import unittest
from tools import protocol, radar


class Experiments(unittest.TestCase):
    def test_full(self):
        x = protocol.episodes({'env':dict(suite=list(protocol.SCORES), task_id='0-9', trial_id='0-49')})
        self.assertEqual(len(x), 2000)
        self.assertAlmostEqual(protocol.weighted({k:500 for k in protocol.SCORES},protocol.SCORES),74.65)

    def test_subset(self):
        counts = dict(zip(protocol.SCORES, [80,80,80,160]))
        self.assertAlmostEqual(protocol.weighted(counts,protocol.SCORES),69.96)

    def test_duplicate(self):
        r = dict(suite=['libero_10'], task_id=[0], trial_id=[1])
        with self.assertRaises(ValueError):
            protocol.episodes({'env':[r,r]})

    def test_group(self):
        self.assertEqual(protocol.mixed_group(0),0)
        self.assertEqual(protocol.mixed_group(1),0)
        self.assertAlmostEqual(protocol.mixed_group(.2),protocol.mixed_group(.8))

    def test_versions(self):
        raw = b'<feed xmlns="http://www.w3.org/2005/Atom"><entry><id>http://arxiv.org/abs/2612.06021v3</id><title>Test</title></entry></feed>'
        rows = radar.parse_feed(raw)
        for version, n in [('v2',1),('v3',0),('v10',0)]:
            self.assertEqual(len(list(radar.classify(rows,{'2612.06021':version}))),n)
        self.assertEqual(len(list(radar.classify(rows,{}))),1)

    def test_non_feed(self):
        with self.assertRaises(ValueError):
            radar.parse_feed(b'<html/>')
