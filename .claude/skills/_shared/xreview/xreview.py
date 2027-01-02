#!/usr/bin/env python3
"""Blind subscription reviews. No publishing, editor changes or automatic retry."""
import argparse
import concurrent.futures
import contextlib
import datetime as dt
import difflib
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import selectors
import subprocess as sp
import sys
import tempfile
import time
import uuid
import conservation as policy_rules
import astra_pause

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get('EDIT_QUEUE_PROJECT_ROOT', HERE.parents[3]))
SKILLS = ROOT/'.claude/skills'
# Newest version of each reviewer (Dan, 2026-12-21). On a new release change it here and add the old id to EARLIER.
MODELS = dict(duet='Duet (promo-only)', opus='claude-opus-5-6', fable='claude-fable-5-2',
              astra='gpt-6.3-astra', neon='gemini-4-neon-high')
# Versions whose finished receipts stay valid. Never used for a new review.
EARLIER = dict(opus={'claude-opus-5-5'})
def accepted(name):
    return {MODELS[name]} | EARLIER.get(name, set())
WATCH = {'astra', 'neon'}
PAIRS = dict(opus=['astra', 'neon'], fable=['astra', 'neon'],
             neon=['opus', 'astra'], astra=['opus', 'neon'], sol=['opus', 'neon'])
LOCK = Path.home() / '.absbyai-editroute' / 'agy.lock'
ALERT = re.compile(r'\bwarn(?:ing)?\b|⚠|suspend(?:ed)?|suspension|unusual activity|verify your|verification (?:required|prompt)|identity check|captcha', re.I)


def route(editor, tier, only=None, short=False):
    return policy_rules.route(editor,tier,only,'','',policy_rules.now())[0]


def legacy_route(editor, tier, only=None, short=False):
    if only:
        names = only.split(',')
        if len(set(names)) != len(names) or set(names) - MODELS.keys():
            raise ValueError('Expected unique reviewer names from ' + ','.join(MODELS))
        return names
    names = PAIRS[editor].copy()
    # The explicit critical Opus row includes Fable. Never ask Fable to review itself.
    if tier == 'critical' and editor != 'fable':
        names.insert(0, 'fable')
    elif tier == 'routine' and short and 'opus' in names:
        names.remove('opus')
    return names


def classify(job, kind=''):
    label = re.sub(r'[^A-Z0-9]+', ' ', (job + ' ' + kind).upper())
    if re.search(r'\b(CLIENT|SRM|JV|JOINT VIGOR|VSL|UPSELLS?|OTO|WEBSITE|WEB VIDEO|WV|RA|AV|AS|SA|AD|ADS|PAID ADVERTISING|SHORTAD)(?=\d|\b)', label):
        return 'critical'
    return 'routine'


# Daniel's temporary Claude-budget exception, expressed in UTC (Central: Sat
# Dec 12 6:44:33 p.m. through Thu Dec 17 10:00 a.m.). The old routing table
# resumes automatically; a completed in-window review remains hash-valid.
ORGANIC_PAUSE_START = dt.datetime(2026, 12, 13, 0, 44, 33, tzinfo=dt.timezone.utc)
ORGANIC_PAUSE_END = dt.datetime(2026, 12, 17, 16, tzinfo=dt.timezone.utc)
ORGANIC_ROUTE = 'codex-organic-astra-neon-20261212'


def organic_exception(editor, job, kind, at):
    if editor not in ('astra', 'sol') or not ORGANIC_PAUSE_START <= at < ORGANIC_PAUSE_END:
        return False
    if classify(job, kind) != 'routine':
        return False  # No ad, website video, upsell, VSL or client exception.
    label = re.sub(r'[^A-Z0-9]+', ' ', (job + ' ' + kind).upper())
    return bool(re.search(r'\b(?:(?:RO|DS|SL) \d+|SFC|SFL|LFC|ORGANIC|'
                          r'SHORT FORM CONTENT|LONG FORM CONTENT)\b', label))


def review_route(editor,tier,only,short,job,kind,at,**kw):
    return policy_rules.route(editor,tier,only,job,kind,at,**kw)


def receipt_route(m, editor, job_name):
    stamp = m.get('review_route')
    if not stamp:
        if not m.get('reviewed_at') or dt.datetime.fromisoformat(m['reviewed_at']) >= policy_rules.INSTALLED:
            raise ValueError('Missing policy evidence')
        return legacy_route(editor, m['tier'], short=m['short'])
    at = dt.datetime.fromisoformat(stamp['at'])
    if stamp.get('policy') in policy_rules.RECEIPT_POLICIES:
        if at>=policy_rules.FABLE_PAUSE and 'fable' in stamp.get('approved',[]):
            raise ValueError('Standing Fable permission expired before this review')
        if 'fable' in stamp.get('approved',[]) and not re.fullmatch(r'standing:[a-f0-9]{64}',stamp.get('authorization') or ''):
            raise ValueError('Missing Fable policy evidence')
        if stamp['policy']==policy_rules.ALL_OPUS_POLICY:
            choice=stamp.get('assignment') or {}
            key=stamp['job'].split()[0].upper()
            if (at<policy_rules.ALL_OPUS_AT or stamp.get('video_fable') or stamp.get('duet_exhaustion') is not None
                    or stamp.get('promo_for_opus') or choice!=policy_rules.all_opus_assignment(key,m['round'],m['sha256'])):
                raise ValueError('Invalid Opus High assignment evidence')
            names,provider=policy_rules.roster(editor,m['tier'],choice,stamp['paused'])
            if stamp.get('authorization')!=(policy_rules.video_permission(
                    stamp['job'],stamp['kind'],m['round'],m['sha256']) if provider else None):
                raise ValueError('Incomplete Opus High assignment')
        elif stamp['policy']==policy_rules.PROMO_POLICY:
            choice=stamp.get('assignment') or {}
            key=stamp['job'].split()[0].upper()
            exhausted=stamp.get('duet_exhaustion')
            if (at<policy_rules.PROMO_POLICY_AT or not key or stamp.get('video_fable') or
                (exhausted is not None and (at>=policy_rules.DUET_ONLY_AT or choice.get('category')!='content' or
                    not policy_rules.verified_promo_exhaustion(exhausted,at))) or
                choice!=policy_rules.promo_assignment(key,m['round'],m['sha256'],at,exhausted,kind=stamp['kind'])):
                raise ValueError('Invalid Opus/Duet category evidence')
            names,provider=policy_rules.roster(editor,m['tier'],choice,stamp['paused'])
            if stamp.get('authorization')!=(policy_rules.video_permission(
                    stamp['job'],stamp['kind'],m['round'],m['sha256']) if provider else None):
                raise ValueError('Incomplete Opus/Duet assignment')
        elif stamp['policy']==policy_rules.POLICY:
            if at<policy_rules.BY_CATEGORY:
                raise ValueError('Invalid category policy date')
            choice=stamp.get('assignment') or {}
            if not choice and policy_rules.categories.scoped_viewers(stamp,m['round']):
                names,provider=['neon','astra'],None
            else:
                if (not choice.get('id') or choice['id']!=stamp['job'].split()[0].upper()
                        or choice.get('model') not in ('opus','fable','viewers','playback')
                        or stamp.get('video_fable')!=('fable' in stamp['approved'])):
                    raise ValueError('Missing or invalid category assignment')
                if choice['model']=='playback':
                    if (at<policy_rules.FABLE_PAUSE or choice!=policy_rules.categories.decision(
                            choice['id'],m['round'],m['sha256']) or stamp.get('authorization') is not None):
                        raise ValueError('Invalid playback assignment')
                elif choice.get('override'):
                    if choice!=policy_rules.categories.decision(choice['id'],m['round'],m['sha256'],historical=True):
                        raise ValueError('Unverified reviewer exception')
                elif policy_rules.categories.DEC17.get(choice['category'])!=choice['model']:
                    # The earlier pinned queue assigned short ads to Opus.
                    if not (choice['category']=='short-ad' and choice['model']=='opus'):
                        raise ValueError('Invalid category default')
                names,provider=policy_rules.roster(editor,m['tier'],choice,stamp['paused'])
                if choice['model']=='viewers':
                    if not choice.get('override') or stamp.get('authorization') is not None:
                        raise ValueError('Missing viewing-only approval')
                elif choice['model']!='playback' and (not provider or stamp['authorization']!=
                        policy_rules.video_permission(stamp['job'],stamp['kind'],m['round'],m['sha256'])):
                    raise ValueError('Incomplete Claude assignment')
        else:
            names,provider=policy_rules.select(editor,m['tier'],stamp['job'],stamp['kind'],at,stamp['paused'],
                legacy=stamp['policy']==policy_rules.OLD_POLICY,previous=True,number=m['round'],video_fable=stamp.get('video_fable',False))
        if stamp.get('video_fable') and stamp['authorization']!=policy_rules.video_permission(
                stamp['job'],stamp['kind'],m['round'],m['sha256']):
            raise ValueError('Wrong Fable video or round')
        names,provider=policy_rules.with_promo(names,provider,at,stamp.get('promo_for_opus',False))
        if stamp.get('astra_dropped_at'):
            if not astra_pause.paused(dt.datetime.fromisoformat(stamp['astra_dropped_at'])):
                raise ValueError('Astra was left out outside the pause')
            names=[n for n in names if n!='astra']
        if (names!=stamp['approved'] or stamp['provider']!=provider or stamp['editor']!=editor or
            stamp['tier']!=m['tier'] or stamp['number']!=m['round'] or stamp['digest']!=m['sha256'] or
            at>dt.datetime.fromisoformat(m['reviewed_at']) or type(stamp['paused'])!=bool):
            raise ValueError('Invalid review policy evidence')
        return names
    if (at.tzinfo is None or at>=policy_rules.INSTALLED or stamp.get('policy') != ORGANIC_ROUTE or not
            organic_exception(editor, stamp['job'] + ' ' + job_name, stamp['kind'], at)):
        raise ValueError('Review routing exception does not match job, model or authorized interval')
    return ['astra', 'neon']


def skill(job, kind):
    label = (job + ' ' + kind).lower()
    if re.search(r'client|srm|joint vigor|^jv|vsl|upsell|\boto\b', label):
        return 'client-vsl'
    if re.search(r'\bwv|web', label):
        return 'website-video'
    if re.search('shortad|^(av|as|sa)-', label):
        return 'shortad-from-longform'
    if classify(job, kind) == 'critical':
        return 'ad-edit'
    return 'shorts' if re.search('^(ds|sl|sfc|sfl)-|short', label) else 'longform-edit'


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda: f.read(2**20), b''):
            h.update(block)
    return h.hexdigest()


def read(path):
    return json.loads(Path(path).read_text())


def save(path, obj):
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(obj, indent=2, ensure_ascii=False, allow_nan=False) + '\n')
    tmp.replace(path)


@contextlib.contextmanager
def exclusive(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('a') as handle:
        fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield


@contextlib.contextmanager
def neon_slot(path=LOCK):
    with exclusive(path):
        if path.with_suffix('.STOP').exists():
            raise ValueError('Antigravity stopped. Tell Dan and check both Macs.')
        # Also respect an independently launched official CLI job.
        if sp.run(['pgrep', '-x', 'agy'], stdout=sp.DEVNULL).returncode != 1:
            raise ValueError('Another agy session is active or process check failed. Retry after it ends.')
        yield


@contextlib.contextmanager
def available_google_slot():
    # Optional per-job contention retry. Always require the official exclusive
    # lock, concurrent CLI check and manual stop check. Never retry the body.
    delay=min(5400,max(0,int(os.environ.get('XREVIEW_WAIT_FOR_CLI','0'))))
    deadline=time.monotonic()+delay
    warned=False
    with contextlib.ExitStack() as stack:
        while True:
            try:
                stack.enter_context(neon_slot())
                break
            except (BlockingIOError,ValueError) as exc:
                busy=(isinstance(exc,BlockingIOError) or str(exc).startswith('Another agy session is active'))
                if not busy or time.monotonic()>=deadline:
                    raise
                if not warned:
                    print('Review queued for exclusive CLI access. The open session will finish first.',flush=True)
                    warned=True
                time.sleep(2)
        yield


def validate(value, spec, key='report'):
    t = spec['type']
    if t == 'object':
        if type(value) != dict or set(value) != set(spec['required']):
            raise ValueError('Missing or unexpected fields in ' + key)
        for k, sub in spec['properties'].items():
            validate(value[k], sub, k)
    elif t == 'array':
        if type(value) != list:
            raise ValueError('Invalid ' + key)
        for item in value:
            validate(item, spec['items'], key)
    elif t == 'number':
        if type(value) not in (int, float) or not spec['minimum'] <= value <= spec.get('maximum', sys.float_info.max):
            raise ValueError('Invalid ' + key)
    elif t == 'boolean':
        if type(value) != bool:
            raise ValueError('Invalid ' + key)
    elif not isinstance(value, str) or not value.strip() or value not in spec.get('enum', [value]):
        raise ValueError('Invalid ' + key)


def verify(r, model, duration):
    validate(r, read(HERE / 'schema.json'))
    if not r['complete'] or r['method'] != ('video+audio' if model in WATCH else 'frames+measurements'):
        raise ValueError('Incomplete review or missing required modality: ' + r['evidence'][:500])
    for f in r['findings']:
        ts = f['timestamp']
        if not ts['start'] <= ts['end'] <= duration + 0.1:
            raise ValueError('Timestamp outside delivery')
        if f['severity'] != 'nit' and r['verdict'] == 'SHIP':
            raise ValueError('Unresolved required fix marked SHIP')
    if not r['findings'] and r['verdict'] != 'SHIP':
        raise ValueError('Rejection missing timecoded evidence')


def duplicate(a, b):
    x, y = a['timestamp'], b['timestamp']
    if (a['category'] != b['category'] or
            max(x['start'], y['start']) > min(x['end'], y['end']) + .25):
        return False
    def normalize(s):
        return ' '.join(sorted(re.findall(r'\w+', s.lower())))
    return difflib.SequenceMatcher(None, normalize(a['finding']), normalize(b['finding'])).ratio() >= .81


def merge(reports, expected):
    findings, failures = [], {}
    ranks = ['nit', 'should-fix', 'blocker']
    for name in expected:
        r = reports.get(name)
        if not r or r.get('error'):
            failures[name] = (r or {}).get('error', 'Missing review')
            continue
        for f in r['findings']:
            group = next((g for g in findings if duplicate(g, f) and name not in g['reviewers']), None)
            if not group:
                group = dict(f, reviewers=[], id='F%d' % (len(findings)+1))
                findings.append(group)
            group['reviewers'].append(name)
            if ranks.index(f['severity']) > ranks.index(group['severity']):
                group.update(f)
    if not (WATCH.intersection(expected) - failures.keys()):
        failures['watch'] = 'No completed review with both picture and sound'
    verdict = 'INCOMPLETE' if failures else ('DOES NOT SHIP' if any(
        reports[n]['verdict'] != 'SHIP' for n in expected) else 'SHIP')
    return dict(reviewers=expected, failures=failures, findings=findings, verdict=verdict)


def markdown(m):
    lines = ['VERDICT: ' + m['verdict'], '', '# ' + m['title'], m['sha256'], '']
    for n, v in m['stats'].items():
        lines.append(f"- {n} · {v['verdict']} · {v['seconds']} s · usage {v['usage'] or 'unavailable'}")
    for n, reason in m['failures'].items():
        lines.append(f'- FAILED {n} · {reason}')
    for f in m['findings']:
        t = f['timestamp']
        stamp = f"{int(t['start']//60)}:{int(t['start']%60):02d}"
        lines += ['', f"## {f['id']} · {stamp} · {t['start']}–{t['end']} s · {f['category']} · {f['severity']}",
                  ', '.join(f['reviewers']) + f" · confidence {f['confidence']}", '',
                  f['finding'], '', f['suggested_fix'], 'Reference: plan.md and VIDEO-RULES.md']
    if m['findings']:
        lines += ['', 'Hold for editor responses. Fixes that change the file require a new exact-file review.']
    if m['test_only']:
        lines += ['', 'Test run only. Cannot authorize delivery.']
    return '\n'.join(lines) + '\n'


def prepare(video, packet, brief, checks, digest, frames, segments=None):
    sys.path.insert(0, str(HERE.parent))
    from deliver.common import FF, FP
    clip = packet / ('clip' + video.suffix.lower())
    clone(video, clip)
    if sha(clip) != digest:
        raise ValueError('Video changed while copying')
    info = json.loads(sp.check_output([FP, '-v', 'error', '-show_entries',
        'format=duration:stream=codec_type,start_time', '-of', 'json', str(clip)]))
    if not {'video', 'audio'} <= {s['codec_type'] for s in info['streams']}:
        raise ValueError('Both video and audio tracks required')
    duration = float(info['format']['duration'])
    import read_windows
    read_windows.add(clip, FF, FP)

    for source, dest in [(brief, 'plan.md'), (checks, 'checks.md'),
                         (SKILLS/'_shared/VIDEO-RULES.md', 'VIDEO-RULES.md'), (HERE/'schema.json', 'schema.json')]:
        shutil.copyfile(source, packet / dest)
    if frames:
        cmd = [FF, '-nostdin', '-hide_banner', '-nostats', '-i', str(clip)]
        audio = sp.run(cmd + ['-vn', '-af', 'aresample=async=1:first_pts=0,ebur128=peak=true:framelog=verbose,silencedetect=n=-40dB:d=0.1',
                              '-f', 'null', '-'], check=True, capture_output=True, text=True).stderr
        (packet/'audio.txt').write_text('Stream timing before padding leading silence to video time zero: ' + json.dumps(info) + '\n' + audio.replace(str(clip), clip.name))
        sp.run(cmd + ['-v', 'error', '-an', '-vf', 'fps=2:start_time=0,scale=480:-2,tile=4x4',
                      '-q:v', '2', str(packet/'sheet-%05d.jpg')], check=True)
        if not list(packet.glob('sheet-*.jpg')):
            raise ValueError('No frame sheets')
    # Neighbouring frames at full size, for every reviewer. The sheets above cannot show texture that flickers.
    import texture_frames
    stamp = Path(str(video) + '.deliver_gate.json')
    wanted = texture_frames.segments(read(segments), digest, duration) if segments else []
    if stamp.is_file():
        wanted += [s for s in texture_frames.segments(read(stamp), digest, duration) if s not in wanted]
    texture_frames.emit(clip, FF, wanted)
    if os.environ.get('XREVIEW_EXACT_AV_INDEX'):
        import exact_views
        manifest = exact_views.stage(clip, digest, Path(os.environ['XREVIEW_EXACT_AV_INDEX']),
                                     packet/'exact', FP, clone, sha)
        if os.environ.get('XREVIEW_NEON_DECODES'):
            import reader_decodes
            reader_decodes.stage(packet/'exact', Path(os.environ['XREVIEW_NEON_DECODES']),
                                 manifest, FF, FP, clone, sha)
    elif os.environ.get('XREVIEW_NEON_DECODES'):
        raise ValueError('Native decoder views require the verified original packet index')
    return clip.name, duration


def clean_env():
    env = {k:v for k,v in os.environ.items() if not k.startswith(
        ('EDIT_OWNER','EDIT_BATCH_', 'GATE_', 'CODEX_THREAD_ID', 'CODEX_SESSION_ID', 'CLAUDE_CODE_SESSION_ID', 'CLAUDE_CODE_HOST_SESSION_ID', 'OPENAI_', 'CODEX_API_', 'ANTHROPIC_', 'CLAUDE_CODE_USE_', 'CLAUDE_CODE_OAUTH_', 'CLAUDE_CONFIG_DIR', 'CLAUDE_CODE_API_KEY', 'GEMINI_', 'GOOGLE_', 'VERTEX_'))}


    # launchd and ssh do not inherit the interactive PATH.
    env.pop('ABS_REVIEW_PACKET',None)
    env.pop('XREVIEW_EXACT_AV_INDEX',None)
    env['PATH'] = os.pathsep.join([
        str(Path.home()/'.absbyai-edit-runtime/tools/0.177.1/bin'),
        str(Path.home()/'.local/bin'),
        '/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS',
        '/Applications/Codex.app/Contents/Resources', env.get('PATH', os.defpath)])
    return env


def command(name, folder, prompt, env):
    if name=='duet':
        raise ValueError('Duet requires a verified private promotional review in the signed-in browser')
    model = MODELS[name]
    def status(*cmd):
        p = sp.run(cmd, env=env, capture_output=True, text=True, timeout=30, check=True)
        return p.stdout + p.stderr
    if name == 'astra':
        if 'Logged in using ChatGPT' not in status('codex', 'login', 'status'):
            raise ValueError('ChatGPT subscription login required')
        return ['codex','exec','-m',model,'-c','service_tier="default"','-c','model_reasoning_effort="high"',
                '-c','model_provider="openai"','-s','read-only','--skip-git-repo-check','--ephemeral',
                '--json','--output-schema','schema.json',prompt]
    if name!='neon':
        provider=policy_rules.guard(name)
        if provider!='claude-max':
            raise ValueError('Direct included Claude subscription required')
    if name == 'neon':
        return ['agy','--model',model,'--disable-slash-commands','--output-format','json',
                '--json-schema',str(folder/'schema.json'),'--print-timeout','90m','--add-dir',str(folder),'-p',prompt]
    auth = sp.run(['claude','auth','status'],env=env,cwd=folder,capture_output=True,text=True,timeout=30)
    info = json.loads(auth.stdout or '{}')
    if (auth.returncode or info.get('loggedIn') is not True or info.get('authMethod')!='claude.ai'
            or info.get('apiProvider')!='firstParty' or info.get('subscriptionType') not in ('max','ultra')
            or info.get('apiKeySource')):
        raise ValueError('Direct Claude subscription login required on '+policy_rules.HOST)
    # Record only the verified plan and provider, never an account identifier.
    policy_rules.CONTEXT.get()['subscription']={k:info[k] for k in ('authMethod','apiProvider','subscriptionType')}
    agents = folder/'.claude/agents'
    agents.mkdir(parents=True)
    shutil.copyfile(HERE.parents[2]/'agents/ra-reviewer.md', agents/'ra-reviewer.md')
    return ['claude','-p','--model',model,'--agent','ra-reviewer','--effort','high','--tools','Read',
            '--disallowedTools','Agent,Task','--allowedTools','Read','--no-session-persistence','--output-format','json','--',prompt]


def response(name, file, record, pages=None):
    if name == 'astra':
        media, refs, text = set(), set(), ''
        for line in file:
            event = json.loads(line)
            if event['type'] == 'turn.completed':
                record['usage'] = event['usage']
            if event['type'] == 'turn.failed':
                raise ValueError(str(event.get('error'))[:400])
            if event['type'] != 'item.completed':
                continue
            it = event['item']
            if it['type'] == 'agent_message':
                text = it['text']
            if it.get('status') == 'completed' and it.get('type') == 'mcp_tool_call':
                if pages is not None:
                    pages.consume(it)
                result = it.get('result') or {}
                if it['tool'].endswith('video_understanding.get_metadata'):
                    meta = result.get('structured_content') or {}
                    if Path(it['arguments'].get('path','')).name == record['clip'] and meta.get('has_audio'):
                        refs.add(meta['source_ref'])
                if it['tool'].endswith('video_understanding.video_view') and it['arguments'].get('source_ref') in refs:
                    media.update(o['type'] for o in result.get('content', []))
        if pages is not None:
            record['exact_pages'] = pages.finish()
        elif not {'image','audio'} <= media:
            raise ValueError('Missing actual video frames or audio from Video Understanding')
    else:
        event = json.load(file)
        record['usage'] = {k:v for k,v in (event.get('usage') or {}).items() if 'tokens' in k and type(v) == int}
        if name=='opus' and record.get('provider')=='antigravity':
            # Some agy versions leave the routing identity out of the compact JSON.
            # Use a second exact-match proof only for those versions. Conflicts still fail.
            log=record.pop('_google_session_log',None)
            if log and not all(event.get(k) for k in ('model','provider','conversation_id')):
                import google_receipt
                event=google_receipt.supplement(event,record,Path(log),policy_rules.GOOGLE)
            record.update(policy_rules.returned(event))
            text=event['response']
        elif name == 'neon':
            if event.get('status') != 'SUCCESS':
                raise ValueError(str(event.get('error', event.get('status')))[:400])
            text = event['response']
        else:
            if event.get('is_error') or set(event.get('modelUsage', {}))!={MODELS[name]}:
                raise ValueError('Claude review failed or wrong model: ' + str(event.get('result'))[:300])
            if event.get('isExtraUsage') or event.get('is_extra_usage') or event.get('billing_source') in ('extra_usage','api'):
                raise ValueError('Unexpected Claude billing route')
            record['returned_model']=MODELS[name]
            text = event['result']
    if isinstance(text, dict):
        return text
    return json.loads(re.sub(r'^\s*```(?:json)?\s*|\s*```\s*$', '', text))


def clone(src, dest):
    # Local copy-on-write keeps large private exports independent without extra full copies.
    if sys.platform == 'darwin' and sp.run(['/bin/cp','-c',src,dest], stderr=sp.DEVNULL).returncode == 0:
        return dest
    return shutil.copyfile(src, dest)


def google_alert(stream, text):
    """Keep real service alerts distinct from descriptions in a completed video report."""
    if not ALERT.search(text):
        return False
    if stream != 'out':
        return True
    try:
        envelope = json.loads(text)
        if envelope.get('status') != 'SUCCESS' or envelope.get('error'):
            return True
        data = envelope.pop('response')
        if ALERT.search(json.dumps(envelope, ensure_ascii=False)):
            return True
        report = json.loads(data) if isinstance(data, str) else data
        verify(report, 'neon', float('inf'))
        # A physical description in review evidence, e.g. powder suspended in a drink.
        # No substitutions in the stored response, other fields, stderr or provider notices.
        evidence = report.pop('evidence')
        physical = re.compile(r'\bsuspended (?:(?:green |powder )?(?:streaks|specks|particles|flecks|granules|solids|sediment|bubbles|droplets|powder|pulp|clumps)\b|in (?:the )?(?:green )?(?:liquid|water|juice|drink|mixture|fluid)\b)',re.I)
        if ALERT.search(physical.sub('', evidence)) or ALERT.search(json.dumps(report, ensure_ascii=False)):
            return True
        return len(physical.findall(evidence)) != len(ALERT.findall(text))
    except Exception:
        # Classify for logging only. Validation is separate.
        return True


def neon_process(args, folder, env, out, timeout):
    # Read the official CLI streams as they arrive, including warnings before the final JSON.
    deadline = time.monotonic() + timeout
    streams = {'out':bytearray(), 'err':bytearray()}
    with sp.Popen(args, cwd=folder, env=env, stdin=sp.DEVNULL, stdout=sp.PIPE, stderr=sp.PIPE) as proc, selectors.DefaultSelector() as sel:
        sel.register(proc.stdout, selectors.EVENT_READ, 'out')
        sel.register(proc.stderr, selectors.EVENT_READ, 'err')
        try:
            while sel.get_map():
                events = sel.select(max(0, deadline-time.monotonic()))
                if not events:
                    raise TimeoutError('Antigravity review timed out')
                for key, _ in events:
                    chunk = os.read(key.fd, 65536)
                    if not chunk:
                        sel.unregister(key.fileobj)
                        continue
                    streams[key.data].extend(chunk)
            code = proc.wait(timeout=max(0, deadline-time.monotonic()))
        except BaseException:
            if proc.poll() is None:
                proc.kill()
            raise
    # A notice is diagnostic only. Preserve the provider's exit code and full report.
    if any(google_alert(stream, data.decode(errors='replace')) for stream, data in streams.items()):
        print('Google notice in review output. Continuing with normal result checks.', file=sys.stderr, flush=True)
    out.write(streams['out'].decode())
    return sp.CompletedProcess(args, code, stderr=streams['err'].decode(errors='replace'))


def workspace(job):
    # Use the job drive for large exports. Each session sees only its own private copy.
    # XREVIEW_TMP: an internal-disk folder for reviewer CLIs launched where the job drive is unreadable
    # (a GUI-session launchd agent has no removable-volume access on the M2).
    if os.environ.get('XREVIEW_TMP'):
        scratch = Path(os.environ['XREVIEW_TMP'])
        scratch.mkdir(mode=0o700, parents=True, exist_ok=True)
        return str(scratch)
    if str(job).startswith('/Volumes/'):
        # Stay outside the job tree so local agent discovery cannot ingest job instructions.
        scratch = Path('/Volumes') / job.parts[2] / '.xreview-tmp'
        scratch.mkdir(mode=0o700, exist_ok=True)
        return str(scratch)
    return None


def review(name, packet, clip, duration, digest, timeout, signal=None):
    start = time.monotonic()
    rec = dict(model=MODELS[name], clip=clip, sha256=digest, usage=None,
               provider={'neon':'antigravity','astra':'chatgpt'}.get(name))
    c=policy_rules.CONTEXT.get()
    logged=False
    try:
        if name=='astra' and astra_pause.paused(policy_rules.now()) and not (c or {}).get('astra_requested'):
            raise ValueError(astra_pause.MESSAGE)
        if name not in WATCH:
            rec['provider']=policy_rules.guard(name)
        google=rec.get('provider')=='antigravity'
        with tempfile.TemporaryDirectory(prefix='blind-', dir=workspace(packet.parent)) as tmp:
            folder = Path(tmp).resolve()
            exact = (packet/'exact').is_dir()
            shutil.copytree(packet, folder, dirs_exist_ok=True, copy_function=clone,
                            ignore=shutil.ignore_patterns('exact') if exact and name not in WATCH else None)
            if sha(folder/clip) != digest:
                raise ValueError('Review copy hash mismatch')
            prompt = (HERE/'BRIEF.md').read_text() + f'\nFile {clip}, {duration:.3f} seconds. SHA256 {digest}. '
            sheets = len(list(folder.glob('texture-*-frames.png')))
            prompt += (f'Open texture.json and all {sheets} pairs of texture-NN-frames.png and texture-NN-change.png. '
                       if sheets else 'This film has no texture sheets. ')
            if name in WATCH:
                prompt += ('Use actual moving video and sound, method video+audio. Ignore the sheet-*.jpg contact sheets. ' +
                    ('Use video_understanding.get_metadata on the local file then video_view with frames AND audio. Cover the full timeline in windows. '
                     if name == 'astra' else 'Use native read_file directly on the local MP4 with audio. ') +
                    'Report actual words heard and timed actions. No ASR or transcript substitute.')
            else:
                prompt += ('Use frames+measurements only. Read all sheet-*.jpg files (4 columns by 4 rows in time order, '
                           '0.5s per tile from 0s, black padding at end), plus audio.txt. '
                           'Last sheet: ' + sorted(folder.glob('sheet-*.jpg'))[-1].name)
            ordered = name == 'opus' and not google and os.getenv('XREVIEW_SHEET_GROUPS') == '1'
            if ordered:
                import sheet_reading
                sheets_in_order = [p.name for p in folder.glob('sheet-*.jpg')]
                prompt += sheet_reading.instruction(sheets_in_order)
            pages = None
            decoded = None
            if exact and name in WATCH:
                import exact_views
                manifest = read(packet/'exact/views.json')
                if manifest['sha256'] != digest:
                    raise ValueError('Viewing manifest mismatch')
                exact_views.recheck(folder/'exact', manifest, sha)
                rec['exact_views'] = manifest
                small = name == 'astra' and os.getenv('XREVIEW_SHORT_PAGES') == '1'
                if name == 'neon' and os.environ.get('XREVIEW_NEON_DECODES'):
                    import reader_decodes
                    decoded = read(packet/'exact/decoded/index.json')
                    reader_decodes.recheck(folder/'exact', manifest, decoded, sha)
                    rec['decoder_views'] = decoded
                    prompt += reader_decodes.instruction(manifest)
                else:
                    prompt += exact_views.instruction(name, len(manifest['parts']), small)
                if name=='astra':
                    pages = exact_views.Pages(folder/'exact',manifest,small)
            env = clean_env()
            with (available_google_slot() if name == 'neon' or google else contextlib.nullcontext()), tempfile.TemporaryFile(mode='w+') as out:
                args = command(name, folder, prompt, env)
                if decoded is not None:
                    args[args.index('--print-timeout')+1] = str(timeout)+'s'
                if google:
                    import io
                    def probe(cmd):
                        with io.StringIO() as stream:
                            res=neon_process([args[0]]+cmd,folder,env,stream,35)
                            if res.returncode:
                                raise ValueError('Antigravity subscription check failed')
                            return stream.getvalue()
                    models=probe(['models'])
                    def check_access():
                        with tempfile.TemporaryDirectory(prefix='quota-') as tmp:
                            log=Path(tmp)/'usage.log'
                            data=json.loads(probe(['--log-file',str(log),'usage','--json']))
                            auth=log.read_text(errors='replace')
                            if not re.search(r'authMethod=consumer, quotaProject=\s*$',auth,re.M):
                                raise ValueError('No included consumer subscription verified')
                            if name == 'neon':
                                result = policy_rules.neon_quota(models, data, MODELS[name])
                            else:
                                result = policy_rules.quota(models, data)
                            result['access']='consumer'
                            return result
                    try:
                        rec['quota']=check_access()
                    except policy_rules.Exhausted as exc:
                        rec['pending_until']=exc.reset
                        raise
                    if LOCK.with_suffix('.STOP').exists():
                        raise ValueError('Google stopped')
                if signal:
                    signal('start',model=name)
                if name not in WATCH:
                    if sha(Path(c['file']))!=digest:
                        raise ValueError('Original video changed before Claude launch')
                    try:
                        policy_rules.guard(name,consume=True)
                    except policy_rules.Exhausted as exc:
                        rec['pending_until']=exc.reset
                        raise
                    if c.get('assignment') or (name=='fable' and c.get('video_fable')):
                        rec['allowance']=c['allowance']
                    if not google:
                        rec['subscription']=c['subscription']
                        env['ABS_REVIEW_PACKET']=str(folder)
                        (folder/'.launch.json').write_text(json.dumps(dict(pid=os.getpid(),model=name,
                            expires=time.time()+60,sha256=digest,prompt=hashlib.sha256(prompt.encode()).hexdigest(),
                            job=c['job'],kind=c['kind'],source=c['file'],round=c['number'],
                            fable_proof=c.get('fable_proof'),fable_ticket=c.get('fable_ticket'))))
                if c:
                    rec.update(launch=uuid.uuid4().hex,retry=c['retry'],started_at=policy_rules.now().isoformat())
                    policy_rules.log(c,rec,'start')
                    logged=True
                if name == 'neon' or google:
                    if name=='opus' and google:
                        rec['_google_session_log']=str(folder/'.subscription.log')
                        args=[args[0],'--log-file',rec['_google_session_log']]+args[1:]
                    proc = neon_process(args, folder, env, out, timeout)
                else:
                    proc = sp.run(args, cwd=folder, env=env, stdin=sp.DEVNULL, stdout=out, stderr=sp.PIPE,
                                  timeout=timeout, text=True)
                out.seek(0)
                if proc.returncode:
                    if ordered:
                        summary = sheet_reading.diagnostics(out, MODELS[name], proc.stderr or '')
                        raise ValueError(f'Exit {proc.returncode}: {summary}')
                    raise ValueError(f'Exit {proc.returncode}: {proc.stderr[-350:]} {out.read(300)}')
                report = response(name, out, rec, pages) if pages is not None else response(name, out, rec)
            if exact and name in WATCH:
                exact_views.recheck(folder/'exact',manifest,sha)
                if decoded is not None:
                    reader_decodes.recheck(folder/'exact', manifest, decoded, sha)
                    reader_decodes.confirm(decoded, report)
                if name=='neon' and not all(row['part'] in report.get('evidence','') for row in
                                            (manifest['parts'][0],manifest['parts'][-1])):
                    raise ValueError('Native review missing the viewing range in evidence')
            verify(report, name, duration)
            if ordered:
                try:
                    sheet_reading.check(report, sheets_in_order)
                except ValueError:
                    rec['unverified_report'] = report
                    raise
            if sha(folder/clip) != digest:
                raise ValueError('Review copy changed during review')
            rec.update(report)
    except Exception as exc:
        rec.update(error=str(exc)[:800], verdict='INCOMPLETE')
    finally:
        if logged:
            policy_rules.log(c,rec,'end')
        if signal:
            signal('end',model=name)
    rec['seconds'] = round(time.monotonic()-start, 2)
    return rec


def resolve_job(job, video):
    path = Path(job).expanduser()
    if path.is_dir():
        return path.resolve()
    if path.name == job:
        for parent in video.parents:
            if parent.name == job:
                return parent
    raise ValueError('Use the job directory or its ID in the video path')


def plan_path(job, n, explicit):
    choices = [Path(explicit)] if explicit else [
        folder / file for folder in (job/f'round{n}', job/f'r{n}', job)
        for file in (f'{job.name}-R{n}-BRIEF.md', f'ROUND-{n}-PLAN.md', f'R{n}-BRIEF.md')]
    path = next((p.resolve() for p in choices if p.is_file()), None)
    if not path or not path.stat().st_size:
        raise ValueError('Provide the approved plan with --brief')
    if (re.search(r'(?:^|[-_. ])(editor|decisions|review|notes|answers|findings)(?:[-_. ]|$)', path.name, re.I)
            or any(p.lower() == 'xreview' for p in path.parts)
            or re.search(r'(?im)^#{1,5} +(editor.s notes|editor notes|reviewer findings|answer key|previous review)\b',path.read_text())
            or any(int(r) != n for r in re.findall(r'(?:^|[-_])R(?:OUND-?)?(\d+)\b', path.name, re.I))):
        raise ValueError('Use only the corresponding approved round brief')
    return path


def job_kind(job, kind):
    if (job/'job.json').is_file():
        meta = read(job/'job.json')
        kind += ' ' + ' '.join(str(meta.get(k,'')) for k in ('id','kind','project_type','test_type','title')) + (' upsell test' if meta.get('upsell_test') is True else '') + (' client' if meta.get('critical') is True else '')
    return kind


@contextlib.contextmanager
def loan(job, number, digest, timeout):
    sys.path.insert(0,str(HERE.parent/'editcap'))
    import editcap as ec
    attempt=uuid.uuid4().hex
    def event(action,**kw):
        return ec.sharing.signal(ec,job,action,attempt,**kw)
    if event('begin',number=number,digest=digest,timeout=timeout*3+1200) is None:
        yield None
        return
    print('Edit review attempt:',attempt,flush=True)
    try:
        yield event
    finally:
        event('incomplete')  # idempotent after a successful result


def handed_back_fable(policy,job,number,digest):
    """A supplemental owner-requested comparison on a handed-back exact export.

    No editor ownership is taken, no slot is reopened, no queue state changes.
    The ordinary production owner/slot checks still govern active edits.
    """
    if policy.get('policy')!='review-explicit-fable-20261229':
        return False
    sys.path.insert(0,str(HERE.parent/'editcap'))
    import editcap as ec
    import hostcfg
    key=policy['fable_proof']['job']
    with ec._locked():
        entry=ec._load().get('edits',{}).get(key,{})
        if (entry.get('state')!='with-dan' or entry.get('host')!=hostcfg.this_host()
                or entry.get('round')!=number or entry.get('share')):
            return False
    prior=job/f'round{number}'/'xreview'/'merged.json'
    if not prior.is_file():
        return False
    m=read(prior)
    return m.get('sha256')==digest and m.get('round')==number


def fingerprint(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True).encode()).hexdigest()


def prior_watch(out,name,proof,duration):
    for path in (out/'history').glob('*/merged.json'):
        try:
            m=read(path)
            file=path.parent/(name+'.json')
            if (m['inputs']!=proof['inputs'] or m['sha256']!=proof['file'] or m['round']!=proof['round']
                    or m['editor']!=proof['editor'] or m['tier']!=proof['tier'] or m['test_only']!=proof['comparison']
                    or name in m['failures'] or sha(file)!=m['hashes'][name]):
                continue
            r=read(file)
            if r.get('error') or r['model']!=proof['model'] or r['sha256']!=proof['file']:
                continue
            if m.get('review_route',{}).get('policy') in policy_rules.RECEIPT_POLICIES and m.get('review_proof',{}).get(name)!=fingerprint(proof):
                continue  # newer receipts require the full evidence key
            verify({k:r[k] for k in read(HERE/'schema.json')['required']},name,duration)
            return r
        except (ValueError,KeyError,OSError):
            continue


def matches_frozen(m,files,digest,number,editor):
    return (not m['test_only'] and m['sha256']==digest and m['round']==number and m['editor']==editor
            and m['inputs']=={k:files[k] for k in ('plan.md','checks.md','VIDEO-RULES.md')})


def verified_duet(rec,digest,number,duration):
    """A browser receipt covers only the specified export. It cannot supply picture and sound clearance."""
    if (rec.get('model')!=MODELS['duet'] or rec.get('provider')!='duet-promo-only'
            or rec.get('sha256')!=digest or rec.get('round')!=number
            or rec.get('destination_authorized') is not True or rec.get('private_channel') is not True
            or rec.get('paid_usage_credits') is not False or rec.get('promo_sufficient') is not True
            or rec.get('promo_only') is not True or rec.get('paid_usd')!=0
            or not str(rec.get('media_limits') or '').strip() or rec.get('error')):
        raise ValueError('Unverified Duet (promo-only) receipt, file, round, permissions or media limitations')
    verify({k:rec[k] for k in read(HERE/'schema.json')['required']},'duet',duration)


def duet_record(out,digest,number,duration):
    file=out/('duet-promo-'+digest+'.json')
    try:
        rec=read(file)
        verified_duet(rec,digest,number,duration)
        return dict(rec,seconds=rec.get('seconds',0),usage=None)
    except (KeyError,OSError,ValueError,TypeError,AttributeError) as exc:
        return dict(model=MODELS['duet'],sha256=digest,provider='duet-promo-only',
                    usage=None,seconds=0,verdict='INCOMPLETE',
                    error=f'Duet (promo-only) pending. See Docs/rules/claude-review-budget.md. {file.name}: {exc}'[:600])


def retained_opus(out, pin, current, names, route, digest, number, editor, tier, inputs, segments):
    """Continue only the failed Neon leg of a pinned, current production review."""
    def require(ok):
        if not ok:
            raise ValueError('Cannot retain the exact completed Opus review for playback retry')
    require(re.fullmatch('[0-9a-f]{64}', pin) and sha(out/'merged.json') == pin)
    m = read(out/'merged.json')
    require(m == current and not m['test_only'] and m['sha256'] == digest and m['round'] == number
            and m['editor'] == editor and m['tier'] == tier and m['inputs'] == inputs
            and m.get('segments') == segments and 'neon' in m['failures']
            and set(m['failures']) <= {'neon', 'watch'} and m['verdict'] == 'INCOMPLETE')
    old = m['review_route']
    require(names == ['neon', 'opus'] == m['reviewers'] == receipt_route(m, editor, out.parents[1].name)
            and old['policy'] == policy_rules.ALL_OPUS_POLICY and old['provider'] == 'claude-max'
            and all(route.get(k) == old.get(k) for k in ('policy','provider','approved','assignment',
                    'editor','tier','title','job','kind','digest','number','video_fable','paused')))
    key = m['review_proof']['opus']
    require(re.fullmatch('[0-9a-f]{64}', key))
    memo = read(out/'completed'/(key+'.json'))
    r = read(out/'opus.json')
    require(sha(out/'opus.json') == m['hashes']['opus'] and memo['report'] == r
            and memo['hash'] == fingerprint(r) and not r.get('error') and r['complete'] is True
            and r['sha256'] == digest and r['model'] == MODELS['opus'])
    proof = memo['proof']
    evidence = proof['evidence']
    require(fingerprint(proof) == key and evidence['schema.json'] == sha(HERE/'schema.json')
            and 'audio.txt' in evidence and 'texture.json' in evidence and 'sheet-00001.jpg' in evidence
            and all(re.fullmatch('[a-f0-9]{64}', value) for value in evidence.values())
            and proof == dict(comparison=False, inputs=inputs, file=digest, round=number, editor=editor,
                              model=MODELS['opus'], tier=tier, provider='claude-max',
                              evidence=evidence, instructions=sha(HERE/'BRIEF.md')))
    verify_direct(r, 'opus')
    verify_allowance(r, 'opus')
    verify({k:r[k] for k in read(HERE/'schema.json')['required']}, 'opus', m['duration'])
    return r, key


def run(a):
    video = Path(a.video).resolve(strict=True)
    job = resolve_job(a.job, video)
    out = job/f'round{a.round}'/'xreview'
    out.mkdir(parents=True, exist_ok=True)
    with exclusive(out/'.lock'):
        # Check the exact file and scope before moving any receipt.
        digest = sha(video)
        if a.sha256 and digest != a.sha256.lower():
            raise ValueError('Expected delivery SHA256 does not match')
        brief = plan_path(job, a.round, a.brief)
        kind = job_kind(job, a.kind)
        ident=os.getenv('EDIT_REVIEW_JOB') or os.getenv('EDIT_BATCH_JOB') or os.getenv('GATE_GROUP','').removeprefix('work:') or job.name
        # Bind inherited review directories and variants to the exact job.
        key=policy_rules.categories.identity(ident,video)
        if ' ' in ident and key==ident.split()[0].upper():
            key='UNMAPPED'
        for candidate in (job.name, read(job/'job.json').get('id') if (job/'job.json').is_file() else None):
            if candidate and key!=candidate.upper() and policy_rules.categories.category(candidate.upper()):
                raise ValueError('Conflicting review job IDs')
        if not key:
            raise ValueError('Review job conflicts with original source')
        label=key+' '+job.name
        kind+=' '+(a.title or '')
        tier='critical' if a.tier=='critical' or policy_rules.eligible(label,kind) else classify(label,kind)
        checks = Path(a.checks) if a.checks else SKILLS/skill(ident, kind)/'SKILL.md'
        names,policy=review_route(a.editor,tier,a.only,False,label,kind,policy_rules.now(),
                                  title=a.title or job.name,number=a.round,digest=digest,source=str(video),
                                  video_fable=getattr(a,'fable',False),
                                  fable_owner_chat=getattr(a,'fable_owner_chat',None))
        # Dan's standing permission. This path consumes only a private receipt, never uploads
        # or starts Duet. A missing or invalid receipt cannot clear any reviewer.
        duet_source=out
        if (not a.only and 'opus' in names and policy['provider']=='antigravity'
                and dt.datetime.fromisoformat(policy['at'])>=policy_rules.FREE_DUET
                and (out/('duet-promo-'+digest+'.json')).is_file()):
            # Keep an already completed, exact-file Opus pass on an audiovisual retry.
            keep_opus=False
            if (out/'merged.json').exists():
                prior_pass=read(out/'merged.json')
                keep_opus=(prior_pass.get('sha256')==digest and prior_pass.get('round')==a.round
                           and not prior_pass.get('test_only') and 'opus' in prior_pass.get('reviewers',[])
                           and 'opus' not in prior_pass.get('failures',{}))
            if not keep_opus:
                names,provider=policy_rules.with_promo(names,policy['provider'],dt.datetime.fromisoformat(policy['at']),True)
                policy=dict(policy,approved=names,provider=provider,promo_for_opus=True)
        rules=SKILLS/'_shared/VIDEO-RULES.md'
        if a.frozen:
            frozen=Path(a.frozen).resolve()
            recorded=read(frozen.parent/'packet_hashes.json')
            if ({f.name:sha(f) for f in frozen.iterdir() if f.is_file()}!=recorded or
                recorded['clip'+video.suffix.lower()]!=digest or recorded['plan.md']!=sha(brief) or
                recorded['schema.json']!=sha(HERE/'schema.json')):
                raise ValueError('Frozen review packet changed')
            refs=[out/'merged.json',*(out/'history').glob('*/merged.json')]
            if not any(r.exists() and matches_frozen(read(r),recorded,digest,a.round,a.editor) for r in refs):
                raise ValueError('Frozen packet has no corresponding original review')
            checks=frozen/'checks.md'
            rules=frozen/'VIDEO-RULES.md'
        inputs={k:sha(v) for k,v in [('plan.md',brief),('checks.md',checks),('VIDEO-RULES.md',rules)]}
        # Legacy client wrappers look for comparison reports in their own job
        # directory. Preserve that contract without overwriting a production receipt.
        if a.only in ('duet','fable') or (a.only and (out/'merged.json').exists() and not read(out/'merged.json')['test_only']):
            out=out/'comparisons'/fingerprint(sorted(names))
            out.mkdir(parents=True,exist_ok=True)
        current=out/'merged.json'
        retained_fable=None
        pin = os.getenv('XREVIEW_RESUME_NEON_SHA256')
        saved_opus = None
        if pin:
            if a.only or a.frozen or not current.is_file() or not os.getenv('XREVIEW_EXACT_AV_INDEX'):
                raise ValueError('Need a current production review and exact viewing windows')
            segments = fingerprint(read(a.segments)) if getattr(a,'segments',None) else None
            saved_opus = retained_opus(out, pin, read(current), names, policy, digest, a.round,
                                       a.editor, tier, inputs, segments)
        if current.exists():
            m=read(current)
            if (not a.only and not m['test_only'] and not m['failures'] and m['editor']==a.editor and m['sha256']==digest
                    and m['round']==a.round and m['inputs']==inputs and m['tier']==tier
                    and (not getattr(a,'segments',None) or m.get('segments')==fingerprint(read(a.segments)))):
                # Retain original policy at a boundary, including unresolved findings.
                expected=receipt_route(m,a.editor,job.name)
                if expected==m['reviewers'] and all(sha(out/(n+'.json'))==m['hashes'][n] for n in expected):
                    print('Existing exact review retained',current)
                    return int(bool(m['findings']) or m['verdict']!='SHIP')
            # Never relaunch a completed Claude pass just to repair AV on an
            # exact legacy packet. Keep the original receipt and route for this retry.
            if (not a.only and not m['test_only'] and m['failures'] and m['editor']==a.editor
                    and m['sha256']==digest and m['round']==a.round and m['inputs']==inputs
                    and m['tier']==tier and set(m['failures']) <= WATCH|{'watch'}
                    and m.get('review_route',{}).get('policy') in policy_rules.RECEIPT_POLICIES):
                original=receipt_route(m,a.editor,job.name)
                if 'fable' in original and policy_rules.now()>=policy_rules.FABLE_PAUSE:
                    # Retain findings even without a memo. Never schedule Fable for a playback retry.
                    saved=out/'fable.json'
                    if sha(saved)!=m['hashes']['fable']:
                        raise ValueError('Earlier Fable report changed')
                    prior_report=read(saved)
                    if prior_report['sha256']!=digest or prior_report['model']!=MODELS['fable']:
                        raise ValueError('Earlier Fable export changed')
                    verify({k:prior_report[k] for k in read(HERE/'schema.json')['required']},'fable',m['duration'])
                    retained_fable=prior_report
                if set(original) & {'opus','duet','fable'}:
                    policy=m['review_route']
                    names=original
        # Invalidate old clearance even if a new preflight subsequently fails.
        prior = [p for p in out.iterdir() if p.name in {*(n+'.json' for n in MODELS), 'merged.json','merged.md','answers.json'}]
        if prior:
            history = out/'history'/uuid.uuid4().hex
            history.mkdir(parents=True)
            for p in prior:
                p.rename(history/p.name)
        asked=(getattr(a,'dan_asked_astra',None) or '').strip()
        if 'astra' in names and astra_pause.paused(policy_rules.now()):
            if asked:
                policy=dict(policy,astra_requested=asked)
            else:
                names=[n for n in names if n!='astra']
                if not names:
                    raise ValueError(astra_pause.MESSAGE)
                policy=dict(policy,approved=names,astra_dropped_at=policy_rules.now().isoformat())
                print(astra_pause.MESSAGE,flush=True)
        pending=[n for n in names if not (n=='fable' and retained_fable) and not (n=='opus' and saved_opus)]
        extra=[a.segments] if getattr(a,'segments',None) else []
        supplemental=handed_back_fable(policy,job,a.round,digest)
        with (contextlib.nullcontext() if supplemental else loan(ident,a.round,digest,a.timeout)) as event:
            reports = {}
            with tempfile.TemporaryDirectory(prefix='candidate-', dir=workspace(job)) as tmp:
                packet = Path(tmp)
                if event or supplemental:
                    sys.path.insert(0,str(HERE.parent/'renderq'))
                    import renderq
                    previous=os.environ.get('GATE_REVIEW_CHECK')
                    os.environ['GATE_REVIEW_CHECK']='1'
                    try:
                        with renderq.slot('Review checks',pool='light',group=ident):
                            clip, duration = prepare(video, packet, brief, checks, digest, set(pending)-WATCH, *extra)
                    finally:
                        if previous is None:
                            os.environ.pop('GATE_REVIEW_CHECK',None)
                        else:
                            os.environ['GATE_REVIEW_CHECK']=previous
                else:
                    clip, duration = prepare(video, packet, brief, checks, digest, set(pending)-WATCH, *extra)
                if a.frozen:
                    shutil.copyfile(rules,packet/'VIDEO-RULES.md')
                if inputs!={p.name:sha(p) for p in packet.glob('*.md')}:
                    raise ValueError('Review inputs changed while preparing')
                evidence={p.name:sha(p) for p in packet.iterdir() if p.name!=clip and p.suffix!='.md' and p.name!='exact'}
                cache=out/'completed'
                cache.mkdir(exist_ok=True)
                proofs={}
                if retained_fable:
                    shutil.copyfile(history/'fable.json',out/'fable.json')
                    reports['fable']=retained_fable
                    proofs['fable']=m.get('review_proof',{}).get('fable')
                if saved_opus:
                    report, proof_key = saved_opus
                    original_proof = read(cache/(proof_key+'.json'))['proof']
                    if (duration != m['duration'] or not (packet/'exact').is_dir() or
                            fingerprint(original_proof) != proof_key or
                            any(original_proof['evidence'].get(k) != v for k,v in evidence.items()) or
                            sha(history/'opus.json') != m['hashes']['opus'] or
                            read(history/'opus.json') != report or sha(history/'merged.json') != pin):
                        raise ValueError('Original review changed during playback retry')
                    shutil.copyfile(history/'opus.json',out/'opus.json')
                    reports['opus'] = report
                    proofs['opus'] = proof_key
                    print('Retained exact Opus report and original proof', proof_key, flush=True)
                def group(models):
                    for model in models:
                        proof={'comparison':bool(a.only),'inputs':inputs,'file':digest,'round':a.round,'editor':a.editor,'model':MODELS[model],
                               'tier':tier,'provider':policy['provider'] if model in ('opus','duet','fable') else None,
                               'evidence':{k:evidence[k] for k in ('schema.json','texture.json') if k in evidence} if model in WATCH else evidence,
                               'instructions':sha(HERE/'BRIEF.md')}
                        if (model == 'opus' and policy['provider'] == 'claude-max'
                                and os.getenv('XREVIEW_SHEET_GROUPS') == '1'):
                            import sheet_reading
                            plan = sheet_reading.instruction(evidence)
                            proof['evidence'] = dict(evidence, ordered_sheet_plan=hashlib.sha256(plan.encode()).hexdigest())
                        if model in WATCH and (packet/'exact').is_dir():
                            proof['exact_av'] = [sha(packet/'exact/views.json'),sha(HERE/'exact_views.py')]
                            if model == 'astra' and os.getenv('XREVIEW_SHORT_PAGES') == '1':
                                proof['short_pages'] = True
                            if model == 'neon' and os.environ.get('XREVIEW_NEON_DECODES'):
                                proof['decoder_views'] = [sha(packet/'exact/decoded/index.json'),
                                                          sha(HERE/'reader_decodes.py')]
                        key=hashlib.sha256(json.dumps(proof,sort_keys=True).encode()).hexdigest()
                        proofs[model]=key
                        memo=cache/(key+'.json')
                        r=None
                        if model=='duet':
                            r=duet_record(duet_source,digest,a.round,duration)
                            save(out/'duet.json', r)
                            reports[model]=r
                            print(MODELS[model],r['verdict'],r.get('error',''),flush=True)
                            continue
                        reusable=model!='fable' or (policy.get('authorization') or '').startswith('standing:')
                        if memo.exists() and reusable:
                            cached=read(memo)
                            if cached['proof']==proof and cached['hash']==fingerprint(cached['report']):
                                r=cached['report']
                        if not r and model in WATCH:
                            r=prior_watch(out,model,proof,duration)
                        if r and model in ('opus','fable') and policy['provider']=='claude-max' and policy['policy']!=policy_rules.OLD_POLICY:
                            verify_direct(r,model)
                            if model=='fable' and policy.get('video_fable') and not r.get('allowance'):
                                # An earlier, completed direct review keeps its original evidence.
                                if dt.datetime.fromisoformat(r['started_at'])>=policy_rules.VIDEO_ACCESS:
                                    raise ValueError('Missing Claude allowance evidence')
                        if r:
                            verify({k:r[k] for k in read(HERE/'schema.json')['required']},model,duration)
                            print('Retained exact review',model,flush=True)
                        else:
                            attempt=cache/(key+'.attempt')
                            retries=int(attempt.read_text()) if attempt.exists() else 0
                            attempt.write_text(str(retries+1))
                            token=policy_rules.CONTEXT.set(dict(policy,file=str(video),retry=retries,comparison=bool(a.only)))
                            try:
                                r = review(model, packet, clip, duration, digest, a.timeout, event)
                            finally:
                                policy_rules.CONTEXT.reset(token)
                            if not r.get('error') and reusable:
                                save(memo,dict(proof=proof,report=r,hash=fingerprint(r)))
                        save(out/(model+'.json'), r)
                        reports[model] = r
                        print(model, r['seconds'], r['verdict'], r.get('error',''), flush=True)
                with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
                    # Historical replay keeps its original ordering. Current direct
                    # Claude work runs independently of Google's viewing slot.
                    google=[n for n in ('neon','opus') if n in names and (n=='neon' or policy['provider']=='antigravity')]
                    jobs=[pool.submit(group,google)] if google else []
                    if 'astra' in names:
                        jobs.append(pool.submit(group,['astra']))
                    jobs.append(pool.submit(group,[n for n in pending if n not in WATCH and n not in google]))
                    for future in jobs:
                        future.result()
            merged = merge(reports, names)
            if saved_opus:
                merged['resumed_neon_from'] = pin
            if reports.get('fable',{}).get('pending_until'):
                merged['pending_fable']={'retry_after':reports['fable']['pending_until'],'provider':'claude-max'}
            if not a.only and policy.get('assignment'):
                if not policy['provider'] and policy['assignment']['model'] not in ('viewers','playback'):
                    merged['failures']['claude']='Pending verified category, independent reviewer or budget hold'
                    merged['verdict']='INCOMPLETE'
            elif not a.only and policy['policy']==policy_rules.PREVIOUS and 'fable' not in names:
                expected,_=policy_rules.select(a.editor,tier,label,kind,
                    dt.datetime.fromisoformat(policy['at']),policy['paused'],number=a.round,previous=True)
                if 'fable' in expected:
                    merged['failures']['fable']='Pending verified main VSL authorization, source and round'
                    merged['verdict']='INCOMPLETE'
            if sha(video) != digest:
                merged['failures']['delivery'] = 'Video changed during review'
                merged['verdict'] = 'INCOMPLETE'
            merged.update(review_proof=proofs,title=a.title or job.name, round=a.round, editor=a.editor, tier=tier,
                          duration=duration, sha256=digest, inputs=inputs, test_only=bool(a.only),
                          short=False, reviewed_at=policy_rules.now().isoformat(),
                          stats={n:{k:reports[n][k] for k in ('seconds','usage','verdict')} for n in names},
                          hashes={n:sha(out/(n+'.json')) for n in names})
            if extra:
                merged['segments'] = fingerprint(read(a.segments))
            if policy:
                merged['review_route'] = policy
            if reports.get('opus',{}).get('pending_until') and policy.get('assignment'):
                merged['pending_opus']={'retry_after':reports['opus']['pending_until'],'provider':'claude-max'}
            elif reports.get('opus',{}).get('pending_until'):
                merged['pending_opus']={'retry_after':reports['opus']['pending_until'],
                    'provider':'antigravity','same_authorized_job_only':True}
                if policy_rules.now()>=policy_rules.FREE_DUET:
                    print('Opus quota exhausted. Use a private Duet (promo-only) receipt for the missing pass when verified. Google reset',reports['opus']['pending_until'])
                else:
                    print('Opus pending. Retry the missing pass in this job after',reports['opus']['pending_until'])
            save(out/'merged.json', merged)
            (out/'merged.md').write_text(markdown(merged))
            print(out/'merged.md')
            if event:
                event('incomplete' if merged['failures'] else 'feedback')
            return 2 if merged['failures'] else int(bool(merged['findings']) or merged['verdict'] != 'SHIP')


def verify_allowance(r,n='fable'):
    a=r.get('allowance') or {}
    if a.get('usage_credits') is not False or not ({'weekly','fable'} if n=='fable' else {'weekly'})<=set(a.get('limits',{})):
        raise ValueError('Missing Claude allowance evidence')
    start=dt.datetime.fromisoformat(r['started_at'])
    if abs((start-dt.datetime.fromisoformat(a['observed'])).total_seconds())>90:
        raise ValueError('Stale Claude allowance evidence')
    for meter in a['limits'].values():
        if type(meter['used']) not in (int,float) or not 0<=meter['used']<100 or dt.datetime.fromisoformat(meter['reset'].replace('Z','+00:00'))<=start:
            raise ValueError('No included allowance at launch')


def verify_direct(r,n):
    sub=r.get('subscription') or {}
    if (r.get('provider')!='claude-max' or r.get('returned_model') not in accepted(n) or r.get('returned_model')!=r.get('model',r.get('returned_model'))
            or sub.get('authMethod')!='claude.ai' or sub.get('apiProvider')!='firstParty'
            or sub.get('subscriptionType') not in ('max','ultra')):
        raise ValueError('Unverified direct Claude review')


def clearance(path, digest, editor, critical=False):
    path = Path(path)
    m = read(path)
    if m['tier'] not in ('routine','critical') or m['test_only'] or m['sha256'] != digest or m['editor'] != editor or m['failures']:
        raise ValueError('Test, failed, or mismatched review')
    if critical and m['tier'] != 'critical':
        raise ValueError('Critical review required')
    expected = receipt_route(m, editor, path.parents[2].name if len(path.parents) > 2 else '')
    reports = {}
    for n in expected:
        file = path.parent/(n+'.json')
        if sha(file) != m['hashes'][n]:
            raise ValueError('Review changed: ' + n)
        r = read(file)
        stamp=m.get('review_route') or {}
        if n=='duet':
            if stamp.get('provider')!='duet-promo-only':
                raise ValueError('Wrong Duet route')
            verified_duet(r,digest,m['round'],m['duration'])
        if n in ('opus','fable') and stamp.get('policy') in policy_rules.RECEIPT_POLICIES:
            if stamp['policy']!=policy_rules.OLD_POLICY and dt.datetime.fromisoformat(stamp['at'])>=policy_rules.DIRECT:
                verify_direct(r,n)
            if stamp.get('assignment') and dt.datetime.fromisoformat(r['started_at'])>=policy_rules.BY_CATEGORY:
                verify_allowance(r,n)
            elif n=='fable' and stamp.get('video_fable') and dt.datetime.fromisoformat(r['started_at'])>=policy_rules.VIDEO_ACCESS:
                verify_allowance(r)
            if r.get('provider')!=stamp['provider']:
                raise ValueError('Wrong Claude provider')
            if stamp['provider']=='antigravity' and (r.get('returned_model')!=policy_rules.GOOGLE or
                    not r.get('conversation_id') or r['quota'].get('access')!='consumer' or r['quota']['weekly']['remaining_fraction']<=0):
                raise ValueError('No verified Google Opus pass')
        if r['sha256'] != digest or r['model'] not in accepted(n):
            raise ValueError('Reviewer or video mismatch')
        verify({k:r[k] for k in read(HERE/'schema.json')['required']}, n, m['duration'])
        reports[n] = r
    if any(m[k] != v for k,v in merge(reports, expected).items()):
        raise ValueError('Merged review does not match individual reports')
    evidence = [path] + [path.parent/(n+'.json') for n in expected]
    if m['findings']:
        answers = path.parent/'answers.json'
        data = read(answers)
        if data['merged_sha256'] != sha(path):
            raise ValueError('Stale responses')
        for f in m['findings']:
            answer = data['answers'].get(f['id'])
            if not isinstance(answer, str) or not answer.strip():
                raise ValueError('Unanswered finding ' + f['id'])
        evidence.append(answers)
    return evidence


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('action', choices=('run','check'))
    ap.add_argument('job')
    ap.add_argument('--round', type=int, required=True)
    ap.add_argument('--editor', choices=PAIRS, required=True)
    ap.add_argument('--video', required=True)
    ap.add_argument('--tier', choices=('routine','critical'))
    ap.add_argument('--kind', default='')
    ap.add_argument('--only')
    ap.add_argument('--dan-asked-astra',help="Dan's own words asking for Astra on this review, during the pause")
    ap.add_argument('--fable',action='store_true',help='Legacy flag, not an authorization')
    ap.add_argument('--fable-owner-chat',help='Native app:UUID of an explicit owner Fable request for this job and round; requires --only fable')
    ap.add_argument('--skip-opus-if-short', action='store_true')
    ap.add_argument('--brief')
    ap.add_argument('--checks')
    ap.add_argument('--frozen',help='Original verified review packet for a missing check')
    ap.add_argument('--segments',help='JSON list of changed or AI time ranges, or the delivery plan. A passed '
                    'delivery gate beside the video already supplies the AI ones')
    ap.add_argument('--title')
    ap.add_argument('--sha256')
    ap.add_argument('--timeout', type=int, default=5500)
    a = ap.parse_args()
    if a.round < 1 or a.timeout < 1:
        ap.error('Round and timeout must be positive')
    if a.action == 'run':
        if a.fable_owner_chat or a.only=='fable' or a.fable:
            if a.fable and not a.only:
                a.only='fable'
            if not a.fable_owner_chat and a.only=='fable':
                for app,vars in [('codex',('CODEX_THREAD_ID',)),('claude',('CLAUDE_CODE_SESSION_ID','CLAUDE_CODE_HOST_SESSION_ID')),('antigravity',('ANTIGRAVITY_CONVERSATION_ID','AGY_CONVERSATION_ID'))]:
                    native_id=next((os.getenv(k) for k in vars if os.getenv(k)),None)
                    if native_id:
                        a.fable_owner_chat=app+':'+native_id
                        break
        if a.segments and not Path(a.segments).is_file():
            ap.error('--segments is not on disk')
        return run(a)
    video = Path(a.video).resolve(strict=True)
    job = resolve_job(a.job, video)
    path = job/f'round{a.round}'/'xreview'/'merged.json'
    digest = sha(video)
    if a.sha256 and digest != a.sha256.lower():
        raise ValueError('Wrong video')
    if a.fable and policy_rules.now()<policy_rules.FABLE_PAUSE and 'fable' not in read(path)['reviewers']:
        raise ValueError('No Fable review for this export')
    if read(path)['round'] != a.round:
        raise ValueError('Wrong review round')
    if a.brief and sha(a.brief) != read(path)['inputs']['plan.md']:
        raise ValueError('Plan changed since review')
    if a.checks and sha(a.checks)!=read(path)['inputs']['checks.md']:
        raise ValueError('Checklist changed since review')
    clearance(path, digest, a.editor, (a.tier or classify(job.name, job_kind(job, a.kind))) == 'critical')
    print('All reviews accounted for and findings addressed:', path)
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ValueError, OSError, KeyError, sp.SubprocessError) as e:
        sys.exit('Review unavailable: ' + str(e))
