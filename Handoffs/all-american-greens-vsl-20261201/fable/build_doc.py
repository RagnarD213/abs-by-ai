#!/usr/bin/env python3
"""Check a marked-up VSL draft and turn it into HTML that Drive converts into a formatted Google Doc.

    python3 build_doc.py draft.txt draft.html

One paragraph per line:
  # / ## / ###   headings. Start the notes after the script with a "# NOTES" heading
  [CUE]          a line that starts with [ is a filming cue (gray)
  !! text        a blank only Dan can fill (yellow)
  **text**       Dan's own words (bold black); in the notes, a bold label
  {{[NOTE 1]}}   a yellow tag inside a line
  anything else  new spoken copy (blue); in the notes, normal black text
Prints the spoken word count, missing outline lines, dashes, and the sha256 reference Drive needs.
"""
import hashlib, html, os, re, sys

# Dan's spoken lines. Case and end punctuation can change to fit a sentence.
DAN = """Today I want to talk about the first step to losing your stubborn belly fat, feeling younger, and performing at your peak. And that is detoxification.
If you’ve tried to get in shape but you’ve struggled to do it, not properly detoxing your body could be the reason why.
Founder of SixPackAbs.com
Got fat and toxic at 38
Detoxing changed everything for me
You’re not eating enough fruits and veggies
Our body was designed to run on 70% veggies and some fruits
Rotten, undigested food in your intestines builds up when you don’t eat enough fruits and veggies
Processed foods with preservatives can take 3-4 days to digest
We’re exposed to huge amounts of toxins daily
Everyone needs to detox, even healthy people
It’s like a flawlessly maintained classic Corvette, vs. one where you never did any maintenance or changed the oil
Detoxing is like changing your body’s oil
Let’s talk about the 5 most important detox foods you should consume
Eat all of these foods you see here daily
OR, you can take this one daily drink""".split("\n")


def main(src, dst):
    text = open(src, encoding="utf-8").read()
    norm = lambda s: re.sub(r"\s+", " ", s.replace("*", "").replace("'", "’")).lower().strip()
    script = re.split(r"(?m)^# NOTES", text)[0]
    spoken = [l for l in script.split("\n") if l.strip() and not re.match(r"#|\[|!!", l)]
    body = norm("\n".join(re.sub(r"\{\{.*?\}\}", "", l) for l in spoken))
    print("words in the script, alternatives and opening key included:", len(body.split()))
    missing = [d for d in DAN if norm(d).rstrip(".") not in body]
    print("missing lines from Dan:", missing or "none")
    print("em dashes:", text.count("—"), "| en dashes:", text.count("–"), "(both must be 0)")

    def inline(s, color):
        out = []
        for p in re.split(r"(\*\*.+?\*\*|\{\{.+?\}\}|https?://\S+)", s):
            if not p:
                continue
            if p.startswith("**"):
                out.append(f'<span style="font-weight:700;color:#000000">{html.escape(p[2:-2], False)}</span>')
            elif p.startswith("{{"):
                out.append(f'<span style="background-color:#ffff00;font-weight:700">{html.escape(p[2:-2], False)}</span>')
            elif p.startswith("http"):
                out.append(f'<a href="{html.escape(p)}">{html.escape(p)}</a>')
            else:
                out.append(f'<span style="color:{color}">{html.escape(p, False)}</span>')
        return "".join(out)

    para = '<p style="margin:0 0 8pt 0;line-height:1.15;font-family:Arial;font-size:11pt">'
    out, notes, first = [], False, True
    for line in filter(None, (l.strip() for l in text.split("\n"))):
        head = re.match(r"(#{1,3}) (.+)", line)
        if head:
            n = len(head.group(1))
            notes = notes or (n == 1 and head.group(2).startswith("NOTES"))
            size = {1: 20, 2: 16, 3: 13}[n]
            out.append(f'<h{n} style="font-family:Arial;font-size:{size}pt;color:#000000">{html.escape(head.group(2), False)}</h{n}>')
        elif line.startswith("!! "):
            out.append(para + inline("{{" + line[3:] + "}}", "#000000") + "</p>")
        elif line.startswith("["):
            out.append(para + f'<span style="color:#666666">{html.escape(line, False)}</span></p>')
        else:
            out.append(para + inline(line, "#000000" if notes or first else "#0b5394") + "</p>")
            first = False
    data = ('<html><head><meta charset="utf-8"></head><body>' + "".join(out) + "</body></html>").encode("utf-8")
    open(dst, "wb").write(data)
    print("base64Content:", f"sha256:{hashlib.sha256(data).hexdigest()}:{os.path.abspath(dst)}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
