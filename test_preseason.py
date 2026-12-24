import unittest,json,datetime
from prepare import zero_report
from season import ROSTER,CONFIG,require_live,ROOT
class PreseasonTests(unittest.TestCase):
    def setUp(self):self.data=zero_report('2026-12-24T07:20:00+00:00')
    def test_zero_scores(self):
        d=self.data
        self.assertEqual(len(d['all_teams']),len(ROSTER))
        self.assertEqual(len({t['team'] for t in d['all_teams']}),len(ROSTER))
        for t in d['all_teams']:
            self.assertEqual((t['wins'],t['losses'],t['score'],t['opponent_quality']),(0,0,0,.5))
            self.assertIsNone(t['rank']);self.assertIsNone(t['combined_rank'])
            self.assertFalse(t['games'])
        self.assertEqual(d['games_count'],0);self.assertEqual(d['prior_weight'],0)
        self.assertEqual(d['rank_history']['current']['fbs'],{});self.assertEqual(d['rank_history']['current']['fcs'],{})
    def test_no_prior_results(self):
        self.assertEqual(len((ROOT/'games_2027.csv').read_text().splitlines()),1)
        self.assertEqual(self.data['season'],2027)
    def test_unranked_conferences_and_pending_postseason(self):
        for c in self.data['conference_comparison']:
            self.assertIsNone(c['rank']);self.assertEqual(c['wins']+c['losses'],0)
            if not c['independent']:self.assertEqual(c['network_score'],50)
        self.assertEqual(self.data['playoffs']['fbs']['mode'],'pending')
        self.assertEqual(self.data['playoffs']['fcs']['field'],[])
        self.assertEqual(self.data['bowls']['games'],[])
    def test_gate(self):
        if not CONFIG['membership_confirmed']:
            with self.assertRaises(ValueError):require_live(datetime.datetime.now(datetime.timezone.utc))
if __name__=='__main__':unittest.main()
