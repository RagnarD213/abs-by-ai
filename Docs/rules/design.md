# Design reviews, phone layouts and design locks

Read `Docs/memory/hub-graphics.md`, `Docs/memory/hub-app.md`. Memory: `design-astra-first`.

Use the newest available Astra at High. Before cart or page design read `Docs/DESIGN_QUALITY_LESSONS.md`. Check the Healthy Back Institute reference and current entry flow. Design the phone version first, then adapt to desktop. Critique mobile and desktop visually before delivery.

For contest design read “Contest task names in the sidebar” in handoffs-and-models.md. The title, including the separate coordinator title, is only for Dan’s local sidebar. Keep blind reviews blind.

- Avoid AI-slop pill badges and chips (Dan, 2026-12-18)
- Supplement upsells (Dan, 2026-12-12)
- Design work: Astra first (Dan, 2026-11-17, replaces the 2026-10-02 Opus-first line)
- Mobile-first website design (Dan, 2026-11-04)
- Multi-AI design process and SixPackAbs lock (Dan, 2026-11-03)
- Cart and page design quality (Dan, 2026-10-02)

## Avoid AI-slop pill badges and chips (Dan, 2026-12-18)

Avoid rounded pill badges, tag chips, and floating pill stickers across websites, sales pages, funnels, and graphic layouts. Dan flagged them as recognizably AI-generated slop ("we avoid these types of pills because they look like AI slop and they're very recognizably AI"). Use clean bullet point lists (`<ul><li>`) for ingredient/feature lists, integrated typography or clean editorial banners for offer callouts, and plain text links for secondary actions. Keep any pill element very sparing and only when functionally needed. Memory: `avoid-ai-slop-pills`.

## Supplement upsells (Dan, 2026-12-12)

- **Receipt exception (Dan, 2026-12-17).** The two approved $47 one-time offers on the final paid receipts, All American Greens after Great Again T and Great Again T after All American Greens, may use their short product blocks without a long-form page or video. They use the original card and address, a linked second order and a combined confirmation. Stock controls visibility after both checkouts launch. This exception covers no other upsell.
- Every supplement upsell must have **both a long-form direct-response sales page and a long-form sales video** before it goes live. Explain what the supplement is, what it does, and why it belongs with the purchase before asking the buyer to add it. Match the existing supplement upsells in voice, structure and depth. The written page must stand on its own for anyone who reads instead of watching. A product photo, price and one-click purchase button alone never qualify. Verify both formats in the actual buyer flow before activation. If either is missing, keep the offer staged.

## Design work: Astra first (Dan, 2026-11-17, replaces the 2026-10-02 Opus-first line)

Dan, after the blind Great Again T sales page contest (2 designs each from Fable, Opus and Astra, all high effort): "Overall, decent job by all models here, but Astra's design was a clear winner. I'm going to favor using Astra more for designs going forward. That especially works because of my shortage of Claude usage, given that I need it for video editing." So website, landing page, sales page, quiz, cart and checkout design (concepts, mockups and design refinement rounds) default to **Codex GPT-6.2 Astra at High** (a newer Astra when one ships), run with the Codex CLI. Claude designs only when Dan asks, or for a design step tied to Claude-owned video work. Contests stay blind when Dan asks for one. His full feedback to every entrant, and what each should do differently, is in `Docs/DESIGN_QUALITY_LESSONS.md` ("Great Again T sales page"); read it before any design task.

## Mobile-first website design (Dan, 2026-11-04)

For every website concept, page and shopping flow, design the phone version first. Dan expects more than 80% of visitors to use phones. At phone width, settle the first screen, content order, product imagery, navigation and primary action. Then adapt that design to desktop. Every review opens with the phone design, or shows phone and desktop together with the phone first and readable. Apply this to all entrants, future briefs and revisions.

Dan expects over 80% of visitors on mobile. For every website brief and design, every AI designs each page on the phone first: settle the first screen, product image, order of information, navigation and main action at phone width (390px for SixPackAbs), then adapt that design to desktop (1440px). Review galleries, exports and copy maps open on the phone design, or show phone and desktop together with phone first and large enough to read. A board composed desktop first is revisited at phone width before delivery. Memory: `website-phone-first`.

## Multi-AI design process and SixPackAbs lock (Dan, 2026-11-03)

For substantial design contests, use `Docs/DESIGN_CONTEST_WORKFLOW.md`: independent proposals from multiple AIs, one shared comparison, Dan’s specific feedback, cross-AI adoption of the strongest contributions, then an exact approved design lock. Respect explicit authorization requirements before launching or messaging other tasks. Dan judged Gemini strongest in the supplement contest, Claude second for scientific clarity, Codex good at coordination but very poor at design, and Grokbot without a significant contribution. Preserve this candid result rather than equating checklist completion with quality. On the Great Again T sales page (2026-11-17) Astra was the clear winner over Fable and Opus, and design now defaults to Astra ("Design work: Astra first"). SixPackAbs packaging is locked in `Contest/approved/DESIGN-LOCK.md`; production handoffs and verified supplier templates are in `Handoffs/sixpackabs-production-20261103/`.

## Cart and page design quality (Dan, 2026-10-02)

- Dan chose Opus's Healthy Back Institute cart from `Cart Mockups R1` over Astra's version; it stays the structural benchmark for carts. Model routing for design is now "Design work: Astra first" above.
- Before cart or page design, read `Docs/DESIGN_QUALITY_LESSONS.md`. Verify the current entry flow, preserve requested reference structure, adapt to the approved brand, and critique mobile and desktop visually before delivery. Technical completeness alone is not design quality.
- For the /start cart, the visitor has not yet supplied photos or body measurements. Follow Dan's selected HBI structure and recorded revisions. Do not assume a personalized goal recap exists.
