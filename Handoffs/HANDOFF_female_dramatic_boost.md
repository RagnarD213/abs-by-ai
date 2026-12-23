# HANDOFF — Make female "dramatic"/"max" transformations as visually dramatic as male ones

**Run with: Claude Sonnet 5, MEDIUM reasoning effort.** Every design decision and every block of new prompt/code text is written out verbatim below — the work is patterned edits to `server.js` and `index.html`. Do not redesign the prompt language beyond what's specified. Where ambiguous, follow the closest existing pattern in the file.

## Why (context)

[HANDOFF_female_generation.md](HANDOFF_female_generation.md) (already executed, live on `main`) fixed three things: sex auto-detection, Gemini `safetySettings` + block-retry, and a full rewrite of the FEMALE prompt language. It also added a post-generation "did this actually change?" verification step (Haiku vision compares before/after; if the change doesn't read as dramatic, one intensified retry fires) and lowered the female body-fat targets (dramatic 18-20%→16-18%, floor 16%→14%).

Real user test after that work (screenshots, 2026-07-15, `absbyai.com`): condition **Average**, intensity **Dramatic**→**More dramatic** (max), sex **Female**, dramatic body-fat number moved 28-32%→17%→15%, but the actual before/after images looked only marginally different — some waist tightening and a tan, no real visible ab definition. User's words: "Significantly better but I'd like it to be more dramatic... produce similar results to male but appropriate for female bodies."

For comparison, the same pipeline on a male photo at dramatic intensity reliably produces a sharp, etched six-pack with visible V-taper (confirmed in the earlier handoff's prod smoke test). Three concrete gaps explain the difference:

1. **The "push harder" booster only fires for `fit`/`very_lean` starting condition** (`index.html` ~2449). The user selected `average`. Both male and female get shortchanged here in theory, but female bodies need it more because gap 2 makes the baseline (non-boosted) female directive weaker in practice.
2. **The FEMALE "must include" list hedges where the MALE list is unconditional** (`index.html` ~2471 vs ~2482). Male: "Shoulder caps must be visibly rounder, more prominent, and WIDER than in the input — **this is required, not optional**." Female: "Shoulder caps visibly rounder and more sculpted than in the input — athletic and defined, **never bulky**." The male version is a hard requirement; the female version's trailing qualifier reads as a soft cap on how far to push. Same pattern on arms, waist, glutes — the female list describes direction ("more toned", "lifted") without the male list's forcing language ("must show", "REQUIRED", explicit before/after comparison instruction).
3. **The weak-change verification (`server.js` ~1811) only retries once, and the YES/NO question is generic** ("clearly and dramatically leaner... visible abs/waist/shoulder changes") rather than anchored to the same anatomical specificity the prompt itself demands (ab separation lines, waist taper). A lenient generic question can pass an edit that a human would still call "basically the same."

Out of scope: changing body-fat target numbers again (just lowered last round — this is about visual forcefulness of the edit, not the numeric target) and male-side changes (male results are already working correctly — do not touch the MALE must-include list, MALE avoid list, or male booster text).

---

## Task 1 — Fire the "push harder" booster for FEMALE at dramatic/max regardless of starting condition

`index.html` ~2449, inside SECTION 1 — TRANSFORMATION DIRECTIVE TEMPLATE. Current text:

```
- When subject_current_condition is "fit" or "very_lean" AND intensity is "dramatic" or "max", add ALL of these: For MALE subjects: "..." For FEMALE subjects use this variant instead: "..."
```

Split this into two separate condition lines — leave the MALE trigger condition exactly as-is (still gated to `fit`/`very_lean`, since male results are already correct and this is out of scope), and change only the FEMALE trigger to fire on **any** starting condition when intensity is dramatic/max:

```
- When subject_current_condition is "fit" or "very_lean" AND intensity is "dramatic" or "max", add this for MALE subjects: "Even though the subject is already lean, the transformation must be dramatic and unmistakable. The abs must be deeply etched with at least twice the visible definition shown in the input — sharp cuts between each muscle block, clear serratus visible. The shoulders must be noticeably broader and rounder than in the input photo. The waist must be tighter. The overall physique must look strikingly more muscular and defined — anyone who sees this single output image must be able to tell this person has a peak-condition physique. Do NOT output a single image that could be mistaken for the original photo."
- When subject_gender is "female" AND intensity is "dramatic" or "max" (regardless of starting condition), add this: "The transformation must be dramatic and unmistakable — do not produce a subtle or near-identical result. The abs must show at least twice the visible definition of the input — clear separation between each upper-ab block, a sharp vertical midline groove, and visible oblique lines framing the waist. The shoulders must be noticeably rounder and more sculpted. The waist must be visibly tighter and more tapered. The overall physique must look strikingly more athletic and defined — anyone who sees this single output image must immediately recognize a peak-condition fitness-cover physique. Do NOT output an image that could be mistaken for the original photo."
```

(Only change from the old FEMALE variant text: the trigger condition, and the opening sentence now says "do not produce a subtle or near-identical result" instead of "even though the subject is already lean" — the old opening assumed the fit/very_lean gate, which no longer applies here.)

---

## Task 2 — Rewrite FEMALE "must include" to match MALE's unconditional, quantified force

`index.html` ~2482–2490. Replace the whole block. Keep the two verbatim breast/hip-preservation lines exactly as they are (safety-critical, do not touch).

```
FEMALE must include:
- Ab definition is REQUIRED, not optional, scaled by intensity: subtle = flat, toned stomach with a faint upper-ab outline; moderate = clearly visible upper-ab outline with a vertical midline groove; dramatic = defined feminine four-pack with sharp separation between the upper abs, a clear vertical midline line down the stomach, and visible oblique definition; max = fully defined feminine six-pack with etched separation and visible oblique lines. At dramatic/max the ab definition must be immediately obvious at a glance — not something the viewer has to look for.
- The waist-to-hip taper MUST be measurably more pronounced than in the input — this is required, not optional. If the before waist looks straight or soft, the after waist must look visibly tapered and athletic.
- Shoulder caps must be visibly rounder and more sculpted than in the input — this is required, not optional. Athletic and defined, not bulky, but the change from the input must be unmistakable.
- Arms must show clearly more toned, defined muscle shape than the input — visible bicep shape, clean tricep line — not just "less soft."
- Glutes must be visibly lifted, rounder, and firmer than in the input.
- Thighs must show visible quad definition and reduced inner-thigh softness compared to the input.
- The difference between the before and after physique must be immediately obvious when the two images are placed side by side — a viewer who has not seen the before photo should still be able to tell this is a peak-condition athletic body.
- ALWAYS include verbatim: "Preserve the subject's natural breast shape, size, and proportions — do not enlarge, reduce, or alter them; allow them to appear naturally proportional to the leaner frame."
- ALWAYS include verbatim: "Preserve natural hip width and bone structure. Only narrow the waist, never the hips."
```

---

## Task 3 — Tighten the weak-change verification and allow a second escalating retry

`server.js` ~1811–1862 (`looksDramaticallyChanged` + the retry block right after it). Two changes:

### 3a. Sharpen the verification question

Replace the question text (~1833) from:

```
'Compare these two photos of the same person. Does the AFTER photo show a clearly and dramatically leaner, more muscular, more athletically defined body than the BEFORE photo — visible abs/waist/shoulder changes, not just lighting or tan differences? Reply with only YES or NO.'
```

to:

```
'Compare these two photos of the same person. In the AFTER photo, is there CLEARLY VISIBLE ab muscle definition (actual separation lines on the stomach, not just a flatter stomach) AND a visibly tighter/more tapered waist compared to the BEFORE photo? A tan, better lighting, or a slightly flatter stomach alone do NOT count — you must be able to see actual muscle definition lines. Reply with only YES or NO.'
```

### 3b. Allow up to two escalating retries instead of one

Replace the retry block (~1855–1862):

```js
    if (result.ok && (intensity === 'dramatic' || intensity === 'max')) {
      const changed = await looksDramaticallyChanged(result.imageBase64, result.imageMime);
      if (!changed) {
        const intensifyPreamble = `Your previous attempt at this edit was too subtle and barely visible — that is a failure. This time you MUST push much harder: make the body-fat reduction, ab definition, and waist tightening dramatically more visible than a typical edit, even if it means a bigger departure from the input photo's body shape. The face, clothing, pose, and framing must still stay exactly the same — only push the body transformation itself much further.\n\n`;
        const retried = await callGemini(intensifyPreamble + prompt);
        if (retried.ok) result = retried;
      }
    }
```

with:

```js
    if (result.ok && (intensity === 'dramatic' || intensity === 'max')) {
      const intensifyPreambles = [
        `Your previous attempt at this edit was too subtle and barely visible — that is a failure. This time you MUST push much harder: make the body-fat reduction, ab definition, and waist tightening dramatically more visible than a typical edit, even if it means a bigger departure from the input photo's body shape. The face, clothing, pose, and framing must still stay exactly the same — only push the body transformation itself much further.\n\n`,
        `Two previous attempts at this edit were both too subtle. This is the final attempt and it MUST show unmistakable, obvious ab muscle definition (visible separation lines, not just a flatter stomach) and a clearly tighter waist. Be aggressive with the transformation — the viewer must be able to see the change instantly without comparing closely to the original. The face, clothing, pose, and framing must still stay exactly the same — only the body transformation itself gets much more dramatic.\n\n`,
      ];
      for (const preamble of intensifyPreambles) {
        const changed = await looksDramaticallyChanged(result.imageBase64, result.imageMime);
        if (changed) break;
        const retried = await callGemini(preamble + prompt);
        if (retried.ok) result = retried;
      }
    }
```

(This now checks after the block-retry result, then re-checks after each escalation, stopping as soon as one passes — at most 2 extra Gemini calls plus up to 2 Haiku verification calls, on top of the original 1-2 calls from the existing block-retry logic. Worst case ~4 Gemini calls; this only happens on the minority of generations that fail verification twice, so the cost/latency tradeoff is acceptable for the accuracy gain.)

---

## Verification

1. `node --check server.js`.
2. Grep `index.html` to confirm: the FEMALE booster condition no longer requires `fit`/`very_lean` (search for `subject_gender is "female"` near line 2449), and the new FEMALE must-include block has `REQUIRED, not optional` appearing at least twice (shoulders + waist).
3. Local preview: `node --check` passing is sufficient; check-photo/generate-image can't run locally (invalid keys).
4. Commit + push to main. **Before committing, run `git status` and `git diff --stat` on `server.js`/`index.html` first** — a concurrent auto-commit process has been landing unrelated commits on `main` mid-session recently; make sure you're not bundling or reverting someone else's in-flight work. If the diff is larger than expected, isolate your own changes (e.g. via `git show HEAD:<file>` diffed against your intended edits) before staging.
5. **Prod smoke test at absbyai.com** — this is the real verification. Reproduce the exact case that prompted this handoff:
   - Female photo, **Average** condition, **Dramatic** intensity, sex left on auto-detected Female → after image must show clearly visible ab separation lines and a visibly tighter waist, not just a tan/minor tightening. Compare side-by-side with [the "before" fix screenshots described above] — this run must look meaningfully more like the male dramatic result (visible muscle definition, not just "less soft").
   - Escalate with "More dramatic" (max) → even more visible definition, still not masculine-looking (no bulk, breasts/hips unchanged).
   - Male photo sanity check at dramatic → unchanged quality (this task must not regress male results — the male booster trigger condition and MALE must-include list were not touched).
   - Time a couple of dramatic/max female generations — confirm the worst case (2 verification failures) doesn't time out client-side; if `fetchWithRetry`'s network-retry logic in `index.html` (~7314, single retry, no timeout override) ever produces a client-visible failure due to added latency, note it but do not change the retry/timeout behavior without discussing — that's a separate concern from this handoff's scope.

## Known limitations to leave alone

- The weak-change verification is a Haiku YES/NO judgment call, not a pixel-level metric — it can still occasionally pass an edit a human would call subtle, or reject one that's actually fine. This handoff sharpens the question; a numeric/embedding-based diff is future work, not in scope here.
- No change to body-fat target numbers (already tuned last round).
- No change to male-side logic, MALE must-include/avoid lists, or the male booster trigger condition.
