"""Edit desk presentation records. Closed receipts identify one exact handoff."""
import copy
import re
from urllib.parse import urlsplit

# (job, register's handoff timestamp). A subsequent release has a new timestamp.
CLOSED = {
    ('SRM-JV-OTO1-R1', 1796915990.834027): 'Dec 10 upsell edit chat: Dan cleared Flow at 16:44 CT and clip production resumed',
    ('RO-41', 1796929454.247319): 'M2 mirror of superseded Healthy Foods review; R3 in progress on M6',
    ('RO-41', 1796921756.853068): 'RO-41/RESUME.md: Dan gave R2 notes; R3 photo fix checked and raisin replacement pending',
    ('EXDEMO-FLOW2', 1793993514.204297): 'Docs/EXERCISE_DEMO_FLOW_PILOT_20261105.md: both retry demos installed',
    ('EXDEMO-CODEX3', 1794345621.5863192): 'Docs/EXERCISE_DEMOS_CODEX_R3_20261110.md: stopped with no acceptable curl',
    ('REALDEMOS-B03', 1794758985.862941): 'Handoffs/real-demos/next-round-20261115.md: installed',
    ('REALDEMOS-B08', 1794783198.193829): 'Docs/REALDEMOS_B08_FLY_INSTALLED_20261115.md: five installed, swing on pickup list',
    ('REALDEMOS-B09', 1794808928.4621289): 'Docs/REALDEMOS_B09_INSTALLED_20261116.md: approved and installed',
    ('RO-24', 1794778200.15375): 'Docs/CELEBRITY_DIETS_R6_UPLOAD_RECEIPT_20261115.md: final approved and uploaded',
    ('SRM-JV-R2', 1794615244.2982929): 'Superseded by Joint Vigor round 4 production on M6',
    ('RA-17', 1796149364.4355478): 'Dan provided R8 picks; R9 production moved to M2',
    ('RA-18', 1796097161.1249778): 'Dan approved R6 graphics; R7 presenter revision is in production on M6',
}

def title(job, catalog, registered=None):
    if job == 'DS-98':
        return 'The Only 5 Machines You Need'
    if job.startswith('SRM-JV-R') and job[8:].isdigit():
        return 'Joint Vigor VSL · Round ' + job[8:]
    if job == 'SRM-GOLDENROOTS-JOINTVIGOR':
        return 'Joint Vigor VSL'
    if job == 'CLIPLIB-V2':
        return 'Vertical AI Dan Clip Library · Round 1'
    batch = re.fullmatch(r'REALDEMOS-B(\d+)', job)
    if batch:
        return 'Real Exercise Demos · Batch ' + str(int(batch[1]))
    name = catalog.get(job, {}).get('title') or registered
    if name and name.upper() != job:
        return name.split(' (RO-')[0] if job.startswith('SL-') else name
    return None

def review_fields(question, link):
    if not isinstance(question, str) or not question.strip() or not isinstance(link, str):
        return {}
    url = urlsplit(link)
    if url.scheme not in ('http', 'https') or not url.hostname or url.username or url.password:
        return {}
    return dict(question=question.strip(), link=link)

def batch_jobs(directory, read):
    """Read the dispatcher's own local ledgers on the M2, including closed rounds."""
    latest = {}
    for manifest in sorted(directory.glob('*/manifest.json')):
        state = read(manifest.parent/'state.json')
        for row in state['jobs'].values():
            ident = row['id']
            rank = (row['round'], row['queued_at'])
            if ident in latest and rank <= latest[ident][0]:
                continue
            outcome = row.get('outcome') or {}
            item = {k:row[k] for k in ('id','title','round','status','queued_at','placement')}
            item['owner'] = (row.get('claim') or {}).get('owner')
            item['enabled'] = state['enabled']
            item['ended'] = row.get('ended', 0)
            item.update(review_fields(outcome.get('question'), outcome.get('link')))
            latest[ident] = (rank, item)
    return [item for _, item in latest.values()]

def reconcile(hosts):
    """Merge independent observations for display, leaving scheduler state untouched."""
    hosts = copy.deepcopy(hosts)
    macs = {h:v.get('data') or {} for h,v in hosts.items()}
    lookup = {h:{j['id']:j for j in d.get('jobs',[])} for h,d in macs.items()}
    titles = {j['id']:j['title'] for jobs in lookup.values() for j in jobs.values()
              if j['title'] != j['id']}
    route = macs['m6'].get('route') or {}
    titles.update({k:v for k,v in route.get('titles',{}).items() if v})
    # The two Macs can retain different rounds of the same job.
    for jobs in lookup.values():
        for ident, job in jobs.items():
            if 'with-dan' not in job['states']:
                continue
            stamp = job.get('waitingSince', 0)
            if (ident, stamp) in CLOSED or any(other.get('lastWork', 0) > stamp or
                   ('with-dan' in other['states'] and other.get('waitingSince', 0) > stamp)
                   for peers in lookup.values() for other in [peers.get(ident, {})]
                   if other and other is not job):
                job['states'].remove('with-dan')
    requests = {}
    pending = []
    shared = []
    for item in macs['m2'].get('batch',[]):
        ident = item['id']
        titles[ident] = item['title']
        host = item['owner'] or item['placement']
        matching = [jobs[ident] for jobs in lookup.values() if ident in jobs]
        for job in matching:
            if 'with-dan' in job['states'] and job.get('waitingSince',0) <= item['queued_at']:
                job['states'].remove('with-dan')
        if any(j.get('phase') for j in matching):
            continue
        status = item['status']
        round_title = item['title'] + ' · Round ' + str(item['round'])
        if status=='completed':
            for job in matching:
                if 'with-dan' in job['states'] and job.get('lastWork',0)<=item['ended']:
                    job['states'].remove('with-dan')
        if status=='needs-dan' and item.get('question') and item.get('link'):
            # A later edit registration is more recent than this handoff.
            if not any(j.get('lastWork',0)>item['ended'] for j in matching):
                requests[ident] = dict(id=ident,title=round_title,question=item['question'],link=item['link'],waitingSince=item['ended'])
        if status not in ('queued','claimed'):
            continue
        # Dan paused DS-51 R2 on Nov 17; its unclaimed disabled registration
        # is saved work, not an actionable waiter. Preserve other rows and claims.
        if (ident == 'DS-51' and item['round'] == 2 and status == 'queued'
                and not item['enabled'] and not item.get('owner')):
            continue
        info = 'Waiting in production queue' if status=='queued' else 'Claimed by production worker'
        if not item['enabled']:
            info += ' · batch paused'
        if host not in lookup:
            shared.append(round_title+' · '+info)
            continue
        jobs = lookup[host]
        if ident not in jobs:
            jobs[ident] = dict(id=ident, title=item['title'], states=[], held=0,tickets=0,occupies=False,auxiliary=False)
            macs[host].setdefault('jobs',[]).append(jobs[ident])
        jobs[ident].update(title=round_title,batchStage=info)
    for h,jobs in lookup.items():
        for j in jobs.values():
            if j['title']==j['id']:
                j['title']=titles.get(j['id']) or 'Project name needs checking'
            if 'with-dan' in j['states'] and j['id'] not in requests:
                if j.get('question') and j.get('link'):
                    requests[j['id']] = j
                else:
                    pending.append(j['title']+' ('+h.upper()+')')
    assigned = {ident for jobs in lookup.values() for ident,j in jobs.items() if j.get('batchStage') or j['occupies'] or j.get('phase')}
    for h,jobs in lookup.items():
        for ident,j in jobs.items():
            if not j.get('phase'):continue
            if any(peer.get(ident,{}).get('occupies') or peer.get(ident,{}).get('phase')
                   for key,peer in lookup.items() if key!=h):
                macs[h]['issues'].append('Conflicting ownership across Macs')
                j['phase']='unknown'
            if hosts[h].get('error') or hosts[h].get('age',0)>120 or macs[h].get('issues'):
                j['phase']='unknown'
            requests.pop(ident,None)
            if j['phase'] in ('returning','paused','granted','unknown'):
                status={'returning':'Next to resume','paused':'Paused with progress saved, waiting to resume',
                        'granted':'Slot returned, waiting for first step','unknown':'Status unconfirmed'}[j['phase']]
                shared.append(j['title']+' · '+h.upper()+' · '+status)
    shared.extend(titles.get(ident) or 'Project name needs checking' for ident in route.get('line',[]) if ident not in assigned)
    return hosts,list(requests.values()),pending,shared,titles

# Exact handoffs retired by a newer decision or moved to publishing setup.
# Do not mask a later edit round or change an editor's registry.
REVIEW_DISPOSITIONS = {
    ('SL-36', 1796047805.716521): ('setup', 'Man Boobs Short 3',
        'Edit approved. Shorts 1 and 2 are scheduled; Short 3 needs only a publishing cover.',
        'http://127.0.0.1:9983/', 'Docs/SL36_SETUP_RECEIPT_20261130.md'),
    ('DS-50', 1795043031.895): ('setup', 'Why I Sleep At 63 Degrees',
        'Edit cleared. Only the publishing cover choice remains.',
        'http://127.0.0.1:9986/#ds50', 'Docs/FOUR_CONTENT_SETUP_RECEIPT_20261130.md'),
    ('DS-106', 1795043031.824639): ('held', 'The Best Protein Snack Costs $2 And Comes In A Can',
        'Held for audio repair. The current default is not to publish as-is.',
        'http://127.0.0.1:9814/', 'Docs/FOUR_CONTENT_SETUP_RECEIPT_20261130.md'),
    ('DS-51', 1795230740.119435): ('held', '3 Ways To Lose Fat Without Losing Muscle',
        'Publishing is held on the voice checks. Keep the hold unless you want to choose an audio alternative or approve as-is.',
        'http://127.0.0.1:9817/', 'Docs/FOUR_CONTENT_SETUP_RECEIPT_20261130.md'),
    ('RO-09', 1796000887.359924): ('held', 'Pushup Masterclass: 6 Levels From Beginner To Advanced',
        'The silent draft was rejected. Needs spoken narration or filmed A-roll before editing resumes.',
        None, 'Handoffs/video-editing/jobs.json: RO-09 blocked'),
}

def classify_reviews(hosts, requests, catalog, pending=None):
    """Apply display-only dispositions to exact old handoffs from either Mac."""
    edit, setup, held = [], [], []
    sections = {'setup': setup, 'held': held}
    for row in requests:
        ident = row['id']
        key = (ident, row.get('waitingSince'))
        disposition = REVIEW_DISPOSITIONS.get(key)
        if key in CLOSED:
            for host in hosts.values():
                for job in (host.get('data') or {}).get('jobs', []):
                    if ((job['id'], job.get('waitingSince')) == key
                            and 'with-dan' in job['states']):
                        job['states'].remove('with-dan')
            continue
        record = catalog.get(ident, {})
        if disposition:
            kind, title, message, link, _source = disposition
            card = dict(id=ident, title=title, question=message, link=link)
            sections[kind].append(card)
            for host in hosts.values():
                for job in (host.get('data') or {}).get('jobs', []):
                    if (job['id'] == ident and job.get('waitingSince') == row.get('waitingSince')
                            and 'with-dan' in job['states']):
                        job['states'].remove('with-dan')
            continue
        # The release and the catalog can write the same handoff a few seconds
        # apart. Use the catalog's specific page only on the same review server
        # and with matching handoff times; never substitute an earlier round.
        fields = review_fields(record.get('review_question'), record.get('review_url'))
        if fields and record.get('state') in ('draft_review', 'delivered'):
            reg_link = row.get('link') or ''
            stamp, ready = row.get('waitingSince'), record.get('review_ready_at')
            old, new = urlsplit(reg_link), urlsplit(fields['link'])
            same_handoff = (
                isinstance(stamp, (int, float)) and isinstance(ready, (int, float))
                and abs(stamp - ready) <= 10
                and (old.scheme, old.netloc) == (new.scheme, new.netloc)
            )
            same_url_generic = (reg_link == fields['link']
                and row.get('question', '').startswith('Ready for your review:'))
            if same_handoff or same_url_generic:
                row = {**row, **fields}
        if row.get('question', '').startswith('Ready for your review:'):
            if pending is not None:
                pending.append(row['title'])
            continue
        edit.append(row)
    return edit, setup, held
