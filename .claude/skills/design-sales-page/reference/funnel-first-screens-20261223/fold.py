#!/usr/bin/env python3
"""First screens approved by Dan and live since 2026-12-23. Both page builders call this after writing the theme files,
so a rebuild keeps them: gat-letter/build_live.py -> apply(THEME, 'gat'); scripts/greens-funnel/build_live.py -> apply(THEME, 'aag').
The script changes themselves are already inside gat-letter/live/gat.js and greens-funnel/live/aag.js.
Every edit must match exactly once, otherwise it stops: a changed page is never patched blindly.
   python3 fold.py THEME_DIR gat|aag"""
import pathlib, shutil, sys
H = pathlib.Path(__file__).resolve().parent
_ns = {}
_b = (H / 'build.py').read_text(encoding='utf-8')
exec(_b[_b.index('EARLY=lambda'):_b.index('TAKE="""')], _ns)          # the early-tap script, one copy only
EARLY = _ns['EARLY']


def _between(start, end, text):
    return text[text.index(start):text.index(end)]


def apply(theme, which):
    theme = pathlib.Path(theme)

    def rd(p): return (theme / p).read_text(encoding='utf-8')
    def wr(p, t): (theme / p).write_text(t, encoding='utf-8')
    def src(n): return (H / 'src' / n).read_text(encoding='utf-8')
    def sub(t, old, new, what):
        if t.count(old) != 1:
            raise SystemExit(f'STOP: first screens, {what}: expected 1 match, found {t.count(old)}')
        return t.replace(old, new)
    env = dict(rd=rd, wr=wr, src=src, sub=sub, EARLY=EARLY)
    if which == 'gat':
        exec(_between('t=rd(\'layout/gat.liquid\')', '# ---- All American Greens', _b), env)
        for f in sorted((H / 'assets').glob('*')):
            shutil.copy2(f, theme / 'assets' / f.name)
    else:
        a = src('aag-edits.py')
        exec(a[a.index("w=rd('layout/aag.liquid')"):], env)


if __name__ == '__main__':
    apply(sys.argv[1], sys.argv[2]); print('ok')
