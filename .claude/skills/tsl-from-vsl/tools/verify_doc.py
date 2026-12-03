#!/usr/bin/env python3
"""Check a sales letter Google Doc against the builder's copy file.

    python3 verify_doc.py <google_doc_id> <letter-copy.txt>            # after the upload
    python3 verify_doc.py <google_doc_id> <letter-copy.txt> --pending  # also list Dan's unanswered suggestions

It exports the Doc with rclone (remote "gdrive:") into a fresh temp folder and reports:
  - every copy block (one paragraph per blank-line-separated block in the copy file) that is not in the Doc
  - em and en dashes in the Doc (must be 0)
  - with --pending: tracked suggestions still waiting, read from a Word export (the plain-text export hides them)

Right after an upload, 0 missing blocks means the Doc holds the whole letter. Later, a missing block is a paragraph
Dan changed: that is how his edits are read. Exit code 1 if blocks are missing or a dash is found.
"""
import glob, html, pathlib, re, subprocess, sys, tempfile, zipfile


def export(doc_id, fmt):
    d = tempfile.mkdtemp(prefix='tsl-verify-')
    r = subprocess.run(['rclone', 'backend', 'copyid', 'gdrive:', doc_id, d + '/', '--drive-export-formats', fmt],
                       capture_output=True, text=True)
    files = glob.glob(d + '/*.' + fmt)
    if not files:
        sys.exit(f'export failed ({fmt}): {r.stderr.strip()[-400:]}')
    return files[0]


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(args) != 2:
        sys.exit(__doc__)
    doc_id, copy_path = args
    doc = pathlib.Path(export(doc_id, 'txt')).read_text(encoding='utf-8-sig')
    blocks = [b for b in pathlib.Path(copy_path).read_text().split('\n\n') if b.strip()]
    flat = norm(doc)
    missing = [b for b in blocks if norm(b) not in flat]
    dashes = len(re.findall('[—–]', doc))
    print(f'copy blocks: {len(blocks)} | missing from the Doc: {len(missing)} | em/en dashes in the Doc: {dashes}')
    for b in missing:
        print('  NOT IN DOC:', norm(b)[:220])
    if '--pending' in sys.argv:
        x = zipfile.ZipFile(export(doc_id, 'docx')).read('word/document.xml').decode('utf8')
        text = lambda s: html.unescape(''.join(re.findall(r'<w:(?:t|delText)\b[^>]*>(.*?)</w:(?:t|delText)>', s, flags=re.S)))
        ins = [text(m) for m in re.findall(r'<w:ins\b[^>]*>(.*?)</w:ins>', x, flags=re.S)]
        dele = [text(m) for m in re.findall(r'<w:del\b[^>]*>(.*?)</w:del>', x, flags=re.S)]
        print(f'pending suggestions: {len(ins)} insertions, {len(dele)} deletions')
        for t in ins:
            print('  +', repr(t))
        for t in dele:
            print('  -', repr(t))
    sys.exit(1 if missing or dashes else 0)


if __name__ == '__main__':
    main()
