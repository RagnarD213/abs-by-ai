# All American Greens VSL: write the Fable version

**For:** a new Claude Code chat in the Abs By AI project, Fable 5.2, High effort, fast mode off. Dan starts it.
**Written:** December 1, 2026. Dan: "write me a handoff to have Fable write out a version in a new document. Start with the same base outline as you started with. I'll go ahead and use the usage credits."

## The job
Write your own full version of Dan's All American Greens VSL from his original outline, and put it in a **new Google Doc**. Opus has already written a version, and Dan will compare the two. Yours has to be independent.

Dan's original request, which also applies here: "flesh out my All American Greens outline as a separate draft. Keep my spoken lines and section order. Work through the bracketed notes, use the matching VSL passages for pacing, and give me your strongest version of each requested addition. Put study links and any facts you need me to confirm in notes outside the spoken copy." The notes marked OPUS in the outline are yours to do.

## Keep it independent
Don't open, search for or read the Opus draft. That means:
- Don't open Google Doc `10K4iwYOGj38sa_WXJQeznQ1us-HGyhwFU-q0jXKUOuo`. Opus's draft is in one of its tabs, and reading the Doc can return every tab. The outline below is an exact copy of what Opus started from. This overrides the Doc links in START-HERE.
- Don't read other chats, session logs, or other sessions' scratchpad files.

## Read these, in this order
Folder: `Handoffs/all-american-greens-vsl-20261201/`
1. `fable/OUTLINE.md`: the original outline. **It replaces the older, shorter outline in START-HERE.**
2. `START-HERE.md`: the assignment and the VSL passage for each section. Its advice still applies, except where this handoff, OUTLINE or RESEARCH says otherwise. Dan has since asked for Great Again T pricing.
3. `fable/RESEARCH.md`: the verified facts, studies, offer terms and limits. **Don't redo this research.**
4. The `/dan-copywriting` skill and its full reference VSL, `examples/great-again-t-vsl-final-20261110.txt`. This is how Dan writes. Match its moves and its claim strength wherever the facts support it.
5. The three VSL transcripts. Unzip `All-American-Greens-Claude-Packet.zip` into a new empty folder in your scratchpad, then read these in `Research/Sales videos/`: `thomas-green-detox-transcript.txt`, `patriot-power-greens-vsl-transcript.txt` and `testogreens-max-transcript.txt`. Long files can get cut off, so read them in parts. The transcripts are models for how to sell. Don't use their health claims as facts. Skip the rest of the packet unless you're missing a fact you need.

## What to write
- **Script:** use every section in Dan's order, under his section titles, with copy he can read straight into the camera. Include Testimonials, but leave it as a blank for real clips. Don't write any quotes.
- **His lines:** keep his spoken lines word for word. You can work short outline points, such as "Got fat and toxic at 38," into full sentences. Section titles and instructions aren't spoken lines.
- **Corvette:** develop his version, then give him alternatives in that section only.
- **Five foods:** spirulina and wheat grass, plus three you choose. Put the studies and quotes he can pick from in the notes.
- **Length:** use the reference VSL (about 5,200 words) as a guide to section length. Don't pad.
- **Style:** no em or en dashes, runs of choppy fragments, insults aimed at the viewer, made-up facts or protein pitch. The video's button is below the player, so use "Click the button below" with down-arrow cues.
- **Notes after the script:** the unsupported claims with replacement lines, the facts Dan needs to confirm, the studies and quotes for each food, other sources, and the VSL passage each section follows. The only notes inside the script are short tags like `{{[NOTE 1]}}`, filming cues and Dan's blanks.

Pick sensible defaults and finish without stopping to ask questions. Put any questions in the notes. Don't run `/copy-edit`; Dan will review this draft first, just as he's doing with Opus's.

## Make the new Doc
1. Write the draft once, in your scratchpad, using the markup at the top of `fable/build_doc.py`. The first line after the title should explain the colors.
2. Run `python3 Handoffs/all-american-greens-vsl-20261201/fable/build_doc.py <draft.txt> <draft.html>` from the project folder. Fix any missing lines from Dan and any dashes. It also prints a word count and the `base64Content` value for the next step. Run it again after every edit, because the value changes.
3. Load the Google Drive connector's `create_file` tool. Use the title **All American Greens VSL - Fable Version**, paste the printed value into `base64Content`, and set `contentMimeType` to `text/html`. Drive turns it into a formatted Google Doc, so **don't paste the script into a tool call**.
4. Share it under Dan's standing rule with `share_file`: `permissionId` `anyoneWithLink`, role `reader`.
5. Check the new Doc once with the Drive connector's `read_file_content`, and make sure its beginning, sections and ending are there. Don't use the Docs connector's `read_doc`, because its raw output is many times larger. Drive may list a brand-new Doc as 1 byte, which is normal. This method was tested December 1, and the colors, headings and links all worked. Make only one new Doc. If `create_file` gives an unclear error, check Drive for that title before trying again.

## Keep the cost down
Dan is paying for this with usage credits. **The estimate is $4 to $7, but it isn't a guarantee.** Work in one chat, with no subagents, web research, extra drafts or fast mode. Batch your file reads, write one careful draft, and make targeted fixes. If this is clearly going to cost more than $10, stop and tell Dan what's done and what's left. Don't change his usage, billing or reset settings. If a limit stops you, tell him.

## Done means
- The new Doc has the full script, with the notes after it, and the original Doc hasn't been touched.
- The checker shows no missing lines or dashes, and you've checked the facts in the script against RESEARCH.md.
- You've given Dan the Doc link, a short list of your main choices, what still needs his decision, and the two wrap-up boxes. Don't compare your version with Opus's.
- You've removed this handoff's entry from the OPEN section of `Handoffs/README.md` and pushed that file with `scripts/git/safe-push.sh`. If the push stops, report it and move on. Don't spend credits fixing Git.
