"""Soft Blue Light tier table. New template: individual copy/layout approval pending RO-23 R1.

Config: id, dur, title, rows [{label, lines, at, filled}], corner (optional).
Times are scene-relative, resolved from the film's spoken phrases before this build.
Uses shared HyperFrames 0.8.97, never a separate renderer.
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import hfbuild as H


def scene(c, out):
    assert len(c['rows']) == 4
    for row in c['rows']:
        assert len(row['lines']) <= (3 if c.get('corner') else 2)
        assert all(H.text_w(t, 24 if c.get('corner') else 44) <= (470 if c.get('corner') else 1360) for t in row['lines']), row
    return H.make_scene(HERE / 'tier-list.template.htm', c, out)


if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1]))
    out = pathlib.Path(sys.argv[2])
    for c in cfg if isinstance(cfg, list) else [cfg]:
        d = scene(c, out)
        H.lint_check(d)
        if '--snap' in sys.argv:
            print(H.snapshot(d, [float(sys.argv[sys.argv.index('--snap') + 1])]))
        if '--render' in sys.argv:
            H.render(d, out / (c['id'] + '.mov'))
