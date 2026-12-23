"""Pure fixtures for display reconciliation; no scheduler, network, or media access."""
import copy
import unittest

from desk_records import REVIEW_DISPOSITIONS, classify_reviews, reconcile


class ReviewDispositions(unittest.TestCase):
    def setUp(self):
        self.hosts = {host: {'data': {'jobs': []}} for host in ('m6', 'm2')}
        self.requests = []
        for (ident, stamp), (_kind, title, _, _, _) in REVIEW_DISPOSITIONS.items():
            row = dict(id=ident, title=title, waitingSince=stamp, question='Old ask',
                       link='http://127.0.0.1:9000/', states=['with-dan'], occupies=False)
            self.requests.append(row)
            self.hosts['m2']['data']['jobs'].append(copy.deepcopy(row))

    def test_exact_stale_rows_move_out_of_owner_review(self):
        edit, setup, held = classify_reviews(self.hosts, self.requests, {})
        self.assertEqual(edit, [])
        self.assertEqual({row['id'] for row in setup}, {'SL-36', 'DS-50'})
        self.assertEqual({row['id'] for row in held}, {'DS-106', 'DS-51', 'RO-09'})
        self.assertTrue(all('with-dan' not in row['states'] for row in self.hosts['m2']['data']['jobs']))

    def test_later_round_stays_open_and_worker_stays_active(self):
        new = dict(self.requests[0], waitingSince=self.requests[0]['waitingSince'] + 1)
        active = dict(new, states=['active'], occupies=True)
        self.hosts['m6']['data']['jobs'].append(active)
        self.assertEqual(classify_reviews(self.hosts, [new], {})[0], [new])
        self.assertTrue(active['occupies'])
        self.assertEqual(active['states'], ['active'])

    def test_batch_retains_timestamp_and_only_exact_old_review_is_classified(self):
        source = next(row for row in self.requests if row['id'] == 'DS-50')
        hosts = {'m6': {'data': {'jobs': []}}, 'm2': {'data': {'jobs': [], 'batch': [
            dict(source, owner=None, placement='m2', round=2, status='needs-dan',
                 queued_at=1, ended=source['waitingSince'])
        ]}}}
        original = copy.deepcopy(hosts)
        copy_hosts, requests, *_ = reconcile(hosts)
        self.assertEqual(requests[0]['waitingSince'], source['waitingSince'])
        self.assertEqual(classify_reviews(copy_hosts, requests, {})[1][0]['id'], 'DS-50')
        self.assertEqual(hosts, original)

    def test_closed_cross_mac_handoff_leaves_new_review_and_active_slot(self):
        old = dict(id='RA-18', waitingSince=1796097161.1249778,
                   states=['with-dan'], occupies=False)
        new = dict(old, waitingSince=old['waitingSince']+1, states=['with-dan'])
        active = dict(id='RA-18', states=['active'], occupies=True)
        self.hosts['m2']['data']['jobs'].append(old)
        self.hosts['m6']['data']['jobs'].append(active)
        self.assertEqual(classify_reviews(self.hosts, [old, new], {})[0], [new])
        self.assertEqual(old['states'], [])
        self.assertEqual(active['states'], ['active'])
        self.assertTrue(active['occupies'])

    def test_later_work_on_other_mac_supersedes_review(self):
        old = dict(id='DS-80', title='Cable crunches', waitingSince=10, lastWork=9,
                   question='Approve the crop?', link='http://127.0.0.1:9000/',
                   states=['with-dan'], occupies=False)
        self.hosts['m6']['data']['jobs'] = [old]
        self.hosts['m2']['data']['jobs'] = [dict(old, states=['active'], lastWork=12, occupies=True)]
        hosts, reviews, *_ = reconcile(self.hosts)
        self.assertEqual(reviews, [])
        self.assertEqual(hosts['m6']['data']['jobs'][0]['states'], [])

    def test_specific_subpage_requires_same_origin_and_handoff_time(self):
        row = dict(id='RA-17', waitingSince=1003, question='Approve the opening?',
                   link='http://127.0.0.1:10057/')
        record = dict(state='delivered', review_ready_at=1000,
                      review_url=row['link'] + 'full-review.html',
                      review_question='Approve the full cut?')
        result = classify_reviews(self.hosts, [row], {'RA-17': record})[0][0]
        self.assertEqual(result['question'], record['review_question'])
        self.assertEqual(result['link'], record['review_url'])
        record['review_ready_at'] = 989
        self.assertEqual(classify_reviews(self.hosts, [row], {'RA-17': record})[0], [row])
        record.update(review_ready_at=1000, review_url='http://127.0.0.1:10058/')
        self.assertEqual(classify_reviews(self.hosts, [row], {'RA-17': record})[0], [row])

    def test_generic_page_without_current_question_needs_editor_confirmation(self):
        row = dict(id='DS-80', title='Cable crunches', waitingSince=100,
                   question='Ready for your review: open the page and give your notes or approval.',
                   link='http://127.0.0.1:9000/')
        pending = []
        self.assertEqual(classify_reviews(self.hosts, [row], {}, pending)[0], [])
        self.assertEqual(pending, ['Cable crunches'])

    def test_prompt_update_requires_exact_review_url(self):
        row = dict(id='RA-18', question='Ready for your review: give notes.',
                   link='http://127.0.0.1:10062/')
        record = dict(state='draft_review', review_url=row['link'],
                      review_question='Approve the grip for animation?')
        self.assertEqual(classify_reviews(self.hosts, [row], {'RA-18': record})[0][0]['question'],
                         record['review_question'])
        record['review_url'] = 'http://127.0.0.1:10061/'
        self.assertEqual(classify_reviews(self.hosts, [row], {'RA-18': record})[0], [])


if __name__ == '__main__':
    unittest.main()
