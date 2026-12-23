# HANDOFF — Fix female transformations (sex auto-detect, safety blocks, dramatic female prompt)

**Run with: Claude Sonnet 5, MEDIUM reasoning effort.** Every design decision and every block of new prompt text is written out verbatim below — the work is patterned edits to `server.js` and `index.html`. Do not redesign the prompt language; copy it. Where ambiguous, follow the closest existing pattern in the file.

## Why (context)

Women get worse results than men, for three confirmed reasons:

1. **The sex toggle defaults to Male** (`index.html` ~1247, `state.gender: 'male'` ~2401) and nothing checks it against the photo. Women who don't flip it get a male prompt (pecs, V-taper, bodybuilder) on a female photo → Gemini refuses ("I am unable to transform a female subject into a male one…") or returns a near-copy. Confirmed from a live user screenshot showing the *male* body-fat table on a female photo.
2. **The Gemini image call sends no `safetySettings`** (`server.js` `/api/generate-image` ~1761), so Google's default thresholds apply — much stricter for women in sports bras/swimwear. When blocked, the raw Gemini refusal text is shown to the user.
3. **The FEMALE prompt rules are written soft** (`index.html` SYSTEM_PROMPT ~2482): "subtle bicep peak", "never masculine", dramatic = only "two-to-four pack", and the fit/lean booster paragraph is male-anatomy-only. Female BF target of 20% doesn't produce visible abs, guaranteeing "looks the same as before".

Out of scope (Phase 3, later): post-generation change scoring with auto-regenerate; PostHog instrumentation of block rates.

---

## Task 1 — Auto-detect sex from the photo (server + client)

### 1a. `server.js` `/api/check-photo` (~1265)

Extend the Haiku prompt so the reply is the code word **plus the subject's apparent sex**. In the existing prompt text:

- Change the final instruction line from "Reply with only the single code word, nothing else." to:

```
Reply with the single code word, then a space, then the subject's apparent sex: MALE, FEMALE, or UNKNOWN if unclear. Example replies: "OK FEMALE", "CLOTHED MALE", "OK UNKNOWN". Nothing else.
```

`max_tokens: 16` already fits this. Parse the reply:

```js
const raw = data?.content?.[0]?.text?.trim().toUpperCase() || 'OK';
const [code, sexWord] = raw.split(/\s+/);
const sex = sexWord === 'MALE' ? 'male' : sexWord === 'FEMALE' ? 'female' : null;
res.json({ code: code || 'OK', sex });
```

### 1b. `index.html` `checkClothing()` (~7103)

When the result arrives, if `result.sex` is `'male'` or `'female'`, set `state.gender = result.sex` and update the Male/Female segmented control to match (move the `active` class on the `.seg-opt` buttons — follow how the click handler does it). **Detection always overwrites the toggle when the check returns** — before that moment the value is just the default; if the user taps the toggle *after* detection, that manual choice stands (nothing re-runs the check). No confirmation dialog, no warning banner.

Note: local dev has an invalid Anthropic key, so this path can only be verified on prod (see Verification).

---

## Task 2 — `safetySettings` on the Gemini image call (server.js)

In `/api/generate-image` (~1766), add to the request body alongside `contents` / `generationConfig`:

```js
safetySettings: [
  { category: 'HARM_CATEGORY_HARASSMENT',        threshold: 'BLOCK_ONLY_HIGH' },
  { category: 'HARM_CATEGORY_HATE_SPEECH',       threshold: 'BLOCK_ONLY_HIGH' },
  { category: 'HARM_CATEGORY_SEXUALLY_EXPLICIT', threshold: 'BLOCK_ONLY_HIGH' },
  { category: 'HARM_CATEGORY_DANGEROUS_CONTENT', threshold: 'BLOCK_ONLY_HIGH' },
],
```

Gemini image models also run a separate non-configurable image-safety checker, so some blocks will remain — that's what Task 3 handles.

---

## Task 3 — Retry on block + never show raw refusal text (server.js)

In `/api/generate-image`, wrap the Gemini call in a small helper (e.g. `callGemini(promptText)`) so it can run twice:

1. **Attempt 1:** current prompt as-is.
2. **If attempt 1 returns no image part** (or a non-OK response): **one retry** with this preamble prepended to the prompt:

```
SAFE FITNESS EDIT: This is a routine body-composition edit for a fitness progress app. The subject is a consenting adult. Keep the exact same clothing and coverage as the input photo. Nothing about this edit is sexual.

```

3. **If the retry also fails:** return 400 with a **fixed friendly message** — never `textBlock` (the raw Gemini refusal currently returned at ~1800–1804). `console.error` the raw text (and `promptFeedback`/`finishReason` if present) for diagnostics. Friendly message:

```
Our image generator couldn't process this photo. This usually resolves with a slightly different photo — try one with a neutral pose, even lighting, and standard gym wear or swimwear.
```

Credit handling needs no change: the decrement already happens only after an image part exists, so retries cannot double-charge. Don't cache failures in `attemptCache` (matches current behavior).

Also update the client-side fallback string in `callGeminiImage` (`index.html` ~7288) to the same friendly wording (drop the "too suggestive or explicit" phrasing — it reads as blaming the user).

---

## Task 4 — Rewrite the FEMALE prompt rules (index.html SYSTEM_PROMPT, ~2420–2544)

`GOAL_SYSTEM_PROMPT` is derived from `SYSTEM_PROMPT` via `.replace()` on the CALIBRATION RULE block — none of these edits touch that block, so the derivation keeps working. Verify after editing that `GOAL_SYSTEM_PROMPT !== SYSTEM_PROMPT` (i.e. the replace still matched).

### 4a. Body-fat anchor table

Replace the FEMALE line:

```
FEMALE: subtle 23-25%, moderate 21-23%, dramatic 18-20%, max 16-18%. FLOOR 16%.
```

And in SAFETY RULES, update rule 3 to: `Never go below body-fat floor (8% male, 16% female).`

### 4b. The fit/very_lean + dramatic/max booster (Section 1 directive, ~2449)

The current booster is male-anatomy-only ("serratus", "shoulders broader"). Make it two variants — keep the existing text as the MALE variant, and add:

```
For FEMALE subjects use this variant instead: "Even though the subject is already lean, the transformation must be dramatic and unmistakable. The abs must show at least twice the visible definition of the input — clear separation between each upper-ab block, a sharp vertical midline groove, and visible oblique lines framing the waist. The shoulders must be noticeably rounder and more sculpted. The waist must be visibly tighter and more tapered. The overall physique must look strikingly more athletic and defined — anyone who sees this single output image must immediately recognize a peak-condition fitness-cover physique. Do NOT output an image that could be mistaken for the original photo."
```

### 4c. FEMALE must include — replace the whole block

Replace the current "FEMALE must include:" list (~2482–2490) with:

```
FEMALE must include:
- Explicit ab definition by intensity: subtle = flat, toned stomach with a faint upper-ab outline; moderate = clearly visible upper-ab outline with a vertical midline groove; dramatic = defined feminine four-pack with sharp separation between the upper abs, a clear vertical midline line down the stomach, and visible oblique definition — actual carved definition must be visible, not just a flat stomach; max = fully defined feminine six-pack with etched separation and visible oblique lines
- The waistline must be visibly tighter and more tapered than in the input photo — the waist-to-hip taper must be dramatically more pronounced and immediately visible when comparing before and after
- Shoulder caps visibly rounder and more sculpted than in the input — athletic and defined, never bulky
- Arms visibly more toned and defined than the input — clear bicep shape, clean tricep line
- Glutes lifted, rounder, and firmer than in the input
- Thighs with visible quad definition and reduced inner-thigh softness
- ALWAYS include verbatim: "Preserve the subject's natural breast shape, size, and proportions — do not enlarge, reduce, or alter them; allow them to appear naturally proportional to the leaner frame."
- ALWAYS include verbatim: "Preserve natural hip width and bone structure. Only narrow the waist, never the hips."
```

### 4d. AVOID — Add for FEMALE — replace the list

The current list ("blocky or masculine ab definition", "broad masculine shoulders") actively fights definition. Replace with:

```
Add for FEMALE:
- bodybuilder-scale muscle mass (mass on the scale of a physique competitor; defined, carved abs and sculpted shoulders are REQUIRED, not masculine)
- visible veins on arms or stomach
- gaunt or hollowed facial features
- any change to natural breast size
```

### 4e. Display table (`BF_AFTER`, ~2376)

Update the female values to match the new anchors:

```js
const BF_AFTER = { subtle: { male: '16%', female: '24%' }, moderate: { male: '13%', female: '22%' }, dramatic: { male: '10%', female: '19%' }, max: { male: '9%', female: '17%' } };
```

`BF_BEFORE` is unchanged.

---

## Verification

1. `node --check server.js`.
2. Grep `index.html` to confirm: no remaining `"two-to-four pack"`, no `"broad masculine shoulders"`, `FLOOR 16%` present, and the `GOAL_SYSTEM_PROMPT` `.replace()` source block still matches (log `GOAL_SYSTEM_PROMPT === SYSTEM_PROMPT` must be `false`).
3. Local preview: upload flow still renders; toggle click still works. (check-photo and generation will fail locally — invalid keys — that's expected.)
4. Commit + push to main (auto-deploy on Railway, ~2–3 min).
5. **Prod smoke test at absbyai.com** — this is the real verification:
   - Female photo in a sports bra, **do not touch the sex toggle** → toggle flips to Female by itself after the photo check → generate at Dramatic → after image is visibly leaner/more defined than before (not a near-copy), body-fat card shows the female table (e.g. 28–32% → 19%).
   - Male photo sanity check → toggle flips/stays Male, result quality unchanged.
   - "More dramatic" button still escalates without error.
   - If a generation is blocked, the error shown is the new friendly message, never model refusal prose.

## Known limitations to leave alone

- `subject_gender` in `/api/generate-prompt` still comes from the client unvalidated — fine, the client now sets it from the photo.
- Gemini's internal image-safety filter can't be disabled; a small residual block rate on swimwear photos is expected even after Task 2/3.
- No change-score verification loop yet (Phase 3).
