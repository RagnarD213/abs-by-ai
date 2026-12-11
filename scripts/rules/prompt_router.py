#!/usr/bin/env python3
"""Claude UserPromptSubmit. Only emit project paths, never the prompt."""
import json
import re
import sys

ROUTES = {
    'video-editing': r'pipeline|slots?|exercises?|demos?|workouts?|reps?|videos?|films?|edits?|render\w*|shorts?|long[- ]?form|footage|b-roll|audio|vsl|captions?|narrat\w*|exercise demo|[a-z]{2}-\d+',
    'ai-generation': r'flow|veo|images?|generate\w*|ai (?:landscapes?|physiques?|shots?|clips?|imag\w*|video\w*)|frames?|clip library',
    'thumbnails-covers': r'cover\w*|thumbnails?|packaging|video setup|ad setup',
    'publishing': r'final master|kitchen|long[- ]?form|shorts?|schedule\w*|publi\w*|setup|set up|upload\w*|release\w*|blotato|youtube|queue|top[- ]?up|unlist\w*|instagram|organic|finaliz\w*',
    'ads': r'ads?|adaptations?|cutdowns?|campaigns?|advertis\w*|engagement|remarketing',
    'copy-and-scripts': r'copy\w*|script\w*|sales video|vsl|marketing|outline\w*|teleprompter|promptsmart',
    'design': r'design\w*|cart|checkout|landing page|website|mockup\w*|layout\w*',
    'handoffs-and-models': r'hand[- ]?offs?|model\w*|contest\w*|codex|claude|gemini|antigravity|context window|subagent\w*',
    'code-and-deploy': r'code|coding|git|commit\w*|push\w*|deploy\w*|railway|bug\w*|app|analytics|sixpackabs\.com|wordpress',
    'client-work': r'clients?|srm|joint vigor|drive|revisions?|upwork',
    'personal-ops': r'travel|trips?|rentals?|payment|book\w*|buy|purchas\w*|calendar|meet\w*|gmail|emails?|dash\w*|outing|public figure|politici\w*|worldview\w*',
}


# Route to related sections even if a task starts halfway through a workflow.
SECTIONS = [
    (r'finaliz\w*|approv\w* (?:the |a )?(?:final )?master', 'Setup starter: verified M6 path.'),
    (r'adaptations?|cutdowns?|pipeline|square', 'Category first, AD-only adaptations.'),
    (r'book\w*|travel|payment|trips?|rentals?', 'Purchases: before spending, dependencies/terms/costs, single ledger, balances, reconciliation.'),
    (r'clients?|drive', 'Sharing: viewers and exceptions.'),
    (r'exercises?|reps?|demos?|workouts?|narrated', 'Demos: library, AI fallback, pickup list, timing.'),
    (r'long[- ]?form|kitchen', 'Long-form: daily limit, Chicago time, phase, queue, verification.'),
    (r'edits?|editors?|slots?', 'Edits: both Macs, slots, acquire/wait/release.'),
    (r'ads?|adaptations?', 'Ads: brand scope and organic rules.'),
    (r'contests?', 'Contest names: sidebar and blind review.'),
]


def route(prompt):
    def match(pattern):
        return re.search(r'\b(?:' + pattern + r')\b', prompt, re.I)
    matches = [name + '.md' for name, pattern in ROUTES.items() if match(pattern)]
    if not matches:
        return ''
    line = 'RULES: read Docs/rules/ ' + ', '.join(matches) + '. Include every applicable condition.'
    if match(r'standing rules?|which rules?|what rules?|rules? appl\w*|explain the rules?'):
        return ('RULES: read Docs/rules/ ' + ', '.join(matches) +
                '. For each decision include “Standing rule” (entire matching AGENTS.md bullet verbatim, including inactive branches), then application, details from full sections and sources.')
    for pattern, reminder in SECTIONS:
        if match(pattern) and len((line + ' ' + reminder).split()) < 40:
            line += ' ' + reminder
    return line


if __name__ == '__main__':
    prompt = json.load(sys.stdin).get('prompt', '')
    message = route(prompt)
    if message:
        print(message)
