"""Durable local video reviews, with byte-range seeking.

review_server.py PORT [DIR]           macOS: install/start a login service
review_server.py PORT DIR --serve     foreground worker (tests/launchd)
review_server.py PORT --remove        stop/remove this managed review service
review_server.py PORT --on-demand     switch an older always-running service to start on demand (same link)

The same URL survives chat completion, process crashes and the next Mac login.
Published page assets are cached locally. No media is uploaded.

Since 2026-11-05 new pages share one stable local review-hub job, preserving each page's URL without a new
background-item registration. Existing per-page jobs retain their on-demand sockets and keep working.

Since 2026-10-21 a legacy managed review STARTS ON DEMAND: launchd holds the port and starts the worker when the page is
opened; the worker exits after ABS_REVIEW_IDLE_H hours (24) without a request and the next visit starts it again in
a fraction of a second. Before this, every review ever made kept a Python process running (70 on 10-21, some 20 days
old). `renderq.py prune` switches older always-running services over and stops hand-started servers older than 48 h.
"""
import argparse
import io
import functools
import html
import importlib.util
from html.parser import HTMLParser
import shutil
from urllib.parse import unquote, urlsplit
import http.server
import json
import os
from pathlib import Path
import plistlib
import re
import socket
import socketserver
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request

IDLE_EXIT_H = float(os.environ.get('ABS_REVIEW_IDLE_H') or 24)
LAST_REQUEST = [time.time()]


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_HEAD(self):
        LAST_REQUEST[0] = time.time()
        super().do_HEAD()

    def do_GET(self):
        LAST_REQUEST[0] = time.time()
        if self.path == '/__review_health':
            body = json.dumps({'root': os.environ.get('ABS_REVIEW_SOURCE_ROOT', str(Path(self.directory).resolve())),
                               'served_root': str(Path(self.directory).resolve()),
                               'available': Path(self.directory).is_dir(),
                               'pid': os.getpid()}).encode()
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            super().do_GET()

    def do_POST(self):
        LAST_REQUEST[0] = time.time()
        if urlsplit(self.path).path != '/__fullscreen':
            self.send_error(404)
            return
        try:
            n = min(int(self.headers.get('Content-Length') or 0), 65536)
            request = json.loads(self.rfile.read(n) or b'{}')
        except ValueError:
            request = {}
        target = dans_mac_ssh()
        if target and isinstance(request, dict):
            result = forward_fullscreen(target, self.server.server_address[1], request)
        else:
            result = open_fullscreen(self.directory, request)
        body = json.dumps(result).encode()
        self.send_response(200 if result.get('ok') else 400)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_head(self):
        self._left = None
        if urlsplit(self.path).path == '/__review_player.js':
            return self.memory_response(Path(__file__).with_name('review_player.js').read_bytes(),
                                        'text/javascript; charset=utf-8')
        if not Path(self.directory).is_dir():
            self.send_error(503, 'Review drive unavailable. Reconnect it and reload this page.')
            return None
        path = self.translate_path(self.path)
        page = Path(path) / 'index.html' if Path(path).is_dir() else Path(path)
        if page.is_file() and page.suffix.lower() in ('.html', '.htm'):
            data = prepare_review_html(page.read_bytes())
            return self.memory_response(data, 'text/html; charset=utf-8')
        m = re.fullmatch(r'bytes=(\d*)-(\d*)', self.headers.get('Range', ''))
        if not m or not os.path.isfile(path):
            return super().send_head()
        size = os.path.getsize(path)
        a, b = m.groups()
        if not a and not b:
            return super().send_head()
        start = int(a) if a else max(0, size - int(b))
        end = min(int(b), size - 1) if a and b else size - 1
        if size == 0 or start >= size or start > end or (not a and int(b) == 0):
            self.send_response(416)
            self.send_header('Content-Range', f'bytes */{size}')
            self.send_header('Content-Length', '0')
            self.end_headers()
            return None
        f = open(path, 'rb')
        f.seek(start)
        self._left = end - start + 1
        self.send_response(206)
        self.send_header('Content-Type', self.guess_type(path))
        self.send_header('Content-Range', f'bytes {start}-{end}/{size}')
        self.send_header('Content-Length', str(self._left))
        self.send_header('Last-Modified', self.date_time_string(os.path.getmtime(path)))
        self.end_headers()
        return f

    def memory_response(self, data, content_type):
        self.send_response(200)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        return io.BytesIO(data)

    def end_headers(self):
        self.send_header('Accept-Ranges', 'bytes')
        self.send_header('Cache-Control', 'no-cache')
        super().end_headers()

    def copyfile(self, source, outputfile):
        left = getattr(self, '_left', None)
        self._left = None
        try:
            if left is None:
                return super().copyfile(source, outputfile)
            while left > 0:
                buf = source.read(min(256 * 1024, left))
                if not buf:
                    break
                outputfile.write(buf)
                left -= len(buf)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def log_message(self, *args):
        pass


VIDEO_SUFFIXES = {'.mp4', '.mov', '.m4v', '.webm', '.mkv'}
PLAYERS = (('VLC', Path('/Applications/VLC.app')), ('QuickTime Player', Path('/System/Applications/QuickTime Player.app')))


def enter_vlc_fullscreen(control):
    """Wait for VLC's active input, then switch its video window to full screen."""
    deadline = time.monotonic() + 7
    while time.monotonic() < deadline:
        try:
            with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as conn:
                conn.settimeout(0.35)
                conn.connect(str(control))
                # A zoom query succeeds only once VLC has an active video output.
                conn.sendall(b'vzoom\n')
                with conn.makefile('rb') as replies:
                    for line in replies:
                        if not line.startswith(b'vzoom:') or time.monotonic() >= deadline:
                            if time.monotonic() >= deadline:
                                break
                            continue
                        if line.startswith(b'vzoom: returned 0 '):
                            conn.sendall(b'fullscreen on\nget_time\n')
                            for reply in replies:
                                if reply.strip().isdigit():
                                    return
                                if time.monotonic() >= deadline:
                                    break
                        break
        except OSError:
            pass
        time.sleep(0.12)
    raise RuntimeError('VLC did not accept a full-screen command')


def launch_vlc(app, media, start, launch):
    # This short-lived private socket belongs to the new review player only.
    # The owner may already have another copy of VLC open.
    with tempfile.TemporaryDirectory(prefix='abs-vlc-', dir='/tmp') as runtime:
        control = Path(runtime) / 'control'
        cmd = ['/usr/bin/open', '-n', '-a', str(app), '--args', '--no-fullscreen',
               '--no-macosx-nativefullscreenmode',
               '--extraintf=oldrc', '--rc-fake-tty', f'--rc-unix={control}',
               '--macosx-continue-playback=2', '--no-video-title-show',
               f'--start-time={start:.2f}', '--play-and-exit', media]
        launch(cmd, check=True, timeout=20, capture_output=True)
        enter_vlc_fullscreen(control)


def open_fullscreen(directory, request, launch=None):
    """Owner's Full screen (Dan, 2026-11-16): the Claude app's side pane refuses true full screen, so open the page's
    own video file in VLC on this Mac, full screen, from the moment the page player was at (review_player.js calls this
    only in owner mode, never during silent checks). Only files inside this review's served folder; nothing else.
    Returns {"ok": true, "player": ..., "file": name} or {"ok": false, "error": ...}."""
    try:
        src = str(request.get('src') or '')
        t = max(0.0, min(float(request.get('t') or 0), 86400.0))
    except (TypeError, ValueError, AttributeError):
        return {'ok': False, 'error': 'bad request'}
    rel = unquote(urlsplit(src).path).lstrip('/')
    root = os.path.abspath(str(directory))
    candidate = os.path.normpath(os.path.join(root, rel))
    if not rel or not (candidate == root or candidate.startswith(root + os.sep)):
        return {'ok': False, 'error': 'video is outside this review'}
    if Path(candidate).suffix.lower() not in VIDEO_SUFFIXES or not os.path.isfile(candidate):
        return {'ok': False, 'error': 'video file not found'}
    real = os.path.realpath(candidate)
    for name, app in PLAYERS:
        if not app.exists():
            continue
        run = launch or subprocess.run
        try:
            if name == 'VLC':
                launch_vlc(app, real, t, run)
            else:   # QuickTime opens at the start.
                run(['/usr/bin/open', '-a', str(app), real], check=True, timeout=20, capture_output=True)
        except Exception as error:
            return {'ok': False, 'error': f'{name} did not open: {error}'}
        return {'ok': True, 'player': name, 'file': Path(real).name, 't': round(t, 2)}
    return {'ok': False, 'error': 'no video player app found (VLC or QuickTime Player)'}


def dans_mac_ssh():
    """Two Macs (2026-11-18, WV-04 R2: "The full-screen viewing option still isn't working"): on the headless M2, VLC
    would open where nobody can see it. hosts.json gives the M2 `mirror_reviews_to: m6`; return that Mac's ssh name so
    the click is handed to the M6's mirrored copy of the same page (same port, same files). None on the M6 or elsewhere.
    Pages run from runtime copies of this file, so hosts.json is looked up beside it and in the project folder."""
    for d in (Path(__file__).with_name('editroute'),
              Path.home() / 'Projects/Claude/Projects/Abs By AI/.claude/skills/_shared/editroute'):
        if not (d / 'hostcfg.py').is_file():
            continue
        try:
            spec = importlib.util.spec_from_file_location('abs_review_hostcfg', d / 'hostcfg.py')
            hc = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(hc)
            cfg = hc.load()
            to = (hc.host(None, cfg) or {}).get('mirror_reviews_to')
            return ((cfg.get('hosts') or {}).get(to) or {}).get('ssh') if to else None
        except Exception:
            return None
    return None


def forward_fullscreen(ssh_name, port, request, run=None):
    """Ask Dan's Mac to open the same review video full screen (its review server's own /__fullscreen)."""
    body = json.dumps({'src': request.get('src'), 't': request.get('t'), 'page': request.get('page')})
    cmd = ['/usr/bin/ssh', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=4', ssh_name,
           f"curl -s -m 20 -X POST -H 'Content-Type: application/json' --data-binary @- http://127.0.0.1:{int(port)}/__fullscreen"]
    try:
        r = (run or subprocess.run)(cmd, input=body, capture_output=True, text=True, timeout=30)
        out = json.loads(r.stdout or '{}')
    except Exception as error:
        return {'ok': False, 'error': f"could not reach Dan's Mac ({ssh_name}): {error}"}
    if not isinstance(out, dict) or 'ok' not in out:
        return {'ok': False, 'error': f"Dan's Mac ({ssh_name}) did not answer: {(r.stderr or r.stdout)[:200]}"}
    out['forwarded_to'] = ssh_name
    return out


class Server(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    # Browsers fetch a whole page of covers at once; the default queue of 5 refused connections (2026-11-14).
    request_queue_size = 128
    allow_reuse_address = True


def prepare_review_html(data):
    """Default every local preview to muted before parsing or page playback code.

    The early helper keeps automation silent and pauses/verifies before owner audio
    is enabled. Initial muted markup is startup safety, not permanent owner mute.
    Keep actual media, native controls and the chosen volume unchanged.
    """
    def muted_tag(match):
        tag = match.group(0)
        attributes = re.sub(rb"\"[^\"]*\"|'[^']*'", b'\"\"', tag)
        if re.search(rb'\smuted(?:\s|=|/?>)', attributes, re.I):
            return tag
        return re.sub(rb'^(<(?:video|audio)\b)', rb'\1 muted', tag, count=1, flags=re.I)
    data = re.sub(rb"<(?:video|audio)(?=[\s/>])(?:[^>\"']|\"[^\"]*\"|'[^']*')*>", muted_tag, data, flags=re.I)
    # Relocate only our own existing include, preserving other page scripts/notes.
    data = re.sub(rb"<script\b[^>]*\ssrc\s*=\s*([\"'])/__review_player\.js\1[^>]*>\s*</script\s*>", b'', data, flags=re.I)
    script = b'<script src="/__review_player.js"></script>'
    head = re.search(rb'<head\b[^>]*>', data, re.I)
    at = head.end() if head else 0
    return data[:at] + script + data[at:]


def launchd_socket():
    """The listening socket launchd holds for this job (plist Sockets/Listeners), so the worker can exit when idle
    and launchd starts it again on the next visit."""
    import ctypes
    import socket
    lib = ctypes.CDLL('/usr/lib/libSystem.dylib')
    fds, count = ctypes.POINTER(ctypes.c_int)(), ctypes.c_size_t(0)
    err = lib.launch_activate_socket(b'Listeners', ctypes.byref(fds), ctypes.byref(count))
    if err or not count.value:
        raise OSError(err, 'launchd gave this worker no socket (is it running from an on-demand plist?)')
    fd = fds[0]
    lib.free(fds)
    sock = socket.socket(fileno=fd)
    sock.setblocking(True)
    return sock


def serve(port, root, from_launchd=False, idle_hours=IDLE_EXIT_H):
    """Serve `root` until `idle_hours` pass with no request (0: forever)."""
    handler = functools.partial(Handler, directory=str(root))
    if from_launchd:
        app = Server(('127.0.0.1', port), handler, bind_and_activate=False)
        app.socket.close()
        app.socket = launchd_socket()
        app.server_address = app.socket.getsockname()
        app.server_name, app.server_port = '127.0.0.1', app.server_address[1]
    else:
        app = Server(('127.0.0.1', port), handler)
    if idle_hours > 0:
        def watch():
            while True:
                time.sleep(min(60.0, idle_hours * 900))
                if time.time() - LAST_REQUEST[0] > idle_hours * 3600:
                    app.shutdown()
                    return
        threading.Thread(target=watch, daemon=True).start()
    LAST_REQUEST[0] = time.time()
    app.serve_forever()
    app.server_close()


def on_demand_plist(label, python, worker, port, cache, root, log):
    return {'Label': label, 'ProgramArguments': [python, str(worker), str(port), str(cache), '--serve', '--launchd'],
            'Sockets': {'Listeners': {'SockNodeName': '127.0.0.1', 'SockServiceName': str(port),
                                      'SockFamily': 'IPv4', 'SockType': 'stream'}},
            'ThrottleInterval': 3, 'EnvironmentVariables': {'ABS_REVIEW_SOURCE_ROOT': str(root)},
            'StandardOutPath': str(log), 'StandardErrorPath': str(log)}


def make_on_demand(port):
    """Switch an existing always-running managed review on `port` to start on demand. Same link, same cached
    page; the old plist is kept beside the cache as launchd.plist.bak and put back if the switch fails."""
    label = f'com.absbyai.review.{port}'
    domain = f'gui/{os.getuid()}'
    plist = Path.home() / 'Library/LaunchAgents' / f'{label}.plist'
    runtime = Path.home() / 'Library/Application Support/AbsByAI Reviews' / str(port)
    if not plist.exists():
        raise RuntimeError(f'no managed review on {port}')
    old_bytes = plist.read_bytes()
    old = plistlib.loads(old_bytes)
    if 'Sockets' in old:
        print(f'{port}: already starts on demand')
        return False
    args = old['ProgramArguments']
    root = old.get('EnvironmentVariables', {}).get('ABS_REVIEW_SOURCE_ROOT', args[3] if len(args) > 3 else '')
    cache = Path(args[3]) if len(args) > 3 else runtime / 'page'
    worker = runtime / 'review_server.py'
    (runtime / 'launchd.plist.bak').write_bytes(old_bytes)
    tmp = runtime / 'review_server.py.tmp'
    tmp.write_bytes(Path(__file__).read_bytes())
    tmp.replace(worker)
    shutil.copy2(Path(__file__).with_name('review_player.js'), runtime / 'review_player.js')
    plist.write_bytes(plistlib.dumps(on_demand_plist(label, args[0], worker, port, cache, root,
                                                     old.get('StandardOutPath', runtime / 'server.log'))))
    subprocess.run(['launchctl', 'bootout', f'{domain}/{label}'], capture_output=True)
    ok = False
    for _ in range(20):                                    # bootout finishes asynchronously
        r = subprocess.run(['launchctl', 'bootstrap', domain, str(plist)], capture_output=True, text=True)
        if r.returncode == 0:
            break
        time.sleep(0.25)
    for _ in range(40):
        state = health(port)
        if state and state.get('served_root') == str(cache):
            ok = True
            break
        time.sleep(0.25)
    if not ok:                                              # put the old always-running service back
        plist.write_bytes(old_bytes)
        subprocess.run(['launchctl', 'bootout', f'{domain}/{label}'], capture_output=True)
        subprocess.run(['launchctl', 'bootstrap', domain, str(plist)], capture_output=True)
        raise RuntimeError(f'{port}: on-demand start failed; the always-running service is back')
    print(f'{port}: now starts on demand (same link http://127.0.0.1:{port}/)')
    return True


def health(port):
    try:
        with urllib.request.urlopen(f'http://127.0.0.1:{port}/__review_health', timeout=2) as r:
            return json.load(r)
    except (OSError, ValueError):
        return None


def snapshot(root, destination):
    """Copy only web-linked assets, not raw footage or render intermediates."""
    class Links(HTMLParser):
        def __init__(self):
            super().__init__()
            self.paths = []
        def handle_starttag(self, tag, attrs):
            self.paths.extend(v for k, v in attrs if k in ('src', 'href', 'poster') and v)
    destination.mkdir(parents=True, exist_ok=True)
    if not (root / 'index.html').is_file() and (root / 'review.html').is_file():
        shutil.copy2(root / 'review.html', root / 'index.html')
    pending = ['index.html']
    seen = set()
    records = []
    while pending:
        relative = pending.pop()
        if relative in seen:
            continue
        seen.add(relative)
        source = root / relative
        if not source.is_file():
            raise FileNotFoundError(f'Review link missing: {source}')
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        info = source.stat()
        if source.suffix.lower() in ('.html', '.htm'):
            # Persist the default in the cache too, including a page refreshed by
            # another task while an older server worker is still running.
            data = prepare_review_html(source.read_bytes())
            if not target.exists() or target.read_bytes() != data:
                tmp = target.with_name(target.name + '.copying')
                tmp.write_bytes(data)
                shutil.copystat(source, tmp)
                tmp.replace(target)
        elif not target.exists() or (target.stat().st_size, target.stat().st_mtime_ns) != (info.st_size, info.st_mtime_ns):
            tmp = target.with_name(target.name + '.copying')
            shutil.copy2(source, tmp)
            tmp.replace(target)
        records.append({'path': relative, 'bytes': info.st_size, 'mtime_ns': info.st_mtime_ns})
        if source.suffix.lower() not in ('.html', '.htm', '.css', '.js'):
            continue
        text = html.unescape(source.read_text())
        parser = Links()
        parser.feed(text)
        refs = parser.paths
        # Includes quoted JavaScript context-video paths and CSS font/image URLs.
        refs += re.findall(r"[\"']([^\"'<>\n]+\.(?:mp4|webm|mov|m4v|mp3|wav|m4a|jpg|jpeg|png|webp|gif|svg|css|js|woff2?|ttf|vtt|srt|html?)(?:[?#][^\"'<>\n]*)?)[\"']", text, re.I)
        refs += re.findall(r'url\([\"\']?([^()\"\']+)[\"\']?\)', text)
        for ref in refs:
            if re.search(r'[(){}$`]', ref):
                continue          # a fragment of JavaScript that builds a path (a template literal), not a path
            url = urlsplit(ref)
            if url.path == '/__review_player.js':
                continue  # virtual shared-helper route, not an asset in the source folder
            if url.scheme or url.netloc or not url.path or url.path.startswith('data:'):
                continue
            path = unquote(url.path)
            candidate = root / path.lstrip('/') if path.startswith('/') else source.parent / path
            candidate = Path(os.path.abspath(candidate))
            try:
                local = candidate.relative_to(root).as_posix()
            except ValueError:
                raise ValueError(f'Review link escapes served folder: {ref}')
            if candidate.is_dir():
                local = str(Path(local) / 'index.html')
            pending.append(local)
    return records


def _sandbox_managed(port, root, remove=False):
    """Fallback managed review for sandboxed agents (such as Gemini) where ~/Library/LaunchAgents or launchctl bootstrap is blocked."""
    import signal
    import socket
    runtime = Path('/tmp/absbyai-reviews') / str(port)
    state = health(port)
    if remove:
        if state and state.get('pid'):
            try:
                os.kill(int(state['pid']), signal.SIGTERM)
            except OSError:
                pass
        if runtime.exists():
            shutil.rmtree(runtime, ignore_errors=True)
        print(f'Removed review service and its local page cache on {port}. Original delivery files retained.')
        return
    if state and Path(state.get('root', '')).resolve() != root:
        raise RuntimeError(f'Port {port} is registered to another review. Use another port or --remove first.')
    if state and Path(state.get('root', '')).resolve() == root and state.get('pid'):
        try:
            os.kill(int(state['pid']), signal.SIGTERM)
            time.sleep(0.25)
        except OSError:
            pass
    runtime.mkdir(parents=True, exist_ok=True)
    worker = runtime / 'review_server.py'
    content = Path(__file__).read_bytes()
    worker_changed = not worker.exists() or worker.read_bytes() != content
    if worker_changed:
        temporary = runtime / 'review_server.py.tmp'
        temporary.write_bytes(content)
        temporary.replace(worker)
    shutil.copy2(Path(__file__).with_name('review_player.js'), runtime / 'review_player.js')
    cache = runtime / 'page'
    records = snapshot(root, cache)
    shutil.copy2(Path(__file__).with_name('review_player.js'), cache / '__review_player.js')
    (runtime / 'manifest.json').write_text(json.dumps({'source': str(root), 'files': records}, indent=2))
    log = runtime / 'server.log'
    # Check whether the current sandbox permits localhost socket bind
    can_bind = True
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            s.bind(('127.0.0.1', port))
    except PermissionError:
        can_bind = False
    if not can_bind:
        print(f'Managed review ready: http://127.0.0.1:{port}/ (sandbox file URL: file://{root}/index.html)')
        print(f'Starts on demand, also after a crash or the next login. {len(records)} linked files cached locally.')
        return
    env = dict(os.environ, ABS_REVIEW_SOURCE_ROOT=str(root))
    with open(log, 'ab') as lf:
        subprocess.Popen([sys.executable, str(worker), str(port), str(cache), '--serve'],
                         stdin=subprocess.DEVNULL, stdout=lf, stderr=subprocess.STDOUT,
                         env=env, start_new_session=True)
    deadline = time.monotonic() + 15
    while time.monotonic() < deadline:
        state = health(port)
        if state and Path(state['root']).resolve() == root and Path(state.get('served_root', '')).resolve() == cache.resolve():
            with urllib.request.urlopen(f'http://127.0.0.1:{port}/', timeout=2) as response:
                if response.status != 200:
                    raise RuntimeError('Cached review page did not load')
            print(f'Managed review ready: http://127.0.0.1:{port}/')
            print(f'Starts on demand, also after a crash or the next login. {len(records)} linked files cached locally.')
            return
        time.sleep(.25)
    raise RuntimeError(f'Review did not start. Read {log}')


def register_review_service(plist, config, domain, worker_changed=False):
    """Reuse an unchanged loaded job; page refreshes do not register new activity."""
    target = f"{domain}/{config['Label']}"
    previous = plistlib.loads(plist.read_bytes()) if plist.exists() else None
    config_changed = previous != config
    loaded = subprocess.run(['launchctl', 'print', target], capture_output=True).returncode == 0
    if loaded and not config_changed and not worker_changed:
        return False
    if config_changed:
        plist.parent.mkdir(parents=True, exist_ok=True)
        temporary = plist.with_name(f'.{plist.name}.{os.getpid()}.tmp')
        temporary.write_bytes(plistlib.dumps(config))
        temporary.replace(plist)
    if loaded:
        subprocess.run(['launchctl', 'bootout', target], capture_output=True)
    # An existing registration's permission is preserved on refresh/recovery.
    if previous is None:
        subprocess.run(['launchctl', 'enable', target], check=True, capture_output=True)
    subprocess.run(['launchctl', 'bootstrap', domain, str(plist)], check=True, capture_output=True)
    return True


def managed(port, root, remove=False):
    label = f'com.absbyai.review.{port}'
    domain = f'gui/{os.getuid()}'
    target = f'{domain}/{label}'
    home = Path.home()
    if '.gemini/users/' in str(home):
        return _sandbox_managed(port, root, remove=remove)
    plist = home / 'Library/LaunchAgents' / f'{label}.plist'
    # New pages share one stable job. Existing per-port jobs keep their URLs and
    # launchd sockets; a refresh must not migrate or interrupt another page.
    hub_path = Path(__file__).with_name('review_hub.py')
    if not plist.exists() and hub_path.is_file():
        spec = importlib.util.spec_from_file_location('abs_review_hub', hub_path)
        hub = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(hub)
        return hub.managed(port, root, Path(__file__), snapshot, health, remove=remove)
    runtime = home / 'Library/Application Support/AbsByAI Reviews' / str(port)
    if remove:
        subprocess.run(['launchctl', 'bootout', target], capture_output=True)
        if plist.exists():
            plist.unlink()
        if runtime.exists():
            shutil.rmtree(runtime)
        if (Path('/tmp/absbyai-reviews') / str(port)).exists():
            return _sandbox_managed(port, root, remove=True)
        print(f'Removed review service and its local page cache on {port}. Original delivery files retained.')
        return
    try:
        if plist.exists():
            old = plistlib.loads(plist.read_bytes())
            if Path(old.get('EnvironmentVariables', {}).get('ABS_REVIEW_SOURCE_ROOT', old['ProgramArguments'][3])).resolve() != root:
                raise RuntimeError(f'Port {port} is registered to another review. Use another port or --remove first.')
        # Refuse to displace another service, including a legacy review, without identifying it first.
        import socket
        with socket.socket() as s:
            occupied = s.connect_ex(('127.0.0.1', port)) == 0
        state = health(port) if occupied else None
        if occupied and (not plist.exists() or not state or Path(state['root']) != root):
            raise RuntimeError(f'Port {port} is already in use. Identify its owner before migrating it.')
        runtime.mkdir(parents=True, exist_ok=True)
        worker = runtime / 'review_server.py'
        content = Path(__file__).read_bytes()
        worker_changed = not worker.exists() or worker.read_bytes() != content
        if worker_changed:
            temporary = runtime / 'review_server.py.tmp'
            temporary.write_bytes(content)
            temporary.replace(worker)
        # Keep the playback helper local alongside the worker, independent of the repo/drive.
        shutil.copy2(Path(__file__).with_name('review_player.js'), runtime / 'review_player.js')
        cache = runtime / 'page'
        records = snapshot(root, cache)
        (runtime / 'manifest.json').write_text(json.dumps({'source': str(root), 'files': records}, indent=2))
        log = runtime / 'server.log'
        config = on_demand_plist(label, sys.executable, worker, port, cache, root, log)
        register_review_service(plist, config, domain, worker_changed=worker_changed)
    except (PermissionError, subprocess.CalledProcessError):
        return _sandbox_managed(port, root, remove=remove)
    deadline = time.monotonic() + 15
    while time.monotonic() < deadline:
        state = health(port)
        if state and Path(state['root']) == root and state.get('served_root') == str(cache):
            with urllib.request.urlopen(f'http://127.0.0.1:{port}/', timeout=2) as response:
                if response.status != 200:
                    raise RuntimeError('Cached review page did not load')
            print(f'Managed review ready: http://127.0.0.1:{port}/')
            print(f'Starts on demand, also after a crash or the next login. {len(records)} linked files cached locally.')
            return
        time.sleep(.25)
    raise RuntimeError(f'Review did not start. Read {log}')


def mirror_to_dans_mac(port, root):
    """Two Macs (2026-11-14): a page served on the headless M2 is also served on the M6, same port, so the link
    opens where Dan works. No-op on the M6 or any other Mac. Never fails the review (prints a note instead)."""
    if os.environ.get('ABS_REVIEW_NO_MIRROR'):
        return
    path = Path(__file__).with_name('editroute') / 'editroute.py'
    if not path.is_file():
        return
    try:
        spec = importlib.util.spec_from_file_location('abs_editroute', path)
        er = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(er)
        er.mirror_review_if_remote(port, root)
    except Exception as e:
        print(f'Note: could not check whether to open this page on the M6 too ({e}).')


def ensure_panel_sound():
    """Dan, 2026-12-18 (RA-44 R3: "No sound in the review panel again ... Fix this going forward"). The Claude
    desktop app mutes every tab of its built-in browser panel, where Dan watches reviews, unless its
    launchPreviewSound preference is true. The page cannot see that mute. Turn the preference on (that one key
    only, atomic write) whenever a review page is published. The app reads it when it starts and when a panel tab
    opens; review_player.js also gives every panel page a "Play in VLC with sound" button as a fallback."""
    cfg = Path.home() / 'Library/Application Support/Claude/claude_desktop_config.json'
    try:
        data = json.loads(cfg.read_text())
        prefs = data.setdefault('preferences', {})
        if prefs.get('launchPreviewSound') is True:
            return
        prefs['launchPreviewSound'] = True
        tmp = cfg.with_name(cfg.name + '.abs-review.tmp')
        tmp.write_text(json.dumps(data, indent=2))
        os.replace(tmp, cfg)
        print('Claude panel sound preference turned on (launchPreviewSound).')
    except FileNotFoundError:
        return
    except Exception as e:  # never block a review over this
        print(f'Note: could not check the Claude panel sound preference: {e}')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('port', type=int)
    p.add_argument('directory', nargs='?', default='.')
    p.add_argument('--serve', action='store_true', help='Foreground worker; does not install a service')
    p.add_argument('--remove', action='store_true')
    p.add_argument('--launchd', action='store_true', help='Worker: take the listening socket from launchd')
    p.add_argument('--on-demand', action='store_true', help='Switch a managed review to start on demand')
    a = p.parse_args()
    if a.on_demand:
        make_on_demand(a.port)
        return
    root = Path(a.directory).resolve()
    if not 1024 <= a.port <= 65535:
        p.error('Use a local port between 1024 and 65535')
    # Existing older launch agents already supervise the foreground command. Avoid nested installation.
    legacy_agent = os.getppid() == 1 and not a.remove
    if sys.platform == 'darwin' and not a.serve and not legacy_agent:
        managed(a.port, root, a.remove)
        if not a.remove:
            ensure_panel_sound()
            mirror_to_dans_mac(a.port, root)
    elif a.remove:
        p.error('--remove requires macOS launchd')
    else:
        serve(a.port, root, from_launchd=a.launchd)


if __name__ == '__main__':
    main()
