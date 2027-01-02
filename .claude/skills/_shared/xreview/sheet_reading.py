"""Optional ordered reading plan for large direct Opus packets. No model calls."""
import json
import re


def ranges(files):
    names = sorted(f for f in files if f.startswith('sheet-') and f.endswith('.jpg'))
    n = len(names)
    if not n or names != [f'sheet-{i:05d}.jpg' for i in range(1, n + 1)]:
        raise ValueError('Missing or nonsequential review sheets')
    return [f'{i}-{min(n, i+7)}' for i in range(1, n+1, 8)]


def instruction(files):
    batches = ', '.join(ranges(files))
    return (
        '\nWork through these consecutive sheet number ranges in order, each inclusive. '
        'Use small Read calls. Read plan.md, checks.md, VIDEO-RULES.md and audio.txt in '
        'manageable line ranges through the last line. Inspect texture pairs individually. '
        'Keep track of the next unread page, full list of actual findings and exact times '
        'as you proceed, including across context compaction. Finish each group before '
        'moving to the next. Do not end early because the entire packet will not fit in '
        'context at once. Do not jump to highlights or skip intervening frames. '
        'In evidence give concrete observations from each group, with timestamps. '
        'On a complete review include one line beginning "Sheets checked: " followed by '
        'the comma-separated ranges actually opened fully in order. If any part could not '
        'be inspected, report complete=false and identify every gap. '
        'Ordered ranges to inspect: ' + batches + '.'
    )


def check(report, files):
    if report.get('complete') is not True:
        return  # Normal verifier retains the incomplete report's own explanation.
    lines = re.findall(r'^Sheets checked:[ \t]*(.+?)\s*$', report.get('evidence', ''), re.M)
    if len(lines) != 1 or [x.strip() for x in lines[0].rstrip('.').split(',')] != ranges(files):
        raise ValueError('Missing or incomplete ordered Opus sheet coverage evidence')


def diagnostics(stream, model, stderr):
    """Report only structured failure categories. Never echo private packet or raw SDK text."""
    try:
        event = json.load(stream)
    except (TypeError, ValueError):
        event = None
    if not isinstance(event, dict):
        return 'Unparseable Max response'
    flags = dict(model_warning='unrecognized_model' in stderr,
                 model_match=isinstance(event.get('modelUsage'), dict)
                 and set(event['modelUsage']) == {model},
                 is_error=event.get('is_error') is True,
                 extra=bool(event.get('isExtraUsage') or event.get('is_extra_usage')
                            or event.get('billing_source') in ('extra_usage', 'api')))
    for k in ('subtype', 'stop_reason', 'api_error_status'):
        v = event.get(k)
        if type(v) is int or (isinstance(v, str) and re.fullmatch('[a-z_]{1,42}', v)):
            flags[k] = v
    raw = str(event.get('result', '')).lower()
    for label, values in dict(context=['context window','context length','prompt is too long',
                                      'too many images','maximum number of images','context limit'],
                              quota=['rate limit','usage limit','quota exceeded'],
                              capacity=['overloaded','capacity error'],
                              time=['timed out','timeout'],
                              media=['image exceeds','image dimensions','file too large']).items():
        if any(s in raw for s in values):
            flags[label] = True
    return json.dumps(flags, sort_keys=True)
