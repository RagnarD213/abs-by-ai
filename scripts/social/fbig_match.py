#!/usr/bin/env python3
"""
Facebook followers -> Instagram follow-back candidates (Dan, 2026-10-22).

Dan's personal Facebook profile (facebook.com/danroseninja, ~2.8K followers) cannot be an ad
audience, so instead a daily routine finds which of those followers have an Instagram account,
and Dan reviews 5 a morning and decides himself whether to follow them from @danrosefit.
Claude never follows, likes or messages anyone. Runbook: Docs/FB_IG_FOLLOW_MATCH.md.

The ledger holds other people's names and profile links, so it lives OUTSIDE the repo:
~/.absbyai-fbig/ledger.json. Commands:

  fbig_match.py load <followers.json>   # add [{u, n}] scraped from the followers page (new ones only)
  fbig_match.py next [N]                # the next N unchecked followers, oldest-loaded first
  fbig_match.py record '<json>'         # one result: {u, result, ig?, igName?, why?, confidence?}
                                        #   result: match | no_account | unsure | already_following | skip
  fbig_match.py review                  # build today's review page from today's matches, print its path
  fbig_match.py stats                   # counts by result

Add `--platform tiktok` to next / record / review / stats for the TikTok pass (Dan, 2026-10-22): same
followers, its own results, its own review page, links to tiktok.com/@handle. `next` on TikTok puts
followers already matched on Instagram first (their Instagram handle is the first thing to try) and
shows each follower's Instagram result; one Instagram judged `skip` (spam or business) is skipped on TikTok too.
"""
import datetime as dt
import html
import json
import os
import sys

HOME = os.path.expanduser("~/.absbyai-fbig")
LEDGER = os.path.join(HOME, "ledger.json")
RESULTS = {"match", "no_account", "unsure", "already_following", "skip"}
PLATFORM = "instagram"
if "--platform" in sys.argv:
    i = sys.argv.index("--platform")
    PLATFORM = sys.argv[i + 1]
    del sys.argv[i:i + 2]
if PLATFORM not in ("instagram", "tiktok"):
    sys.exit("--platform must be instagram or tiktok")
RKEY = "results" if PLATFORM == "instagram" else "results_tiktok"
PROFILE = {"instagram": "https://www.instagram.com/%s/", "tiktok": "https://www.tiktok.com/@%s"}[PLATFORM]
LABEL = {"instagram": "Instagram", "tiktok": "TikTok"}[PLATFORM]


def today():
    return dt.datetime.now().strftime("%Y-%m-%d")


def load_ledger():
    if not os.path.exists(LEDGER):
        return {"followers": [], "results": {}, "results_tiktok": {}}
    with open(LEDGER) as f:
        led = json.load(f)
    led.setdefault("results", {})
    led.setdefault("results_tiktok", {})
    return led


def save_ledger(led):
    os.makedirs(HOME, mode=0o700, exist_ok=True)
    tmp = LEDGER + ".tmp"
    with open(tmp, "w") as f:
        json.dump(led, f, indent=1, ensure_ascii=False)
    os.replace(tmp, LEDGER)
    os.chmod(LEDGER, 0o600)


def cmd_load(path):
    led = load_ledger()
    known = {x["u"] for x in led["followers"]}
    rows = json.load(open(path))
    added = 0
    for r in rows:
        if r.get("u") and r["u"] not in known:
            led["followers"].append({"u": r["u"], "n": r.get("n", ""), "loaded": today()})
            known.add(r["u"])
            added += 1
    save_ledger(led)
    print("added %d new followers (%d in the list)" % (added, len(led["followers"])))


def cmd_next(n=20):
    led = load_ledger()
    todo = [x for x in led["followers"] if x["u"] not in led[RKEY]]
    if PLATFORM == "tiktok":
        rank = {"match": 0, "already_following": 1, "unsure": 2}
        ig = led["results"]
        todo = [dict(x, ig_result=ig.get(x["u"], {}).get("result"), ig=ig.get(x["u"], {}).get("ig"))
                for x in todo]
        todo.sort(key=lambda x: rank.get(x["ig_result"], 3))  # stable: list order within each rank
    print(json.dumps(todo[:int(n)], ensure_ascii=False, indent=1))


def cmd_record(raw):
    r = json.loads(raw)
    if r.get("result") not in RESULTS:
        sys.exit("result must be one of %s" % sorted(RESULTS))
    led = load_ledger()
    if r["u"] not in {x["u"] for x in led["followers"]}:
        sys.exit("unknown follower %s (load the followers list first)" % r["u"])
    r["day"] = today()
    r["platform"] = PLATFORM
    led[RKEY][r["u"]] = r
    save_ledger(led)
    print("recorded %s: %s" % (r["u"], r["result"]))


def cmd_review():
    led = load_ledger()
    names = {x["u"]: x["n"] for x in led["followers"]}
    rows = [r for r in led[RKEY].values() if r["result"] == "match" and r["day"] == today()]
    cards = []
    for i, r in enumerate(rows, 1):
        ig = r["ig"].lstrip("@")
        url = PROFILE % ig
        cards.append(
            '<li><div class="n">%d</div><div class="b"><div class="who">%s</div>'
            '<div class="links"><a href="%s" target="_blank">Facebook</a>'
            '<a class="ig" href="%s" target="_blank">%s @%s</a></div>'
            '<div class="why">%s</div><div class="conf">%s</div></div></li>' % (
                i, html.escape(names.get(r["u"], "")), html.escape(r["u"]), html.escape(url), LABEL, html.escape(ig),
                html.escape(r.get("why", "")), html.escape(r.get("confidence", ""))))
    done = len(led[RKEY])
    page = """<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s follow-back review</title><style>
:root{--bg:#f6f8fb;--card:#fff;--ink:#14202e;--mute:#5b6b7d;--acc:#2f6fd6;--line:#e1e7ef}
@media (prefers-color-scheme:dark){:root{--bg:#10151c;--card:#18202a;--ink:#e8eef5;--mute:#9aabbd;--acc:#7aa7ff;--line:#2a3542}}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.45 -apple-system,system-ui,sans-serif}
main{max-width:720px;margin:0 auto;padding:24px 16px}h1{font-size:22px;margin:0 0 4px}p{color:var(--mute);margin:0 0 20px}
ol{list-style:none;padding:0;margin:0;display:grid;gap:12px}li{display:flex;gap:14px;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px}
.n{font-weight:700;color:var(--acc);min-width:18px}.who{font-weight:600;font-size:17px}.links{display:flex;gap:14px;margin:4px 0 6px}
a{color:var(--acc);text-decoration:none}a:hover{text-decoration:underline}.why{font-size:14px}.conf{font-size:13px;color:var(--mute);margin-top:4px}
</style></head><body><main><h1>%s follow-back review, %s</h1>
<p>%d possible matches between your Facebook followers and %s. Each %s profile is open in its own tab. Confirm it is the same person, then follow from @danrosefit if you want to. %d of %d followers checked so far.</p>
<ol>%s</ol></main></body></html>""" % (LABEL, LABEL, today(), len(rows), LABEL, LABEL, done, len(led["followers"]), "".join(cards) or "<li>No matches today.</li>")
    out = os.path.join(HOME, "review-%s%s.html" % ("" if PLATFORM == "instagram" else "tiktok-", today()))
    with open(out, "w") as f:
        f.write(page)
    print(out)


def cmd_stats():
    led = load_ledger()
    counts = {}
    for r in led[RKEY].values():
        counts[r["result"]] = counts.get(r["result"], 0) + 1
    print(json.dumps({"platform": PLATFORM, "followers": len(led["followers"]), "checked": len(led[RKEY]),
                      "left": len(led["followers"]) - len(led[RKEY]), **counts}))


if __name__ == "__main__":
    a = sys.argv[1:] or ["stats"]
    {"load": lambda: cmd_load(a[1]), "next": lambda: cmd_next(*a[1:2]), "record": lambda: cmd_record(a[1]),
     "review": cmd_review, "stats": cmd_stats}[a[0]]()
