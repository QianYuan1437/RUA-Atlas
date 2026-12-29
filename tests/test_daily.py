import unittest
from datetime import date
from unittest.mock import patch
from pathlib import Path
from tools.daily import collect, links, papers, shortlist, topic


class Daily(unittest.TestCase):
    def test_metadata(self):
        raw = b"""<feed xmlns="http://www.w3.org/2005/Atom"><entry>
          <id>http://arxiv.org/abs/2612.11111v2</id>
          <title>Robot-use agents on hardware</title>
          <author><name>Test</name></author><published>2026-12-26T12:00:00Z</published>
          <summary>https://demo.github.io/test/ https://github.com/org/code.</summary>
          </entry></feed>"""
        p, = papers(raw)
        self.assertEqual(p['code'], 'https://github.com/org/code')
        self.assertEqual(p['project'], 'https://demo.github.io/test/')
        self.assertEqual(p['published'], '2026-12-26')
        self.assertEqual(p['topic'], '机器人智能体')
        self.assertEqual(links('https://github.com.evil.net/x/y https://x.github.io@evil.com'), {})
        self.assertIsNone(topic('On the meaning of language'))

    def test_select(self):
        def row(n, name='A', day='2026-12-28'):
            return dict(id='2612.0000'+str(n)+'v2', topic=name, published=day, author='X')
        result = shortlist([row(1),row(1),row(2),row(3,'B'),row(4,'C','2026-12-20'),
                            row(5),row(6,'D','2026-12-30')],
                           {'2612.00002':'https://github.com/org/repo'},
                           {'2612.00005'}, date(2026,12,29))
        self.assertEqual([x['id'] for x in result], [row(i)['id'] for i in (2,3,1)])
        self.assertTrue(result[0]['hf'])

    @patch('builtins.print')
    def test_empty_day(self, log):
        with patch('tools.daily.fetch',return_value=b'<feed/>'), patch('tools.daily.urlopen', side_effect=TimeoutError):
            self.assertIsNone(collect(date(2026,12,30),Path('data/daily')))
            log.assert_called_once()
