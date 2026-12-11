---
name: coverimage
description: "Design a grid-safe cover from real or generated images for a Short, Reel or TikTok. Use for “cover image,” “grid thumbnail,” cover options or a revised crop for a vertical video. Cutting the Short, long-form YouTube packaging and personal photo edits are separate tasks."
---
For Abs By AI, first read `Docs/rules/ai-generation.md`, `Docs/rules/thumbnails-covers.md`, `Docs/rules/publishing.md` from the project root.

## When to use

Build the cover image (grid thumbnail) for an Abs By AI Short/Reel — pick the
most ripped source image, crop it grid-safe, and deliver five unique designs
made with Codex on the subscription (two distinct AI images of Dan acting out the topic, one real pool OR studio photo, and two history-guided Codex choices). Use whenever Dan asks for a cover, a cover photo, a
thumbnail for a short, or says a short's cover looks wrong — even if he doesn't
say "/coverimage". For cutting the short itself use /shorts. For long-form
YouTube thumbnails use /youtube-packaging. For retouching Dan's personal photos
use /photo-edit.


> **Image generation: Codex only (Dan, 2026-10-01).** Every still image this skill generates (backgrounds, plates, AI frames, thumbnails, covers, posts, retouch passes) is made with `.claude/skills/_shared/codex-image.sh` on the ChatGPT subscription. Where the steps below name Nano Banana Pro, Gemini, Seedream, FLUX, `gemini-image.js`, `rep-t2i.js` or `replicate-edit.js` for a still image, use the helper instead. Read `.claude/skills/_shared/IMAGE-GENERATION.md` first. Video generation is unchanged.

Read `_shared/VIDEO-RULES.md` first.

# Cover images for Shorts

**Run this as its own task, never inside a shorts editing task (Dan, 2026-09-25).** Since 2026-10-01 the covers are made inside the one Claude setup task (`/video-setup`) with Codex on the subscription (`_shared/codex-image.sh --model gpt-6.1-sol --effort high`); an editing session only lists the shorts that still need covers.

Instagram defaults a Reel's cover to frame 0, which on our shorts is the black
opening frame — an empty tile in the profile grid. Every short needs a built cover.

**When a cover shows Dan, his abs must read clearly.** Choose strong definition and a natural extended torso. The two discretionary slots may omit him when the concept is likely to win based on his actual picks; that exception does not weaken physique checks on images that show him.

## Vacuum covers use touched-up real screenshots (Dan, 2026-10-29)

Dan rejected the SL-11 AI vacuum covers: "these AI-generated vacuum images of me are not turning out" and "The touched-up real photos ... are better than these AI photos for the vacuum." For stomach-vacuum covers and thumbnails, default to touched-up real camera screenshots of Dan actually holding a vacuum, including his previously used front-facing version when suitable. This is a topic-specific exception to the required AI-Dan mix below: do not manufacture new AI vacuum bodies by default. Preserve existing approved covers. Keep designs genuinely different; the standard count remains five unless Dan requests another count. For SL-11 he requested three designs per Short, both platform layouts, with at least one using the previously used front screenshot. Source/provenance: `Docs/memory/vacuum-covers-real-screenshots.md`.

**Cover setup does not reserve video-edit slots** (Dan, 2026-11-16). Follow the setup workflow’s resource distinction; do not call editcap acquire/wait for cover work.

## Reaction-video covers (Dan, 2026-11-16; tightened 2026-12-06)

At least half of all distinct designs presented, including comparison choices, must look like a **real screenshot straight from the video**: the actual clip being reacted to fills the background **full-screen** behind Dan, and Dan is visibly reacting in the foreground as if naturally part of the video, with different reactions across designs. NEVER add a white sticker outline or keyline border around Dan, and do not wrap the clip in a graphic card or split-screen collage: match Dan's real video-camera lighting, outfit/glasses, soft natural chroma-key edge, and bottom-anchored framing with clean video-native title styling. If several people appear, feature the big-name person. Round up, so 3 of 5 or 4 of 8; platform layouts are not separate choices. Generic topic scenes do not count. Match the reaction scene rather than forcing a standalone physique pose. Honor a specific requested count and preserve approved covers. Full rule: [VIDEO-RULES, Reaction covers](../_shared/VIDEO-RULES.md#reaction-covers-at-least-half-resemble-a-real-screenshot-of-the-reaction-dan-2026-11-16-tightened-2026-12-06).

## Required five-choice review

Follow `_shared/VIDEO-RULES.md`, "Thumbnails: the five, each its own design, always made by Codex" (Dan, 2026-10-25): **two distinct AI images of Dan acting out the topic, one real photo from either the pool or studio shoot, and two choices at Codex's discretion based on his actual past picks.** The two discretionary choices may be more AI Dan; object-only designs are not a required quota. Five unique designs, same approved copy, all generated by Codex on the subscription with the newest supported stable GPT at high effort (currently `gpt-6.1-sol`). Show both Instagram and YouTube layouts per Short, then stop for picks. Handoffs state this mix. The old mandatory pool + studio + one AI Dan mix is retired.

**Choose for Dan's demonstrated preferences.** Before the design plan, inspect recent `covers/approved-*/picks.json` and their final images, plus `Docs/memory/cover-picks-ai-dan-acting-topic.md`. The five Calories Shorts C picks (2026-10-25) are a strong current reference: recognisable lean Dan, a natural action illustrating that exact Short, clear abs, readable type. Prefer more of those winning qualities and fewer no-Dan concepts he rarely picks, while giving each option a genuinely different design. Do not infer that the same layout must be repeated. Preserve the real photograph's original person pixels; AI Dan uses a real identity reference and a face check. Record every actual pick and final hash so later sets keep learning.

**Bottom-title layout (Dan, 2026-10-27):** when a design puts his picture on top and the headline stacked at the bottom, make the picture slightly larger, drop the eyebrow pill and make the headline significantly larger (three balanced lines), keeping the abs clear. Memory `cover-bottom-title-layout-rule`; recipe `scripts/covers/ds02-03-07-11-20261026/round2.py`.

## The rules, in priority order

1. **For the real-photo slot, prefer a photograph over a video frame.** Shoot photography is lit, posed and
   already retouched; a video frame is captured for motion, not physique. If
   `photos/finalized social media photos/` holds a shot of the same movement —
   toe touch, plank, twist, deadlift — use it. This source preference does not replace the two mandatory AI Dan concepts.
2. **Abs as ripped as possible.** Sharp separation, visible obliques, good
   directional light. This outranks topic match, expression and composition.
3. **Never hunched, folded or soft.** No frame where the torso compresses at the
   waist or the posture reads heavy. Dan rejected a V4 frame for exactly this on
   2026-08-13 — it was on-topic, eyes to camera, hands clear, and still a fail.
4. **For non-reaction videos, a screenshot is optional within the two discretionary choices (2026-10-25).** If one is used, it is an authentic frame from this video: pick on abs, sharp face and exercise readability first.

## Preferred topic-backdrop studio-cutout template (Dan, 2026-09-18)

Dan strongly approved the visual concept from the `v3-short5_jelly-bean-vs-soda`
thumbnail B and wants it treated as a reusable starting point for future thumbnail
and cover-image tasks:

- Build a bold, topic-specific photographic environment in the background rather
  than dropping Dan onto a generic texture. Keep the topic props large enough to
  read on a phone but subordinate to Dan and the headline.
- Composite an approved **real studio-photo cutout** of Dan prominently in the
  lower half. Do not AI-repaint Dan. Add a clean, crisp white keyline around the
  cutout so he separates immediately from the busy background.
- Use a very short curiosity headline in the clear upper band, with heavy Impact
  type, high contrast, one accent colour, and no copy over Dan's face or hair.
- For YouTube Shorts, do not leave a large empty black cap above the design. Put
  the category badge close to the top safe edge, raise the headline, and let the
  topic background continue upward behind and around the copy. Keep only enough
  darkening for clean readability.
- Keep supporting copy to one compact outlined pill when it adds real context.
  Judge the finished design at 270×480 phone size before delivery.
- This is a preferred visual family, not a mandate to reuse the same food props,
  colours, portrait or wording. Adapt the environment to the actual subject.

Reference build and approved direction:
`Short-form video content/covers/review/jelly-bean-refresh/build.py`: B's visual
configuration and the requested `B2-jelly-beans-beat-soda.png` copy swap.

Search order: `photos/finalized social media photos/` → the short's own longform.
Do **not** pull from `photos/finalized dating photos/` — retouched for dating apps,
not the brand.

## Run order

### 1. Identify the short and its topic
`YouTube Long Form Video Content/SHORTS_UPLOAD_PLAN.json` maps every short file to
its parent longform, title, hook and tags. Read the entry before choosing an image.

### 2. Find the photo
The libraries have no useful filenames (`photo-44_FINAL_PRIMARY.jpg`,
`SNAPPR Dan Rose Fitness-149.JPG`), so **look, don't grep.** Build a contact sheet
of the whole finalized folder and read it:

```python
from PIL import Image, ImageDraw
import glob, os
fs = sorted(glob.glob('photos/finalized social media photos/*.jpg'))
cols, tw, th = 6, 320, 240
rows = (len(fs) + cols - 1) // cols
sheet = Image.new('RGB', (cols*tw, rows*(th+20)), (20, 20, 20))
d = ImageDraw.Draw(sheet)
for i, f in enumerate(fs):
    im = Image.open(f); im.draft('RGB', (tw*2, th*2))
    im = im.convert('RGB'); im.thumbnail((tw, th))
    x, y = (i % cols)*tw, (i // cols)*(th+20)
    sheet.paste(im, (x, y)); d.text((x+4, y+th+3), os.path.basename(f)[:38], fill=(255,255,255))
sheet.save('sheet.png')
```

Colour-signature searches do **not** work — a greenness scan for the grass-and-mat
toe-touch photo scored it below threshold and missed it entirely. Read the sheet.

### 3. Pull a screenshot option (optional in a discretionary slot; the 2026-10-25 mix does not require it)
Frames come from the **original longform, never the finished short** — the short has
burned-in word captions across the abs and there is no caption-free frame to steal.

Locate the topic in the longform's `*-words.json` (`chunks[].timestamp`), sample
every 4s across that section, contact-sheet it, then sample every 1.5s around the
best few. Two things that cost time on V4:
- The exercise demo itself is usually **horizontal on the mat** and crops terribly
  into a vertical cover. The talking segments before and after are upright and
  better framed.
- Some frames carry the video's own **teal overlay pill**. Either crop right of it
  (`x > 693` on the V4 source) or pick a frame that has none.

Then retouch it with `_shared/codex-image.sh` (Codex only, 2026-10-01; see `_retouch-prompt.txt` in the covers folder for the
wording): deepen ab shadows, keep skin tone, moles, clothing and identity, **add no size**. Codex redraws people, so check the face reads as him.

### 4. Set the crop
Panel aspect is `1080 / (1920 - PANEL_Y)`. Overlay a coordinate grid on the source
and read the real pixel bounds rather than guessing:

```python
p = im.resize((1600, int(1600*h/w)))
for x in range(0, p.width, 100): d.line([(x,0),(x,p.height)], fill=(255,0,0)); d.text((x+3,3), str(int(x*w/1600)), fill=(255,255,0))
```

Frame the **whole movement** when it fits — for the toe touch that is ball → arms →
face → abs, which happened to land at 0.81 aspect against the panel's 0.794.

**Keep the abs above y=1680 in the output.** The profile tile crops to 3:4 and
everything below 1680 is gone. On a lying-down subject the abs drift low; check
where they land before committing.

### 5. Build it
For a batch, copy `Short-form video content/covers/posted covers/_build-cover-batch2-final.py`
— it holds the locked geometry, the asserts, a `HEAD_TOP` table and one config row
per short. For a single cover `_build-cover-short2.py` is the smaller template.
Do not rewrite either; adapt the config.

**Three rules Dan set on 2026-08-17, all enforced in code, not by eye:**
- **Never crop the top of his head.** `HEAD_TOP` stores where his hairline sits in
  each source as a fraction of image height, and `photo()` refuses to build a cover
  whose crop starts below it. Add a row when you introduce a new photo.
- **Headline on two lines, never three.** Raise `head_size` and let `fit()` shrink
  each line to the column; three lines eats the panel and shrinks the photo.
- **The type block is CENTRED in the black and never touches the photo.** Size the
  panel to the block (`panel_y = TILE_TOP + h + 2*PAD`), then centre the block in
  `TILE_TOP → panel_y`. Parking the text at the bottom of a tall black band was the
  single thing Dan rejected most.

**J2 type hierarchy (Dan shipped this as cover D, 2026-08-13). Historical: since 2026-10-13 all five covers are unique designs, so this is one possible design, not the house layout; J2/olive was retired for new shorts graphics on 2026-10-01.**

| slot | example | font |
|---|---|---|
| eyebrow — attention-getting category | `KILLER SIX-PACK ABS EXERCISE` | Copperplate 36, olive, letterspaced |
| headline — the specific, descriptive thing | `THE TOE TOUCH` | Impact ~150, white |
| subtitle | `TARGET: LOWER ABS` | Impact ~74, olive |

Eyebrow and subtitle are both optional. Dropping them is the right move when one
long headline needs the room (Dan did exactly that on the milk cover).

The **specific** line is the big one. A generic category phrase as the headline
tests worse and looks like every other fitness account — that is why the variant
leading with `KILLER SIX-PACK ABS EXERCISE` in Impact lost.

**Copy comes from the short's own on-screen graphic first.** Screenshot the first
seconds of the short and reuse what is burned in. Only write fresh copy when the
short has no title card; then take the eyebrow from the category and the headline
from `SHORTS_UPLOAD_PLAN.json`'s title.

Deliver **five visual options** in the required mix above. Use distinct photos or designs and consistent copy so Dan can compare the visuals. Build the options, show the finished review, and stop for Dan's picks. Keep Instagram and YouTube layouts paired for each option.

### 6. Verify before sending
- 1080×1920 RGB.
- Every text element between y=240 and y=1620 (the script asserts this).
- Type block clears `PANEL_Y` or the feather eats the last line (asserted).
- Headline fits the column — use the auto-fit helper, never let a line clip.
- Wordmark bottom-**right** (the grid tile paints its play count bottom-left), with
  its scrim if it lands on skin or grass, or it disappears.
- `git check-ignore` the output path before anything is staged — the repo is public
  and these are Dan's personal photos. `Short-form video content/` is ignored.

Save to `Short-form video content/covers/posted covers/` as
`<shortslug>_cover-<X>.png`, and copy the build script beside it as
`_build-cover-<shortslug>.py`. Delete superseded variants so the folder stays
unambiguous when Dan is picking a file in Finder.

### 7. Two layouts — Instagram and YouTube are NOT the same file
Settled with Dan 2026-08-17: **maintain both, and use each on its own platform.**
Instagram centre-crops the profile tile to 3:4 and throws away `y<240`, so the
Instagram build reserves that band. **YouTube shows the whole 1080×1920 frame**, so
that reservation is dead black there.

| | Instagram | YouTube |
|---|---|---|
| builder | `_build-covers-batch2-final.py` | `_build-covers-youtube.py` |
| top of type | y 240 | y 96 |
| panel_y | 560–762 | 470–620 |
| wordmark | y 1540 | y 1758 |
| output | `posted covers/` | `posted covers/youtube/` |

**The YouTube builder IMPORTS the Instagram config** rather than copying it, so copy
and crops cannot drift; only the layout differs. Keep it that way.

**The trap when porting a crop:** the YouTube panel is TALLER, and crop width is
`ch * 1080 / panel_height`, so the same crop is **narrower** on YouTube. A crop tuned
for Instagram can push a head or an arm out of frame sideways with nothing changed
vertically — it turned short4 into an extreme face crop. Re-check wide/landscape
sources by eye after any retune. (An automated "head must clear the feather" rule was
tried and removed: it flagged covers Dan had already approved, and short4's head was
never actually inside the feather — the crop tightness was the real cause.)

If a cover's original photo source is gone, `panel_from_png()` lifts the approved
photo panel straight out of the finished file and re-lays the type around it — same
image, new layout, no redesign. That is how short1 was ported.

### 8. Install on YouTube (only when Dan asks)
YouTube Studio takes the 1080×1920 cover as a Shorts thumbnail **uncropped** — no
16:9 conversion, no letterboxing. Per video, in Dan's own Chrome (Studio needs his
session; the in-app Browser pane has none):

1. `navigate` to `studio.youtube.com/video/<ytId>/edit` — ids are in
   `SHORTS_UPLOAD_PLAN.json`.
2. `find` "thumbnail file input" → ref. **The ref changes on every page load**, so
   find it each time; it cannot be cached.
3. `file_upload` with that ref and the local path.
4. Save with `document.querySelector('ytcp-button#save').click()` in
   `javascript_tool`, then **wait ~13s and assert the button went `disabled`**.

**The save timing is the trap.** Saving takes 6–13s. Navigating away early raises a
"Leave site?" block, and answering it with `force: true` **discards the thumbnail**
— that happened once and the cover had to be redone. Never force-navigate without
first confirming `#save` is disabled. Some blocks are a stale `beforeunload` firing
after a save that did land, so check the button state before deciding.

**What does NOT work, so don't retry it:** fetching the image from a local
`http://127.0.0.1` server inside the Studio page. Chrome's Private Network Access
rules make the request hang forever with no error, even with the PNA headers set —
a 5-byte file never resolves. Injecting base64 through `javascript_tool` is also
out; one cover is ~354 KB of base64. `file_upload` with a `paths` argument is the
only route that works, and it does work despite older notes saying otherwise.

Convert to JPEG q88 first (`~250-310 KB` vs `~1.6 MB` PNG) — well under the 2 MB
limit and visually identical at thumbnail scale.

Verify on `studio.youtube.com/channel/UC/videos/short` by eye: the row thumbnails
render the covers. Do not try to read the thumbnail URL from the row model — the
browser tool blocks the string, and a `custom` substring test is meaningless.

**Do NOT verify a published Short against `i.ytimg.com/vi/<id>/oardefault.jpg`.** That
path is heavily CDN-cached and kept serving the OLD thumbnail long after the new one
was saved, cache-buster query included — it reads as a failed install when nothing
failed. Studio's own preview is the authority. That same URL IS useful for the
opposite job: reading what is *currently* live on a published video, which is how the
short1–4 covers were identified as an older design generation.

## Geometry that must not drift

```
1080x1920               canvas
y 240-1680              what Instagram's 3:4 profile tile keeps
y > 1630                Reels caption row paints over this
right ~15%              Reels action buttons
PANEL_Y 560-700         photo top; type block lives above it
170px feather           photo's top edge ramped into the black, no hard seam
BG (13,14,11)  OLIVE (140,152,88)  GRID (27,30,19)  INSET 28
```

Impact and Copperplate live in `/System/Library/Fonts/Supplemental/`.
`ffmpeg`/`ffprobe` are at `Media/video_edit/bin/` — there is no system ffmpeg.

## Lessons already paid for

- **Photography beat the video frame outright.** The V4 frame was on-topic and
  clean; Dan's verdict was "looks fat, abs aren't defined." The shoot photo of the
  same exercise was better in every way and took one lookup.
- **Don't judge a frame from a thumbnail sheet alone.** Crop the top candidates to
  the subject at full resolution and compare side by side — the ab definition
  difference between adjacent frames is invisible at contact-sheet size.
- **The wordmark vanishes on skin.** Short 1's sat on black and was fine; short 2's
  lands on a sunlit torso and needed a rounded dark scrim behind it.
- **Assert, don't eyeball.** The width assert caught `LOWER AB KILLER` overflowing
  at 1078px against a 964px column before it ever rendered.
- **A re-uploaded Short loses its cover — YouTube does not carry it to the new
  video id.** The 2026-09-02 centring fix re-uploaded 8 scheduled Shorts as new
  ids; `3J_ZSNDkZSU` ("Make AI Macro Estimates Way More Accurate", the retitled
  `v2-short7_chicken-soup-trick`) went public on 09-05 with an auto-generated
  frame. **After ANY re-upload, re-set the thumbnail in Studio.**
  Audit the whole channel logged-out in one command — a custom cover serves
  `sardefault.jpg`, an auto frame serves `oar1`/`frame0`:

  ```bash
  curl -s "https://www.youtube.com/@danrosefit/shorts" -H "Accept-Language: en-US" > /tmp/s.html
  python3 - <<'PY'
  import re
  h=open('/tmp/s.html').read()
  ids=list(dict.fromkeys(re.findall(r'"entityId":"shorts-shelf-item-([\w-]+)"',h)))
  for v in ids:
      seg=h[h.find('shorts-shelf-item-'+v):][:6000]
      t=re.search(r'"primaryText":\{"content":"(.*?)"',seg)
      ok=bool(set(re.findall(r'i\.ytimg\.com/vi/'+v+r'/(\w+)\.jpg',seg)) & {'sardefault','oardefault'})
      print('OK ' if ok else 'MISSING', v, (t.group(1) if t else '')[:55])
  PY
  ```

  Dan's own logged-in Studio/channel view can show a cached or placeholder image,
  so always confirm with this logged-out fetch before concluding anything.
  Fixing it: `studio.youtube.com/video/<id>/edit` → `find` the thumbnail file
  input → `file_upload` the 1080x1920 JPG from
  `Short-form video content/covers/review/upload-youtube/` → Save. Studio may
  throw a "Verify it's you" dialog first; clicking **Next** opens a Google popup
  that clears itself, then reload the edit page.

- **A Blotato-released Short never gets the vertical cover, and the API cannot fix it
  (2026-09-21).** Blotato publishes a NEW video id (not the Private holding copy), and both
  its `coverImageUrl` and `scripts/youtube/set-thumbnail.js` only produce the wide 16:9
  thumbnail. The Shorts shelf then serves an auto frame (`oar2`), which is what happened to
  DS-17 jump rope `LTkjlBr_3tg` and DS-04 vacuum `le2OyN3biW4`. After every Blotato Shorts
  release, run the audit above and upload the 1080x1920 JPG through the Studio file input
  on the PUBLIC id. The audit flips to `sardefault` within a minute.

## Instagram: changing the cover on a SCHEDULED reel (2026-09-28)

- The Blotato MCP `blotato_update_schedule` edits `coverImageUrl` in place: pass the WHOLE post (accountId, platform,
  text, mediaUrls, every target field) with only the cover URL changed. Schedule ID, time and all other fields survive.
  Proven on 12 @danrosefit reels on 2026-09-28. The REST `PATCH /v2/schedules/{id}` still returns 500 for any content
  change, so do not recreate-and-delete for a cover swap anymore.
- Upload the JPG with `blotato_create_presigned_upload_url`, PUT the bytes, then confirm the public URL serves the same SHA-256.
- Back up the full schedule list first and diff every record after; nothing but the cover should differ.

## TikTok and Facebook covers on the queue (2026-09-28)

- TikTok: rebuild the frame-0 video with `tiktok_cover.build()` from the ORIGINAL uncovered source (the pre-cover
  post body in `scripts/blotato/cover_backup/`), never from the queued file, or the old cover stacks under the new one.
  Upload it, then `blotato_update_schedule` in place with the new `mediaUrls` and `videoCoverTimestamp: 0`.
- Facebook: Blotato has no cover field, but the Graph API sets one on a LIVE reel. `scripts/blotato/fb_reel_covers.py`
  does it via the LaunchAgent `com.absbyai.fb-reel-covers` every 20 minutes, from a copy in `~/.absbyai/fb-reel-covers/`
  (launchd cannot read ~/Documents). Add a row to `fb_reel_covers.json` for every new FB reel and refresh the copy.

## Instagram: fixing the cover on a reel that is already posted (2026-09-10)

- **Cause seen:** a Blotato post created without `coverImageUrl` (the 08-24 @danrosefit
  backfill in `scripts/blotato/danrosefit_migration.py` passed none for the night-snacking
  reel `DdAIo4-j_RS`), so Instagram used a video frame. Always pass `coverImageUrl` on reels.
- **The website cannot change a cover** — instagram.com's Edit shows caption, location,
  collaborators and accessibility only. The Graph API cannot either.
- **What works:** the iPhone app via iPhone Mirroring (needs full-screen control; background
  clicks do not reach the mirrored phone). First put the 1080x1920 cover in Dan's library —
  `sips -s format jpeg` it, then `osascript -e 'tell application "Photos" to import {POSIX file "<jpg>"} skip check duplicates true'`;
  iCloud has it on the phone within a minute. Then: profile → the reel → ⋯ → Edit → tap
  **Cover** → Add from camera roll → pick it → check the **Profile grid** tab (3:4 crop
  must keep the title) → ✓ → ✓. Verify on the web grid; the phone app shows its cached
  tile for a while.

## TikTok: the cover has to be INSIDE the video (2026-09-17)

- **TikTok's API takes no cover image at all** — only `video_cover_timestamp_ms`, a timestamp
  into the video (Blotato: `videoCoverTimestamp`). Send nothing and TikTok uses **frame 0**,
  measured: three published videos' frame 0 matched their profile-grid tile exactly. On our
  shorts that is Dan mid-word under a burned caption, which is the "it's just a screenshot"
  Dan flagged on 2026-09-17.
- **So the cover must BE frame 0.** `scripts/blotato/tiktok_cover.py` prepends this skill's
  cover PNG as one frame (1/24 s — imperceptible in playback) and pins `videoCoverTimestamp: 0`.
  Lossless: video stream-copied, audio mapped with `-itsoffset` so the mix is never re-encoded.
  Run it after ANY script queues a TikTok post. Full reasoning: `Docs/TIKTOK_COVERS.md`.
- **Already posted?** Same constraint as Instagram: no web route, no API route. The iPhone app
  within **7 days** of posting — ⋯ → Edit post → Edit cover → Upload → pick the 1080×1920 from
  the camera roll (import it to Photos the same way as above). Past 7 days the only option is
  delete + re-upload, which throws away the post's views and comments — so cover a post
  BEFORE it goes out, not after.

## No claims in cover / thumbnail copy (Dan, 2026-09-10)

Covers and thumbnails on anything that runs as a paid ad are rarely seen by viewers but are scrutinised by
Google Ads compliance. Never put a result claim, a before/after promise or a number in the copy ("THIS PICTURE
GOT ME ABS" → "HOW TO USE AI TO GET IN SHAPE"). How-to, topic or command phrasing only. Same rule lives in
`/youtube-packaging`.
