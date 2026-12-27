from datetime import date
import unittest
from tools import weekly

DAY = date(2026, 12, 24)
FEED = b"""<feed xmlns="http://www.w3.org/2005/Atom">
<entry><id>http://arxiv.org/abs/2612.06021v4</id><published>2026-12-24</published>
<updated>2026-12-25</updated><title>Robot-Use Agents</title></entry>
<entry><id>http://arxiv.org/abs/2612.41437v1</id><published>2026-12-24</published>
<updated>2026-12-24</updated><title>New system</title><summary>Agentic manipulation</summary></entry>
<entry><id>http://arxiv.org/abs/2612.38446v1</id><published>2026-12-24</published>
<updated>2026-12-24</updated><title>Robot use in surveys</title></entry></feed>"""


class Weekly(unittest.TestCase):
    def test_omit_known_and_irrelevant(self):
        rows = weekly.select(FEED, {'2612.06021':'v3'}, DAY, DAY)
        self.assertEqual([p['id'] for p in rows], ['2612.41437'])
        self.assertFalse(rows[0]['title_match'])

    def test_time_window(self):
        self.assertEqual(weekly.select(FEED, {}, date(2026,12,25),date(2026,12,26)), [])

    def test_version_and_completeness(self):
        self.assertEqual(weekly.revisions(FEED,{'2612.06021':'v3'})[0]['version'],'v4')
        with self.assertRaises(ValueError):
            weekly.revisions(FEED,{'2612.00001':'v1'})

    def test_no_active_markdown(self):
        text = weekly.plain('![image](javascript:x)<script>{{ x }}')
        for char in '<!{[(':
            self.assertNotIn(char,text)
