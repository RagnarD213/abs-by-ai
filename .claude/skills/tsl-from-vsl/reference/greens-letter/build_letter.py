#!/usr/bin/env python3
"""All American Greens sales letter (2026-12-03): the working template for /tsl-from-vsl.

Copy this folder to the job folder and adapt it; do not build inside the skill folder. Dan approved this letter
("you did a good job adapting the script into a sales letter"), and this file carries its final wording, including
the softened lines he accepted the same day.

Method: every body paragraph is a line of Dan's polished VSL script, placed by line index; every change is logged; the
build fails unless every script line is used, lifted to a subhead or cut with a reason, and fails if a line moved.
`python3 build_letter.py` writes body.html (Google Doc source), letter-v1-copy.txt (page words only, one block per
paragraph, used by tools/verify_doc.py) and changelog.json.
"""
import html, json, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
raw = (HERE / 'vsl-script-polished-20261203.txt').read_text(encoding='utf-8-sig')
assert not re.search('[—–]', raw)
L = [l.strip() for l in raw.split('\n') if l.strip() and not l.strip().startswith('[')]
assert len(L) == 172, len(L)
assert L[0].startswith('HEADLINE: ')
PAGE_HEADLINE = L[0][len('HEADLINE: '):]


def curl(s):
    s = s.replace("'", '’')
    s = re.sub(r'"([^"]*)"', r'“\1”', s)
    return s


L = [curl(x) for x in L]
T = list(L)
LOG = {}
HEADSRC = []
USED = [0]    # the headline line is used in A2
DOC = []
COPY = []
CLOG = []     # Google Ads wording: (before, after, why)


def log(i, kind, detail=''):
    LOG.setdefault(i, []).append((kind, detail))


def sub(i, old, new, why):
    old, new = curl(old), curl(new)
    assert old in T[i], (i, old, T[i])
    T[i] = T[i].replace(old, new).strip()
    log(i, 'edit', f'“{old.strip()}” became “{new.strip()}”: {why}' if new.strip() else f'“{old.strip()}” removed: {why}')


def cut(i, why):
    USED.append(i)
    log(i, 'cut', why)


def lift(i, why):
    USED.append(i)
    log(i, 'lift', why)


def csub(i, old, new, why):
    old, new = curl(old), curl(new)
    assert old in T[i], (i, old, T[i])
    before = T[i]
    T[i] = T[i].replace(old, new).strip()
    CLOG.append((before, T[i], why))


def sec(title): DOC.append(('sec', title))
def note(text): DOC.append(('note', text))


def P(i, style=''):
    USED.append(i)
    DOC.append(('p' + style, T[i]))
    COPY.append(T[i])


def H(text, src=None, kind='h'):
    text = curl(text)
    DOC.append((kind, text))
    COPY.append(text)
    if src is not None:
        HEADSRC.append((src, text))


def words(text, flag=True):
    DOC.append(('pw' if flag else 'p', curl(text)))
    COPY.append(curl(text))


def button(label='Claim My Free Month’s Supply'):
    DOC.append(('btn', label))
    COPY.append(label)


def ul(items):
    for i in items:
        USED.append(i)
        COPY.append(T[i])
    DOC.append(('ul', [T[i] for i in items]))


def ol(items):
    DOC.append(('ol', items))
    COPY.extend(items)


# ---------- spoken-to-written edits ----------
sub(3, 'in today’s episode,', 'in today’s video and article,', 'the page has both; your own phrase from the Abs By AI and Great Again T letters')
sub(6, 'This was me back then. ', '', 'the sentence is now the subhead above the photos')
sub(15, 'to the end of this video, and take notes, because eating a bit of these five detox foods each day can change your life.',
    'to the end of this page, and take notes.',
    'a reader is on a page; and the paragraph right above already ends on “change your life”, so in print the same words twice in a row show')
sub(17, 'watching', 'reading', 'reader')
sub(25, ' And it’s not just me. Later in this video, I’m going to share stories from real people like you who changed their lives just by eating the five detox foods I’m about to show you.',
    '', 'the page has no customer stories yet, so the promise would not be kept. It goes back in when the reviews section goes live')
sub(28, 'Let’s talk about why doctors and scientists believe that detoxing should be the first step when it comes to losing weight. ', '', 'the sentence is now the subhead')
sub(44, 'Your body already knows how to clear this stuff out. ', '', 'the sentence is now the subhead')
sub(70, 'Number four is chlorella. ', '', 'the sentence is now the title of this block')
sub(78, 'So how do you get these five foods into your body? ', '', 'the question is now the subhead')
sub(86, 'It’s a daily detox drink made with all five of the foods I just showed you. ', '', 'the sentence is now the subhead')
sub(112, 'thinking. "Dan, I\'ve tried greens before, and they taste like lawn clippings."', 'thinking…', 'the quote is now the subhead')
sub(122, 'click the button below this video right now', 'click the button below right now', 'the button is in the letter')
sub(123, 'If you’re still here,', 'If you’re still reading,', 'reader')
sub(123, 'But you’re probably wondering what a formula like this is going to cost you.', 'But you’re probably wondering…', 'the question is now the subhead')
sub(129, 'If you order today, I’ll send you your first month’s supply for FREE. ', '', 'the sentence is now the subhead')
sub(147, 'Your money back guarantee is good for a full YEAR. ', '', 'the sentence is now the heading of the guarantee block')
sub(150, 'Still here? ', '', 'a video pause')
sub(165, 'close this video', 'close this page', 'reader')

# ---------- Google Ads wording (same approach as Great Again T) ----------
csub(156, 'or take prescription meds', 'or take any medication', 'the word “prescription”')
# Softened in the copy-edit pass the same day (Dan's rulings; see SKILL.md, "Risky promises"):
csub(27, 'You just need to eat', 'It all starts with eating', 'after “you don’t have to live in the gym”, “just need” says the foods alone do it')
csub(75, 'with chronic indigestion', 'with bloating and digestive problems', 'Dan’s own wording: who the study was on, without the name of a condition')
csub(75, 'got real relief from bloating and sluggish digestion', 'had less bloating and smoother digestion', '“relief” is treatment wording')
csub(76, 'significantly improved liver health and cholesterol numbers', 'supported liver health and healthy cholesterol numbers', 'read as fixing a liver problem')

BTN = 'Claim My Free Month’s Supply'
FOOD = 'DETOX FOOD'

# =====================================================================================================
# PART A
# =====================================================================================================
sec('PART A · TOP OF THE PAGE (every word above the letter, in one place)')
note('The look of the page (header, colours, type, buttons, offer card) comes from the funnel design you pick in the All American Greens redesign contest. This part only fixes the words and the order. Words marked [P] are placeholder words you have not written yourself; change any of them here and the design task will pick them up.')

sec('A1 · Logo strip and menu')
note('SixPackAbs.com logo on the left, menu on the right. Pinned while scrolling. On every page of the funnel.')
words('Menu: Questions · Contact · Shipping and Returns · Privacy Policy · Terms and Conditions')

sec('A2 · Headline')
note('Dark green band. Centred, one colour, no highlighted word. Your wording from the top of the script, unchanged.')
H(PAGE_HEADLINE, kind='h')

sec('A3 · Video')
note('Vertical 9:16 player at nearly full phone height on the same dark green band, so the headline and the whole player fit on the first phone screen. Plays muted with the sound box over it. Same staged reveal as the funnel design: the offer appears when the video reaches “So if you already know you want this”.')
words('Sound box: Your video is playing / Tap for sound')

sec('A4 · Text under the video')
note('White background, centred. The first sentence is your Great Again T wording with “food swaps” changed to “detox foods”.')
words('This is a science-based presentation backed by real research. To see the research supporting the detox foods in this video, see the studies below.')
words('Link under it: Prefer to read? Read the presentation instead.')
note('The link jumps to the letter headline (L1), past the studies. It shows only before the offer appears; after the reveal the offer card takes its place.')

sec('A5 · Offer card (appears at the reveal)')
note('Arrows point down from the video. Card: the approved tub (front view, label readable) with a FREE TUB burst, your note, the price lines, the terms box, one button, three small notes. The same card is reused twice in the letter (L24 and L27) without the note. At the reveal an offer bar also pins to the header: tub thumbnail, “All American Greens / First month FREE”, small button “Claim My Free Tub”. The one-time $97 choice lives on the checkout page, as in the funnel brief; your “Dabblers” line in L24 covers it in the letter.')
DOC.append(('p', L[129]))
COPY.append(L[129])
words('Price lines: Regular price $97 (struck through) / First month FREE, just $9.99 shipping / Then $67 a month')
words('Terms box title: How Your Free Month Works')
words('Today you pay only $9.99 for shipping. Your first 30-day tub of All American Greens is free.')
words('If you love it, you’ll get a new tub every 30 days for $67, starting about 30 days after your order. That’s 31% off the regular $97 price.')
words('Don’t love it? Cancel anytime before then, keep your free tub, and you won’t be billed again.')
words('Return any unopened tubs within one year for a 100% refund.')
button(BTN)
words('Notes under every button: 1 year money back guarantee · $9.99 shipping today · Cancel anytime')

sec('A6 · Studies')
note('Directly under the offer card (or under the read link before the reveal). Small serif text, numbered, always visible, not expandable, nothing clickable. Same rule as Great Again T for Google Ads: each study is listed WITHOUT the title of the paper. The numbers matter: every study card in the letter carries the number of its entry here. Details pulled from PubMed today, so they are exact.')
words('Heading: Studies referenced in this video')
STUDIES = [
    'Dietary Guidelines for Americans. U.S. Department of Agriculture and U.S. Department of Health and Human Services.',
    'Lee SH, Moore LV, Park S, Harris DM, Blanck HM. MMWR Morb Mortal Wkly Rep. 2022;71(1):1-9. doi:10.15585/mmwr.mm7101a1. PMID: 34990439.',
    'Carwile JL, Ye X, Zhou X, et al. JAMA. 2011;306(20):2218-2220. doi:10.1001/jama.2011.1721. PMID: 22110104.',
    'Calafat AM, Wong LY, Kuklenyik Z, et al. Environ Health Perspect. 2007;115(11):1596-1602. doi:10.1289/ehp.10598. PMID: 18007991.',
    'Zeinalian R, Farhangi MA, Shariat A, et al. BMC Complement Altern Med. 2017;17(1):225. doi:10.1186/s12906-017-1670-y. PMID: 28431534.',
    'Hossein N, Mehdi M, Karim D, et al. Hormones (Athens). 2025;24(1):23-31. doi:10.1007/s42000-024-00595-2. PMID: 39259404.',
    'Misbahuddin M, Islam AZ, Khandker S, et al. Clin Toxicol (Phila). 2006;44(2):135-141. doi:10.1080/15563650500514400. PMID: 16615668.',
    'Kumar N, Iyer U. J Diet Suppl. 2017;14(5):503-513. doi:10.1080/19390211.2016.1267063. PMID: 28121470.',
    'Egner PA, Chen JG, Zarth AT, et al. 2014;7(8):813-823. doi:10.1158/1940-6207.CAPR-14-0103. PMID: 24913818.',
    'Ryu NH, Lim Y, Park JE, et al. Nutr J. 2014;13:57. doi:10.1186/1475-2891-13-57. PMID: 24920270.',
    'Holtmann G, Adam B, Haag S, et al. Aliment Pharmacol Ther. 2003;18(11-12):1099-1105. doi:10.1046/j.1365-2036.2003.01767.x. PMID: 14653829.',
    'Panahi Y, Kianpour P, Mohtashami R, et al. Phytother Res. 2018;32(7):1382-1387. doi:10.1002/ptr.6073. PMID: 29520889.',
]
ol(STUDIES)

# =====================================================================================================
# PART B
# =====================================================================================================
sec('PART B · THE SALES LETTER')
note('Starts directly under the studies. One reading column: 20 px side gutters on the phone, 640 px wide on a tablet, 720 px centred on desktop. Black text below is page copy, word for word. Gold bracketed lines are instructions, never page copy.')

sec('L1 · Letter headline')
note('The letter gets its own start, so a reader who taps “Prefer to read?” does not land mid-page. White background. Small gold eyebrow in capitals, then the headline centred (about 30 px on the phone, 44 px on desktop, weight 800, one colour), then the subheadline (about 19 px phone, 24 px desktop, weight 600). A thin gold rule under it, then L2.')
words('Eyebrow: Prefer to read? Here is the full presentation.')
H('How To Detox Your Body And Feel Years Younger', kind='h1')
H('SUBHEADLINE: The Five Detox Foods That Helped Me Get In Better Shape At 41 Than I Was In My Twenties', kind='h')
note('DAN: these two lines are the only sentences in the letter I put together myself. Every phrase is yours (“detox your body”, “feel years younger”, “five detox foods”, “in better shape now than I was in my twenties”), but the combination is mine. Rewrite them freely.')

sec('L2 · The promise')
note('White background. The first paragraph is set large (about 22 px, weight 700). The third is bold. Under it, one picture at full column width: the five foods laid out on the kitchen counter.')
P(1, 'big')
P(2)
P(3, 'b')
note('IMAGE: the five foods on the counter in bowls and trays (spirulina, wheatgrass, broccoli sprouts, chlorella, artichoke leaf). Still from the film.')

sec('L3 · Who I am')
note('White background. Founder card first: a round head-and-shoulders photo of you, shirt on, with “Daniel Rose” and “Founder, SixPackAbs.com” beside it. Under the first paragraph, the channel proof to your two-shot standard: two real desktop YouTube screenshots side by side (stacked on the phone), you speaking and you exercising, with the genuine view and subscriber counts visible in both. The same ones as the Great Again T film.')
words('Founder card: Daniel Rose / Founder, SixPackAbs.com')
P(4)
note('IMAGE: the two channel screenshots, counts visible. Real screenshots, not redrawn.')
P(5)

sec('L4 · What I looked like')
note('Tint background. The subhead, then the three real before photos in one row, each at its natural shape so nothing crops the belly, with the small label under the row. Then the paragraphs. Before photos and after photos are never on the same screen. The last line is a bold lead-in into the next subhead.')
H('This Was Me Back Then', src=6)
note('IMAGE: three before photos (the Great Again T page files story-before-1, -2, -3).')
words('Label under the photos: Real Photos of Me')
words('Caption on each before photo: Before 40')
P(6)
P(7)
P(8)
P(9, 'lead')

sec('L5 · What I look like today')
note('Same tint section, new subhead. The three real after photos in one row under the subhead (the strongest in the middle and larger on the phone), same label. The line that starts “And the single biggest key” is a pull line: larger, bold, gold left border.')
H('Here’s What I Look Like Today, At 41 Years Old', src=10)
lift(10, 'the whole line is now a subhead')
note('IMAGE: three after photos (story-after-2 main, story-after-1, story-after-3).')
words('Label under the photos: Real Photos of Me')
words('Caption on each after photo: Today, at 41')
P(11)
P(12, 'big')
P(13)
P(14)
P(15)

sec('L6 · You have felt it too')
note('White background. Subhead left aligned, Title Case exactly as typed (about 25 px phone, 34 px desktop, weight 800). All subheads in the letter use this one style. “But now, something’s different.” is bold on its own line.')
H('Why Toxins, Not Aging, Are The Reason Staying Healthy Has Become Such A Struggle For You', src=16)
lift(16, '“Let’s talk about” dropped; the rest is the subhead')
P(17)
P(18)
P(19, 'b')
P(20)
P(21)
P(22)
P(23)
P(24)
P(25)
P(26)
P(27, 'b')

sec('L7 · Why detox comes first')
note('Tint background. Two numbered blocks: the words before the colon are a small gold eyebrow in capitals (“REASON #1”), the words after it are the title. Four study cards as listed. Card 2 carries a two-bar chart. The last line, “But here’s the good news…”, is a bold lead-in that sits 12 px above the next subhead so the two read as one sentence. Every line in this letter that ends in “…” directly before a subhead gets that treatment.')
H('Why Doctors And Scientists Believe That Detoxing Should Be The First Step When It Comes To Losing Weight', src=28)
P(28)
P(29, 'b')
H('Reason #1: You’re Not Eating Enough Fruits And Veggies', src=30, kind='h3')
lift(30, 'turned into the title of block 1')
P(31)
P(32)
note('STUDY CARD: Study 1 · Dietary Guidelines for Americans · 3 servings of vegetables + 2 servings of fruit a day (2,000 calorie diet).')
P(33)
P(34)
note('STUDY CARD: Study 2 · CDC, 2019 survey · Adults meeting the vegetable recommendation. Bar chart: All adults 10.0%, Men 7.6%.')
P(35, 'b')
P(36)
P(37)
P(38)
H('Reason #2: We’re Exposed To Huge Amounts Of Toxins Every Day', src=39, kind='h3')
lift(39, 'turned into the title of block 2')
P(40)
note('STUDY CARD: Study 3 · Carwile et al., 2011, JAMA · 1 serving of canned soup a day for 5 days. Urinary BPA up more than 1,000%.')
P(41)
note('STUDY CARD: Study 4 · Calafat et al., 2007 · U.S. blood samples from 2003-2004. Forever chemicals detected in more than 98%.')
P(42)
P(43, 'lead')

sec('L8 · The good news')
note('White background. Short section.')
H('Your Body Already Knows How To Clear This Stuff Out', src=44)
P(44)

sec('L9 · The Corvette')
note('White background. After the second paragraph, the split picture from the film at full column width: a gleaming 1967 Corvette on the left, the same model rusting under a tarp on the right. The two paragraphs that start “The first Corvette” and “Now look at the second Corvette” are a pair: two cards, a green left border on the first and a red left border on the second, with those opening words in bold. Stacked on the phone, side by side on desktop. No added labels. “Your body works the exact same way. Detoxing is like changing your body’s oil.” is set large and bold. The last line is a bold lead-in into the next subhead.')
H('The Easiest Way I Know To Think About Detoxing', src=45)
lift(45, '“First, here’s” dropped; the rest is the subhead')
P(46)
note('IMAGE: the two 1967 Corvettes, split screen. From the film.')
P(47)
P(48)
P(49)
P(50)
P(51, 'big')
P(52)
P(53, 'lead')

sec('L10 · Detox Food #1')
note('Tint background for all five food blocks, which run as one section under one subhead. Numbered blocks: gold eyebrow in capitals (“DETOX FOOD #1”), then the title. Each block opens with the close-up of that food from the film, full column width, 16:9. Study card after the trial paragraph.')
H('The Five Most Important Detox Foods You Should Be Eating Every Day', src=54)
lift(54, '“Let’s talk about” dropped; the rest is the subhead')
H('Detox Food #1: Spirulina', src=55, kind='h3')
lift(55, 'turned into the title of block 1')
note('IMAGE: close-up of deep blue-green spirulina powder.')
P(56)
P(57)
P(58)
note('STUDY CARD: Study 5 · Zeinalian et al., 2017, BMC Complementary and Alternative Medicine · 12 weeks, placebo controlled, 1 g a day of spirulina. Significant reduction in appetite vs. placebo.')
P(59)
P(60, 'b')

sec('L11 · Detox Food #2')
H('Detox Food #2: Wheatgrass', src=61, kind='h3')
lift(61, 'turned into the title of block 2')
note('IMAGE: tray of bright green wheatgrass and wheatgrass leaf powder.')
P(62)
P(63)
note('STUDY CARD: Study 8 · Kumar & Iyer, 2017, Journal of Dietary Supplements · 10 weeks, 3.5 g a day of wheatgrass powder. Lower total cholesterol, triglycerides (-9.5%), and ApoB.')
P(64)

sec('L12 · Detox Food #3')
note('“I didn’t say broccoli.” opens the block right under the jar picture. “That’s right. A food helped their bodies get rid of the pollution they were breathing every day.” is set large and bold. The study card carries a two-bar chart.')
H('Detox Food #3: The One That’s Going To Surprise You: Broccoli Sprouts', src=65, kind='h3')
lift(65, 'turned into the title of block 3')
note('IMAGE: you holding up the jar of sprouts. Still from the film.')
P(66)
P(67)
P(68)
note('STUDY CARD: Study 9 · Egner et al., 2014 · Broccoli sprout beverage. Bar chart: Benzene breakdown product cleared +61%, Acrolein +23%.')
P(69, 'big')

sec('L13 · Detox Food #4')
H('Detox Food #4: Chlorella', src=70, kind='h3')
note('IMAGE: bowl of deep green chlorella powder.')
P(70)
P(71)
P(72)
note('STUDY CARD: Study 10 · Ryu et al., 2014, Nutrition Journal · 63 adults, 4 weeks, 5 g a day, placebo controlled. Lutein/zeaxanthin +89.6% vs. -1.7%. Triglycerides -10.3% vs. +11.9%.')

sec('L14 · Detox Food #5')
H('Detox Food #5: A Food Almost Nobody Thinks To Eat For Digestion And Detox: Artichoke Leaf', src=73, kind='h3')
lift(73, 'turned into the title of block 5')
note('IMAGE: whole globe artichoke with the outer leaves highlighted.')
P(74)
P(75)
note('STUDY CARD: Study 11 · Holtmann et al., 2003, Alimentary Pharmacology & Therapeutics · 247 adults, 6 weeks, placebo controlled. Less bloating and smoother digestion vs. placebo.')
P(76)

sec('L15 · Two ways to get them')
note('White background. First the picture of all five foods on the counter, so “sitting right here on this counter” makes sense to a reader, then the paragraph. After the subhead, the “You’d have to” paragraph becomes a short list: one row per chore with a red X (find a store that sells fresh wheatgrass, buy a juicer, grow sprouts in a jar, boil artichoke leaves, choke down spirulina). Your words, only laid out as rows. The last line is a bold lead-in that runs straight into the dark green reveal with no gap.')
note('IMAGE: the five foods on the counter, the same picture as L2.')
P(77)
H('So How Do You Get These Five Foods Into Your Body?', src=78)
P(78)
P(79)
P(80)
P(81)
P(82)
P(83, 'lead')

sec('L16 · The reveal')
note('The dark green product section: the approved tub centred, label readable, with the gold 1 YEAR seal overlapping its lower right and a glass of the mixed drink beside it. “It’s called All American Greens.” is the white heading, the next paragraph in gold-cream under it. The only dark green section in the letter.')
P(84, 'h')
P(85)

sec('L17 · One scoop')
note('White background. After the first paragraph, five small chips in a row with the five foods’ names and pictures. After the paragraph that names the 31 ingredients, nothing: the full list comes in L20. “Just add one scoop…” is bold, with the one-shot picture strip under it: scoop, mix, glass held up.')
H('A Daily Detox Drink Made With All Five Of The Foods I Just Showed You', src=86)
P(86)
note('CHIPS: Spirulina · Wheatgrass · Broccoli sprouts · Chlorella · Artichoke leaf extract')
P(87)
P(88)
P(89, 'b')
note('IMAGE: three stills from the uncut shot: you scoop, mix, and hold up the glass.')

sec('L18 · The taste')
note('Tint background. Short section. A picture of the glass with a slice of watermelon beside the tub.')
H('Unlike Most Green Drinks, It Doesn’t Taste Like A Salad', src=90)
lift(90, 'the whole line is now a subhead')
P(91)
note('IMAGE: the mixed drink in a glass beside the tub.')

sec('L19 · What sets it apart')
note('White background. Three badges after the manufacturing paragraph (Made in the USA, FDA-registered facility, GMP certified). “And that’s not the only thing that sets All American Greens apart.” is bold. After the paragraph that names organic wheatgrass and organic spirulina, the close-up of the real Supplement Facts panel with the top two lines highlighted. “And look at the top two lines of our label.” is bold, then the paragraph with the two amounts, then the callout.')
H('What Sets All American Greens Apart')
P(92)
P(93)
P(94)
note('BADGES: Made in the USA · FDA-registered facility · GMP certified')
P(95, 'b')
P(96)
note('IMAGE: the Supplement Facts panel, 6,000 mg organic wheatgrass and 1,000 mg organic spirulina highlighted. The real panel, not redrawn.')
P(97)
P(98)
P(99, 'b')
P(100)
note('CALLOUT: 6,000 mg organic wheatgrass + 1,000 mg organic spirulina = 7,000 mg real organic greens per scoop')
P(101)

sec('L20 · The other 29')
note('Tint background. The three paragraphs that start “First”, “Second” and “Third” are three cards. In each card the opening words up to “you get” (or “we included”) are the bold lead and the ingredients are chips, in the order typed. Under the cards, the full 31-ingredient grid from the real panel. “There’s zero added sugar…” is bold.')
H('And We Didn’t Stop There', src=102)
lift(102, 'the whole line is now a subhead')
P(103)
P(104)
P(105)
P(106)
note('INGREDIENT GRID: all 31 ingredients grouped as on the real ROC937 Supplement Facts panel, amounts from the panel.')
P(107, 'b')
cut(108, 'says the same thing as the manufacturing paragraph one screen above (made in the USA, FDA-registered, GMP-certified, what’s on the label is in the tub); in print the echo shows')
P(109)
P(110)

sec('L20b · Reviews (hidden at launch)')
note('Build the review cards (bold title line, the review, first name and state) and keep the whole section switched off. It goes live here only when real buyer reviews exist. When it does, it opens with your line “But you don’t have to take my word for it. Here’s what people are saying about All American Greens.” Never placeholder or invented reviews on the live page.')
cut(111, 'introduces the testimonials, which do not exist yet; it goes live with the reviews section')

sec('L21 · “They taste like lawn clippings”')
note('White background. The first line is the bold lead-in, the quote is the subhead, in quote marks. “And a green drink you don’t drink does nothing for you.” is set large and bold.')
P(112, 'lead')
H('“Dan, I’ve Tried Greens Before, And They Taste Like Lawn Clippings”', src=112)
P(113)
P(114, 'big')
P(115)
P(116)
P(117)

sec('L22 · What it feels like')
note('Tint background. The three “Imagine” lines are a checklist (green ticks). FIRST BUTTON of the letter at the end, under your invitation line, with the three small notes under it.')
H('By Now, I’m Guessing You’re Ready To Taste All American Greens And Feel The Difference For Yourself', src=118)
lift(118, 'the whole line is now a subhead')
ul([119, 120, 121])
P(122, 'b')
button()

sec('L23 · The price')
note('White background. The last sentence of the first paragraph, “But you’re probably wondering…”, is the bold lead-in to the subhead. After the sentence that gives the regular price, show the real store listing, as the film does: the All American Greens listing on the SixPackAbs.com shop at $97, in a phone frame on the phone and a browser frame on desktop, cropped to the product name, picture and price.')
P(123)
H('What Is A Formula Like This Going To Cost You?', src=123)
P(124)
P(125)
P(126)
note('IMAGE: the All American Greens store listing at $97.')
P(127)
P(128)

sec('L24 · The free month')
note('Cream background (the offer colour). You explain the free month and the $67 first, then the card sums it up. Order: subhead, the paragraphs, the first question in bold, its answer, then the OFFER CARD (tub with FREE TUB burst, price lines, terms box, SECOND BUTTON, notes; no note paragraph inside it). Then the second question in bold, its answer, and the THIRD BUTTON under “Click the button below right now”.')
H('Order Today, And I’ll Send You Your First Month’s Supply For FREE', src=129)
P(129)
P(130, 'b')
P(131)
P(132)
P(133)
P(134)
note('OFFER CARD here (copy in A5, without the note paragraph).')
button()
P(135, 'b')
P(136)
P(137)
P(138)
P(139)
button()

sec('L25 · Zero risk')
note('White background. After the fourth paragraph, the bold lead-in “And even after your first free month, you’re STILL protected.”, then the guarantee block: gold 1 YEAR seal (on top and centred on the phone, on the left on desktop), the heading beside it, then the two paragraphs inside a bordered card. FOURTH BUTTON at the end.')
H('Why You Have Zero Risk When You Claim Your All American Greens Today', src=140)
lift(140, '“Still here? Then let me show you” dropped (a video pause); the rest is the subhead')
P(141)
P(142)
P(143)
P(144)
P(145, 'lead')
H('Your Money Back Guarantee Is Good For A Full YEAR', src=147, kind='h3')
P(146)
P(147)
P(148)
P(149)
button()

sec('L26 · Questions')
note('Tint background. Four numbered cards (1 to 4), always open: no accordion, nothing to tap. The question is the bold heading of its card. In card 4 the line “And the answer is…NO.” is set large on its own line. Your answers are word for word; the questions are your own wording without “First,”, “Second,”, “Third,” and “And finally,”.')
H('The Most Common Questions About All American Greens')
P(150)
H('1. How do I take All American Greens, and how long will it take to notice a difference?', src=151, kind='h3')
lift(151, 'turned into the question that heads card 1')
P(152)
P(153)
H('2. What about sugar and allergies?', src=154, kind='h3')
lift(154, 'turned into the question that heads card 2')
P(155)
P(156)
H('3. How does the free first month work? Am I locked into some sneaky contract?', src=157, kind='h3')
lift(157, 'turned into the question that heads card 3')
P(158)
H('4. Can you buy All American Greens on Amazon or in local stores?', src=159, kind='h3')
lift(159, 'turned into the question that heads card 4')
P(160, 'big')
P(161)
P(162)

sec('L27 · The close')
note('White background. The two choices are a pair: “Choice number one…” in a card with a red left border; “Or there’s choice number two.” and the paragraph after it in a card with a green left border. Stacked on the phone, side by side on desktop. “You have nothing to lose, and everything to gain.” is set large and bold. Then the last paragraph, the final OFFER CARD (same card as L24) with the FIFTH and last BUTTON, and the sign-off: small round photo, “Daniel Rose”, “Founder, SixPackAbs.com”.')
H('I’ve Answered Your Questions. Now It’s Time To Make A Decision.', src=163)
lift(163, 'the whole line is now a subhead')
P(164)
P(165)
P(166, 'b')
P(167)
P(168)
P(169)
P(170, 'big')
P(171)
note('OFFER CARD here (copy in A5, without the note paragraph).')
button()
words('Sign-off: Daniel Rose / Founder, SixPackAbs.com')

sec('A7 · Footer')
note('As on the rest of the funnel.')
words('SixPackAbs.com is owned and operated by Rose Digital Holdings LLC · 3520 Cavu Rd, Georgetown, TX 78628 · Support: support@sixpackabs.com')
words('Questions · Contact · Shipping and Returns · Privacy Policy · Terms and Conditions')
words('These statements have not been evaluated by the Food and Drug Administration. This product is not intended to diagnose, treat, cure, or prevent any disease.')
words('© 2026 SixPackAbs.com. All rights reserved.')

# ---------- checks ----------
want = list(range(172))
assert sorted(USED) == want, ('missing', sorted(set(want) - set(USED)), 'dupes', sorted({x for x in USED if USED.count(x) > 1}))
alltext = '\n'.join(COPY) + '\n'.join(t if isinstance(t, str) else ' '.join(t) for _, t in DOC)
assert not re.search('[—–]', alltext), 'dash'
assert "'" not in '\n'.join(COPY) and '"' not in '\n'.join(COPY)
order = [i for i in USED[1:] if not any(k in ('cut', 'lift') for k, _ in LOG.get(i, []))]
moved = [i for a, i in zip(order, order[1:]) if i < a]
assert not moved, moved
BANNED = re.compile(r'prescription|\bdrugs?\b|needle|inject|cancer|diabet|obes|dyspepsia|poisoning|fatty liver|hypercholesterol|cardiovascular|\bdie\b|death|steroid', re.I)
FDA = 'Food and Drug Administration'
bad = [c for c in COPY if BANNED.search(c.replace(FDA, ''))]
assert not bad, bad
nbtn = sum(1 for k, _ in DOC if k == 'btn')
assert nbtn == 6, nbtn      # one in A5 plus five in the letter


# ---------- output ----------
def esc(s): return html.escape(s, quote=False)


G = 'color:#8a6100'
out = ['<html><head><meta charset="utf-8"></head><body style="font-family:Arial;font-size:11pt">']
out.append('<h1>All American Greens sales letter: draft v1</h1>')
out.append('<p><i>Draft v1, 2026-12-03. Adapted from your polished VSL script (ALL AMERICAN GREENS VSL SCRIPT - DRAFT, as it stood on December 3) for the All American Greens sales page: video, offer, studies, then this letter. <b>Black text is the copy that appears on the page.</b> '
           f'<span style="{G}"><b>[Gold bracketed lines are layout and image directions for the design task, not page copy.]</b></span> Edit anything directly; the design task installs whatever this Doc says, word for word.</i></p>')
out.append('<p><i>How it was made: the same way as the Great Again T letter. Every paragraph of the letter is a line from your script. Nothing was added to the body. The changes (subheads, reader wording, lines cut) are listed at the end under “What changed from the VSL script” and “Google Ads wording”.</i></p>')

for kind, t in DOC:
    if kind == 'sec':
        tag = 'h2' if t.startswith('PART') else 'h3'
        out.append(f'<{tag} style="color:#444">{esc(t)}</{tag}>')
    elif kind == 'note':
        out.append(f'<p style="{G}"><b>[{esc(t)}]</b></p>')
    elif kind == 'h1':
        out.append(f'<p style="font-size:17pt"><b>HEADLINE: {esc(t)}</b></p>')
    elif kind in ('h', 'ph'):
        out.append(f'<p style="font-size:14pt"><b>{esc(t)}</b></p>')
    elif kind == 'h3':
        out.append(f'<p style="font-size:12pt"><b>{esc(t)}</b></p>')
    elif kind in ('pb', 'pbig', 'plead'):
        out.append(f'<p><b>{esc(t)}</b></p>')
    elif kind == 'pw':
        out.append(f'<p>{esc(t)} <span style="{G}">[P]</span></p>')
    elif kind == 'btn':
        out.append(f'<p style="{G}"><b>[BUTTON: {esc(t)}]</b></p>')
    elif kind == 'ul':
        out.append('<ul>' + ''.join(f'<li>{esc(x)}</li>' for x in t) + '</ul>')
    elif kind == 'ol':
        out.append('<ol>' + ''.join(f'<li>{esc(x)}</li>' for x in t) + '</ol>')
    else:
        out.append(f'<p>{esc(t)}</p>')


def h2(t): out.append(f'<h2 style="color:#444">{esc(t)}</h2>')
def h3(t): out.append(f'<h3 style="color:#444">{esc(t)}</h3>')
def para(t): out.append(f'<p>{t}</p>')
def bullets(items): out.append('<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>')


def table(head, rows):
    out.append('<table border="1" cellpadding="5" style="border-collapse:collapse;font-size:10pt"><tr>' + ''.join(f'<th>{esc(c)}</th>' for c in head) + '</tr>')
    for r in rows:
        out.append('<tr>' + ''.join(f'<td>{esc(c)}</td>' for c in r) + '</tr>')
    out.append('</table>')


# ---------- PART C ----------
h2('PART C · DIRECTIONS FOR THE DESIGN TASK (whole page)')
para('For the design task that installs this letter on the All American Greens page. Phone first (390 px), then tablet (768 px), then desktop (1440 px). Mockups only: nothing here touches the live shop.')
h3('C1 · What comes from the funnel design')
bullets([
    'The header, colours, type, button style, offer card, checkout and upsells come from the funnel design Dan picks in the All American Greens redesign contest. This Doc decides the words of the video page and the order of the letter under it.',
    'The approved tub artwork is used as it is, label readable: on the offer card, in the reveal (L16) and on the final card.',
    'One button colour, one button label in the letter (“Claim My Free Month’s Supply”), every button goes to the checkout.',
    'Dark green appears in three places only: the header, the band behind the headline and player, and the reveal (L16). The rest of the letter is white, tint or cream.',
])
h3('C2 · Order of the page')
para('<b>Before the video reaches the offer:</b> A1 logo strip · A2 headline · A3 video · A4 text under the video and the “Prefer to read?” link · A6 studies · the letter (L1 to L27, complete, buttons included) · A7 footer.')
para('<b>After the reveal:</b> A1 logo strip with the offer bar pinned under it · A2 · A3 · A4 text under the video · arrows · A5 offer card · A6 studies · the letter · A7 footer. The reveal changes nothing inside the letter.')
h3('C3 · The letter, section by section')
table(('Section', 'Background', 'What is in it'), [
    ('L1 Letter headline', 'White', 'Eyebrow, headline, subheadline, gold rule'),
    ('L2 The promise', 'White', 'One large paragraph, two paragraphs, five foods picture'),
    ('L3 Who I am', 'White', 'Founder card, paragraph, two channel screenshots, paragraph'),
    ('L4 What I looked like', 'Tint', 'Subhead, three before photos with label, paragraphs, bold lead-in'),
    ('L5 What I look like today', 'Tint', 'Subhead, three after photos with label, paragraphs, pull line'),
    ('L6 You have felt it too', 'White', 'Subhead, eleven paragraphs'),
    ('L7 Why detox comes first', 'Tint', 'Subhead; Reason #1 with study cards 1 and 2 (chart); Reason #2 with study cards 3 and 4; bold lead-in'),
    ('L8 The good news', 'White', 'Subhead, one paragraph'),
    ('L9 The Corvette', 'White', 'Subhead, split picture, the two-car pair as cards, large line, bold lead-in'),
    ('L10 to L14 Five detox foods', 'Tint', 'One subhead, five numbered blocks, each with its picture; study cards 5, 8, 9 (chart), 10, 11'),
    ('L15 Two ways', 'White', 'Counter picture, paragraph, subhead, red X chore list, bold lead-in'),
    ('L16 The reveal', 'Dark green', 'Tub with seal and glass, heading, paragraph'),
    ('L17 One scoop', 'White', 'Subhead, five chips, paragraphs, three-still strip'),
    ('L18 The taste', 'Tint', 'Subhead, paragraph, glass picture'),
    ('L19 What sets it apart', 'White', 'Subhead, paragraphs, badges, label close-up, 7,000 mg callout'),
    ('L20 The other 29', 'Tint', 'Subhead, three ingredient cards, full grid, paragraphs'),
    ('L20b Reviews', 'White', 'Built, switched off'),
    ('L21 Lawn clippings', 'White', 'Lead-in, quote subhead, paragraphs'),
    ('L22 What it feels like', 'Tint', 'Subhead, Imagine checklist, invitation line, button 1'),
    ('L23 The price', 'White', 'Lead-in, subhead, paragraphs, store listing at $97'),
    ('L24 The free month', 'Cream', 'Subhead, paragraphs, offer card with button 2, second question, button 3'),
    ('L25 Zero risk', 'White', 'Subhead, paragraphs, guarantee block with seal, button 4'),
    ('L26 Questions', 'Tint', 'Subhead, intro line, four numbered cards'),
    ('L27 The close', 'White then cream', 'Subhead, two-choice pair, paragraphs, offer card with button 5, sign-off'),
])
h3('C4 · Type and spacing')
bullets([
    'Body 18 px on the phone, 19 px on desktop, line height about 1.6, paragraphs as typed. Never merge or split Dan’s paragraphs. Serif only inside the study list.',
    'Subheads: Title Case exactly as typed in this Doc, left aligned, one colour, about 25 px on the phone and 34 px on desktop. Words in capitals stay in capitals with no colour.',
    'A bold lead-in line directly above a subhead sits 12 px above it, so the two read as one sentence: “And by taking a totally new and different approach to health, I managed to turn everything around.”, “But here’s the good news…”, “So how do you give your body the daily maintenance it needs?”, “Or you can do what I do - just mix up this one daily detox drink.”, “Now, I know what some of you are thinking…”, “But you’re probably wondering…” and “And even after your first free month, you’re STILL protected.”',
    'Numbered blocks (Reason #1 and #2, Detox Food #1 to #5): the words before the first colon are a small gold eyebrow in capitals, the words after it are the title.',
    'Section padding 40 px on the phone, 72 px on desktop. No white gap between two white sections.',
])
h3('C5 · Study cards')
bullets([
    'Nine cards, each headed “Study N” where N is that study’s number in the list above the letter, then the source line and the finding exactly as written in the gold notes (the on-screen wording from the script).',
    'Two cards carry a two-bar chart (studies 2 and 9). The rest are text.',
    'Cards are not links. Phone: full column width. Desktop: two cards that follow each other with no paragraph between them sit side by side.',
    'Studies 6, 7 and 12 are in the list because the letter cites them, but have no card, because the film shows none.',
])
h3('C6 · Buttons')
bullets([
    'Five in the letter: end of L22, inside the offer card in L24, end of L24, end of L25, inside the final offer card in L27. No button anywhere else in the letter, and none inside the story or the teaching sections (L2 to L21).',
    'Each button has the three small notes under it. The offer bar stays pinned the whole time after the reveal, so a button is always on screen.',
])
h3('C7 · Pictures to collect')
table(('Where', 'Picture', 'Source'), [
    ('L2, L15', 'The five foods on the kitchen counter', 'Still from the film'),
    ('L3', 'Round founder photo, shirt on', 'The Great Again T page founder photo'),
    ('L3', 'Two desktop YouTube screenshots (speaking, exercising), counts visible', 'The same pair used in the Great Again T film'),
    ('L4', 'Three before photos', 'Great Again T page files story-before-1, -2, -3'),
    ('L5', 'Three after photos', 'Great Again T page files story-after-1, -2, -3'),
    ('L9', 'Two 1967 Corvettes, split screen', 'The graphic from the film'),
    ('L10 to L14', 'One close-up per food (five)', 'Stills from the film'),
    ('L16, A5, L24, L27', 'Tub, front view and three-quarter view', 'The approved packshots web-front.png and web-three-quarter.png'),
    ('L17', 'Scoop, mix, glass held up (three stills)', 'The uncut shot in the film'),
    ('L18', 'Mixed drink in a glass beside the tub', 'Still from the film'),
    ('L19, L20', 'Supplement Facts panel close-up and the 31-ingredient grid', 'The real ROC937 panel'),
    ('L23', 'Store listing at $97', 'Screenshot of the All American Greens listing on the SixPackAbs.com shop, or the listing graphic from the film'),
])
para('Real photos of Dan carry the label “Real Photos of Me”. Before photos and after photos never share a screen. The film is not shot yet, so every “still from the film” slot ships as a grey block that names what goes there until the film exists.')
h3('C8 · Desktop and tablet')
bullets([
    'The letter is one centred column (640 px tablet, 720 px desktop). Section backgrounds run the full width of the window; the text does not.',
    'Side by side on desktop: the two channel screenshots in L3, the photo rows in L4 and L5, the two-car pair in L9, the three ingredient cards in L20, the two-choice pair in L27, the offer card (tub left, terms and button right) and the guarantee block (seal left).',
    'Pictures never grow wider than the column.',
])
h3('C9 · How to build it')
bullets([
    'Build from this Doc, not from the VSL script: export the Doc, read it with the design-sales-page parse_doc.py, and place every black paragraph by its position, so the words come from the Doc. Gold bracketed lines and [P] tags never reach the page.',
    'The check to pass before showing Dan: every black paragraph of Part B is on the page once, in order, word for word; no gold text on the page; no em or en dashes; five buttons in the letter; none of the words in Part F on the page.',
    'Show the phone letter first, then tablet and desktop.',
])

# ---------- PART D ----------
h2('PART D · WHAT CHANGED FROM THE VSL SCRIPT')
cuts = [(i, d) for i in sorted(LOG) for k, d in LOG[i] if k == 'cut']
lifts = [(i, d) for i in sorted(LOG) for k, d in LOG[i] if k == 'lift']
edits = [(i, d) for i in sorted(LOG) for k, d in LOG[i] if k == 'edit']
para(f'Your polished script has 171 spoken lines under the headline. {len(order)} are paragraphs of the letter. {len(lifts)} became subheads, block titles or question headings. {len(cuts)} were cut for the letter. None were moved. Nothing was added to the body.')
h3(f'Cut for the letter ({len(cuts)} lines). Put either back by typing it into the letter.')
bullets([f'“{esc(L[i])}” <span style="{G}">Why: {esc(d)}.</span>' for i, d in cuts])
h3('Trimmed or reworded for a reader')
bullets([esc(d) + '.' for i, d in edits if 'subhead' not in d and 'heading' not in d and 'title' not in d])
h3('Subheads and titles (all lifted from your own lines)')
bullets([f'“{esc(t)}”' for _, t in HEADSRC] + [
    'Labels I added: the numbering (“Reason #1” and “#2”, “Detox Food #1” to “#5”), “What Sets All American Greens Apart” (from your line “that’s not the only thing that sets All American Greens apart”) and “The Most Common Questions About All American Greens” (from your line “I’ll answer the most common questions right now”).',
    'The letter headline and subheadline in L1 are the only lines I composed.'])
para('Also: straight apostrophes and quote marks in the script are curly in the letter.')

# ---------- PART E ----------
h2('PART E · OPEN ITEMS')
bullets([
    '<b>Two spots where the same thing is said twice.</b> I cut the second “made right here in the USA in an FDA-registered, GMP-certified facility” paragraph and trimmed “can change your life” where it came twice in a row. A viewer does not notice a repeat; a reader does. Both are in Part D if you want them back.',
    '<b>Reviews.</b> You have no testimonials yet, so the reviews section is built and hidden, and the two lines that promise customer stories are off the page until it goes live.',
    '<b>“Studies on dark leafy greens” (Detox Food #2).</b> The research file has no study behind this sentence, so the study list has none for it. Send me the study and I will add it, or leave it as a general line.',
    '<b>The 8-week spirulina trial in men (Detox Food #1).</b> I matched it to the one 8-week trial in the research file (study 6). In that trial the men also did circuit training. Confirm it is the one you meant.',
    '<b>Dietary Guidelines edition.</b> Study 1 is listed without an edition year. Tell me the edition you are quoting and I will add it.',
    '<b>Shipping amount.</b> The page says $9.99 wherever the offer appears, from the funnel brief. Your script only says “just cover the shipping costs”.',
    '<b>Words marked [P].</b> You have not written these yourself: the line under the video, the read link, the sound box, the terms box, the button label, the notes under buttons, photo captions, the founder title, the footer. They are short and factual; edit any of them.',
    '<b>Audience wording.</b> The polished script no longer says “guy”, and the letter matches it. Left as you wrote them: “helped millions of men” (a fact about your first channel), “For men, it was 7.6%” (the survey) and “a tank of gas for your truck”.',
    '<b>The film.</b> Most pictures are stills from a film that is not shot yet. The design task can lay the page out with grey blocks now and drop the stills in later.',
])

# ---------- PART F ----------
h2('PART F · GOOGLE ADS WORDING')
para('The same approach as the Great Again T letter: keep the words most likely to trip Google Ads off the page, change as little as possible, and list every change here.')
h3('1. Lines reworded')
bullets([f'<b>Was:</b> {esc(b)}<br><b>Now:</b> {esc(a)} <span style="{G}">(Why: {esc(w)}.)</span>' for b, a, w in CLOG])
h3('2. The study list and cards')
bullets([
    'The 12 studies are listed without the titles of the papers: authors, journal, year, volume, pages, DOI and PMID. Several titles name medical conditions. Every study can still be looked up.',
    'Study 9 is listed without the name of its journal, on the list and on its card, because the journal’s name contains the name of a disease. The year, volume, pages, DOI and PMID are all there.',
    'The chlorella study card says “63 adults”. The script’s on-screen card adds the condition those adults had; that stays in the film and off the page.',
])
h3('3. Left in on purpose')
bullets([
    '“Detox”, “detoxing”, “toxins”: the whole argument of the letter.',
    '“Cholesterol”, “triglycerides”, “liver function”, “liver health”, “bloating”: everyday body words, not names of diseases.',
    '“Arsenic-contaminated water”, “BPA”, “forever chemicals”, “benzene”, “cigarette smoke”: the pollutants the studies measured.',
    '“One of the most polluted cities in China”: where the study was run, not a comment on other makers.',
    '“Love life”, “drive”: your soft wording already.',
    '“FDA-registered, GMP-certified facility” and “talk with your doctor first”: your claims and your caution as written.',
    '“Food and Drug Administration” in the footer disclaimer: the standard required sentence, word for word.',
])
h3('4. The promises (your ruling, December 3)')
para('Promises of feeling better stay exactly as you wrote them, for example “you’ll feel years younger before you know it”, “after a few weeks, you’ll feel like you did in your twenties again” and “you’ll start feeling smoother digestion, less bloating, and steadier energy”. Softened: the lines that could read as treating a medical condition, or as the only thing a reader has to do. Each is listed under 1 above. Nothing in the letter promises an amount of weight loss, or weight loss by a date.')
h3('5. Where the same rule still has to be applied')
bullets(['The quiz, checkout and upsell pages of the greens funnel, when the design task builds them.', 'The film itself is not changed.'])
out.append('</body></html>')

doc = '\n'.join(out)
assert not re.search('[—–]', doc)
(HERE / 'body.html').write_text(doc)
(HERE / 'letter-v1-copy.txt').write_text('\n\n'.join(COPY) + '\n')
rows = [(i, kind, d) for i in sorted(LOG) for kind, d in LOG[i]]
(HERE / 'changelog.json').write_text(json.dumps({'rows': rows, 'google_ads': CLOG, 'lines': {i: L[i] for i in sorted(LOG)}}, ensure_ascii=False, indent=1))
body_words = sum(len(T[i].split()) for i in order)
print('OK. spoken lines:', len(L) - 1, '| kept as paragraphs:', len(order), '| lifted:', len(lifts), '| cut:', len(cuts),
      '| script words:', sum(len(x.split()) for x in L[1:]), '| letter body words:', body_words, '| buttons in letter:', nbtn - 1)
