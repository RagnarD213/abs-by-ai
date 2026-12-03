#!/usr/bin/env python3
"""Build a standalone review with mixed-excerpt assembly from a versioned JSON packet."""
import argparse
import hashlib
import json
from pathlib import Path


def validate(p):
    for k in ('id', 'title', 'opening'):
        if not isinstance(p.get(k), str):
            raise ValueError(f'{k} must be a string')
    if not isinstance(p.get('sections'), list) or not p['sections']:
        raise ValueError('At least one review section is required')
    ids = set()
    for s in p['sections']:
        if not s.get('id') or s['id'] in ids:
            raise ValueError('Section IDs must be present and unique')
        ids.add(s['id'])
        if not isinstance(s.get('title'), str) or not isinstance(s.get('entries'), list):
            raise ValueError('Section needs title and entries')
        keys = set()
        for e in s['entries']:
            for k in ('id', 'label', 'text', 'round', 'model', 'source'):
                if k not in e:
                    raise ValueError(f'Entry needs {k}')
            if not e['id'] or e['id'] in keys:
                raise ValueError('Entry IDs must be present and unique in a section')
            keys.add(e['id'])
            if not isinstance(e['text'], str):
                raise ValueError('Entry text must be a string')
    return p


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('packet', type=Path)
    ap.add_argument('output', type=Path)
    args = ap.parse_args()
    packet = validate(json.loads(args.packet.read_text()))
    canonical = json.dumps(packet, sort_keys=True, ensure_ascii=False)
    payload = dict(packet, fingerprint=hashlib.sha256(canonical.encode()).hexdigest())
    data = json.dumps(payload, ensure_ascii=False).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')
    template = (Path(__file__).resolve().parents[1] / 'assets/review.html').read_text()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(template.replace('__PACKET__', data))
    print(args.output.resolve())


if __name__ == '__main__':
    main()
