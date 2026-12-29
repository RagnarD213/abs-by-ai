#!/usr/bin/env python3
"""Builds the LIVE All American Greens funnel for shop.sixpackabs.com from the locked prototype.

Usage:
    python3 scripts/greens-funnel/build_live.py
    python3 scripts/greens-funnel/build_live.py check
    python3 scripts/greens-funnel/build_live.py --theme-dir /path/to/theme

Source of truth (READ-ONLY, SHA-256 verified on every build):
    Contest/approved/all-american-greens-funnel-final-20261209/prototype/

Writes into <SixPackAbs Shop Theme>:
    layout/aag.liquid
    templates/page.aag-sales.liquid          -> /pages/greens
    templates/page.aag-quiz.liquid           -> /pages/greens-quiz
    templates/page.aag-order.liquid          -> /pages/greens-order
    templates/page.aag-upsell-1.liquid       -> /pages/greens-offer-1
    templates/page.aag-upsell-2.liquid       -> /pages/greens-offer-2
    templates/page.aag-upsell-3.liquid       -> /pages/greens-offer-3
    templates/page.aag-upsell-4.liquid       -> /pages/greens-offer-4
    templates/page.aag-thanks.liquid         -> /pages/greens-thank-you
    templates/page.aag-account.liquid        -> /pages/greens-account
    templates/page.aag-info.liquid           -> 5 policy/info pages
    snippets/aag-info-*.liquid
    assets/aag-*.css, assets/aag*.js, assets/aag-*.(png|jpg|webp|gif)

Also writes plain static HTML files into scripts/greens-funnel/live-preview/ for local Playwright QA.
NEVER hand-edit generated files in the theme repo: edit scripts/greens-funnel/ and re-run this script.
"""
import hashlib
import html
import json
import pathlib
import re
import shutil
import subprocess
import sys
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]
PROTO = REPO / 'Contest/approved/all-american-greens-funnel-final-20261209/prototype'
THEME = pathlib.Path.home() / 'Projects/Claude/Projects/SixPackAbs Shop Theme'
if '--theme-dir' in sys.argv:
    _ti = sys.argv.index('--theme-dir')
    THEME = pathlib.Path(sys.argv[_ti + 1]).expanduser().resolve()
PREVIEW = HERE / 'live-preview'

sys.path.insert(0, str(HERE))
import info_pages  # noqa: E402

# ---------------------------------------------------------------- locked prototype checksums
EXPECTED_SHA256 = {
    'index.html': '7cd1cbc18d5eb4368e273e286207cdc35fad446ca0ce3596a30b99eccccd4720',
    'letter.html': '99d59f47918f802350bc7596c8a1846d9ea2a2e678ffa2491812d776465bce19',
    'upsell.html': '0a49c3cd7352f9b1ae7a576867ea4e6fbcf79270eca118a6bf5539d76dfe20ce',
    'upsell-data.js': '9105cd06f145ebfcf8741832b4b872e806bfd6665b7218a0289887e131790bbd',
    'content.js': '3b66f01d22f3b4dba17a0bf3198d067d4e23f8340510424b2c345b218f641cd7',
    'letter-data.js': 'f98e7f51261f9df2b338edb7aa8d923453d5212bc9d8791d105f1224977e45d1',
}

# ---------------------------------------------------------------- central configuration
LAUNCHED = True  # Synced with live Shopify theme #196663869762 (launched 2026-12-18).
POSTHOG_KEY = 'phc_s3ZXKWHRFQVqK6pYRBRBKtc2ex7LL78CFMHtCfENEQrU'
SUPPORT = 'support@sixpackabs.com'

HANDLES = {
    'sales': 'greens',
    'quiz': 'greens-quiz',
    'order': 'greens-order',
    'upsell-1': 'greens-offer-1',
    'upsell-2': 'greens-offer-2',
    'upsell-3': 'greens-offer-3',
    'upsell-4': 'greens-offer-4',
    'thanks': 'greens-thank-you',
    'account': 'greens-account',
    'questions': 'greens-questions',
    'contact': 'greens-contact',
    'shipping': 'greens-shipping-and-returns',
    'privacy': 'greens-privacy-policy',
    'terms': 'greens-terms',
}

# Exact Shopify Page titles. Note Upsell 3 title is strictly mystery-safe!
TITLES = {
    'sales': 'All American Greens',
    'quiz': 'Quiz',
    'order': 'All American Greens Order',
    'upsell-1': 'Wait! Before Your Order Confirmation',
    'upsell-2': 'Before We Ship Your Order',
    'upsell-3': 'Take Your Results To The Next Level',
    'upsell-4': 'Final Step Before Your Order Confirmation',
    'thanks': 'All American Greens Order Confirmation',
    'account': 'All American Greens Account',
    'questions': 'All American Greens Questions',
    'contact': 'All American Greens Contact',
    'shipping': 'All American Greens Shipping and Returns',
    'privacy': 'All American Greens Privacy Policy',
    'terms': 'All American Greens Terms and Conditions',
}

CFG = {
    'launched': LAUNCHED,
    'api': 'https://absbyai.com/api/aag',
    'singlePrice': 9700,
    'shipping': 999,
    'monthly': 6700,
    'support': SUPPORT,
    'ads': {
        'id': 'AW-18361229851',
        'label': 'gn-sCO6ukM4dEJvEqLNE',  # All American Greens Purchase (primary via campaign custom goal)
        'labels': {
            'single': 'UXMSCMj8gdMdEJvEqLNE',    # AAG | $97 One-Time Sale (secondary)
            'trial': 't4HpCMv8gdMdEJvEqLNE',     # AAG | Free Trial Signup (secondary)
            'u1': '-D8yCM78gdMdEJvEqLNE',        # AAG | Upsell 1 - Prepaid Pack (secondary)
            'downsell': 'QCSCCNH8gdMdEJvEqLNE',  # AAG | Downsell 1 - Extra Tub ($47) (secondary)
            'u2': '8OwhCNT8gdMdEJvEqLNE',        # AAG | Upsell 2 - Eternal Burn (secondary)
            'u3': 'yXFVCPykjNMdEJvEqLNE',        # AAG | Upsell 3 - ACV Gummies (secondary)
            'u4': '-8LxCP-kjNMdEJvEqLNE',        # AAG | Upsell 4 - Abs By AI Lifetime (secondary)
            'receipt': '-jxdCIKljNMdEJvEqLNE',   # AAG | Receipt Add-On - Great Again T (secondary)
        },
    },
    # Drop final YouTube IDs or Shopify CDN mp4 URLs + revealAt seconds here when videos finish editing:
    'videos': {
        'sales': {'youtubeId': 'M-fQKJHsmgc', 'mp4': '', 'phone': '', 'desk': '', 'poster': 'aag-sales-poster.jpg', 'revealAt': 1024.5},
        'upsell-1': {'youtubeId': '5zL-DM-cGCg', 'mp4': '', 'phone': '', 'desk': '', 'poster': 'aag-packs.jpg', 'revealAt': 459.192},
        'upsell-2': {'youtubeId': 'QIn7LiWXKrM', 'mp4': '', 'phone': '', 'desk': '', 'poster': 'aag-eternal-burn.jpg', 'revealAt': 594.56},
        'upsell-3': {'youtubeId': '1FVZds6k1fQ', 'mp4': '', 'phone': '', 'desk': '', 'poster': 'aag-offer-3-poster.jpg', 'revealAt': 386.15},
        'upsell-4': {'youtubeId': '65_YpOk2t2w', 'mp4': '', 'phone': '', 'desk': '', 'poster': 'aag-abs-by-ai-poster.jpg', 'revealAt': 309.65},
    },
    # Drop exported film still filenames (relative to prototype/assets, prototype/letter-art, or live/) here when ready:
    'filmStills': {
        'L2': 'assets/still-l2-five-foods.jpg',
        'L9': 'assets/still-l9-corvettes.jpg',
        'L10': 'assets/still-l10-spirulina.jpg',
        'L11': 'assets/still-l11-wheatgrass.jpg',
        'L12': 'assets/still-l12-broccoli-sprouts.jpg',
        'L13': 'assets/still-l13-chlorella.jpg',
        'L14': 'assets/still-l14-artichoke.jpg',
        'L15': 'assets/still-l15-counter-foods.jpg',
        'L16_glass': 'assets/still-l16-reveal-counter.jpg',
        'L17_1': 'assets/still-l17-1-scoop.jpg',
        'L17_2': 'assets/still-l17-2-mix.jpg',
        'L17_3': 'assets/still-l17-3-glass.jpg',
        'L18': 'assets/still-l18-watermelon.jpg',
        'L23_store': 'assets/still-l23-store-97.jpg',
    },
    'showBuyerReviews': False,  # Keep L20b hidden until real verified buyer reviews exist
    'links': {k: f'/pages/{h}' for k, h in HANDLES.items()},
}

US_STATES = [
    ('AL', 'Alabama'), ('AK', 'Alaska'), ('AZ', 'Arizona'), ('AR', 'Arkansas'), ('CA', 'California'),
    ('CO', 'Colorado'), ('CT', 'Connecticut'), ('DE', 'Delaware'), ('DC', 'District of Columbia'),
    ('FL', 'Florida'), ('GA', 'Georgia'), ('HI', 'Hawaii'), ('ID', 'Idaho'), ('IL', 'Illinois'),
    ('IN', 'Indiana'), ('IA', 'Iowa'), ('KS', 'Kansas'), ('KY', 'Kentucky'), ('LA', 'Louisiana'),
    ('ME', 'Maine'), ('MD', 'Maryland'), ('MA', 'Massachusetts'), ('MI', 'Michigan'), ('MN', 'Minnesota'),
    ('MS', 'Mississippi'), ('MO', 'Missouri'), ('MT', 'Montana'), ('NE', 'Nebraska'), ('NV', 'Nevada'),
    ('NH', 'New Hampshire'), ('NJ', 'New Jersey'), ('NM', 'New Mexico'), ('NY', 'New York'),
    ('NC', 'North Carolina'), ('ND', 'North Dakota'), ('OH', 'Ohio'), ('OK', 'Oklahoma'), ('OR', 'Oregon'),
    ('PA', 'Pennsylvania'), ('RI', 'Rhode Island'), ('SC', 'South Carolina'), ('SD', 'South Dakota'),
    ('TN', 'Tennessee'), ('TX', 'Texas'), ('UT', 'Utah'), ('VT', 'Vermont'), ('VA', 'Virginia'),
    ('WA', 'Washington'), ('WV', 'West Virginia'), ('WI', 'Wisconsin'), ('WY', 'Wyoming'),
]

APP_SCREENS = [
    ('assets/app-taco-bowls.jpg', 'Custom Meal Plans Around Foods You Love',
     'Abs By AI meal prep screen showing Cilantro-Lime Ground Beef Taco Bowls with calories and protein'),
    ('assets/app-salmon.gif', 'Photo Calorie Tracking With Zero Math',
     'Abs By AI photo macro tracker logging a meal from a photo'),
    ('assets/app-workout-day.jpg', 'Custom Workouts Built Around You',
     'Abs By AI custom workout day screen with guided exercises'),
    ('assets/app-exercise.jpg', 'Starts Right Where You Are Today',
     'Abs By AI step-by-step beginner exercise form breakdown'),
    ('assets/app-home.jpg', 'Automatically Adapts As You Get Stronger',
     'Abs By AI daily brief screen updating training and nutrition targets'),
    ('assets/app-sleep-briefing.jpg', 'Morning Sleep Coach',
     'Abs By AI morning sleep briefing screen'),
    ('assets/goal-lock-screen.jpg', 'See Your Future Body',
     'Abs By AI future body preview on an iPhone lock screen'),
]

EXTRA_STUDIES = [
    'Kalafati M, Jamurtas AZ, Nikolaidis MG, et al. Med Sci Sports Exerc. 2010;42(1):142-151. doi:10.1249/MSS.0b013e3181ac7a45. PMID: 20010119.',
    'Johnson M, Hassinger L, Davis J, et al. Int J Food Sci Nutr. 2016;67(2):203-206. doi:10.3109/09637486.2016.1144719. PMID: 26888417.',
    'Mazokopakis EE, Starakis IK, Papadomanolaki MG, et al. J Sci Food Agric. 2014;94(3):432-437. doi:10.1002/jsfa.6261. PMID: 23754631.',
    'Kwak JH, Baek SH, Woo Y, et al. Nutr J. 2012;11:53. doi:10.1186/1475-2891-11-53. PMID: 22849818.',
    'Bundy R, Walker AF, Middleton RW, et al. Phytomedicine. 2008;15(9):668-675. doi:10.1016/j.phymed.2008.03.001. PMID: 18424099.',
    'Morris MC, Wang Y, Barnes LL, et al. Neurology. 2018;90(3):e214-e222. doi:10.1212/WNL.0000000000004815. PMID: 29263222.',
    'Curtis PJ, van der Velpen V, Berends L, et al. Am J Clin Nutr. 2019;109(6):1535-1545. doi:10.1093/ajcn/nqy380. PMID: 31136659.',
    'Fastinger ND, Karr-Lilienthal LK, Spears JK, et al. J Am Coll Nutr. 2008;27(2):356-366. doi:10.1080/07315724.2008.10719712. PMID: 18689571.',
]

# ---------------------------------------------------------------- helpers
def esc(s):
    return html.escape(str(s if s is not None else ''), quote=True)


def verify_prototype_checksums():
    for fname, expected in EXPECTED_SHA256.items():
        p = PROTO / fname
        actual = hashlib.sha256(p.read_bytes()).hexdigest()
        assert actual == expected, f'Locked prototype modified! {fname}: {actual} != {expected}'


def load_proto_data():
    script = f"""
    const fs = require('fs');
    global.window = {{}};
    eval(fs.readFileSync({json.dumps(str(PROTO / 'content.js'))}, 'utf8'));
    eval(fs.readFileSync({json.dumps(str(PROTO / 'letter-data.js'))}, 'utf8'));
    eval(fs.readFileSync({json.dumps(str(PROTO / 'upsell-data.js'))}, 'utf8'));
    process.stdout.write(JSON.stringify({{
      content: window.GreensContent,
      letterRows: window.letterRows,
      letterIngredients: window.letterIngredients,
      upsells: window.UpsellPagesData
    }}));
    """
    out = subprocess.check_output(['node', '-e', script], text=True)
    return json.loads(out)


def extract_style(html_path):
    raw = html_path.read_text(encoding='utf-8')
    m = re.search(r'<style>(.*?)</style>', raw, re.S)
    assert m, f'No <style> block found in {html_path}'
    css = m.group(1)
    # Strip the relative local @font-face pointing to ./assets/archivo.ttf
    css = re.sub(r'@font-face\s*\{[^}]*archivo\.ttf[^}]*\}', '', css, flags=re.S)
    return css.strip()


def seal_svg(grad_id, cls='guarantee-seal-svg', w=None):
    size_attr = f' width="{w}" height="{w}"' if w else f' class="{cls}"'
    return (
        f'<svg viewBox="0 0 120 120"{size_attr} role="img" aria-label="1 Year Money Back Guarantee">'
        f'<defs><linearGradient id="{grad_id}" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0%" stop-color="#E6C982"/><stop offset="50%" stop-color="#C8A458"/>'
        '<stop offset="100%" stop-color="#9A742B"/></linearGradient></defs>'
        f'<circle cx="60" cy="60" r="56" fill="url(#{grad_id})"/>'
        '<circle cx="60" cy="60" r="49" fill="#092A1D" stroke="#F5F0E4" stroke-width="2"/>'
        '<circle cx="60" cy="60" r="44" fill="none" stroke="#D8B66E" stroke-width="1" stroke-dasharray="3 2"/>'
        '<text x="60" y="45" text-anchor="middle" fill="#D8B66E" font-family="Archivo, sans-serif" font-size="8.6" font-weight="800" letter-spacing="0.6">100% BACKED</text>'
        '<text x="60" y="68" text-anchor="middle" fill="#FFFFFF" font-family="Archivo, sans-serif" font-size="20" font-weight="900">1 YEAR</text>'
        '<text x="60" y="83" text-anchor="middle" fill="#D8B66E" font-family="Archivo, sans-serif" font-size="8.4" font-weight="800" letter-spacing="0.5">GUARANTEE</text>'
        '</svg>'
    )


def upgrade_scripts():
    checkout = HERE.parent / 'checkout'
    copy = json.loads((checkout / 'extra-unit.json').read_text(encoding='utf-8'))['aag']
    shared = (checkout / 'extra-unit-ui.js').read_text(encoding='utf-8')
    shared = shared.replace('/*EXTRA_COPY*/{}', json.dumps(copy, ensure_ascii=False))
    receipt_ui = (checkout / 'receipt-add-on.js').read_text(encoding='utf-8') + '\n' + (checkout / 'receipt-cross-sell.js').read_text(encoding='utf-8')
    pay = (HERE / 'live/aag-pay.js').read_text(encoding='utf-8').replace('/*RECEIPT_UI*/', receipt_ui)
    upgrades = (HERE / 'live/aag-upgrades.js').read_text(encoding='utf-8')
    return (pay.replace('/*EXTRA_RECEIPT*/null', json.dumps(copy['receipt'])),
            upgrades.replace('/*EXTRA_UI*/', shared))


def a1_header(links, context_html='', questions_href=None, is_sales=False):
    q_href = questions_href or links['questions']
    brand_href = links['quiz'] if is_sales else links['sales']
    ctx = f'<span class="header-step-tag" id="header-context">{context_html}</span>' if context_html else ''
    right_open = '<div class="header-right">' if context_html else ''
    right_close = '</div>' if context_html else ''
    return (
        '<header class="site-header" id="A1-header">'
        '<div class="header-inner">'
        f'<a href="{brand_href}" class="brand-link" aria-label="SixPackAbs.com">'
        '<img src="assets/sixpackabs-gold.png" alt="SixPackAbs.com" class="brand-logo" width="176" height="22">'
        '</a>'
        f'{right_open}{ctx}'
        '<nav class="a1-nav" id="a1-nav" aria-label="Site navigation">'
        '<button type="button" class="a1-toggle" id="open-menu-btn" aria-expanded="false" aria-controls="a1-menu">'
        '<span class="a1-burger" aria-hidden="true"><i></i><i></i><i></i></span>'
        '<span class="sr-only">Menu</span>'
        '</button>'
        '<ul class="a1-menu" id="a1-menu">'
        f'<li><a href="{q_href}" class="a1-link" data-close-menu="true">Questions</a></li>'
        f'<li><a href="{links["contact"]}" class="a1-link" data-close-menu="true">Contact</a></li>'
        f'<li><a href="{links["shipping"]}" class="a1-link" data-close-menu="true">Shipping and Returns</a></li>'
        f'<li><a href="{links["privacy"]}" class="a1-link" data-close-menu="true">Privacy Policy</a></li>'
        f'<li><a href="{links["terms"]}" class="a1-link" data-close-menu="true">Terms and Conditions</a></li>'
        '</ul>'
        '</nav>'
        f'{right_close}'
        '</div>'
        '</header>'
    )


def a7_footer(links, questions_href=None, open_blank=False):
    q_href = questions_href or links['questions']
    t_attr = ' target="_blank" rel="noopener"' if open_blank else ''
    return (
        '<footer class="site-footer" id="A7">'
        '<div class="footer-inner">'
        '<p class="footer-owner">SixPackAbs.com is owned and operated by Rose Digital Holdings LLC · 3520 Cavu Rd, Georgetown, TX 78628 · Support: '
        f'<a href="mailto:{SUPPORT}">{SUPPORT}</a></p>'
        '<nav class="footer-links" aria-label="Footer links">'
        f'<a href="{q_href}" class="footer-link"{t_attr}>Questions</a>'
        f'<a href="{links["contact"]}" class="footer-link"{t_attr}>Contact</a>'
        f'<a href="{links["shipping"]}" class="footer-link"{t_attr}>Shipping and Returns</a>'
        f'<a href="{links["privacy"]}" class="footer-link"{t_attr}>Privacy Policy</a>'
        f'<a href="{links["terms"]}" class="footer-link"{t_attr}>Terms and Conditions</a>'
        '</nav>'
        '<p class="footer-fda">These statements have not been evaluated by the Food and Drug Administration. '
        'This product is not intended to diagnose, treat, cure, or prevent any disease.</p>'
        '<p class="footer-copy">© 2026 SixPackAbs.com. All rights reserved.</p>'
        '</div></footer>'
    )


# ---------------------------------------------------------------- Sales Page (/pages/greens)
def build_sales_body(data, links):
    R = data['letterRows']
    ING = data['letterIngredients']
    checkout_href = links['order']
    stills = CFG['filmStills']

    def clean(i, prefix=''):
        s = re.sub(r'\s*\[P\]\s*$', '', R[i] or '').strip()
        if prefix and s.startswith(prefix):
            s = s[len(prefix):].strip()
        return s

    def split_colon(i):
        s = clean(i)
        pos = s.index(':')
        return s[:pos].strip(), s[pos + 1:].strip()

    cta_notes = clean(29, 'Notes under every button:')
    gold_seal_html = (
        '<img src="assets/seal-365-gold.png" alt="365 Day 100% Refund Guarantee" '
        'class="guarantee-seal-img" width="128" height="128" loading="lazy" decoding="async">'
    )

    def cta_block():
        return (
            '<div class="letter-cta-wrap">'
            f'<a href="{checkout_href}" class="letter-cta-btn" data-letter-cta="true">'
            '<span>Claim My Free Month’s Supply</span>'
            '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="5" y1="12" x2="19" y2="12"></line><polyline points="12 5 19 12 12 19"></polyline></svg>'
            '</a>'
            f'<p class="cta-notes">{esc(cta_notes)}</p>'
            '</div>'
        )

    def offer_card(include_note):
        a5_raw = clean(21)
        a5_split = 'FREE.'
        if include_note and a5_split in a5_raw:
            idx = a5_raw.index(a5_split) + len(a5_split)
            note_html = (
                f'<p class="aag-o5-intro"><strong>{esc(a5_raw[:idx])}</strong> '
                f'{esc(a5_raw[idx:].strip())}</p>'
            )
        elif include_note:
            note_html = f'<p class="aag-o5-intro">{esc(a5_raw)}</p>'
        else:
            note_html = ''
        counter_img = stills.get('L16_glass', 'assets/still-l16-reveal-counter.jpg')
        arrow_svg = (
            '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<path d="M3 12h17m-7-7 7 7-7 7"/></svg>'
        )
        return (
            f'{note_html}'
            '<article class="offer-card aag-o5-showcase">'
            '<figure class="aag-o5-figure">'
            f'<img class="aag-o5-photo" src="{esc(counter_img)}" width="1080" height="920" '
            'alt="All American Greens, a glass of mixed greens and superfoods on the counter" loading="lazy" decoding="async">'
            '<figcaption class="aag-o5-figcap">'
            '<img class="aag-o5-seal" src="assets/seal-365-gold.png" width="400" height="400" '
            'alt="365 day 100% refund" loading="lazy" decoding="async">'
            '</figcaption>'
            '</figure>'
            '<div class="aag-o5-purchase">'
            '<p class="aag-o5-regular">Regular price <s>$97</s></p>'
            '<h2 class="aag-o5-price-head">First month FREE, <span>just $9.99 shipping</span></h2>'
            '<p class="aag-o5-renewal">Then $67 a month</p>'
            '<div class="aag-o5-action">'
            f'<a class="aag-o5-claim" href="{checkout_href}" data-letter-cta="true">'
            f'Claim My Free Month’s Supply{arrow_svg}</a>'
            f'<p class="aag-o5-notes">{esc(cta_notes)}</p>'
            '</div>'
            '</div>'
            '<div class="aag-o5-terms">'
            f'<h3 class="aag-o5-terms-title">{esc(clean(23, "Terms box title:"))}</h3>'
            '<div class="aag-o5-details">'
            f'<p>{esc(clean(24))}</p><p>{esc(clean(25))}</p><p>{esc(clean(26))}</p><p>{esc(clean(27))}</p>'
            '</div>'
            '</div>'
            '</article>'
        )

    def study_card(num, source, finding, bars=None):
        chart_html = ''
        if bars:
            rows = []
            for idx, (lbl, val_txt, pct) in enumerate(bars):
                alt_cls = ' alt' if idx == 1 else ''
                rows.append(
                    '<div class="chart-row">'
                    f'<div class="chart-meta"><span>{esc(lbl)}</span><span>{esc(val_txt)}</span></div>'
                    f'<div class="chart-track"><div class="chart-fill{alt_cls}" style="width:{pct}%;"></div></div>'
                    '</div>'
                )
            chart_html = f'<div class="study-chart" aria-label="Study {num} comparison chart">{"".join(rows)}</div>'
        return (
            f'<aside class="study-card" aria-label="Study {num}">'
            f'<div class="study-card-bar"><span>Study {num}</span><span>Published Reference</span></div>'
            '<div class="study-card-body">'
            f'<p class="study-source">{esc(source)}</p>'
            f'<p class="study-finding">{esc(finding)}</p>'
            f'{chart_html}'
            '</div></aside>'
        )

    def film_slot(slot_key, title, sub='', show_caption=True):
        img_file = stills.get(slot_key, '')
        if img_file:
            cap = f'<figcaption class="film-still-cap">{esc(title)}</figcaption>' if (show_caption and title) else ''
            return (
                f'<figure class="film-still-fig" data-film-slot="{esc(slot_key)}">'
                f'<img src="{esc(img_file)}" alt="{esc(title)}" loading="lazy" decoding="async">{cap}</figure>'
            )
        sub_html = f'<p class="film-slot-sub">{esc(sub)}</p>' if sub else ''
        return (
            f'<div class="film-slot" data-film-slot="{esc(slot_key)}" role="img" aria-label="{esc(title)}">'
            '<span class="film-slot-tag">Film Still Pending</span>'
            f'<p class="film-slot-title">{esc(title)}</p>{sub_html}</div>'
        )

    def l16_reveal_hero():
        img_file = stills.get('L16_glass', 'assets/still-l16-reveal-counter.jpg')
        h_raw = clean(193)
        lead_word = 'It’s called '
        if h_raw.startswith(lead_word):
            h_inner = f'{esc(lead_word.strip())} <span>{esc(h_raw[len(lead_word):])}</span>'
        else:
            h_inner = esc(h_raw)
        return (
            '<div class="aag-o5-reveal" data-film-slot="L16_glass">'
            '<figure class="aag-o5-reveal-fig">'
            f'<img class="aag-o5-photo" src="{esc(img_file)}" width="1080" height="920" '
            'alt="All American Greens, a glass of mixed greens and superfoods on the counter" loading="lazy" decoding="async">'
            '<img class="aag-o5-seal" src="assets/seal-365-gold.png" width="400" height="400" '
            'alt="365 day 100% refund" loading="lazy" decoding="async">'
            '</figure>'
            '<div class="aag-o5-reveal-desc">'
            f'<h2>{h_inner}</h2>'
            f'<p>{esc(clean(194))}</p>'
            '</div>'
            '</div>'
        )

    def l17_trio():
        steps = [('L17_1', '1. Scoop'), ('L17_2', '2. Mix'), ('L17_3', '3. Glass held up')]
        parts = []
        for sk, lbl in steps:
            img_file = stills.get(sk, '')
            if img_file:
                parts.append(
                    f'<figure class="mini-still-slot has-img" data-film-slot="{sk}">'
                    f'<img src="{esc(img_file)}" alt="{esc(lbl)}" loading="lazy" decoding="async">'
                    f'<figcaption><strong>{esc(lbl)}</strong></figcaption></figure>'
                )
            else:
                parts.append(f'<div class="mini-still-slot" data-film-slot="{sk}"><strong>{esc(lbl)}</strong><span>Film still pending</span></div>')
        return f'<div class="three-still-strip" aria-label="Three-step mixing sequence">{"".join(parts)}</div>'

    def l23_store():
        img_file = stills.get('L23_store', '')
        if img_file:
            return (
                '<div class="store-frame-shell" data-film-slot="L23_store" '
                'aria-label="SixPackAbs.com All American Greens $97 store listing">'
                '<div class="store-frame-chrome"><div class="store-frame-dots" aria-hidden="true"><span></span><span></span><span></span></div>'
                '<span>sixpackabs.com</span><span aria-hidden="true"></span></div>'
                f'<img src="{esc(img_file)}" alt="SixPackAbs.com All American Greens $97 store listing" style="width:100%;display:block;border-radius:12px;" loading="lazy" decoding="async">'
                '</div>'
            )
        inner = (
            '<div class="store-frame-screen">'
            '<span class="film-slot-tag">Store Listing Capture Pending</span>'
            '<p class="film-slot-title">Reserved for verified SixPackAbs.com shop capture of All American Greens at $97</p>'
            '<p class="film-slot-sub">Product name, approved tub photo, and regular $97 listing price</p>'
            '</div>'
        )
        return (
            '<div class="store-frame-shell" data-film-slot="L23_store" role="img" '
            'aria-label="Reserved frame for verified SixPackAbs.com All American Greens $97 store listing capture">'
            '<div class="store-frame-chrome"><div class="store-frame-dots" aria-hidden="true"><span></span><span></span><span></span></div>'
            '<span>sixpackabs.com</span><span aria-hidden="true"></span></div>'
            f'{inner}</div>'
        )

    chore_rows = [
        'You’d have to find a store that sells fresh wheatgrass,',
        'and buy a juicer that can handle it.',
        'You’d be growing broccoli sprouts in a jar next to your sink.',
        'You’d be boiling artichoke leaves on the stove,',
        'and you’d be choking down spoonfuls of spirulina, which tastes like the bottom of a pond.',
    ]
    chore_html = ''.join(
        '<li class="chore-item"><span class="chore-x" aria-hidden="true">'
        '<svg width="10" height="10" viewBox="0 0 12 12" fill="none"><path d="M2 2l8 8M10 2l-8 8" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>'
        f'</span><span>{esc(r)}</span></li>'
        for r in chore_rows
    )

    l23_lead_full = clean(257)
    l23_split = l23_lead_full.index('But you’re probably wondering…')
    l23_first = l23_lead_full[:l23_split].strip()
    l23_lead_in = l23_lead_full[l23_split:].strip()

    r1_eye, r1_title = split_colon(105)
    r2_eye, r2_title = split_colon(116)
    f1_eye, f1_title = split_colon(142)
    f2_eye, f2_title = split_colon(151)
    f3_eye, f3_title = split_colon(159)
    f4_eye, f4_title = split_colon(167)
    f5_eye, f5_title = split_colon(174)

    studies_html = ''.join(f'<li>{esc(item)}</li>' for item in (R[33:45] + EXTRA_STUDIES))

    sound_icon_off = (
        '<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
        '<polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"></polygon>'
        '<line x1="23" y1="9" x2="17" y2="15"></line><line x1="17" y1="9" x2="23" y2="15"></line></svg>'
    )

    sticky_header = (
        '<a class="skip-link" href="#A2">Skip to presentation</a>'
        '<div class="header-sticky-wrap" id="A1">'
        + a1_header(links, questions_href='#L26', is_sales=True)
        + '<div class="pinned-offer-bar" id="pinned-offer-bar" aria-label="All American Greens offer bar" hidden>'
        '<div class="pinned-offer-inner">'
        '<div class="pinned-left">'
        '<img src="letter-art/web-front.png" alt="All American Greens tub" class="pinned-thumb">'
        '<div class="pinned-text"><span class="pinned-name">All American Greens</span>'
        '<span class="pinned-sub">First month FREE</span></div></div>'
        f'<a href="{checkout_href}" class="pinned-cta">Claim My Free Tub</a>'
        '</div></div></div>'
    )

    l20b_attr = '' if CFG['showBuyerReviews'] else ' hidden aria-hidden="true"'

    body = f'''{sticky_header}
<main id="letter-root">
  <div class="hero-band">
    <section class="hero-headline-wrap" id="A2" aria-label="Presentation headline">
      <h1 class="hero-headline">{esc(clean(10))}</h1>
    </section>

    <section class="hero-player-wrap" id="A3" aria-label="Video presentation">
      <div class="player-stage" id="hero-player-btn" data-muted-preview="assets/sales-preview-muted.mp4" role="button" tabindex="0" data-sound="off" aria-pressed="false" aria-label="Your video is playing. Tap for sound.">
        <img src="assets/sales-poster.jpg" width="1080" height="1920" alt="Daniel Rose presenting All American Greens in the kitchen" class="player-poster">
        <div class="player-scrim" aria-hidden="true"></div>
        <span class="sound-box-btn" id="sound-toggle-pill">
          <span class="sound-icon" aria-hidden="true">{sound_icon_off}</span>
          <span class="sound-copy">
            <span class="sound-sub">Your video is playing</span>
            <span class="sound-main">Tap for sound</span>
          </span>
        </span>
      </div>

      <div class="review-controls-row" id="sales-review-controls" hidden>
        <span class="review-standin-note">Poster stand-in (film pending)</span>
        <button type="button" class="reveal-preview-btn" id="toggle-reveal-btn">Preview offer reveal</button>
      </div>
    </section>
  </div>

  <section class="a4-band" id="A4">
    <div class="col">
      <p class="a4-text">{esc(clean(16))}</p>
      <div id="a4-read-mount">
        <a href="#L1" class="a4-read-link" id="a4-read-link">{esc(clean(17, 'Link under it:'))}</a>
      </div>
    </div>
  </section>

  <section class="band band-white aag-o5-band-a5" id="A5" aria-label="Special offer" hidden>
    <div class="col">
      <div class="reveal-arrows" aria-hidden="true">
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="5" x2="12" y2="19"></line><polyline points="19 12 12 19 5 12"></polyline></svg>
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="5" x2="12" y2="19"></line><polyline points="19 12 12 19 5 12"></polyline></svg>
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="5" x2="12" y2="19"></line><polyline points="19 12 12 19 5 12"></polyline></svg>
      </div>
      {offer_card(True)}
    </div>
  </section>

  <section class="studies-band" id="A6" aria-labelledby="studies-title">
    <div class="col">
      <h2 class="studies-heading" id="studies-title">{esc(clean(32, 'Heading:'))}</h2>
      <ol class="studies-list">{studies_html}</ol>
    </div>
  </section>

  <section class="band band-white l1-wrap" id="L1">
    <div class="col">
      <p class="l1-eyebrow">{esc(clean(49, 'Eyebrow:'))}</p>
      <h2 class="l1-headline">{esc(clean(50, 'HEADLINE:'))}</h2>
      <p class="l1-subheadline">{esc(clean(51, 'SUBHEADLINE:'))}</p>
      <hr class="gold-rule">
    </div>
  </section>

  <section class="band band-white" id="L2">
    <div class="col">
      <p class="letter-p large-opener">{esc(clean(55))}</p>
      <p class="letter-p">{esc(clean(56))}</p>
      <p class="letter-p bold-line">{esc(clean(57))}</p>
      {film_slot('L2', 'The Five Most Powerful Detox Foods', 'Spirulina, wheatgrass, broccoli sprouts, chlorella, and artichoke leaf in bowls and trays', show_caption=True)}
    </div>
  </section>

  <section class="band band-white" id="L3">
    <div class="col">
      <div class="founder-card">
        <img src="assets/founder-portrait.jpg" alt="Daniel Rose, Founder of SixPackAbs.com" class="founder-avatar" loading="lazy" decoding="async">
        <div>
          <span class="founder-name">Daniel Rose</span>
          <span class="founder-role">Founder, SixPackAbs.com</span>
          <span class="founder-role">41 years old</span>
        </div>
      </div>
      <p class="letter-p">{esc(clean(62))}</p>
      <div class="channel-proof-grid">
        <figure class="proof-shot-fig">
          <img src="letter-art/channel-speaking.jpg" alt="SixPackAbs.com YouTube video showing Daniel Rose speaking with 4.46M subscribers and 1.1M views" loading="lazy" decoding="async">
        </figure>
        <figure class="proof-shot-fig">
          <img src="letter-art/channel-exercise.jpg" alt="SixPackAbs.com YouTube workout video showing Daniel Rose exercising with 4.46M subscribers and 2.6M views" loading="lazy" decoding="async">
        </figure>
      </div>
      <p class="letter-p">{esc(clean(64))}</p>
    </div>
  </section>

  <div class="band band-tint">
    <section class="col" id="L4">
      <h2 class="subhead">{esc(clean(67))}</h2>
      <div class="photo-row-before" data-before-photos="true">
        <figure class="story-fig">
          <img src="letter-art/story-before-1-standing.jpg" alt="Real photo of Daniel Rose before age 40 standing" loading="lazy" decoding="async">
          <figcaption>Before 40</figcaption>
        </figure>
        <figure class="story-fig">
          <img src="letter-art/story-before-2-poolside.jpg" alt="Real photo of Daniel Rose before age 40 poolside" loading="lazy" decoding="async">
          <figcaption>Before 40</figcaption>
        </figure>
        <figure class="story-fig">
          <img src="letter-art/story-before-3-ride.jpg" alt="Real photo of Daniel Rose before age 40 on an amusement park ride" loading="lazy" decoding="async">
          <figcaption>Before 40</figcaption>
        </figure>
      </div>
      <p class="real-photos-label">Real Photos of Me</p>

      <div class="l4-story-body">
        <p class="letter-p">{esc(clean(71))}</p>
        <p class="letter-p">{esc(clean(72))}</p>
        <p class="letter-p">{esc(clean(73))}</p>
        <p class="letter-p lead-in" style="margin-bottom:0;">{esc(clean(74))}</p>
      </div>
    </section>

    <section class="col" id="L5">
      <h2 class="subhead">{esc(clean(77))}</h2>
      <div class="photo-row-after" data-after-photos="true">
        <figure class="story-fig">
          <img src="letter-art/story-after-1.jpg" width="932" height="1400" alt="Real photo of Daniel Rose today at 41 in green shorts" loading="lazy" decoding="async">
          <figcaption>Today, at 41</figcaption>
        </figure>
        <figure class="story-fig after-card-main">
          <img src="letter-art/story-after-2.jpg" width="932" height="1400" alt="Real photo of Daniel Rose today at 41 in jeans" loading="lazy" decoding="async">
          <figcaption>Today, at 41</figcaption>
        </figure>
        <figure class="story-fig">
          <img src="letter-art/story-after-3.jpg" width="932" height="1400" alt="Real photo of Daniel Rose today at 41 wearing glasses" loading="lazy" decoding="async">
          <figcaption>Today, at 41</figcaption>
        </figure>
      </div>
      <p class="real-photos-label">Real Photos of Me</p>

      <p class="letter-p">{esc(clean(81))}</p>
      <p class="letter-p pull-line">{esc(clean(82))}</p>
      <p class="letter-p">{esc(clean(83))}</p>
      <p class="letter-p">{esc(clean(84))}</p>
      <p class="letter-p">{esc(clean(85))}</p>
    </section>
  </div>

  <section class="band band-white" id="L6">
    <div class="col">
      <h2 class="subhead">{esc(clean(88))}</h2>
      <p class="letter-p">{esc(clean(89))}</p>
      <p class="letter-p">{esc(clean(90))}</p>
      <p class="letter-p bold-line">{esc(clean(91))}</p>
      <p class="letter-p">{esc(clean(92))}</p>
      <p class="letter-p">{esc(clean(93))}</p>
      <p class="letter-p">{esc(clean(94))}</p>
      <p class="letter-p">{esc(clean(95))}</p>
      <p class="letter-p">{esc(clean(96))}</p>
      <p class="letter-p bold-line">{esc(clean(97))}</p>
      <p class="letter-p">{esc(clean(98))}</p>
      <p class="letter-p">{esc(clean(99))}</p>
    </div>
  </section>

  <section class="band band-tint" id="L7">
    <div class="col">
      <h2 class="subhead">{esc(clean(102))}</h2>
      <p class="letter-p">{esc(clean(103))}</p>
      <p class="letter-p">{esc(clean(104))}</p>

      <div class="num-block">
        <p class="num-eyebrow">{esc(r1_eye)}</p>
        <h3 class="num-title">{esc(r1_title)}</h3>
        <p class="letter-p">{esc(clean(106))}</p>
        <p class="letter-p">{esc(clean(107))}</p>
        {study_card(1, 'Dietary Guidelines for Americans', '3 servings of vegetables + 2 servings of fruit a day (2,000 calorie diet).')}
        <p class="letter-p">{esc(clean(109))}</p>
        <p class="letter-p">{esc(clean(110))}</p>
        {study_card(2, 'CDC, 2019 survey', 'Adults meeting the vegetable recommendation.', [('All adults', '10.0%', 40), ('Men', '7.6%', 30.4)])}
        <p class="letter-p">{esc(clean(112))}</p>
        <p class="letter-p">{esc(clean(113))}</p>
        <p class="letter-p">{esc(clean(114))}</p>
        <p class="letter-p">{esc(clean(115))}</p>
      </div>

      <div class="num-block">
        <p class="num-eyebrow">{esc(r2_eye)}</p>
        <h3 class="num-title">{esc(r2_title)}</h3>
        <p class="letter-p">{esc(clean(117))}</p>
        {study_card(3, 'Carwile et al., 2011, JAMA', '1 serving of canned soup a day for 5 days. Urinary BPA up more than 1,000%.')}
        <p class="letter-p">{esc(clean(119))}</p>
        {study_card(4, 'Calafat et al., 2007', 'U.S. blood samples from 2003-2004. Forever chemicals detected in more than 98%.')}
        <p class="letter-p">{esc(clean(121))}</p>
        <p class="letter-p lead-in" style="margin-bottom:0;">{esc(clean(122))}</p>
      </div>
    </div>
  </section>

  <section class="band band-white" id="L8" style="padding-top:16px;">
    <div class="col">
      <h2 class="subhead">{esc(clean(125))}</h2>
      <p class="letter-p">{esc(clean(126))}</p>
    </div>
  </section>

  <section class="band band-white" id="L9">
    <div class="col">
      <h2 class="subhead">{esc(clean(129))}</h2>
      <p class="letter-p">{esc(clean(130))}</p>
      {film_slot('L9', 'Two 1967 Corvettes, split screen', 'Gleaming maintained 1967 Corvette on the left vs. neglected rusting 1967 Corvette under a tarp on the right', show_caption=False)}
      <p class="letter-p">{esc(clean(132))}</p>

      <div class="pair-grid">
        <div class="pair-card green-edge">
          <p><strong>The first Corvette</strong> {esc(clean(133)[len('The first Corvette '):])}</p>
        </div>
        <div class="pair-card red-edge">
          <p><strong>Now look at the second Corvette.</strong> {esc(clean(134)[len('Now look at the second Corvette. '):])}</p>
        </div>
      </div>

      <p class="letter-p">{esc(clean(135))}</p>
      <p class="letter-p big-bold">{esc(clean(136))}</p>
      <p class="letter-p">{esc(clean(137))}</p>
      <p class="letter-p lead-in" style="margin-bottom:0;">{esc(clean(138))}</p>
    </div>
  </section>

  <div class="band band-tint">
    <div class="col">
      <section id="L10">
        <h2 class="subhead">{esc(clean(141))}</h2>
        <div class="num-block">
          <p class="num-eyebrow">{esc(f1_eye)}</p>
          <h3 class="num-title">{esc(f1_title)}</h3>
          {film_slot('L10', 'Close-up of deep blue-green spirulina powder', show_caption=False)}
          <p class="letter-p">{esc(clean(144))}</p>
          <p class="letter-p">{esc(clean(145))}</p>
          <p class="letter-p">{esc(clean(146))}</p>
          {study_card(5, 'Zeinalian et al., 2017, BMC Complementary and Alternative Medicine', '12 weeks, placebo controlled, 1 g a day of spirulina. Significant reduction in appetite vs. placebo.')}
          <p class="letter-p">{esc(clean(148))}</p>
          <p class="letter-p">{esc(clean(149))}</p>
        </div>
      </section>

      <section id="L11" class="num-block">
        <p class="num-eyebrow">{esc(f2_eye)}</p>
        <h3 class="num-title">{esc(f2_title)}</h3>
        {film_slot('L11', 'Tray of fresh bright green wheatgrass', show_caption=False)}
        <p class="letter-p">{esc(clean(153))}</p>
        <p class="letter-p">{esc(clean(154))}</p>
        {study_card(8, 'Kumar & Iyer, 2017, Journal of Dietary Supplements', '10 weeks, 3.5 g a day of wheatgrass powder. Lower total cholesterol, triglycerides (-9.5%), and ApoB.')}
        <p class="letter-p">{esc(clean(156))}</p>
      </section>

      <section id="L12" class="num-block">
        <p class="num-eyebrow">{esc(f3_eye)}</p>
        <h3 class="num-title">{esc(f3_title)}</h3>
        {film_slot('L12', 'Fresh broccoli sprouts in a glass jar', show_caption=False)}
        <p class="letter-p">{esc(clean(161))}</p>
        <p class="letter-p">{esc(clean(162))}</p>
        <p class="letter-p">{esc(clean(163))}</p>
        {study_card(9, 'Egner et al., 2014', 'Broccoli sprout beverage.', [('Benzene breakdown product cleared', '+61%', 82), ('Acrolein cleared', '+23%', 31)])}
        <p class="letter-p big-bold">{esc(clean(165))}</p>
      </section>

      <section id="L13" class="num-block">
        <p class="num-eyebrow">{esc(f4_eye)}</p>
        <h3 class="num-title">{esc(f4_title)}</h3>
        {film_slot('L13', 'Bowl of deep green chlorella powder', show_caption=False)}
        <p class="letter-p">{esc(clean(169))}</p>
        <p class="letter-p">{esc(clean(170))}</p>
        <p class="letter-p">{esc(clean(171))}</p>
        {study_card(10, 'Ryu et al., 2014, Nutrition Journal', '63 adults, 4 weeks, 5 g a day, placebo controlled. Lutein/zeaxanthin +89.6% vs. -1.7%. Triglycerides -10.3% vs. +11.9%.')}
      </section>

      <section id="L14" class="num-block">
        <p class="num-eyebrow">{esc(f5_eye)}</p>
        <h3 class="num-title">{esc(f5_title)}</h3>
        {film_slot('L14', 'Whole globe artichoke and outer leaves', show_caption=False)}
        <p class="letter-p">{esc(clean(176))}</p>
        <p class="letter-p">{esc(clean(177))}</p>
        {study_card(11, 'Holtmann et al., 2003, Alimentary Pharmacology & Therapeutics', '247 adults, 6 weeks, placebo controlled. Less bloating and smoother digestion vs. placebo.')}
        <p class="letter-p">{esc(clean(179))}</p>
      </section>
    </div>
  </div>

  <section class="band band-white l15-band" id="L15">
    <div class="col">
      {film_slot('L15', 'The five detox foods sitting on the kitchen counter', 'Same counter setup as opening', show_caption=False)}
      <p class="letter-p">{esc(clean(183))}</p>
      <h2 class="subhead" style="margin-top:28px;">{esc(clean(184))}</h2>
      <p class="letter-p">{esc(clean(185))}</p>
      <p class="letter-p">{esc(clean(186))}</p>
      <p class="letter-p">{esc(clean(187))}</p>
      <ul class="chore-list">{chore_html}</ul>
      <p class="letter-p" style="margin-bottom:0;">{esc(clean(189))}</p>
    </div>
    <div class="l15-reveal-lead">
      <div class="col">
        <p class="letter-p">{esc(clean(190))}</p>
      </div>
    </div>
  </section>

  <section class="band reveal-band aag-o5-reveal-band" id="L16">
    {l16_reveal_hero()}
  </section>

  <section class="band band-white" id="L17">
    <div class="col">
      <h2 class="subhead">{esc(clean(197))}</h2>
      <p class="letter-p">{esc(clean(198))}</p>
      <p class="letter-p">{esc(clean(200))}</p>
      <p class="letter-p">{esc(clean(201))}</p>
      <p class="letter-p bold-line">{esc(clean(202))}</p>
      {l17_trio()}
    </div>
  </section>

  <section class="band band-tint" id="L18">
    <div class="col">
      <h2 class="subhead">{esc(clean(206))}</h2>
      <p class="letter-p">{esc(clean(207))}</p>
      {film_slot('L18', 'Mixed watermelon drink in a glass beside the All American Greens tub', 'With a slice of fresh watermelon')}
    </div>
  </section>

  <section class="band band-white" id="L19">
    <div class="col">
      <h2 class="subhead">{esc(clean(211))}</h2>
      <p class="letter-p">{esc(clean(212))}</p>
      <p class="letter-p">{esc(clean(213))}</p>
      <p class="letter-p">{esc(clean(214))}</p>

      <ul class="trust-badges-row" aria-label="Manufacturing standards">
        <li class="trust-badge">
          <span class="trust-badge-icon" aria-hidden="true">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="M5 21V4M5 4h12l-2 4 2 4H5"></path></svg>
          </span>
          <span>Made in the USA</span>
        </li>
        <li class="trust-badge">
          <span class="trust-badge-icon" aria-hidden="true">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M3 21h18M5 21V10l7-5 7 5v11M9 21v-6h6v6"></path></svg>
          </span>
          <span>FDA-registered facility</span>
        </li>
        <li class="trust-badge">
          <span class="trust-badge-icon" aria-hidden="true">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"></path><path d="M8.5 12l2.5 2.5 4.5-5"></path></svg>
          </span>
          <span>GMP certified</span>
        </li>
      </ul>

      <p class="letter-p bold-line">{esc(clean(216))}</p>
      <p class="letter-p">{esc(clean(217))}</p>

      <p class="letter-p">{esc(clean(219))}</p>
      <p class="letter-p">{esc(clean(220))}</p>
      <p class="letter-p bold-line">{esc(clean(221))}</p>
      <p class="letter-p">{esc(clean(222))}</p>

      <div class="mg-callout" role="note" aria-label="6,000 mg organic wheatgrass plus 1,000 mg organic spirulina equals 7,000 mg real organic greens per scoop">
        <span class="co-part"><b>6,000 mg</b><span>organic wheatgrass</span></span>
        <span class="co-op" aria-hidden="true">+</span>
        <span class="co-part"><b>1,000 mg</b><span>organic spirulina</span></span>
        <span class="co-op co-op-eq" aria-hidden="true">=</span>
        <span class="co-part co-sum"><b>7,000 mg</b><span>real organic greens per scoop</span></span>
      </div>

      <p class="letter-p">{esc(clean(224))}</p>
    </div>
  </section>

  <section class="band band-tint" id="L20">
    <div class="col">
      <h2 class="subhead">{esc(clean(227))}</h2>
      <p class="letter-p">{esc(clean(228))}</p>

      <div class="group-cards-grid">
        <article class="group-card" data-step="01">
          <p class="group-card-lead"><strong>First, for your daily green detox, you get:</strong></p>
          <ul class="ing-bullet-list">
            <li>Organic Broccoli Sprout Powder</li>
            <li>Organic Chlorella</li>
            <li>Artichoke Leaf Extract</li>
            <li>Organic Barley Grass</li>
            <li>Organic Alfalfa Grass</li>
            <li>Organic Kale</li>
            <li>Spinach</li>
            <li>Cabbage</li>
            <li>Parsley Leaf</li>
          </ul>
        </article>
        <article class="group-card" data-step="02">
          <p class="group-card-lead"><strong>Second, for everyday antioxidant protection, you get</strong> a superfruit and vegetable blend with:</p>
          <ul class="ing-bullet-list">
            <li>Organic Pomegranate</li>
            <li>Acai Berry</li>
            <li>Blueberry</li>
            <li>Acerola Cherry standardized for Vitamin C</li>
            <li>Red Raspberry Seed</li>
            <li>Beet Root</li>
          </ul>
          <p class="group-card-sublead">It also includes:</p>
          <ul class="ing-bullet-list">
            <li>Mango</li>
            <li>Papaya</li>
            <li>Pineapple</li>
            <li>Organic Carrot</li>
            <li>Organic Apple</li>
            <li>Organic Tomato</li>
            <li>Watermelon Juice Powder</li>
          </ul>
        </article>
        <article class="group-card" data-step="03">
          <p class="group-card-lead"><strong>Third, to help keep your digestion moving smoothly, we included</strong> natural plant fibers and gut support like:</p>
          <ul class="ing-bullet-list">
            <li>Flaxseed Powder</li>
            <li>Apple Pectin</li>
            <li>Guar Gum</li>
            <li>Fibersol-2</li>
            <li>Oat Flour</li>
            <li>Lactobacillus acidophilus (probiotic)</li>
          </ul>
        </article>
      </div>

      <p class="letter-p bold-line">{esc(clean(233))}</p>
      <p class="letter-p">{esc(clean(234))}</p>
      <p class="letter-p">{esc(clean(235))}</p>
    </div>
  </section>

  <section class="band band-white" id="L20b"{l20b_attr}>
    <div class="col">
      <h2 class="subhead">But you don’t have to take my word for it. Here’s what people are saying about All American Greens.</h2>
      <div class="review-cards-slot"></div>
    </div>
  </section>

  <section class="band band-white" id="L21">
    <div class="col">
      <p class="letter-p lead-in" style="margin-top:0;">{esc(clean(240))}</p>
      <h2 class="subhead">{esc(clean(241))}</h2>
      <p class="letter-p">{esc(clean(242))}</p>
      <p class="letter-p big-bold">{esc(clean(243))}</p>
      <p class="letter-p">{esc(clean(244))}</p>
      <p class="letter-p">{esc(clean(245))}</p>
      <p class="letter-p">{esc(clean(246))}</p>
    </div>
  </section>

  <section class="band band-tint" id="L22">
    <div class="col">
      <h2 class="subhead">{esc(clean(249))}</h2>
      <ul class="imagine-list">
        <li class="imagine-item"><span class="imagine-tick" aria-hidden="true">&#10003;</span><span>{esc(clean(250))}</span></li>
        <li class="imagine-item"><span class="imagine-tick" aria-hidden="true">&#10003;</span><span>{esc(clean(251))}</span></li>
        <li class="imagine-item"><span class="imagine-tick" aria-hidden="true">&#10003;</span><span>{esc(clean(252))}</span></li>
      </ul>
      <p class="letter-p bold-line">{esc(clean(253))}</p>
      {cta_block()}
    </div>
  </section>

  <section class="band band-white" id="L23">
    <div class="col">
      <p class="letter-p">{esc(l23_first)}</p>
      <p class="letter-p lead-in">{esc(l23_lead_in)}</p>
      <h2 class="subhead">{esc(clean(258))}</h2>
      <p class="letter-p">{esc(clean(259))}</p>
      <p class="letter-p">{esc(clean(260))}</p>
      <p class="letter-p">{esc(clean(261))}</p>
      {l23_store()}
      <p class="letter-p">{esc(clean(263))}</p>
      <p class="letter-p">{esc(clean(264))}</p>
    </div>
  </section>

  <section class="band band-cream" id="L24">
    <div class="col">
      <h2 class="subhead">{esc(clean(267))}</h2>
      <p class="letter-p">{esc(clean(268))}</p>
      <p class="letter-p bold-line">{esc(clean(269))}</p>
      <p class="letter-p">{esc(clean(270))}</p>
      <p class="letter-p">{esc(clean(271))}</p>
      <p class="letter-p">{esc(clean(272))}</p>
      <p class="letter-p">{esc(clean(273))}</p>

      <div style="margin:26px 0 30px;">{offer_card(False)}</div>

      <p class="letter-p bold-line">{esc(clean(276))}</p>
      <p class="letter-p">{esc(clean(277))}</p>
      <p class="letter-p">{esc(clean(278))}</p>
      <p class="letter-p">{esc(clean(279))}</p>
      <p class="letter-p bold-line">{esc(clean(280))}</p>
      {cta_block()}
    </div>
  </section>

  <section class="band band-white" id="L25">
    <div class="col">
      <h2 class="subhead">{esc(clean(284))}</h2>
      <p class="letter-p">{esc(clean(285))}</p>
      <p class="letter-p">{esc(clean(286))}</p>
      <p class="letter-p">{esc(clean(287))}</p>
      <p class="letter-p">{esc(clean(288))}</p>
      <p class="letter-p lead-in">{esc(clean(289))}</p>

      <div class="guarantee-card">
        <div class="guarantee-seal-wrap">{gold_seal_html}</div>
        <div>
          <h3 class="guarantee-title">{esc(clean(290))}</h3>
          <p class="letter-p">{esc(clean(291))}</p>
          <p class="letter-p">{esc(clean(292))}</p>
        </div>
      </div>

      <p class="letter-p">{esc(clean(293))}</p>
      <p class="letter-p bold-line">{esc(clean(294))}</p>
      {cta_block()}
    </div>
  </section>

  <section class="band band-tint" id="L26">
    <div class="col">
      <h2 class="subhead">{esc(clean(298))}</h2>
      <p class="letter-p">{esc(clean(299))}</p>

      <div class="faq-stack">
        <article class="faq-card">
          <h3 class="faq-q">{esc(clean(300))}</h3>
          <p class="letter-p">{esc(clean(301))}</p>
          <p class="letter-p">{esc(clean(302))}</p>
        </article>
        <article class="faq-card">
          <h3 class="faq-q">{esc(clean(303))}</h3>
          <p class="letter-p">{esc(clean(304))}</p>
          <p class="letter-p">{esc(clean(305))}</p>
        </article>
        <article class="faq-card">
          <h3 class="faq-q">{esc(clean(306))}</h3>
          <p class="letter-p">{esc(clean(307))}</p>
        </article>
        <article class="faq-card">
          <h3 class="faq-q">{esc(clean(308))}</h3>
          <p class="faq-no-line">{esc(clean(309))}</p>
          <p class="letter-p">{esc(clean(310))}</p>
          <p class="letter-p">{esc(clean(311))}</p>
        </article>
      </div>
    </div>
  </section>

  <section id="L27">
    <div class="band band-white" style="padding-bottom:32px;">
      <div class="col">
        <h2 class="subhead">{esc(clean(314))}</h2>
        <p class="letter-p">{esc(clean(315))}</p>

        <div class="pair-grid">
          <div class="pair-card red-edge"><p>{esc(clean(316))}</p></div>
          <div class="pair-card green-edge"><p><strong>{esc(clean(317))}</strong></p><p>{esc(clean(318))}</p></div>
        </div>

        <p class="letter-p">{esc(clean(319))}</p>
        <p class="letter-p">{esc(clean(320))}</p>
        <p class="letter-p big-bold">{esc(clean(321))}</p>
        <p class="letter-p">{esc(clean(322))}</p>
      </div>
    </div>

    <div class="band band-white aag-o5-band-l27" style="padding-top:26px;">
      <div class="col">
        {offer_card(False)}
        <figure class="aag-o5-signoff">
          <img src="letter-art/story-after-2.jpg" alt="Daniel Rose" width="932" height="1400" loading="lazy" decoding="async">
          <figcaption><strong>Daniel Rose</strong>Founder, SixPackAbs.com</figcaption>
        </figure>
      </div>
    </div>
  </section>

  {a7_footer(links, questions_href='#L26')}
</main>

<div class="modal-backdrop" id="tub-modal" role="dialog" aria-modal="true" aria-labelledby="tub-modal-title">
  <div class="modal-panel">
    <div class="modal-head">
      <h2 id="tub-modal-title">All American Greens · Front Label</h2>
      <button type="button" class="close-btn" data-close-modal="true" aria-label="Close">&times;</button>
    </div>
    <div style="background:var(--cream-100);border-radius:14px;padding:18px;display:flex;justify-content:center;">
      <img src="letter-art/web-front.png" alt="All American Greens Detox Greens Powder Watermelon tub front label" style="max-height:66vh;width:auto;">
    </div>
  </div>
</div>'''
    return body


# ---------------------------------------------------------------- Quiz Page (/pages/greens-quiz)
QUIZ_STEPS = [
    ("Which of these would you most like to accomplish?",
     ["Lose stubborn belly fat", "Have more energy throughout the day", "Look and feel younger", "All of the above"]),
    ("If there were 5 superfoods you could combine into one delicious smoothie to help you accomplish your goals, would you drink it every morning?",
     ["Yes, absolutely", "Maybe, if it tastes good", "I'd like to learn more"]),
    ("What’s the biggest thing stopping you from eating more superfoods every day?",
     ["I don't know which ones are best for me", "They're too expensive", "I don't have time to prepare them", "I hate the way they taste", "All of the above"]),
    ("Would you like to discover how I get all 5 superfoods into one delicious drink in just 7 seconds, without even using a blender?",
     ["Absolutely! Show me how", "I'm skeptical, but I'd like to see it", "Tell me more"]),
]


def build_quiz_body(links):
    q0, first_answers = QUIZ_STEPS[0]
    total = len(QUIZ_STEPS)
    segs = ''.join(
        f'<div class="progress-seg{" current" if i == 0 else ""}"><div class="progress-seg-fill"></div></div>'
        for i in range(total)
    )
    init_btns = ''.join(
        f'<button type="button" class="quiz-answer-btn" data-quiz-answer="{esc(opt)}">'
        f'<span>{esc(opt)}</span>'
        '<span class="quiz-answer-arrow" aria-hidden="true">'
        '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"></polyline></svg>'
        '</span></button>'
        for opt in first_answers
    )
    hdr = a1_header(links, context_html='<span class="header-diamond" aria-hidden="true"></span>4-Step Check')
    return (
        '<a class="skip-link" href="#app-main">Skip to main content</a>'
        + hdr +
        f'''<main id="app-main" tabindex="-1">
  <section class="label-stage quiz-stage" aria-labelledby="quiz-q-heading">
    <div class="wrap-narrow">
      <div class="quiz-frame">
        <div class="quiz-meta">
          <span class="quiz-step-label" id="quiz-step-label">Question 1 of {total}</span>
          <button type="button" class="quiz-back-btn" id="quiz-back-btn" hidden>
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="15 18 9 12 15 6"></polyline></svg>
            Back
          </button>
        </div>

        <div class="progress-segments" role="progressbar" aria-valuenow="1" aria-valuemin="1" aria-valuemax="{total}" aria-label="Question 1 of {total}">
          {segs}
        </div>

        <h1 class="quiz-question" id="quiz-q-heading" tabindex="-1">{esc(q0)}</h1>

        <div class="quiz-answers" id="quiz-answers">{init_btns}</div>

        <p class="quiz-note">Four quick questions before the short presentation. No email required.</p>
      </div>
    </div>
  </section>
</main>'''
        + a7_footer(links)
    )


# ---------------------------------------------------------------- Order Page (/pages/greens-order)
def build_order_body(links):
    state_opts = '<option value="">Select</option>' + ''.join(f'<option value="{c}">{esc(n)}</option>' for c, n in US_STATES)
    lock_svg = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect><path d="M7 11V7a5 5 0 0 1 10 0v4"></path></svg>'
    lock_hdr = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect><path d="M7 11V7a5 5 0 0 1 10 0v4"></path></svg><span>Secure Checkout</span>'
    arrow_svg = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="chev"><polyline points="9 18 15 12 9 6"></polyline></svg>'
    seal = seal_svg('gSealCo', w=108)
    hdr = a1_header(links, context_html=lock_hdr)

    return (
        '<a class="skip-link" href="#app-main">Skip to main content</a>'
        + hdr +
        f'''<main id="app-main" tabindex="-1">
  <section class="gat-co" aria-label="Order All American Greens">
    <div class="co-grid">
      <div class="co-left">
        <div class="co-choose" role="radiogroup" aria-label="Choose your order">
          <label class="co-opt on" data-plan-select="trial">
            <input type="radio" name="aag-option" value="trial" checked>
            <span class="co-radio" aria-hidden="true"></span>
            <img src="assets/web-front.png" alt="All American Greens tub">
            <div>
              <b>Free Month’s Supply</b>
              <span class="co-opt-sub">30 servings (Watermelon). Just pay $9.99 shipping today</span>
              <span class="co-opt-then">Then $67 a month, cancel any time</span>
            </div>
            <em>$0.00</em>
          </label>
          <label class="co-opt" data-plan-select="single">
            <input type="radio" name="aag-option" value="single">
            <span class="co-radio" aria-hidden="true"></span>
            <img src="assets/web-front.png" alt="All American Greens tub">
            <div>
              <b>One tub, one time</b>
              <span class="co-opt-sub">30 servings (Watermelon). No monthly shipments</span>
            </div>
            <em>$97.00</em>
          </label>
        </div>

        <p class="co-newonly" id="co-note">Your first tub is free. You pay only $9.99 shipping today.</p>
      </div>

      <form class="co-right" id="op-form" novalidate>
        <h2 class="co-step"><span>1</span>Shipping information</h2>
        <div class="co-fields">
          <label class="co-field half" for="op-first">
            <span>First name<i>*</i></span>
            <input id="op-first" name="op-first" type="text" autocomplete="given-name" required>
          </label>
          <label class="co-field half" for="op-last">
            <span>Last name<i>*</i></span>
            <input id="op-last" name="op-last" type="text" autocomplete="family-name" required>
          </label>
          <label class="co-field" for="op-email">
            <span>Email<i>*</i></span>
            <input id="op-email" name="op-email" type="email" inputmode="email" autocomplete="email" required>
          </label>
          <label class="co-field" for="op-phone">
            <span>Phone<i>*</i></span>
            <input id="op-phone" name="op-phone" type="tel" inputmode="tel" autocomplete="tel" required>
          </label>
          <label class="co-toggle">
            <input type="checkbox" id="op-sms">
            <span class="co-sw" aria-hidden="true"></span>
            <span>Text me order updates and exclusive offers</span>
          </label>
          <label class="co-field" for="op-country">
            <span>Country<i>*</i></span>
            <select id="op-country" name="op-country" autocomplete="country">
              <option value="US" selected>United States</option>
            </select>
          </label>
          <label class="co-field" for="op-addr1">
            <span>Address<i>*</i></span>
            <input id="op-addr1" name="op-addr1" type="text" autocomplete="address-line1" required>
          </label>
          <label class="co-field" for="op-addr2">
            <span>Apt, suite, building</span>
            <input id="op-addr2" name="op-addr2" type="text" autocomplete="address-line2">
          </label>
          <label class="co-field" for="op-city">
            <span>City<i>*</i></span>
            <input id="op-city" name="op-city" type="text" autocomplete="address-level2" required>
          </label>
          <label class="co-field half" for="op-state">
            <span>State<i>*</i></span>
            <select id="op-state" name="op-state" autocomplete="address-level1" required>{state_opts}</select>
          </label>
          <label class="co-field half" for="op-zip">
            <span>ZIP code<i>*</i></span>
            <input id="op-zip" name="op-zip" type="text" inputmode="numeric" autocomplete="postal-code" required>
          </label>
        </div>

        <label class="co-check">
          <input type="checkbox" id="op-billdiff">
          <span>My billing address is different from my shipping address</span>
        </label>

        <div class="co-fields co-bill" id="op-bill" hidden>
          <label class="co-field" for="op-b-addr1">
            <span>Billing address<i>*</i></span>
            <input id="op-b-addr1" name="op-b-addr1" type="text" autocomplete="billing address-line1">
          </label>
          <label class="co-field" for="op-b-addr2">
            <span>Apt, suite, building</span>
            <input id="op-b-addr2" name="op-b-addr2" type="text" autocomplete="billing address-line2">
          </label>
          <label class="co-field" for="op-b-city">
            <span>City<i>*</i></span>
            <input id="op-b-city" name="op-b-city" type="text" autocomplete="billing address-level2">
          </label>
          <label class="co-field half" for="op-b-state">
            <span>State<i>*</i></span>
            <select id="op-b-state" name="op-b-state" autocomplete="billing address-level1">{state_opts}</select>
          </label>
          <label class="co-field half" for="op-b-zip">
            <span>ZIP code<i>*</i></span>
            <input id="op-b-zip" name="op-b-zip" type="text" inputmode="numeric" autocomplete="billing postal-code">
          </label>
        </div>

        <h2 class="co-step"><span>2</span>Order summary</h2>
        <table class="co-sum" id="co-summary-table">
          <tr>
            <td id="co-sum-item">All American Greens, free month’s supply</td>
            <td id="co-sum-item-val">$0.00</td>
          </tr>
          <tr><td>Subtotal</td><td id="co-sum-sub">$0.00</td></tr>
          <tr><td>Shipping and handling</td><td id="co-sum-ship">$9.99</td></tr>
          <tr><td>Sales tax</td><td>$0.00</td></tr>
          <tr class="tot"><td>Order total</td><td id="co-sum-tot">$9.99</td></tr>
        </table>

        <h2 class="co-step"><span>3</span>Payment information</h2>
        <p class="co-secure-row">{lock_svg}<span>Secure checkout, 256-bit encryption</span></p>
        <div class="co-cardlogos" aria-label="We accept Visa, Mastercard, American Express and Discover">
          <span>VISA</span><span>Mastercard</span><span>AMEX</span><span>DISCOVER</span>
        </div>
        <div class="co-fields">
          <label class="co-field" for="op-name">
            <span>Name on card<i>*</i></span>
            <input id="op-name" name="op-name" type="text" autocomplete="cc-name" required>
          </label>
          <div class="co-field" id="op-card-number-f">
            <span>Card number<i>*</i></span>
            <div class="input stripe" id="op-card-number"></div>
          </div>
          <div class="co-field half" id="op-card-exp-f">
            <span>Expiration<i>*</i></span>
            <div class="input stripe" id="op-card-exp"></div>
          </div>
          <div class="co-field half" id="op-card-cvc-f">
            <span>CVV<i>*</i></span>
            <div class="input stripe" id="op-card-cvc"></div>
          </div>
        </div>

        <div id="co-trial-wrap">
          <div class="co-trial-box">
            <h3>How this FREE Trial Offer Works</h3>
            <p>With your order today, you will receive a full 30-serving tub of All American Greens at no cost. You just pay $9.99 shipping &amp; handling plus any applicable tax.</p>
            <p>You will automatically be enrolled in our Monthly Savings program and will have 30 days to try All American Greens. If you choose to continue after the first free tub, we will ship you a fresh tub every 30 days (beginning 30 days from your initial order date). Any future tubs will be billed $67 plus tax per tub, shipping included, until you decide to cancel.</p>
            <p>You can pause, change the frequency, or cancel your Monthly Savings subscription quickly and easily anytime by emailing support@sixpackabs.com.</p>
          </div>
          <label class="co-check agree">
            <input type="checkbox" id="co-agree">
            <span>By checking this box, you are agreeing to the terms of the offer stated above.</span>
          </label>
        </div>

        <p class="co-err" id="co-err" role="alert" hidden></p>

        <button type="submit" class="co-cta-order" id="op-pay">
          <span class="co-cta-main"><span id="op-pay-label">Complete My Order</span>{arrow_svg}</span>
          <small>{lock_svg}<span>Secure 256-bit encryption</span></small>
        </button>

        <div class="co-policy-links">
          <a href="{links['terms']}" target="_blank" rel="noopener">Terms and Conditions</a>
          <a href="{links['privacy']}" target="_blank" rel="noopener">Privacy Policy</a>
          <a href="{links['shipping']}" target="_blank" rel="noopener">Shipping and Returns</a>
        </div>

        <p class="co-support"><b>Ask Questions By Email</b><br><a href="mailto:{SUPPORT}">{SUPPORT}</a></p>
        <p class="co-legal" id="co-legal-line">By requesting your free tub today, you agree to our terms and conditions. Charge will appear as “SIXPACKABS.COM” on your credit card/bank statement.</p>
        <p class="co-fine">Important: Please read all supporting material before use.</p>
        <p class="co-fine">†These statements have not been evaluated by the Food and Drug Administration. Individual results may vary. This product is not intended to diagnose, treat, cure, or prevent any disease.</p>
      </form>
    </div>
  </section>

  <section class="co-more" aria-label="All American Greens overview and guarantee">
    <div class="co-more-in">
      <h2>All American Greens</h2>
      <p class="co-more-sub">Clean, research-backed daily detox greens built to help you look and feel years younger.</p>
      <ul class="co-checks">
        <li>A massive 6,000 milligrams of organic wheatgrass powder in every scoop</li>
        <li>A full 1,000 milligrams of organic spirulina (7,000 milligrams of core organic greens total)</li>
        <li>29 additional superfoods, digestive fibers, and antioxidants with zero proprietary blends</li>
        <li>Crisp watermelon flavor that takes about seven seconds a day to mix</li>
        <li>Made right here in the USA, in FDA-registered facilities that are GMP certified</li>
      </ul>
      <div class="co-guar">
        <div class="co-guar-seal">{seal}</div>
        <div>
          <h3>I guarantee you’ll love it, or you don’t pay.</h3>
          <p>Just return any unopened tubs, and I’ll happily give you a 100% money back refund. Your money back guarantee is good for a full YEAR after you receive your shipment.</p>
        </div>
      </div>
    </div>
  </section>
</main>'''
        + a7_footer(links, open_blank=True)
    )


# ---------------------------------------------------------------- Upsells 1..4 (/pages/greens-offer-1..4)
def build_upsell_body(U, links):
    step = U['num']
    O = U['offer']
    seal = seal_svg(f'gSealU{step}')

    def render_study_card(cue_text):
        body = re.sub(r'^STUDY CARD:\s*', '', cue_text, flags=re.I)
        parts = body.split(' · ')
        study_num = parts[0] if parts else 'Study'
        source = parts[1] if len(parts) > 1 else ''
        finding = ' · '.join(parts[2:])
        return (
            f'<aside class="study-card" aria-label="{esc(study_num)}">'
            f'<div class="study-card-bar"><span>{esc(study_num)}</span><span>Published Reference</span></div>'
            f'<div class="study-card-body"><p class="study-source">{esc(source)}</p>'
            f'<p class="study-finding">{esc(finding)}</p></div></aside>'
        )

    def render_offer_card(slot_id):
        sel_idx = O.get('defaultIndex', 0)
        is_duo = len(O['images']) > 1
        art_cls = 'offer-art-box' + (' duo' if is_duo else '') + (' phone-art' if step == 4 else '')
        art_imgs = ''.join(f'<img src="{esc(src)}" alt="{esc(O["imageAlt"])}">' for src in O['images'])
        if O.get('singleLifetime'):
            selector_html = (
                '<div class="lifetime-price-box">'
                f'<p class="lifetime-reg"><del>{esc(O["priceRegular"])}</del></p>'
                f'<p class="lifetime-hero">{esc(O["priceHero"])}</p>'
                f'<p class="lifetime-sub">{esc(O["priceSub"])}</p></div>'
            )
        else:
            choices = []
            for idx, pkg in enumerate(O['packages']):
                checked = idx == sel_idx
                subs = []
                if pkg.get('perUnit'):
                    subs.append(esc(pkg['perUnit']))
                if pkg.get('regular'):
                    subs.append(f'Regular <del>{esc(pkg["regular"])}</del>')
                if pkg.get('extra'):
                    subs.append(esc(pkg['extra']))
                badge = f'<span class="pkg-pill">{esc(pkg["badge"])}</span>' if pkg.get('badge') else ''
                save = f'<span class="pkg-save">{esc(pkg["save"])}</span>' if pkg.get('save') else ''
                choices.append(
                    f'<label class="pkg-choice{" selected" if checked else ""}">'
                    f'<input type="radio" name="pkg-{slot_id}" data-pkg-idx="{idx}"{" checked" if checked else ""}>'
                    '<span class="pkg-meta">'
                    f'<span class="pkg-label-row"><span>{esc(pkg["label"])}</span>{badge}</span>'
                    f'<span class="pkg-sub">{" · ".join(subs)}</span>'
                    '</span>'
                    f'<span class="pkg-price-col"><strong class="pkg-price">${pkg["price"]}</strong>{save}</span>'
                    '</label>'
                )
            selector_html = (
                '<fieldset class="pkg-fieldset"><legend class="pkg-legend">Choose your package</legend>'
                f'<div class="pkg-list">{"".join(choices)}</div></fieldset>'
            )

        checkbox_html = ''
        if O.get('replacesMonthly'):
            checkbox_html = (
                '<div class="keep-monthly-box">'
                '<label class="keep-monthly-label">'
                '<input type="checkbox" data-keep-monthly="true">'
                f'<span>{esc(O["checkboxLabel"])}</span>'
                '</label>'
                f'<p class="keep-monthly-note">{esc(O["checkboxNote"])}</p>'
                '</div>'
            )

        app_icon = f'<img src="{esc(O["appIcon"])}" alt="">' if O.get('appIcon') else ''
        return (
            f'<div class="offer-card-shell" data-offer-card="{slot_id}">'
            '<div class="offer-card-head">'
            f'<div class="{art_cls}">{art_imgs}</div>'
            '<div class="offer-head-copy">'
            f'<span class="offer-head-badge">{app_icon}<span>One-Time Post-Order Upgrade</span></span>'
            f'<h3 class="offer-head-title">{esc(O["heading"])}</h3>'
            '</div></div>'
            f'{selector_html}'
            f'<button type="button" class="upgrade-cta-btn" data-accept-offer="true"><span>{esc(O["cta"])}</span></button>'
            '<p class="gu-err" role="alert" hidden></p>'
            f'{checkbox_html}'
            f'<p class="cta-notes">{esc(O["notes"])}</p>'
            '<div class="quiet-skip-wrap">'
            f'<button type="button" class="quiet-skip-btn" data-skip-offer="true">{esc(U["skipLinkText"])}</button>'
            '</div></div>'
        )

    offer_counter = [0]

    def render_cue(sec_id, cue):
        if re.match(r'^OFFER CARD #', cue, re.I):
            offer_counter[0] += 1
            return render_offer_card(f'letter-{offer_counter[0]}')
        if re.match(r'^STUDY CARD:', cue, re.I):
            return render_study_card(cue)
        if re.match(r'^CALLOUT BANNER:', cue, re.I):
            return '<div class="warning-banner" role="note">IMPORTANT WARNING</div>'
        if re.match(r'^CALLOUT CARD:', cue, re.I):
            return (
                '<div class="alert-callout-card" role="note">'
                '<span class="alert-callout-kicker">Supply &amp; Restock Window</span>'
                '<strong class="alert-callout-main">8 TO 12 WEEKS TO RESTOCK</strong></div>'
            )
        if re.match(r'^CALLOUT BOX:', cue, re.I):
            msg = re.sub(r'^CALLOUT BOX:\s*', '', cue, flags=re.I)
            return f'<div class="dark-callout-box" role="note">{esc(msg)}</div>'
        if sec_id == 'U1-L3' and re.match(r'^GRAPHIC:', cue, re.I):
            return (
                '<div class="calc-card" aria-label="7,000 mg organic greens plus 29 superfoods">'
                '<p class="calc-eyebrow">Every 11.4 g Scoop of All American Greens</p>'
                '<div class="calc-row">'
                '<div class="calc-part"><b>6,000 mg</b><span>Organic Wheatgrass</span></div>'
                '<span class="calc-op">+</span>'
                '<div class="calc-part"><b>1,000 mg</b><span>Organic Spirulina</span></div>'
                '<div class="calc-part calc-sum"><b>7,000 mg Organic Greens + 29 Superfoods</b>'
                '<span>Daily nutrition in, everyday toxins out</span></div></div></div>'
            )
        if sec_id == 'U1-L4' and re.match(r'^IMAGE:', cue, re.I):
            return (
                '<div class="split-grid" aria-label="Classic 1967 Corvette maintenance comparison">'
                '<div class="split-card green-accent"><span class="split-kicker">Maintained Every Day</span>'
                '<h4 class="split-title">Clean Oil &amp; Peak Performance</h4>'
                '<p class="split-body">Like a gleaming 1967 Corvette with regular oil changes: steady energy, smooth digestion, and clean internal systems.</p></div>'
                '<div class="split-card red-accent"><span class="split-kicker">Skip A Few Weeks</span>'
                '<h4 class="split-title">Gunk Builds Right Back Up</h4>'
                '<p class="split-body">Skip maintenance and everyday toxins, bloating, and afternoon crashes creep right back in.</p></div></div>'
            )
        if sec_id == 'U1-L8' and re.search(r'6 tubs of All American Greens', cue, re.I):
            return (
                '<div class="price-visual-card"><div class="price-visual-art">'
                '<img src="assets/web-front.png" alt="All American Greens tub front" loading="lazy" decoding="async">'
                '<img src="assets/web-three-quarter.png" alt="All American Greens tub three-quarter view" loading="lazy" decoding="async">'
                '</div><p class="price-visual-reg">Regular price <del>$97 per tub</del> (<del>$582</del> for 6 tubs)</p>'
                '<p class="price-visual-hero">6 Tubs Today: $199 ($33/tub)</p>'
                '<p class="price-visual-sub">Save $383 today · About $1 a day</p></div>'
            )
        if sec_id == 'U1-L8' and re.search(r'All three bundles side by side', cue, re.I):
            return (
                '<div class="bundle-strip">'
                '<div class="bundle-tile"><strong>3 Tubs</strong><span class="b-price">$177</span><span class="b-sub">$59/tub · Save $114</span></div>'
                '<div class="bundle-tile featured"><span class="bundle-badge">Most Popular</span><strong>6 Tubs</strong><span class="b-price">$199</span><span class="b-sub">$33/tub · Save $383</span></div>'
                '<div class="bundle-tile"><strong>9 Tubs</strong><span class="b-price">$299</span><span class="b-sub">$33/tub · Save $574</span></div>'
                '</div>'
            )
        if sec_id == 'U1-L8' and re.match(r'^VISUAL CALLOUT', cue, re.I):
            return (
                '<div class="checkbox-callout-visual" aria-label="Monthly replacement checkbox visual">'
                '<span class="checkbox-mock-box" aria-hidden="true"></span>'
                '<span>Leave the box unchecked below: replaces your $67/mo shipments automatically.</span></div>'
            )
        if sec_id == 'U2-L4' and re.match(r'^DIAGRAM:', cue, re.I):
            return (
                '<div class="split-grid" aria-label="Two-step stacking strategy">'
                '<div class="split-card gold-accent"><span class="split-kicker">Step 1 · Detox</span>'
                '<h4 class="split-title">All American Greens</h4>'
                '<p class="split-body">Floods your body with daily organic greens and helps clear out everyday toxins.</p></div>'
                '<div class="split-card green-accent"><span class="split-kicker">Step 2 · Stacking</span>'
                '<h4 class="split-title">Burn Belly Fat 24/7</h4>'
                '<p class="split-body">Targets stored belly fat day and night so locked-away waste gets flushed out for good.</p></div></div>'
            )
        if sec_id == 'U2-L5' and re.match(r'^IMAGE:', cue, re.I):
            return (
                '<div class="reveal-stage-row">'
                '<div class="reveal-stage-item"><img src="assets/web-front.png" alt="All American Greens tub" loading="lazy" decoding="async"><span class="reveal-stage-cap">Step 1 · Greens</span></div>'
                '<span class="reveal-plus" aria-hidden="true">+</span>'
                '<div class="reveal-stage-item"><div class="reveal-duo-bottles">'
                '<img src="assets/eternal-burn-am.webp" alt="Eternal Burn AM bottle" loading="lazy" decoding="async">'
                '<img src="assets/eternal-burn-pm.webp" alt="Eternal Burn PM bottle" loading="lazy" decoding="async">'
                '</div><span class="reveal-stage-cap">Step 2 · Eternal Burn AM + PM</span></div></div>'
            )
        if sec_id == 'U2-L6' and re.match(r'^IMAGE:', cue, re.I):
            return (
                '<figure class="editorial-fig">'
                '<img src="assets/garcinia-fruit.jpg" alt="Fresh whole and sliced garcinia cambogia tropical fruit" loading="lazy" decoding="async">'
                '<figcaption>Garcinia Cambogia · Standardized to 50% HCA</figcaption></figure>'
            )
        if sec_id == 'U2-L6' and re.match(r'^BADGE STRIP:', cue, re.I):
            return '<div class="badge-strip">ZERO STIMULANTS · No Caffeine · No Jitters · No Crash</div>'
        if sec_id == 'U2-L7' and re.match(r'^CHIPS:', cue, re.I):
            chips = ['Valerian Root', 'Chamomile', 'GABA', 'L-Tryptophan', 'Microdose Melatonin']
            return '<div class="chips-row">' + ''.join(f'<span class="spec-chip">{esc(c)}</span>' for c in chips) + '</div>'
        if sec_id == 'U2-L11' and re.match(r'^VISUAL:', cue, re.I):
            return (
                '<div class="price-visual-card"><div class="price-visual-art">'
                '<img src="assets/eternal-burn-am.webp" alt="Eternal Burn AM" loading="lazy" decoding="async">'
                '<img src="assets/eternal-burn-pm.webp" alt="Eternal Burn PM" loading="lazy" decoding="async">'
                '</div><p class="price-visual-reg">Regular price <del>$134 for both bottles</del></p>'
                '<p class="price-visual-hero">1 Pair $97 · 3 Pairs $147 · 6 Pairs $247</p>'
                '<p class="price-visual-sub">As low as about $41 for both bottles · Less than $1.40 a day</p></div>'
            )
        if sec_id == 'U3-L5' and re.match(r'^IMAGE:', cue, re.I):
            return (
                '<figure class="editorial-fig">'
                '<img src="assets/apples-acv.jpg" alt="Fresh crisp red apples beside golden unfiltered apple cider vinegar" loading="lazy" decoding="async">'
                '<figcaption>Apple Cider Vinegar · Backed by Modern Clinical Studies</figcaption></figure>'
            )
        if sec_id == 'U3-L6' and re.match(r'^IMAGE:', cue, re.I):
            return (
                '<figure class="editorial-fig">'
                '<img src="assets/vinegar-cabinet.jpg" alt="Liquid vinegar bottle pushed to the back of a kitchen cabinet beside a shot glass" loading="lazy" decoding="async">'
                '<figcaption>Where most liquid vinegar bottles end up after week one</figcaption></figure>'
            )
        if sec_id == 'U3-L7' and re.match(r'^IMAGE:', cue, re.I):
            return (
                '<div class="reveal-stage-row">'
                '<div class="reveal-stage-item"><img src="assets/web-front.png" alt="All American Greens tub" loading="lazy" decoding="async"><span class="reveal-stage-cap">All American Greens</span></div>'
                '<span class="reveal-plus" aria-hidden="true">+</span>'
                '<div class="reveal-stage-item"><img src="assets/acv-detox-gummies.png" alt="ACV Detox Gummies bottle" loading="lazy" decoding="async"><span class="reveal-stage-cap">ACV Detox Gummies</span></div></div>'
            )
        if sec_id == 'U3-L7' and re.match(r'^CHIPS:', cue, re.I):
            chips = ['1,000 mg Apple Cider Vinegar', 'Vitamin B12 + Folate', 'Beet + Pomegranate', '2 Sweet Apple Gummies a Day']
            return '<div class="chips-row">' + ''.join(f'<span class="spec-chip">{esc(c)}</span>' for c in chips) + '</div>'
        if sec_id == 'U3-L7' and re.match(r'^BADGES:', cue, re.I):
            return (
                '<ul class="trust-badges-row" aria-label="Quality standards">'
                '<li class="trust-badge"><span class="trust-badge-icon" aria-hidden="true"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z"></path><line x1="4" y1="22" x2="4" y2="15"></line></svg></span><span>Made in the USA</span></li>'
                '<li class="trust-badge"><span class="trust-badge-icon" aria-hidden="true"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21h18"></path><path d="M5 21V7l7-4 7 4v14"></path><path d="M9 21v-6h6v6"></path></svg></span><span>FDA-Registered Facility</span></li>'
                '<li class="trust-badge"><span class="trust-badge-icon" aria-hidden="true"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path><polyline points="9 12 11 14 15 10"></polyline></svg></span><span>Outside-Lab Tested Every Batch</span></li>'
                '</ul>'
            )
        if sec_id == 'U3-L10' and re.match(r'^VISUAL:', cue, re.I):
            return (
                '<div class="price-visual-card"><div class="price-visual-art">'
                '<img src="assets/acv-detox-gummies.png" alt="ACV Detox Gummies bottle" loading="lazy" decoding="async">'
                '</div><p class="price-visual-reg">Regular price <del>$49 a bottle</del></p>'
                '<p class="price-visual-hero">1 Bottle $39 · 3 Bottles $89 · 6 Bottles $149</p>'
                '<p class="price-visual-sub">Under $25 a bottle on the 6-pack · Less than $1 a day</p></div>'
            )
        if sec_id == 'U4-L2' and re.match(r'^3-PILLAR GRAPHIC:', cue, re.I):
            return (
                '<div class="pillar-grid" aria-label="Three pillars of faster results">'
                '<div class="pillar-card"><span class="pillar-num">1</span><h4 class="pillar-title">How You Train</h4><p class="pillar-sub">Triggers sweat and clears liver and deep belly fat</p></div>'
                '<div class="pillar-card"><span class="pillar-num">2</span><h4 class="pillar-title">What You Eat</h4><p class="pillar-sub">Exact calories and protein built around foods you enjoy</p></div>'
                '<div class="pillar-card"><span class="pillar-num">3</span><h4 class="pillar-title">How You Sleep</h4><p class="pillar-sub">Daily recovery guidance so your body repairs overnight</p></div></div>'
            )
        if sec_id == 'U4-L3' and re.match(r'^IMAGE:', cue, re.I):
            return (
                '<div class="reveal-stage-row">'
                '<div class="reveal-stage-item"><img src="assets/web-front.png" alt="All American Greens tub" loading="lazy" decoding="async"><span class="reveal-stage-cap">All American Greens</span></div>'
                '<span class="reveal-plus" aria-hidden="true">+</span>'
                '<div class="reveal-stage-item phone-item"><img src="assets/app-home.jpg" alt="Abs By AI mobile app" loading="lazy" decoding="async"><span class="reveal-stage-cap">Abs By AI App</span></div></div>'
            )
        if sec_id == 'U4-L5' and re.match(r'^GRAPHIC:', cue, re.I):
            return (
                '<div class="split-grid" aria-label="Two halves of one plan">'
                '<div class="split-card gold-accent"><span class="split-kicker">Half 1 · All American Greens</span><h4 class="split-title">Clean Oil &amp; Fresh Filters</h4><p class="split-body">What goes into your glass every morning so your internal engine stays clean.</p></div>'
                '<div class="split-card green-accent"><span class="split-kicker">Half 2 · Abs By AI</span><h4 class="split-title">Maintenance Plan &amp; Driver</h4><p class="split-body">Handles your training, your meals, and your sleep every day with zero guesswork.</p></div></div>'
            )
        if sec_id == 'U4-L8' and re.match(r'^VISUAL:', cue, re.I):
            return (
                '<div class="price-visual-card"><div class="price-visual-art">'
                '<img src="assets/app-home.jpg" alt="Abs By AI mobile app" style="max-height:150px;border-radius:14px;box-shadow:0 8px 20px rgba(9,42,29,0.18);" loading="lazy" decoding="async">'
                '</div><p class="price-visual-reg">Regular price <del>$19.99/month</del> (<del>$240/year</del>)</p>'
                '<p class="price-visual-hero">One Single Payment of $67, For Life</p>'
                '<p class="price-visual-sub">Lifetime Access · No Monthly Fees Ever</p></div>'
            )
        return ''

    SUBHEAD_SECTIONS = {
        'U1-L4', 'U1-L6', 'U1-L8', 'U1-L9',
        'U2-L2', 'U2-L3', 'U2-L4', 'U2-L5', 'U2-L6', 'U2-L7', 'U2-L8', 'U2-L9', 'U2-L10', 'U2-L11', 'U2-L12',
        'U3-L4', 'U3-L5', 'U3-L6', 'U3-L7', 'U3-L8', 'U3-L9', 'U3-L10', 'U3-L12',
        'U4-L2', 'U4-L3', 'U4-L4', 'U4-L5', 'U4-L6', 'U4-L7', 'U4-L8', 'U4-L10',
    }
    INLINE_SUBHEADS = {
        'Why You’ve Earned A Special, One-Time-Only Discount Today',
        'The Only Reasons You’re Seeing It At All?',
        'When You Stock Up Today, Your Package REPLACES Your Monthly Shipments',
        'Here’s Why It Matters Now',
        'Here’s Why Stocking Up Makes So Much Sense Right Now',
    }
    BIG_FRAGMENTS = (
        'draining the bathtub',
        'Let that sink in',
        'Stop struggling and start THRIVING',
        'can’t afford to miss a single day',
        'something you don’t take can’t do anything',
        'future body picture from the app',
        'still planning to start on Monday',
    )

    def render_section(sec):
        items = sec['items']
        sid = sec['id']
        band_cls = 'reveal-band' if sec['band'] == 'reveal' else f'band band-{sec["band"]}'

        if sid.endswith('-L1'):
            eyebrow = 'Prefer to read? Here is the full message.'
            headline = ''
            subheadline = ''
            rest = []
            for it in items:
                if it['kind'] == 'meta' and it['text'].startswith('Eyebrow:'):
                    eyebrow = re.sub(r'^Eyebrow:\s*', '', it['text'])
                elif it['kind'] == 'meta' and it['text'].startswith('HEADLINE:'):
                    headline = re.sub(r'^HEADLINE:\s*', '', it['text'])
                elif it['kind'] == 'meta' and it['text'].startswith('SUBHEADLINE:'):
                    subheadline = re.sub(r'^SUBHEADLINE:\s*', '', it['text'])
                elif it['kind'] != 'meta':
                    rest.append(it)
            rest_html = ''.join(
                f'<p class="{"letter-p open-lead" if idx == 0 else ("letter-p bold-line" if it["kind"] == "bold" else "letter-p")}">{esc(it["text"])}</p>'
                for idx, it in enumerate(rest)
            )
            return (
                f'<section class="band band-white" id="{sid}"><div class="col">'
                '<div class="l1-wrap">'
                f'<p class="l1-eyebrow">{esc(eyebrow)}</p>'
                f'<h2 class="l1-headline">{esc(headline)}</h2>'
                f'<p class="l1-subheadline">{esc(subheadline)}</p>'
                '<hr class="gold-rule">'
                '<div class="quiet-skip-wrap" style="margin-top:14px;">'
                f'<button type="button" class="quiet-skip-btn" data-skip-offer="true">{esc(U["l1SkipText"])}</button>'
                '</div></div>'
                + (f'<div style="margin-top:10px;">{rest_html}</div>' if rest_html else '')
                + '</div></section>'
            )

        parts = []
        i = 0
        used_top_subhead = False
        while i < len(items):
            it = items[i]
            if it['kind'] == 'meta':
                if it['text'].startswith('Sign-off:'):
                    parts.append(
                        '<div class="signoff-row">'
                        '<img src="assets/dan-avatar.jpg" alt="Daniel Rose" class="signoff-avatar" width="78" height="108" loading="lazy" decoding="async">'
                        '<div><span class="signoff-name">Daniel Rose</span><span class="signoff-role">Founder, SixPackAbs.com</span></div></div>'
                    )
                i += 1
                continue

            if it['kind'] == 'cue' and re.match(r'^GUARANTEE BLOCK:', it['text'], re.I):
                g_title = items[i + 1]['text'] if (i + 1 < len(items) and items[i + 1]['kind'] in ('bold', 'p')) else ''
                g_paras = []
                j = i + 2
                max_inside = 2 if sid in ('U4-L9', 'U2-L11') else 1
                while j < len(items) and len(g_paras) < max_inside and items[j]['kind'] == 'p':
                    g_paras.append(items[j]['text'])
                    j += 1
                parts.append(
                    f'<div class="guarantee-card"><div class="guarantee-seal-wrap">{seal}</div><div>'
                    f'<h3 class="guarantee-title">{esc(g_title)}</h3>'
                    + ''.join(f'<p class="letter-p">{esc(t)}</p>' for t in g_paras)
                    + '</div></div>'
                )
                i = j
                continue

            if sid == 'U2-L9' and it['kind'] == 'cue' and re.match(r'^TIMELINE CARDS:', it['text'], re.I):
                cards = []
                j = i + 1
                while j < len(items) and items[j]['kind'] == 'p' and re.match(r'^(Week \d|Month \d)', items[j]['text']):
                    raw_t = items[j]['text']
                    dot = raw_t.find('.')
                    stage = raw_t[:dot].strip() if dot > 0 else 'Stage'
                    body_t = raw_t[dot + 1:].strip() if dot > 0 else raw_t
                    cards.append(f'<div class="timeline-card"><span class="timeline-badge">{esc(stage)}</span><p>{esc(body_t)}</p></div>')
                    j += 1
                parts.append(f'<div class="timeline-stack">{"".join(cards)}</div>')
                i = j
                continue

            if sid == 'U4-L6' and it['kind'] == 'cue' and re.match(r'^APP SCREEN \d+:', it['text'], re.I):
                fcards = []
                j = i
                while j < len(items) and items[j]['kind'] == 'cue':
                    m = re.match(r'^APP SCREEN (\d+):', items[j]['text'], re.I)
                    if not m:
                        break
                    s_idx = max(0, min(len(APP_SCREENS) - 1, int(m.group(1)) - 1))
                    img_p, title_s, alt_s = APP_SCREENS[s_idx]
                    copy_p = items[j + 1]['text'] if (j + 1 < len(items) and items[j + 1]['kind'] in ('p', 'bold')) else ''
                    fcards.append(
                        '<article class="app-feature-card">'
                        f'<div class="app-feature-phone"><img src="{esc(img_p)}" alt="{esc(alt_s)}" loading="lazy" decoding="async"></div>'
                        '<div class="app-feature-copy">'
                        f'<span class="app-feature-num">Feature 0{s_idx + 1}</span>'
                        f'<h3 class="app-feature-title">{esc(title_s)}</h3>'
                        f'<p>{esc(copy_p)}</p></div></article>'
                    )
                    j += 2 if copy_p else 1
                parts.append(f'<div class="app-feature-stack">{"".join(fcards)}</div>')
                i = j
                continue

            if it['kind'] == 'bullet':
                bullets = []
                j = i
                while j < len(items) and items[j]['kind'] == 'bullet':
                    bullets.append(f'<li class="imagine-item"><span class="imagine-tick" aria-hidden="true">&#10003;</span><span>{esc(items[j]["text"])}</span></li>')
                    j += 1
                parts.append(f'<ul class="imagine-list">{"".join(bullets)}</ul>')
                i = j
                continue

            if sid == 'U1-L8' and it['kind'] == 'p' and it['text'].startswith('One, you just invested'):
                r1 = items[i]['text'] if i < len(items) else ''
                r2 = items[i + 1]['text'] if i + 1 < len(items) else ''
                r3 = items[i + 2]['text'] if i + 2 < len(items) else ''
                parts.append(
                    '<div class="reason-list">'
                    f'<div class="reason-row"><span class="reason-num">01</span><p>{esc(r1)}</p></div>'
                    f'<div class="reason-row"><span class="reason-num">02</span><p>{esc(r2)}</p></div>'
                    f'<div class="reason-row"><span class="reason-num">03</span><p>{esc(r3)}</p></div></div>'
                )
                i += 3
                continue

            if sid == 'U1-L9' and it['kind'] == 'p' and it['text'].startswith('You can run out of All American Greens'):
                opt1 = items[i]['text']
                opt2 = items[i + 1]['text'] if i + 1 < len(items) else ''
                parts.append(
                    '<div class="split-grid">'
                    f'<div class="split-card red-accent"><span class="split-kicker">Option 1 · Run Out</span><p class="split-body">{esc(opt1)}</p></div>'
                    f'<div class="split-card red-accent"><span class="split-kicker">Option 2 · Pay Full Price</span><p class="split-body">{esc(opt2)}</p></div></div>'
                )
                i += 2
                continue

            if sid == 'U4-L10' and it['kind'] == 'p' and it['text'].startswith('You can take All American Greens alone'):
                pos = it['text'].find('Or you can accept')
                if pos > 0:
                    parts.append(
                        '<div class="split-grid">'
                        f'<div class="split-card muted-accent"><span class="split-kicker">Choice 1 · Greens Alone</span><p class="split-body">{esc(it["text"][:pos].strip())}</p></div>'
                        f'<div class="split-card green-accent"><span class="split-kicker">Choice 2 · Greens + Abs By AI</span><p class="split-body">{esc(it["text"][pos:].strip())}</p></div></div>'
                    )
                    i += 1
                    continue

            if it['kind'] == 'cue':
                parts.append(render_cue(sid, it['text']))
                i += 1
                continue

            if it['kind'] == 'bold' and ((not used_top_subhead and i == 0 and sid in SUBHEAD_SECTIONS) or it['text'] in INLINE_SUBHEADS):
                used_top_subhead = True
                style_attr = ' style="margin-top:26px;"' if i > 0 else ''
                parts.append(f'<h2 class="subhead"{style_attr}>{esc(it["text"])}</h2>')
                i += 1
                continue

            if it['kind'] == 'bold':
                is_open = (sid == 'U1-L2' and i == 0)
                is_big = any(frag in it['text'] for frag in BIG_FRAGMENTS)
                cls = 'letter-p open-lead' if is_open else ('letter-p big-bold' if is_big else 'letter-p bold-line')
                parts.append(f'<p class="{cls}">{esc(it["text"])}</p>')
            else:
                parts.append(f'<p class="letter-p">{esc(it["text"])}</p>')
            i += 1

        return f'<section class="{band_cls}" id="{sid}"><div class="col">{"".join(parts)}</div></section>'

    sound_icon_off = (
        '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
        '<polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"></polygon>'
        '<line x1="23" y1="9" x2="17" y2="15"></line><line x1="17" y1="9" x2="23" y2="15"></line></svg>'
    )
    research_intro = f'<p class="a4-text">{esc(U["researchIntro"])}</p>' if U.get('hasResearchIntro') else ''
    studies_html = ''
    if U.get('studies'):
        items_li = ''.join(f'<li>{esc(s)}</li>' for s in U['studies'])
        studies_html = (
            f'<section class="studies-band" id="U{step}-A6" aria-label="Studies referenced in this presentation">'
            '<div class="col"><h2 class="studies-heading">Studies referenced in this presentation</h2>'
            f'<ol class="studies-list">{items_li}</ol></div></section>'
        )
    letter_html = ''.join(render_section(sec) for sec in U['sections'])

    # Build top-card HTML separately and put it in the bottom JSON block (AFTER U3-L12!) so Upsell 3 has ZERO spoilers above U3-L5.
    top_card_raw = render_offer_card('top')
    meta_obj = {
        'step': step,
        'shortName': U['shortName'],
        'cta': O['cta'],
        'defaultIndex': O.get('defaultIndex', 0),
        'replacesMonthly': bool(O.get('replacesMonthly')),
        'packages': [{'qty': p['qty'], 'label': p['label'], 'price': p['price']} for p in O['packages']],
        'topCardHtml': top_card_raw,
    }

    body_html = f'''<div class="header-sticky-wrap" id="top-header">
  <header class="site-header">
    <div class="header-inner">
      <a href="{links['sales']}" class="brand-link" aria-label="SixPackAbs.com">
        <img src="assets/sixpackabs-gold.png" alt="SixPackAbs.com" class="brand-logo" width="176" height="22">
      </a>
      <span class="secure-badge">
        <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect><path d="M7 11V7a5 5 0 0 1 10 0v4"></path></svg>
        <span>Secure Checkout</span>
      </span>
    </div>
  </header>
  <div id="pinned-bar-mount"></div>
</div>

<main id="upsell-root">
  <div class="funnel-progress-band" id="U{step}-A1">
    <ol class="funnel-steps" aria-label="Order progress">
      <li class="funnel-step done">1. Order Confirmed</li>
      <li class="funnel-step active" aria-current="step">{esc(U['progressLabel'])}</li>
      <li class="funnel-step">3. Order Complete</li>
    </ol>
  </div>
  <div class="notice-strip" role="status">{esc(U['notice'])}</div>

  <div class="hero-band">
    <section class="hero-headline-wrap" id="U{step}-A2">
      <h1 class="hero-headline">{esc(U['headline'])}</h1>
    </section>

    <section class="hero-player-wrap" id="U{step}-A3" aria-label="Upsell video presentation">
      <div class="player-stage" id="hero-player-btn" role="button" tabindex="0" data-sound="off" aria-pressed="false" aria-label="Your video is playing. Tap for sound.">
        <img {'src="assets/offer-3-poster.jpg" width="1080" height="1920"' if int(step) == 3 else 'src="assets/presentation.jpg" width="1350" height="760"'} alt="{esc(U['videoAlt'])}" class="player-poster">
        <div class="player-scrim" aria-hidden="true"></div>
        <span class="sound-box-btn">
          <span class="sound-icon" aria-hidden="true">{sound_icon_off}</span>
          <span class="sound-copy">
            <span class="sound-sub">Your video is playing</span>
            <span class="sound-main">Tap for sound</span>
          </span>
        </span>
      </div>
      <div class="review-controls-row" id="upsell-review-controls" hidden>
        <span class="review-standin-note">Poster stand-in (film pending)</span>
        <button type="button" class="reveal-preview-btn" id="toggle-reveal-btn">Preview offer reveal</button>
      </div>
    </section>
  </div>

  <section class="a4-band" id="U{step}-A4">
    <div class="col">
      {research_intro}
      <a href="#U{step}-L1" class="a4-read-link">Prefer to read? Read the full message below.</a>
      <div class="quiet-skip-wrap">
        <button type="button" class="quiet-skip-btn" data-skip-offer="true">{esc(U['skipLinkText'])}</button>
      </div>
    </div>
  </section>

  <div id="a5-mount"></div>

  {studies_html}
  {letter_html}
</main>
{a7_footer(links, open_blank=True)}'''

    return body_html, meta_obj


# ---------------------------------------------------------------- Thank You Page (/pages/greens-thank-you)
def build_thanks_body(links):
    hdr = a1_header(links, context_html='<span class="header-diamond" aria-hidden="true"></span>Order Summary')
    return (
        '<a class="skip-link" href="#app-main">Skip to main content</a>'
        + hdr +
        f'''<main id="app-main" tabindex="-1">
  <section class="page-band" aria-labelledby="receipt-heading">
    <div class="wrap-narrow">
      <p class="ty-wait" id="ty-wait" role="status">One moment. We are confirming your order.</p>

      <div id="ty-done" hidden>
        <div class="receipt-head">
          <div class="receipt-confirm-pill">
            <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="20 6 9 17 4 12"></polyline></svg>
            <span>Order Confirmed</span>
          </div>
          <h1 class="receipt-title" id="receipt-heading">Order summary</h1>
          <p class="ty-order-num" id="ty-order-wrap" hidden>Order number: <b id="ty-order"></b></p>
        </div>

        <div class="receipt-sheet">
          <div class="r-sec">
            <p class="r-cap">Base order</p>
            <div class="r-line">
              <div class="receipt-thumb-box">
                <img src="assets/web-front.png" alt="All American Greens Watermelon tub front">
              </div>
              <div class="r-line-copy">
                <strong>All American Greens</strong>
                <span id="ty-plan-title">Free Month’s Supply</span>
                <span id="ty-plan-terms">First tub FREE. Pay only $9.99 shipping today. Then $67 every 30 days, cancel any time.</span>
              </div>
              <b class="r-line-price" id="ty-base-price">$9.99</b>
            </div>
            <div class="r-kv-group">
              <div class="r-kv">
                <span>Charged today</span>
                <b id="ty-charged-today">$9.99</b>
              </div>
              <div class="r-kv">
                <span>Recurring</span>
                <b id="ty-recurring">$67 every 30 days</b>
              </div>
            </div>
          </div>

          <div class="r-sec">
            <p class="r-cap">Added offers</p>
            <div id="ty-added-offers"><p class="r-none">No added offers.</p></div>
          </div>

          <p class="r-note">A confirmation email is on its way to you. Charges will appear as “SIXPACKABS.COM” on your credit card or bank statement.</p>
        </div>

        <div class="receipt-next-stack" aria-label="Next steps for your order">
          <article class="receipt-info-card">
            <div class="receipt-info-head">
              <span class="receipt-info-icon" aria-hidden="true">
                <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="1" y="3" width="15" height="13"></rect><polygon points="16 8 20 8 23 11 23 16 16 16 16 8"></polygon><circle cx="5.5" cy="18.5" r="2.5"></circle><circle cx="18.5" cy="18.5" r="2.5"></circle></svg>
              </span>
              <h2>When your order will arrive</h2>
            </div>
            <p>Your order is being prepared at our US fulfillment center and typically ships out within <strong>2 to 5 business days</strong>. Most US orders arrive within <strong>5 to 10 business days</strong> from your order date.</p>
            <p>As soon as your package leaves the warehouse, we will email you a shipping confirmation with your live tracking link so you can follow it straight to your door. If you do not see your confirmation email within a few minutes, check your spam or promotions folder.</p>
            <p>Questions about your order? Email our support team anytime at <a href="mailto:{SUPPORT}">{SUPPORT}</a>.</p>
          </article>

          <article class="receipt-info-card">
            <div class="receipt-info-head">
              <span class="receipt-info-icon" aria-hidden="true">
                <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.69l5.66 5.66a8 8 0 1 1-11.31 0z"></path></svg>
              </span>
              <h2>How to use All American Greens</h2>
            </div>
            <div class="receipt-mix-callout">
              Mix 1 scoop into 8 to 12 ounces of cold water, stir or shake until dissolved, and drink.
            </div>
            <p>Take one scoop daily. Most people like drinking it first thing in the morning or right before the mid-afternoon slump. Keep your tub tightly sealed in a cool, dry place.</p>
          </article>
        </div>
      </div>

      <div class="receipt-sheet" id="ty-miss" hidden style="padding-top:20px;">
        <h1 class="receipt-title" style="font-size:24px;margin-bottom:10px;">We could not find that order</h1>
        <p class="ty-p">If you just paid, your confirmation email is on its way and your order is safe. If you have a question, email <a href="mailto:{SUPPORT}">{SUPPORT}</a>.</p>
        <p class="ty-p"><a href="{links['sales']}">Back to All American Greens</a></p>
      </div>
    </div>
  </section>
</main>'''
        + a7_footer(links)
    )


# ---------------------------------------------------------------- Account Page (/pages/greens-account)
def build_account_body(links):
    hdr = a1_header(links, context_html='<span class="header-diamond" aria-hidden="true"></span>Your Account')
    return (
        '<a class="skip-link" href="#app-main">Skip to main content</a>'
        + hdr +
        f'''<main id="app-main" tabindex="-1">
  <section class="page-band" aria-labelledby="ac-heading">
    <div class="wrap-narrow">
      <div class="acct-card">
        <p class="acct-kicker">Your account</p>
        <h1 class="acct-title" id="ac-heading">Your All American Greens Monthly Delivery</h1>
        <p class="ty-wait" id="ac-wait" role="status">One moment. We are loading your details.</p>

        <div id="ac-on" hidden>
          <p class="ty-p" id="ac-hello"></p>
          <table class="co-sum" style="margin:14px 0 18px;">
            <tr><td>Monthly delivery</td><td id="ac-status">Active</td></tr>
            <tr><td>Next tub ships, and your card is charged</td><td id="ac-next"></td></tr>
            <tr><td>Amount</td><td>$67.00, shipping included</td></tr>
          </table>
          <p class="co-ok" id="ac-ok" role="status" hidden></p>
          <button type="button" class="acct-btn" id="ac-skip">Skip My Next Month</button>
          <p class="acct-note" id="ac-skipnote"></p>
          <button type="button" class="acct-btn" id="ac-card">Update My Card</button>
          <button type="button" class="acct-btn quiet" id="ac-cancel">Cancel My Monthly Delivery</button>
          <div class="acct-confirm" id="ac-confirm" hidden>
            <p><b>Cancel your monthly delivery?</b> You will not be charged again and no more tubs will ship. Any order that was already charged will still ship.</p>
            <button type="button" class="acct-btn stop" id="ac-yes">Yes, Cancel My Monthly Delivery</button>
            <button type="button" class="acct-btn" id="ac-no">Keep My Monthly Delivery</button>
          </div>
        </div>

        <div id="ac-off" hidden>
          <div class="co-trial-box" style="margin-top:8px;">
            <h3>Your Monthly Delivery Is Canceled</h3>
            <p>You will not be charged again and no more tubs will ship. Any order that was already charged will still ship, and it is covered by our one-year money-back guarantee on unopened tubs.</p>
            <p>Want to start again? Email <a href="mailto:{SUPPORT}">{SUPPORT}</a> or <a href="{links['order']}">place a new order</a>.</p>
          </div>
        </div>

        <div id="ac-single" hidden>
          <div class="co-trial-box" style="margin-top:8px;">
            <h3>One-Time Order</h3>
            <p>Your order was a one-time order. There are no monthly shipments and nothing to cancel.</p>
          </div>
        </div>

        <div id="ac-miss" hidden>
          <div class="co-trial-box" style="margin-top:8px;">
            <h3>This Link Did Not Work</h3>
            <p>Please use the account page link in your order confirmation email. If you cannot find it, email <a href="mailto:{SUPPORT}">{SUPPORT}</a> and we will help you right away.</p>
          </div>
        </div>

        <p class="co-err" id="ac-err" role="alert" hidden></p>
        <p class="co-support" style="margin-top:20px;"><b>Ask Questions By Email</b><br><a href="mailto:{SUPPORT}">{SUPPORT}</a></p>
      </div>
    </div>
  </section>
</main>'''
        + a7_footer(links)
    )


# ---------------------------------------------------------------- Live extra CSS per bundle
LIVE_PLAYER_CSS = '''
/* ---------- live video player & test banner (build_live.py) ---------- */
.op-test{background:#8f2f25;color:#fff;text-align:center;font-size:14px;font-weight:700;line-height:1.4;padding:9px 14px}
.op-test span{font-weight:500;white-space:nowrap}
.player-stage .aag-video-el{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;background:#06150E;z-index:2}
.player-stage .aag-preview-el{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;background:#06150E;z-index:2;pointer-events:none}
.player-stage.sound-active .aag-preview-el{display:none}
.player-stage .yt-box{position:absolute;inset:0;z-index:2;opacity:0;transition:opacity .25s ease;background:#06150E}
.player-stage.has-muted-preview .yt-box{z-index:1;opacity:0;pointer-events:none}
.player-stage.is-playing .yt-box{opacity:1}
.player-stage.has-muted-preview.sound-active .yt-box{z-index:2;opacity:1;pointer-events:auto}
.player-stage .yt-box iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.player-stage .yt-shield{position:absolute;inset:0;z-index:3;cursor:pointer;background:transparent}
.player-stage .yt-shield[hidden]{display:none}
.player-stage .sound-box-btn{z-index:4}
.player-stage .sound-box-btn[hidden]{display:none}
.pinned-offer-bar[hidden],#A5[hidden],#a4-read-mount[hidden],.review-controls-row[hidden]{display:none!important}
.film-still-fig{margin:20px 0 24px;border:1.5px solid var(--border);border-radius:var(--radius-md);overflow:hidden;background:var(--white);box-shadow:var(--shadow-sm)}
.film-still-fig img{width:100%;display:block;height:auto}
.film-still-cap{padding:10px 14px;background:var(--cream-50);border-top:1px solid var(--cream-200);font-size:13px;font-weight:700;color:var(--ink-700);text-align:center}
.reveal-glass-slot.has-img{padding:0;overflow:hidden;border-style:solid;border-color:rgba(216,182,110,0.7);background:transparent}
.reveal-glass-slot.has-img img{width:100%;height:100%;object-fit:cover;display:block}
.mini-still-slot.has-img{aspect-ratio:auto;padding:0;overflow:hidden;margin:0;border:1.5px solid var(--border);background:var(--cream-50);justify-content:flex-start}
.mini-still-slot.has-img img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block}
.mini-still-slot.has-img figcaption{padding:6px 8px;text-align:center;color:var(--ink-900);border-top:1px solid var(--cream-200);width:100%}
.film-still-fig[data-film-slot="L15"]{max-width:440px;margin-left:auto;margin-right:auto}
'''

LIVE_SALES_CSS = LIVE_PLAYER_CSS + '''
/* ---------- sales page desktop + mobile polish revisions (build_live.py) ---------- */
.founder-card{display:flex;align-items:center;gap:16px;padding:12px 16px 12px 12px;margin-bottom:20px;border-radius:14px;box-shadow:0 2px 10px rgba(9,42,29,0.05)}
.founder-avatar{width:86px;height:114px;border-radius:10px;object-fit:cover;object-position:center top}
.founder-card .founder-name{font-size:18.5px;line-height:1.25}
.founder-card .founder-role{font-size:14.5px;line-height:1.4;margin-top:3px}
.signoff-row{flex-direction:column;justify-content:center;align-items:center;text-align:center;gap:12px;margin-top:28px;padding-top:24px}
.signoff-avatar{width:118px;height:162px;border-radius:12px;object-fit:cover;object-position:center 40%}
.signoff-row .founder-name{font-size:19px}
.signoff-row .founder-role{font-size:14.5px;margin-top:3px}

/* ---------- L20 clean bullet lists (no AI-slop pills) ---------- */
.ing-bullet-list{margin:10px 0 0;padding-left:19px;list-style:disc;color:var(--ink-900)}
.ing-bullet-list li{font-size:14.5px;font-weight:600;line-height:1.45;margin-bottom:5px;color:var(--ink-900)}
.ing-bullet-list li::marker{color:var(--gold-600)}
.ing-bullet-list li:last-child{margin-bottom:0}
.group-card-sublead{margin:14px 0 0;font-size:14.5px;font-weight:800;color:var(--green-950)}

/* ---------- L25 embossed gold 365-day guarantee seal ---------- */
.guarantee-seal-img{width:124px;height:124px;display:block;filter:drop-shadow(0 6px 14px rgba(9,42,29,0.22))}

/* ---------- Option 5 Full-Bleed Architectural Storefront (#A5, #L16, #L24, #L27) - Mobile-first 390px -> Desktop 1440px ---------- */
#A5.aag-o5-band-a5{background:var(--white);padding:26px 0 42px}
#L24.band-cream{background:#FAF7F0}
.aag-o5-band-l27{background:var(--white);padding-bottom:46px}
.aag-o5-intro{margin:0 auto 24px;max-width:650px;text-align:center;text-wrap:balance;color:var(--green-900);font-size:18px;line-height:1.5;font-weight:450}
.aag-o5-intro strong{font-weight:700}
.offer-card.aag-o5-showcase{background:transparent;border:0;border-radius:0;padding:0;box-shadow:none;max-width:720px;margin:0 auto}
.aag-o5-figure{margin:0 -20px;position:relative}
.aag-o5-photo{width:100%;height:auto;display:block}
.aag-o5-figcap{display:flex;align-items:center;position:relative;margin-inline:6%;padding-top:7px;min-height:44px}
.aag-o5-figcap::after{content:"";height:1px;flex:auto;background:var(--gold-500);margin-right:30%}
.aag-o5-seal{filter:drop-shadow(0 3px 3px rgba(59,37,0,0.16));display:block;height:auto}
.aag-o5-figcap .aag-o5-seal{position:absolute;right:0;bottom:-1px;width:27%}
.aag-o5-purchase{text-align:center;margin:20px auto 0}
.aag-o5-regular{margin:0;font-size:16px;color:var(--ink-700);font-weight:500}
.aag-o5-regular s{text-decoration-thickness:1.5px;color:var(--ink-700)}
.aag-o5-price-head{margin:8px 0 0;color:var(--green-900);font-size:clamp(31px,9.2vw,47px);font-weight:750;line-height:1.1;letter-spacing:-0.04em;text-wrap:balance}
.aag-o5-price-head span{display:block;font-size:0.74em;font-weight:560;letter-spacing:-0.03em;margin-top:4px}
.aag-o5-renewal{margin:11px 0 0;font-weight:500;color:var(--ink-700);font-size:18px}
.aag-o5-action{max-width:440px;margin:23px auto 0}
.aag-o5-claim{text-decoration:none;display:flex;align-items:center;justify-content:center;gap:0.6em;background:var(--green-900);color:var(--white);font-size:clamp(15px,4.5vw,19.5px);font-weight:700;letter-spacing:-0.02em;white-space:nowrap;line-height:1.2;min-height:62px;padding:12px 12px;border-radius:2px;transition:background-color 0.18s ease}
.aag-o5-claim:hover{background:#164732}
.aag-o5-claim:active{background:var(--ink-900)}
.aag-o5-claim svg{display:block;width:1.15em;height:1.15em;flex:none;color:var(--gold-400)}
.aag-o5-notes{color:var(--ink-700);font-size:14px;text-align:center;line-height:1.45;margin:12px auto 0;text-wrap:balance;font-weight:500}
.aag-o5-terms{max-width:580px;margin:30px auto 0}
.aag-o5-terms::before,.aag-o5-reveal-desc h2::after{content:"";display:block;width:58px;height:2px;margin:0 auto 24px;background:var(--gold-500)}
.aag-o5-terms-title{margin:0 0 18px;text-align:center;color:var(--green-900);font-size:clamp(22px,6vw,27px);font-weight:750;line-height:1.15;letter-spacing:-0.03em}
.aag-o5-details{color:var(--ink-700);font-size:16.5px;line-height:1.58}
.aag-o5-details p{margin:0}
.aag-o5-details p+p{margin-top:13px}
.aag-o5-signoff{display:flex;align-items:center;justify-content:center;gap:17px;margin:36px auto 0;padding-top:28px;border-top:1px solid var(--gold-500);max-width:580px}
.aag-o5-signoff img{width:82px;height:96px;object-fit:cover;object-position:50% 13%;display:block;flex:none}
.aag-o5-signoff figcaption{color:var(--ink-700);font-size:15px;line-height:1.4}
.aag-o5-signoff strong{display:block;font-size:21px;font-weight:800;letter-spacing:-0.025em;color:var(--green-900);margin-bottom:2px}

/* L16 Full-Bleed Architectural Reveal */
.band.reveal-band.aag-o5-reveal-band{padding:0;background:var(--green-900);background-image:none;border-top:none;border-bottom:none}
.aag-o5-reveal-fig{margin:0;position:relative}
.aag-o5-reveal-fig .aag-o5-seal{position:absolute;left:50%;bottom:0;transform:translate(-50%,55%);width:25%;max-width:124px}
.aag-o5-reveal-desc{padding:19% 22px 42px;text-align:center}
.aag-o5-reveal-desc h2{margin:0;color:var(--white);font-weight:460;font-size:21px;line-height:1.15;letter-spacing:-0.03em;text-wrap:balance}
.aag-o5-reveal-desc h2::after{margin:21px auto;height:1px}
.aag-o5-reveal-desc h2 span{display:block;font-size:clamp(26px,8vw,42px);font-weight:750;letter-spacing:-0.04em;margin-top:7px}
.aag-o5-reveal-desc p{margin:0 auto;font-size:18px;line-height:1.55;color:#FAF7F0;text-wrap:balance;max-width:520px}

@media (max-width:359px){
  .aag-o5-claim svg{display:none}
  .aag-o5-notes{font-size:12.5px}
}
@media (min-width:570px){
  .aag-o5-figure{margin:0}
  .aag-o5-intro{font-size:20px;margin-bottom:28px}
  .aag-o5-figcap{margin-inline:0;padding-top:14px;min-height:52px}
  .aag-o5-figcap::after{margin-right:25%}
  .aag-o5-figcap .aag-o5-seal{width:19%;bottom:-7px;right:3%}
  .aag-o5-purchase{margin-top:14px}
  .aag-o5-price-head{font-size:46px}
  .aag-o5-price-head span{font-size:32px}
  .aag-o5-regular{font-size:18px}
  .aag-o5-renewal{font-size:20px}
  .aag-o5-terms{margin-top:32px}
  .aag-o5-details{font-size:18px}
  .aag-o5-signoff{margin-top:42px}
  .aag-o5-reveal-desc{padding:92px 10% 50px}
}
@media (min-width:880px){
  .aag-o5-reveal{display:grid;grid-template-columns:50% 50%;max-width:1600px;margin:0 auto;align-items:center}
  .aag-o5-reveal-fig .aag-o5-seal{left:100%;bottom:50%;transform:translate(-50%,50%);width:20%;max-width:146px}
  .aag-o5-reveal-desc{padding:38px 9% 38px 16%}
  .aag-o5-reveal-desc h2{font-size:25px}
  .aag-o5-reveal-desc h2 span{font-size:clamp(33px,3.65vw,54px)}
  .aag-o5-reveal-desc h2::after{margin:28px auto;width:74px}
  .aag-o5-reveal-desc p{font-size:clamp(18px,1.55vw,22px);max-width:490px}
}
@media (min-width:1024px){
  .band{padding:36px 0}
  .band.l1-wrap{padding-top:36px;padding-bottom:36px}
  .band.l15-band{padding-bottom:0}
  .band.reveal-band.aag-o5-reveal-band{padding:0}
  .band-white+.band-white{padding-top:0}
  .band>.col>.film-slot:last-child,.band>.col>.film-still-fig:last-child{margin-bottom:0}
  .founder-card{display:inline-flex;gap:18px;min-width:360px;max-width:100%;padding:12px 26px 12px 12px;margin-bottom:22px}
  .founder-avatar{width:90px;height:120px}
  .founder-card .founder-name{font-size:19px}
}
'''

LIVE_UPSELL_CSS = LIVE_PLAYER_CSS + '''
.gu-err{margin:12px 0 0;padding:11px 13px;border-radius:8px;background:#FBF2F2;border:1px solid #E3B6B6;color:#8F2F25;font-size:14px;font-weight:700;line-height:1.45;text-align:center}
.gu-err[hidden]{display:none}
.upgrade-cta-btn[disabled]{opacity:.65;cursor:wait;transform:none}
.keep-monthly-box[hidden],.checkbox-callout-visual[hidden],.a4-band[hidden]{display:none!important}
'''

LIVE_APP_CSS = '''
/* ---------- live Stripe Elements, receipt, account & info pages (build_live.py) ---------- */
.op-test{background:#8f2f25;color:#fff;text-align:center;font-size:14px;font-weight:700;line-height:1.4;padding:9px 14px}
.op-test span{font-weight:500;white-space:nowrap}
.co-field .input.stripe{height:50px;width:100%;border:1px solid #D9C8A2;background:#FFFDF8;border-radius:8px;padding:14px 12px;color:var(--ink-900);display:block}
.co-field .input.stripe.focus{outline:3px solid var(--gold-400);outline-offset:1px;border-color:var(--gold-600);background:var(--white)}
.co-field.bad input,.co-field.bad select,.co-field.bad .input.stripe{border-color:#C23B2F;background:#FFF6F4}
.co-field .ferr{display:block;color:#A8281C;font-size:13px;font-weight:700;line-height:1.35;margin-top:4px}
.co-err{margin:14px 0 0;padding:12px 14px;border-radius:8px;background:#FBF2F2;border:1px solid #E3B6B6;color:#8F2F25;font-weight:700;font-size:14.5px;line-height:1.45}
.co-err[hidden]{display:none}
.co-ok{margin:14px 0 0;padding:12px 14px;border-radius:8px;background:#E8F4ED;border:1px solid #A8D2BA;color:var(--green-800);font-weight:700;font-size:14.5px;line-height:1.45}
.co-ok[hidden]{display:none}
.co-cta-order[disabled],.co-cta-order.busy{opacity:.72;cursor:wait;transform:none}
.co-cta-order.busy .chev{display:none}
.co-policy-links a{padding:4px 2px;color:var(--ink-700);font-size:13px;font-weight:700;text-decoration:underline;text-underline-offset:3px}
.co-policy-links a:hover{color:var(--green-900)}
.ty-wait{font-size:17px;font-weight:700;color:var(--green-950);padding:26px 0;text-align:center}
.ty-wait[hidden]{display:none}
.ty-order-num{margin:8px 0 0;font-size:15px;color:var(--ink-700)}
.ty-order-num[hidden]{display:none}
.ty-p{font-size:15.5px;line-height:1.58;color:var(--ink-700);margin:10px 0}
.ty-p a{color:var(--green-900);font-weight:700}
.ty-app-link{display:block;margin-top:6px;font-size:13px;color:var(--ink-700)}
.ty-app-link a{color:var(--green-900);font-weight:800;text-decoration:underline}
.acct-card{background:var(--white);border:1.5px solid var(--border);border-top:4px solid var(--green-900);border-radius:var(--radius-md);padding:22px 20px 24px;box-shadow:var(--shadow-md)}
.acct-kicker{margin:0 0 4px;font-size:12px;font-weight:900;letter-spacing:.1em;text-transform:uppercase;color:var(--gold-600)}
.acct-title{margin:0 0 12px;font-size:25px;font-weight:900;line-height:1.18;color:var(--green-950)}
.acct-btn{display:block;width:100%;min-height:52px;margin-top:12px;border:2px solid var(--green-900);border-radius:10px;background:var(--green-900);color:var(--ivory);font:inherit;font-size:16.5px;font-weight:800;cursor:pointer;padding:10px 14px}
.acct-btn:hover{background:var(--green-700);border-color:var(--green-700)}
.acct-btn.quiet{background:var(--white);color:var(--green-950);border-color:var(--border);font-weight:700}
.acct-btn.quiet:hover{background:var(--cream-50)}
.acct-btn.stop{background:#8F2F25;border-color:#8F2F25;color:#fff}
.acct-btn[disabled]{opacity:.6;cursor:wait}
.acct-note{font-size:13.5px;color:var(--ink-500);margin:6px 0 0}
.acct-confirm{margin-top:16px;padding:16px;border:1px solid #E3B6B6;background:#FBF2F2;border-radius:10px;font-size:15px;line-height:1.5;color:var(--ink-900)}
.acct-confirm[hidden]{display:none}
/* Info / Policy pages */
.info-main{padding:32px 0 54px;background:var(--cream-50);flex:1 0 auto}
.info-col{max-width:720px;margin:0 auto;padding:28px 20px 34px;background:var(--white);border:1px solid var(--border);border-top:4px solid var(--green-900);border-radius:var(--radius-md);box-shadow:var(--shadow-sm)}
.info-col h1{margin:0 0 10px;font-size:28px;font-weight:900;line-height:1.18;color:var(--green-950)}
.info-rule{height:2px;border:0;background:var(--gold-500);width:76px;margin:0 0 18px}
.info-date{font-size:13.5px;font-weight:700;color:var(--ink-500);margin:0 0 16px}
.info-lead{font-size:17px;color:var(--ink-700);line-height:1.58;margin:0 0 20px}
.info-col h2{margin:26px 0 10px;font-size:20px;font-weight:800;color:var(--green-950);line-height:1.25}
.info-col h3{margin:18px 0 8px;font-size:16.5px;font-weight:800;color:var(--green-900)}
.info-col p,.info-col li{font-size:16px;line-height:1.62;color:var(--ink-700)}
.info-col p{margin:0 0 12px}
.info-col ul{margin:0 0 14px;padding-left:22px}
.info-col li{margin-bottom:6px}
.info-col a{color:var(--green-900);font-weight:700;text-decoration:underline;text-underline-offset:2px}
.info-box{background:var(--cream-50);border:1.5px solid var(--gold-500);border-radius:12px;padding:16px 18px;margin:14px 0 18px}
.info-box ul{margin-bottom:0}
.info-step{padding:8px 12px;background:var(--cream-50);border-left:3px solid var(--gold-500);border-radius:6px;margin-bottom:8px}
.info-form{margin:14px 0 20px;display:flex;flex-direction:column;gap:14px}
.info-field{display:flex;flex-direction:column;gap:5px}
.info-field label{font-size:14px;font-weight:700;color:var(--green-950)}
.info-field label span{font-weight:500;color:var(--ink-500)}
.info-field input,.info-field select,.info-field textarea{width:100%;border:1px solid #D9C8A2;background:#FFFDF8;border-radius:8px;padding:11px 12px;font:inherit;font-size:16px;color:var(--ink-900)}
.info-field textarea{min-height:120px;resize:vertical}
.info-send{min-height:52px;border:2px solid var(--gold-400);border-radius:10px;background:var(--green-900);color:var(--ivory);font:inherit;font-size:17px;font-weight:800;cursor:pointer;padding:10px 18px}
.info-send:hover{background:var(--green-700)}
.info-formline{font-size:13.5px;color:var(--ink-500);margin:0}
.info-formok{padding:12px 14px;border-radius:8px;background:#E8F4ED;border:1px solid #A8D2BA;color:var(--green-800);font-weight:700}
.info-formerr{padding:12px 14px;border-radius:8px;background:#FBF2F2;border:1px solid #E3B6B6;color:#8F2F25;font-weight:700}
@media (max-width:767px){.info-col{margin:0 14px;padding:22px 16px 28px}}
'''


# ---------------------------------------------------------------- asset flattening & optimization
ASSET_REF_RE = re.compile(r'(src|srcset|href|data-muted-preview)="((?:assets|letter-art)/([^"]+))"')
GENERATED_ASSETS = {'assets/founder-portrait.jpg'}
IMG_MAX = {
    'web-front.png': 900,
    'web-three-quarter.png': 900,
    'acv-detox-gummies.png': 650,
    'apples-acv.jpg': 1200,
    'garcinia-fruit.jpg': 1200,
    'vinegar-cabinet.jpg': 1200,
}


def flat_name(basename):
    return 'aag-' + basename


def find_source_asset(rel_path):
    bn = pathlib.Path(rel_path).name
    live_cand = HERE / 'live' / bn
    if live_cand.is_file():
        return live_cand
    p = PROTO / rel_path
    if p.is_file():
        return p
    bn = pathlib.Path(rel_path).name
    for sub in ('assets', 'letter-art'):
        cand = PROTO / sub / bn
        if cand.is_file():
            return cand
    raise FileNotFoundError(f'Missing prototype asset: {rel_path}')


def copy_optimized_asset(rel_path, outdir):
    if rel_path == 'assets/founder-portrait.jpg':
        dst = outdir / flat_name('founder-portrait.jpg')
        if not dst.exists():
            with Image.open(PROTO / 'letter-art/story-after-2.jpg') as im:
                # Tight top-cropped founder portrait (head near top of frame, down through belt & jeans waistband)
                crop = im.crop((88, 122, 828, 1110)).resize((360, 480), Image.LANCZOS)
                crop.convert('RGB').save(dst, quality=90, optimize=True, progressive=True)
        return flat_name('founder-portrait.jpg')
    src = find_source_asset(rel_path)
    bn = src.name
    dst = outdir / flat_name(bn)
    if dst.exists():
        return flat_name(bn)
    limit = IMG_MAX.get(bn)
    if limit and src.suffix.lower() in ('.png', '.jpg', '.jpeg'):
        with Image.open(src) as im:
            if im.width > limit:
                im = im.resize((limit, round(im.height * limit / im.width)), Image.LANCZOS)
            if src.suffix.lower() == '.png':
                im.save(dst, optimize=True)
            else:
                im.convert('RGB').save(dst, quality=84, optimize=True, progressive=True)
    else:
        shutil.copyfile(src, dst)
    return flat_name(bn)


def to_liquid_html(body):
    assert '{{' not in body and '{%' not in body, 'Body HTML must not contain raw Liquid tags before conversion'
    return ASSET_REF_RE.sub(lambda m: f'{m.group(1)}="{{{{ \'{flat_name(m.group(3))}\' | asset_url }}}}"', body)


def to_preview_html(body, live_links, preview_links):
    out = ASSET_REF_RE.sub(lambda m: f'{m.group(1)}="{flat_name(m.group(3))}"', body)
    for k, live_href in live_links.items():
        out = out.replace(f'href="{live_href}"', f'href="{preview_links[k]}"')
    return out


def contact_to_liquid(body):
    a, b = body.index('<form class="info-form"'), body.index('</form>') + 7
    form = body[a:b]
    inner = form[form.index('>') + 1:-7]
    inner = (
        inner.replace('name="Name"', 'name="contact[Name]"')
        .replace('name="Email"', 'name="contact[email]"')
        .replace('name="Order number"', 'name="contact[Order number]"')
        .replace('name="Topic"', 'name="contact[Topic]"')
        .replace('name="Message"', 'name="contact[body]"')
    )
    assert inner.count('name="contact[') == 5, inner
    live_form = (
        "{% form 'contact', class: 'info-form', id: 'ContactForm' %}"
        "{% if form.posted_successfully? %}<p class=\"info-formok\" role=\"status\">Thank you. Your message was sent.</p>{% endif %}"
        "{% if form.errors %}<p class=\"info-formerr\" role=\"alert\">Please check your email address and message, then send again.</p>{% endif %}"
        + inner + "{% endform %}"
    )
    return to_liquid_html(body[:a]) + live_form + to_liquid_html(body[b:])


# ---------------------------------------------------------------- layout/aag.liquid
PH_SNIPPET = (
    "!function(t,e){var o,n,p,r;e.__SV||(window.posthog=e,e._i=[],e.init=function(i,s,a){"
    "function g(t,e){var o=e.split(\".\");2==o.length&&(t=t[o[0]],e=o[1]);t[e]=function(){t.push([e].concat(Array.prototype.slice.call(arguments,0)))}}"
    "(p=t.createElement(\"script\")).type=\"text/javascript\",p.async=!0,p.src=s.api_host+\"/static/array.js\","
    "(r=t.getElementsByTagName(\"script\")[0]).parentNode.insertBefore(p,r);var u=e;for(void 0!==a?u=e[a]=[]:a=\"posthog\","
    "u.people=u.people||[],u.toString=function(t){var e=\"posthog\";return\"posthog\"!==a&&(e+=\".\"+a),t||(e+=\" (stub)\"),e},"
    "u.people.toString=function(){return u.toString(1)+\" (stub)\"},"
    "o=\"capture identify alias people.set people.set_once set_config register register_once unregister opt_out_capturing "
    "has_opted_out_capturing opt_in_capturing reset isFeatureEnabled onFeatureFlags getFeatureFlag getFeatureFlagPayload reloadFeatureFlags group "
    "updateEarlyAccessFeatureEnrollment getEarlyAccessFeatures getActiveMatchingSurveys getSurveys onSessionId\".split(\" \"),n=0;n<o.length;n++)g(u,o[n]);"
    "e._i.push([i,s,a])},e.__SV=1)}(document,window.posthog||[]);"
    f"posthog.init('{POSTHOG_KEY}',{{api_host:'https://us.i.posthog.com',person_profiles:'identified_only',mask_all_text:false}});"
    "posthog.register({site:'shop.sixpackabs.com',funnel:'all-american-greens',funnel_variant:'f-locked-v1'});"
)

EARLY_SNIPPET = (
    "try{if(document.body.getAttribute('data-aag')==='sales'&&"
    "(/[?&](revealed|offer)=1(&|$)/.test(location.search)||localStorage.getItem('aag_revealed')==='1'))"
    "{document.body.classList.add('is-revealed')}}catch(e){}"
)

FONTS_HTML = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62.5..125,400..900&display=swap" rel="stylesheet">'
)

FAVICON_HTML = (
    '<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 32 32\'%3E'
    '%3Crect width=\'32\' height=\'32\' rx=\'8\' fill=\'%23092A1D\'/%3E'
    '%3Crect x=\'4\' y=\'4\' width=\'24\' height=\'24\' rx=\'5\' fill=\'none\' stroke=\'%23D8B66E\' stroke-width=\'2\'/%3E'
    '%3Ccircle cx=\'16\' cy=\'16\' r=\'5\' fill=\'%23D8B66E\'/%3E%3C/svg%3E">'
)

ROBOTS_HTML = '' if LAUNCHED else '<meta name="robots" content="noindex,nofollow">'

# Note: window.__aagAssets is ONLY injected on 'thanks' so Upsell 3 never contains any product asset filenames above U3-L5!
THANKS_ASSETS_LIQUID = (
    "{% if aag == 'thanks' %}<script>window.__aagAssets={"
    "'aag-web-front.png':'{{ 'aag-web-front.png' | asset_url }}',"
    "'aag-web-three-quarter.png':'{{ 'aag-web-three-quarter.png' | asset_url }}',"
    "'aag-eternal-burn-am.webp':'{{ 'aag-eternal-burn-am.webp' | asset_url }}',"
    "'aag-eternal-burn-pm.webp':'{{ 'aag-eternal-burn-pm.webp' | asset_url }}',"
    "'aag-acv-detox-gummies.png':'{{ 'aag-acv-detox-gummies.png' | asset_url }}',"
    "'aag-app-home.jpg':'{{ 'aag-app-home.jpg' | asset_url }}'"
    "};</script>{% endif %}"
)

LAYOUT_LIQUID = (
    '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
    '<title>{{ page.title | escape }} | SixPackAbs.com</title>\n'
    '{% if page_description %}<meta name="description" content="{{ page_description | escape }}">{% endif %}\n'
    '<link rel="canonical" href="{{ canonical_url }}">\n'
    + (ROBOTS_HTML + '\n' if ROBOTS_HTML else '')
    + FAVICON_HTML + '\n'
    + FONTS_HTML + '\n'
    "{% assign aag = template.suffix | remove: 'aag-' %}\n"
    "{% if aag == 'sales' %}{{ 'aag-sales.css' | asset_url | stylesheet_tag }}"
    "{% elsif aag contains 'upsell-' %}{{ 'aag-upsell.css' | asset_url | stylesheet_tag }}"
    "{% else %}{{ 'aag-app.css' | asset_url | stylesheet_tag }}{% endif %}\n"
    '<script>{% raw %}' + PH_SNIPPET + '{% endraw %}</script>\n'
    '<script async src="https://www.googletagmanager.com/gtag/js?id=AW-18361229851"></script>\n'
    '<script>{% raw %}window.dataLayer=window.dataLayer||[];window.gtag=window.gtag||function(){if(arguments[0]===\x27set\x27&&arguments[1]===\x27user_data\x27&&arguments[2]&&typeof arguments[2]===\x27object\x27){try{sessionStorage.setItem(\x27__spa_ec_ud\x27,JSON.stringify(arguments[2]))}catch(x){}}window.dataLayer.push(arguments)};if(!/[?&]preview=1(&|$)/.test(location.search)){gtag(\x27js\x27,new Date());gtag(\x27config\x27,\x27AW-18361229851\x27,{allow_enhanced_conversions:true});try{var u=sessionStorage.getItem(\x27__spa_ec_ud\x27);if(u)gtag(\x27set\x27,\x27user_data\x27,JSON.parse(u))}catch(e){}}window.addEventListener(\x27pagehide\x27,function(){try{for(var i=window.dataLayer.length-1;i>=0;i--){var e=window.dataLayer[i];if(e&&e[0]===\x27set\x27&&e[1]===\x27user_data\x27&&e[2]&&typeof e[2]===\x27object\x27){sessionStorage.setItem(\x27__spa_ec_ud\x27,JSON.stringify(e[2]));break}}}catch(x){}});{% endraw %}</script>\n'
    '{{ content_for_header }}\n</head>\n'
    "<body data-aag=\"{{ aag }}\"{% if aag contains 'upsell-' %} data-step=\"{{ aag | remove: 'upsell-' }}\"{% endif %}>\n"
    '<script>{% raw %}' + EARLY_SNIPPET + '{% endraw %}</script>\n'
    + THANKS_ASSETS_LIQUID + '\n'
    '{{ content_for_layout }}\n'
    "<script src=\"{{ 'aag.js' | asset_url }}\" defer></script>\n"
    "{% if aag == 'order' or aag == 'thanks' or aag == 'account' %}<script src=\"{{ 'aag-pay.js' | asset_url }}\" defer></script>{% endif %}\n"
    "{% if aag contains 'upsell-' %}<script src=\"{{ 'aag-upgrades.js' | asset_url }}\" defer></script>{% endif %}\n"
    '</body>\n</html>\n'
)


def preview_doc(kind, title, body_html, extra_tail='', step=None):
    css_file = 'aag-sales.css' if kind == 'sales' else ('aag-upsell.css' if kind.startswith('upsell-') else 'aag-app.css')
    step_attr = f' data-step="{step}"' if step else ''
    font_local = "<style>@font-face{font-family:'Archivo';src:url('aag-archivo.ttf') format('truetype');font-weight:100 900;font-stretch:62% 125%;font-display:swap;}</style>"
    scripts = '<script src="aag.js" defer></script>'
    if kind in ('order', 'thanks', 'account'):
        scripts += '<script src="aag-pay.js" defer></script>'
    if kind.startswith('upsell-'):
        scripts += '<script src="aag-upgrades.js" defer></script>'
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>{esc(title)} | SixPackAbs.com</title>{ROBOTS_HTML}{FAVICON_HTML}{font_local}'
        f'<link rel="stylesheet" href="{css_file}"></head>'
        f'<body data-aag="{kind}"{step_attr}><script>{EARLY_SNIPPET}</script>'
        f'{body_html}{extra_tail}{scripts}</body></html>'
    )


def build():
    verify_prototype_checksums()
    data = load_proto_data()
    live_links = CFG['links']
    preview_links = {k: f'{h}.html' for k, h in HANDLES.items()}

    # Build HTML bodies
    sales_html = build_sales_body(data, live_links)
    quiz_html = build_quiz_body(live_links)
    order_html = build_order_body(live_links)
    thanks_html = build_thanks_body(live_links)
    account_html = build_account_body(live_links)
    upsell_pages = {}
    for n in range(1, 5):
        u_body, u_meta = build_upsell_body(data['upsells'][str(n)], live_links)
        upsell_pages[n] = (u_body, u_meta)

    infos_raw = info_pages.info_pages(live_links)
    info_bodies = {}
    for key, (title, main_html) in infos_raw.items():
        hdr = a1_header(live_links, context_html=f'<span class="header-diamond" aria-hidden="true"></span>{esc(title)}')
        info_bodies[key] = '<a class="skip-link" href="#app-main">Skip to main content</a>' + hdr + main_html + a7_footer(live_links)

    # Collect every referenced image/asset across all pages + dynamic receipt assets
    all_html_for_assets = [sales_html, quiz_html, order_html, thanks_html, account_html]
    all_html_for_assets.extend(info_bodies.values())
    for n in range(1, 5):
        all_html_for_assets.append(upsell_pages[n][0])
        all_html_for_assets.append(upsell_pages[n][1]['topCardHtml'])

    used_refs = set()
    for h in all_html_for_assets:
        for m in ASSET_REF_RE.finditer(h):
            used_refs.add(m.group(2))
    # Receipt dynamic thumbnails + poster
    for dyn in (
        'assets/web-front.png', 'assets/web-three-quarter.png',
        'assets/eternal-burn-am.webp', 'assets/eternal-burn-pm.webp',
        'assets/acv-detox-gummies.png', 'assets/app-home.jpg', 'assets/presentation.jpg',
    ):
        used_refs.add(dyn)

    # Extract exact locked CSS from the 3 prototype HTML files
    css_sales = extract_style(PROTO / 'letter.html') + '\n' + LIVE_SALES_CSS
    css_upsell = extract_style(PROTO / 'upsell.html') + '\n' + LIVE_UPSELL_CSS
    css_app = extract_style(PROTO / 'index.html') + '\n' + LIVE_APP_CSS

    # Read JS sources
    js_main = (HERE / 'live/aag.js').read_text(encoding='utf-8')
    js_pay, js_up = upgrade_scripts()
    assert '/*CFG*/{}' in js_main and '/*CFG*/{}' in js_pay and '/*CFG*/{}' in js_up

    def inject_cfg(src, links_map, **overrides):
        payload = {
            'api': CFG['api'],
            'launched': CFG['launched'],
            'singlePrice': CFG['singlePrice'],
            'shipping': CFG['shipping'],
            'monthly': CFG['monthly'],
            'support': CFG['support'],
            'ads': CFG['ads'],
            'videos': CFG['videos'],
            'quiz': data['content']['questions'],
            'quizAnswers': data['content']['answers'],
            'links': links_map,
        }
        if src == js_main:
            payload['quiz'] = [q for q, _ in QUIZ_STEPS]
            payload['quizAnswers'] = [opts for _, opts in QUIZ_STEPS]
        payload.update(overrides)
        return src.replace('/*CFG*/{}', json.dumps(payload, ensure_ascii=False, separators=(',', ':')))

    # ---------------- write into Shopify Theme repo (ONLY aag* files!)
    for d in ('layout', 'templates', 'snippets', 'assets'):
        assert (THEME / d).is_dir(), f'Missing theme directory: {THEME / d}'

    # Clean only our own prior aag* generated files (never touch gat* or anything else!)
    for old in list((THEME / 'assets').glob('aag-*')) + list((THEME / 'assets').glob('aag.js')) + list((THEME / 'snippets').glob('aag-info-*.liquid')):
        old.unlink()

    (THEME / 'layout/aag.liquid').write_text(LAYOUT_LIQUID, encoding='utf-8')
    head = "{% layout 'aag' %}\n"

    (THEME / 'templates/page.aag-sales.liquid').write_text(head + to_liquid_html(sales_html) + '\n', encoding='utf-8')
    (THEME / 'templates/page.aag-quiz.liquid').write_text(head + to_liquid_html(quiz_html) + '\n', encoding='utf-8')
    (THEME / 'templates/page.aag-order.liquid').write_text(head + to_liquid_html(order_html) + '\n', encoding='utf-8')
    (THEME / 'templates/page.aag-thanks.liquid').write_text(head + to_liquid_html(thanks_html) + '\n', encoding='utf-8')
    (THEME / 'templates/page.aag-account.liquid').write_text(head + to_liquid_html(account_html) + '\n', encoding='utf-8')

    for n in range(1, 5):
        u_body, u_meta = upsell_pages[n]
        meta_live = dict(u_meta, topCardHtml=to_liquid_html(u_meta['topCardHtml']))
        meta_tag = f'\n<script type="application/json" id="aag-upsell-meta">{json.dumps(meta_live, ensure_ascii=False, separators=(",", ":"))}</script>\n'
        (THEME / f'templates/page.aag-upsell-{n}.liquid').write_text(head + to_liquid_html(u_body) + meta_tag, encoding='utf-8')

    case_tpl = head + '{% case page.handle %}\n'
    for key, body in info_bodies.items():
        liq = contact_to_liquid(body) if key == 'contact' else to_liquid_html(body)
        (THEME / f'snippets/aag-info-{key}.liquid').write_text(liq + '\n', encoding='utf-8')
        case_tpl += f"{{% when '{HANDLES[key]}' %}}{{% render 'aag-info-{key}' %}}\n"
    (THEME / 'templates/page.aag-info.liquid').write_text(case_tpl + '{% endcase %}\n', encoding='utf-8')

    (THEME / 'assets/aag-sales.css').write_text(css_sales, encoding='utf-8')
    (THEME / 'assets/aag-upsell.css').write_text(css_upsell, encoding='utf-8')
    (THEME / 'assets/aag-app.css').write_text(css_app, encoding='utf-8')
    (THEME / 'assets/aag.js').write_text(inject_cfg(js_main, live_links), encoding='utf-8')
    (THEME / 'assets/aag-pay.js').write_text(inject_cfg(js_pay, live_links), encoding='utf-8')
    (THEME / 'assets/aag-upgrades.js').write_text(inject_cfg(js_up, live_links), encoding='utf-8')

    copied = set()
    for ref in sorted(used_refs):
        copied.add(copy_optimized_asset(ref, THEME / 'assets'))

    # pictures for the detox plan under the sales video (live 2026-12-23): aag.js finds them beside the video poster
    for img in sorted((HERE / 'live/plan').glob('aag-plan-*.jpg')):
        shutil.copyfile(img, THEME / 'assets' / img.name)
        copied.add(img.name)

    # first screens approved 2026-12-23 (early taps, sideways phones): keep them on every rebuild
    sys.path.insert(0, str(HERE.parents[1] / '.claude/skills/design-sales-page/reference/funnel-first-screens-20261223'))
    import fold
    fold.apply(THEME, 'aag')

    # ---------------- write local preview HTML files
    if PREVIEW.exists():
        shutil.rmtree(PREVIEW)
    PREVIEW.mkdir(parents=True)
    for fn in sorted(copied):
        shutil.copyfile(THEME / 'assets' / fn, PREVIEW / fn)
    shutil.copyfile(PROTO / 'assets/archivo.ttf', PREVIEW / 'aag-archivo.ttf')

    (PREVIEW / 'aag-sales.css').write_text(css_sales, encoding='utf-8')
    (PREVIEW / 'aag-upsell.css').write_text(css_upsell, encoding='utf-8')
    (PREVIEW / 'aag-app.css').write_text(css_app, encoding='utf-8')
    preview_assets_map = {fn: fn for fn in copied}
    (PREVIEW / 'aag.js').write_text(inject_cfg(js_main, preview_links), encoding='utf-8')
    (PREVIEW / 'aag-pay.js').write_text(inject_cfg(js_pay, preview_links, assets=preview_assets_map), encoding='utf-8')
    (PREVIEW / 'aag-upgrades.js').write_text(inject_cfg(js_up, preview_links), encoding='utf-8')

    (PREVIEW / f'{HANDLES["sales"]}.html').write_text(preview_doc('sales', TITLES['sales'], to_preview_html(sales_html, live_links, preview_links)), encoding='utf-8')
    (PREVIEW / f'{HANDLES["quiz"]}.html').write_text(preview_doc('quiz', TITLES['quiz'], to_preview_html(quiz_html, live_links, preview_links)), encoding='utf-8')
    (PREVIEW / f'{HANDLES["order"]}.html').write_text(preview_doc('order', TITLES['order'], to_preview_html(order_html, live_links, preview_links)), encoding='utf-8')
    (PREVIEW / f'{HANDLES["thanks"]}.html').write_text(preview_doc('thanks', TITLES['thanks'], to_preview_html(thanks_html, live_links, preview_links)), encoding='utf-8')
    (PREVIEW / f'{HANDLES["account"]}.html').write_text(preview_doc('account', TITLES['account'], to_preview_html(account_html, live_links, preview_links)), encoding='utf-8')

    for n in range(1, 5):
        u_body, u_meta = upsell_pages[n]
        meta_prev = dict(u_meta, topCardHtml=to_preview_html(u_meta['topCardHtml'], live_links, preview_links))
        meta_tag = f'<script type="application/json" id="aag-upsell-meta">{json.dumps(meta_prev, ensure_ascii=False, separators=(",", ":"))}</script>'
        (PREVIEW / f'{HANDLES[f"upsell-{n}"]}.html').write_text(
            preview_doc(f'upsell-{n}', TITLES[f'upsell-{n}'], to_preview_html(u_body, live_links, preview_links), extra_tail=meta_tag, step=n),
            encoding='utf-8',
        )

    for key, body in info_bodies.items():
        (PREVIEW / f'{HANDLES[key]}.html').write_text(
            preview_doc('info', TITLES[key], to_preview_html(body, live_links, preview_links)),
            encoding='utf-8',
        )

    manifest = {
        'handles': HANDLES,
        'titles': TITLES,
        'templates': {
            k: (f'aag-{k}' if k in ('sales', 'quiz', 'order', 'upsell-1', 'upsell-2', 'upsell-3', 'upsell-4', 'thanks', 'account') else 'aag-info')
            for k in HANDLES
        },
        'assets': sorted(copied),
    }
    (HERE / 'live/pages.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')

    kb = sum((THEME / 'assets' / fn).stat().st_size for fn in copied) // 1024
    print(f'AAG live build complete: 14 pages, {len(copied)} assets ({kb} KB), theme={THEME}, preview={PREVIEW}')


def check():
    """Static verification suite on all generated Liquid templates, JS assets, and local preview pages."""
    verify_prototype_checksums()
    data = load_proto_data()

    # 1. Verify no unresolved relative asset paths or .html links in Liquid templates
    liq_files = (
        [THEME / 'layout/aag.liquid']
        + sorted((THEME / 'templates').glob('page.aag-*.liquid'))
        + sorted((THEME / 'snippets').glob('aag-info-*.liquid'))
    )
    assert len(liq_files) == 16, f'Expected 16 Liquid files, got {len(liq_files)}'
    for f in liq_files:
        raw = f.read_text(encoding='utf-8')
        assert 'src="assets/' not in raw and 'srcset="assets/' not in raw and 'src="letter-art/' not in raw and 'data-muted-preview="assets/' not in raw, f'Unconverted asset src in {f.name}'
        assert 'href="./' not in raw and '.html"' not in raw, f'Prototype .html link in {f.name}'
        assert f.stat().st_size < 250_000, f'Template too large ({f.stat().st_size}): {f.name}'
        # Ensure zero model/designer names leaked anywhere (carbon appears literally in Dan's L9 Corvette engine copy)
        for forbidden in ('opus', 'neon', 'astra', 'fable', 'claude', 'codex', 'gemini', 'chatgpt'):
            assert not re.search(rf'\b{forbidden}\b', raw, re.I), f'Forbidden word {forbidden} in {f.name}'

    # 2. Verify noindex while LAUNCHED is False
    layout_raw = (THEME / 'layout/aag.liquid').read_text(encoding='utf-8')
    if not LAUNCHED:
        assert '<meta name="robots" content="noindex,nofollow">' in layout_raw
    # Layout must NOT mention acv/vinegar/gumm anywhere outside thanks-only conditional!
    layout_non_thanks = re.sub(r"\{% if aag == 'thanks' %\}.*?\{% endif %\}", '', layout_raw, flags=re.S)
    assert not re.search(r'(apple cider|vinegar|acv|gumm)', layout_non_thanks, re.I), 'Spoiler leaked into layout/aag.liquid!'

    # 3. Strict Upsell 3 mystery guard on generated page.aag-upsell-3.liquid AND preview HTML
    for label, p in [('liquid', THEME / 'templates/page.aag-upsell-3.liquid'), ('preview', PREVIEW / 'greens-offer-3.html')]:
        raw = p.read_text(encoding='utf-8')
        pos = raw.index('id="U3-L5"')
        above = raw[:pos]
        m = re.search(r'(apple cider|vinegar|acv|gumm)', above, re.I)
        assert not m, f'Upsell 3 mystery guard FAILED in {label} above U3-L5: matched {m.group(0)!r}'
        assert 'acv-detox-gummies' not in above.lower(), f'Upsell 3 bottle artwork above U3-L5 in {label}'

    # 4. Upsells 1..4 checks: zero [P], zero em/en dashes, every buy button reads "Yes, Upgrade My Order"
    for n in range(1, 5):
        raw = (PREVIEW / f'greens-offer-{n}.html').read_text(encoding='utf-8')
        # Exclude the script tag at bottom when checking visible page text
        visible_html = raw[:raw.index('<script type="application/json" id="aag-upsell-meta">')]
        text_only = re.sub(r'<[^>]+>', ' ', visible_html)
        assert '[P]' not in text_only, f'Upsell {n} contains [P]'
        assert '—' not in text_only and '–' not in text_only, f'Upsell {n} contains em/en dash'
        btns = re.findall(r'<button[^>]*data-accept-offer="true"[^>]*><span>([^<]+)</span></button>', raw)
        assert len(btns) >= 2, f'Upsell {n} missing buy buttons: {btns}'
        assert all(b == 'Yes, Upgrade My Order' for b in btns), f'Upsell {n} wrong CTA text: {btns}'

    # 5. Sales page checks: L20b hidden, 20 studies, no Supplement Facts img in L19, no AI-slop pills, gold 365 seal, captions
    sales_raw = (PREVIEW / 'greens.html').read_text(encoding='utf-8')
    assert 'id="L20b" hidden aria-hidden="true"' in sales_raw, 'L20b must be hidden'
    a6 = sales_raw[sales_raw.index('id="A6"'):sales_raw.index('id="L1"')]
    assert a6.count('<li>') == 20, f'Expected 20 studies in A6, found {a6.count("<li>")}'
    l19 = sales_raw[sales_raw.index('id="L19"'):sales_raw.index('id="L20"')]
    assert 'supplier-facts' not in l19, 'Supplement Facts image must not be in L19'
    assert '[P]' not in re.sub(r'<[^>]+>', ' ', sales_raw), 'Sales page contains [P]'
    assert 'food-chips-row' not in sales_raw and 'ing-chip' not in sales_raw, 'AI-slop pill chips must stay removed from sales page'
    assert 'Inspect front label' not in sales_raw, 'Inspect front label link must stay removed from sales page'
    assert 'All 31 Ingredients Per Scoop' not in sales_raw and 'panel-grid-box' not in sales_raw, '31-ingredients table must stay removed from L20'
    assert 'aag-seal-365-gold.png' in sales_raw, 'Gold 365-day seal missing from sales page'
    assert 'aag-still-l16-reveal-counter.jpg' in sales_raw, 'Unified counter hero missing from sales page'
    assert '<figcaption class="film-still-cap">The Five Most Powerful Detox Foods</figcaption>' in sales_raw, 'L2 caption mismatch'
    for sk in ('L9', 'L10', 'L11', 'L12', 'L13', 'L14', 'L15'):
        m = re.search(rf'<figure[^>]*data-film-slot="{sk}"[^>]*>(.*?)</figure>', sales_raw, re.S)
        assert m and '<figcaption' not in m.group(1), f'Slot {sk} must not have a figcaption'

    # 6. Order page checks: Stripe Elements mounts, both options, agree box, SIXPACKABS.COM
    order_raw = (PREVIEW / 'greens-order.html').read_text(encoding='utf-8')
    for need in ('id="op-form"', 'id="op-card-number"', 'id="op-card-exp"', 'id="op-card-cvc"',
                 'value="trial"', 'value="single"', 'id="co-agree"', 'Complete My Order', 'SIXPACKABS.COM'):
        assert need in order_raw, f'Order page missing {need}'

    # 7. Thank-you page checks: shipping timeline, mixing directions, no Start over / Change base choice
    thanks_raw = (PREVIEW / 'greens-thank-you.html').read_text(encoding='utf-8')
    for need in ('Order Confirmed', 'When your order will arrive', '2 to 5 business days', '5 to 10 business days',
                 'How to use All American Greens', 'Mix 1 scoop into 8 to 12 ounces of cold water, stir or shake until dissolved, and drink.'):
        assert need in thanks_raw, f'Thank-you page missing {need}'
    assert 'Start over' not in thanks_raw and 'Change base choice' not in thanks_raw

    # 8. Preview asset integrity + JS forbidden word check
    for f in sorted(PREVIEW.glob('*.html')):
        raw = f.read_text(encoding='utf-8')
        for src in re.findall(r'(?:src|href|data-muted-preview)="(aag-[^"]+)"', raw):
            assert (PREVIEW / src).exists(), f'{f.name} missing local asset {src}'
    for js_name in ('aag.js', 'aag-pay.js', 'aag-upgrades.js'):
        jtxt = (THEME / 'assets' / js_name).read_text(encoding='utf-8')
        for forbidden in ('opus', 'neon', 'astra', 'fable', 'carbon', 'claude', 'codex', 'gemini', 'chatgpt'):
            assert not re.search(rf'\b{forbidden}\b', jtxt, re.I), f'Forbidden word {forbidden} in {js_name}'

    # 9. Verify U2-L5 mobile 3-bottle rules exist in aag-upsell.css
    ucss = (THEME / 'assets/aag-upsell.css').read_text(encoding='utf-8')
    assert 'min(155px, 34vw)' in ucss and 'max-width: 47%' in ucss, 'U2-L5 mobile 3-bottle rules missing from aag-upsell.css!'

    print('PASS (AAG live build): 14 pages + 16 Liquid files verified; SHA-256 prototype lock intact; '
          'Upsell 3 mystery guard airtight; zero [P]/dashes in upsells; all buy buttons unified; all assets resolve.')


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'check':
        check()
    else:
        build()
        check()
