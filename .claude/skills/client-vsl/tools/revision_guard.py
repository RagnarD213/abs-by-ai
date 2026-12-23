"""Check cumulative client instructions and asset history independently of a page's selected rows."""
import argparse
from pathlib import Path
import sys

from delivery_gate import fingerprint, load_json, sha256, write_json, ledger_fingerprint
from micro_approval import confirm


def need(ok, message):
    if not ok:
        raise ValueError(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def span(pair, duration=float("inf")):
    return (isinstance(pair, list) and len(pair) == 2
            and all(type(i) in (int, float) for i in pair)
            and 0 <= pair[0] < pair[1] <= duration)


def plan_check(job, plan, register, ledger, inputs=None):
    if inputs is None:
        inputs = {}
    items = {i["id"]: i for i in ledger["items"]}
    need(items and plan["items"].keys() == items.keys(),
         f"Account for every ledger ID, including previous rounds: {sorted(items.keys() ^ plan['items'].keys())}")
    sources = {s["id"]: s for s in ledger["sources"]}
    need(plan["sources"] == {k: s["sha256"] for k, s in sources.items()},
         "Source versions changed. Reconcile prior documents and current references.")
    for k, s in sources.items():
        inputs["feedback_" + k] = fingerprint(job/s["copy"])
        need(s["itemized"] and not s.get("pending_changes") and inputs["feedback_" + k]["sha256"] == s["sha256"],
             f"{k}: feedback changed or has unresolved edits")
    targets = set()
    rejected = set()
    for key, rule in plan["items"].items():
        item = items[key]
        kind = rule["scope"]
        need(nonempty(rule.get("why")), f"{key}: describe the requirement or exclusion")
        if kind == "check":
            for t in rule["targets"]:
                need(nonempty(t), f"{key}: missing acceptance criterion")
                targets.add(t)
            need(rule["targets"], f"{key}: no review targets")
        elif kind == "superseded":
            other = item.get("superseded_by")
            need(item["status"] == kind and other in items and other != key
                 and sources[items[other]["source"]]["kind"] != "ours"
                 and items[other]["status"] != "superseded", f"{key}: tie supersession to a live client decision")
        elif kind == "waived":
            need(item["status"] == kind and nonempty(item.get("client_words"))
                 and sources[item["waived_by"]]["kind"] != "ours", f"{key}: missing client waiver")
        elif kind == "correspondence":
            need(item["type"] in ("promise", "question", "note"), f"{key}: film rule cannot be correspondence")
        else:
            need(kind == "other-deliverable" and nonempty(rule.get("deliverable")),
                 f"{key}: unresolved or ambiguous scope")
        if rule.get("rejects"):
            rejected.update(rule["rejects"])
    need(targets and targets == set(plan["targets"]), "Review targets do not match the cumulative plan")
    for key, target in plan["targets"].items():
        need(target.get("decision") in ("clear", "client"), f"{key}: assess client acceptance first")
        need(target["mode"] in ("picture", "motion", "audio", "global") and nonempty(target["expect"]),
             f"{key}: describe the observable outcome")
    refs = {r["id"]: r for r in register}
    need(len(refs) == len(register) and rejected == set(refs), "Rejected source register and plan disagree")
    for key, ref in refs.items():
        need(nonempty(ref["reason"]) and nonempty(key) and ref["start"] >= 0
             and (ref["end"] is None or ref["end"] > ref["start"])
             and sha256(Path(ref["path"])) == ref["sha256"], f"{key}: invalid or stale rejected source")
    origins = {}
    for use in plan["uses"]:
        need(span(use["source"]) and span(use["film"]) and nonempty(use["origin"]),
             "Missing original source or film range")
        origin = Path(use["path"]).resolve(strict=True)
        if origin not in origins:
            origins[origin] = sha256(origin)
        need(origins[origin] == use["origin"], f"Trace {origin.name} back to the actual original")
        for key, ref in refs.items():
            if use["origin"] == ref["sha256"] and use["source"][1] > ref["start"] and (
                    ref["end"] is None or use["source"][0] < ref["end"]):
                raise ValueError(f"{key}: rejected footage used at {use['film']} from {use['source']}")
    need(plan["uses"] or nonempty(plan.get("no_inserts_reason")), "Missing timeline insert inventory")
    return confirm(job, plan["targets"], ledger, inputs)


def review_check(job, evidence, digest, duration, fps, editor, inputs):
    def read(key, path):
        inputs[key] = fingerprint(path)
        return load_json(path)

    def proof(key, record):
        actual = fingerprint(record["path"])
        need(actual == record and Path(actual["path"]).stat().st_size, f"{key}: missing or changed evidence")
        inputs[key] = actual

    inputs["ledger"] = ledger_fingerprint(job/"CLIENT-LEDGER.json")
    ledger = load_json(job/"CLIENT-LEDGER.json")
    plan = read("revision_plan", job/"revision-plan.json")
    refs = read("rejections", job/"rejected-sources.json")
    chosen = plan_check(job, plan, refs, ledger, inputs)
    review = read("revision_review", evidence/"revision-review.json")
    need(review["sha256"] == digest and review["plan_sha256"] == inputs["revision_plan"]["sha256"]
         and review["register_sha256"] == inputs["rejections"]["sha256"], "Review is for another film, plan or register")
    need(nonempty(review["reviewer"]) and review["reviewer"].strip().casefold() != editor.strip().casefold()
         and review["verdict"] == "PASS" and review["unresolved"] == [],
         "Independent revision review incomplete or an open issue remains")
    for key in ("source_coverage", "full_timeline", "retained_work"):
        need(review[key]["result"] == "PASS" and nonempty(review[key]["observed"]), f"{key}: missing whole-job review")
        proof(key, review[key]["evidence"])
    need(review["targets"].keys() == plan["targets"].keys(), "Review skipped or added a planned target")
    for key, target in plan["targets"].items():
        r = review["targets"][key]
        need(r["result"] == "PASS" and nonempty(r["observed"]) and span(r["film"], duration+1/fps),
             f"{key}: missing observation or unresolved decision")
        if key in chosen:
            need(r.get("matched_sha256") == chosen[key], f"{key}: verify this export against the chosen clip")
        if target["mode"] == "motion":
            need(r["method"] == "continuous" and r["normal_speed"] is True and r["contact_checked"] is True,
                 f"{key}: sampled frames cannot clear movement")
        if target["mode"] == "global":
            need(r["method"] == "whole-film" and r["film"][0] == 0 and r["film"][1] >= duration-1/fps
                 and isinstance(r["occurrences"], list) and all(span(a, duration+1/fps) for a in r["occurrences"]),
                 f"{key}: incomplete whole-film coverage")
        if target["mode"] == "audio":
            need(r["method"] == "synchronized", f"{key}: synchronized review required")
        proof("target_" + key, r["evidence"])
    need(all(span(u["film"], duration+1/fps) for u in plan["uses"]), "Insert outside the export")
    if refs:
        report = read("reuse_scan", evidence/"reuse-scan.json")
        need(report["sha256"] == digest and report["register"] == inputs["rejections"]
             and report["fps"] == 2 and report["threshold"] == .92
             and abs(report["samples"] - duration*2) <= 1
             and set(report["hits"]) == {r["id"] for r in refs}, "Incomplete or stale rejected footage scan")
        hits = {key: times for key, times in report["hits"].items() if times}
        need(review["false_matches"].keys() == hits.keys(), "Inspect every suspected reappearance")
        for key, times in hits.items():
            decision = review["false_matches"][key]
            need(decision["times"] == times and decision["result"] == "DIFFERENT SOURCE"
                 and nonempty(decision["observed"]), f"{key}: rejected source match unresolved")
            proof("match_" + key, decision["evidence"])
    return {"result": "PASS", "items": len(plan["items"]), "targets": len(plan["targets"]),
            "reviewer": review["reviewer"], "references": len(refs)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("job", type=Path)
    parser.add_argument("--init", action="store_true", help="Write missing templates only, never infer approvals")
    args = parser.parse_args()
    job = args.job
    ledger = load_json(job/"CLIENT-LEDGER.json")
    plan, register = job/"revision-plan.json", job/"rejected-sources.json"
    if args.init:
        if not plan.exists():
            write_json(plan, {"sources": {s["id"]: s["sha256"] for s in ledger["sources"]},
                              "items": {i["id"]: {"scope": "pending", "why": "", "targets": []}
                                        for i in ledger["items"]}, "targets": {}, "uses": []})
        if not register.exists():
            write_json(register, [])
    plan_check(job, load_json(plan), load_json(register), ledger)
    print("History, source versions and declared original media checked. Export review still required.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, TypeError, OSError, KeyError, AttributeError) as exc:
        sys.exit(f"REVISION CHECK INCOMPLETE: {exc}")
