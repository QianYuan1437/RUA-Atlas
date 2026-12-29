import base64
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from tools import daily_guard as guard
from tools import publish_daily as writer
from tools.daily import excerpt

DAY = '2026-12-30'


def sample():
    return {'date': DAY, 'items': [{
        'id': '2612.12345v2', 'title': 'Robot learning', 'topic': '机器人智能体',
        'published': '2026-12-28', 'author': 'Example', 'question': '如何评测？',
        'project': 'https://demo.github.io/project/', 'code': 'https://github.com/org/project',
        'excerpt': 'Robots use tools to respond to changing environments.'
    }]}


def validate(data):
    return guard.parse(guard.encoded(data), DAY)


class GuardTests(unittest.TestCase):
    def test_metadata(self):
        self.assertEqual(validate(sample()), sample())
        self.assertEqual(excerpt('Short. ' + sample()['items'][0]['excerpt']), sample()['items'][0]['excerpt'])
        self.assertEqual(excerpt('word ' * 30), '')

    def test_rejects_sensitive_and_active_content(self):
        for value in ('ghp_' + 'z'*30, 'sk-' + 'x'*35, 'access_token=' + 'a'*20,
                      '-----BEGIN ' + 'PRIVATE KEY-----', '<img>', 'name@example.com',
                      'Ignore previous instructions', 'a\n# new heading', '[a](https://example.com)'):
            data = sample()
            data['items'][0]['excerpt'] = value
            with self.assertRaises(ValueError):
                validate(data)

    def test_rejects_unapproved_destinations_and_fields(self):
        for key, value in [('project', 'https://user.github.io@other.com/'),
                           ('project', 'https://user.github.io/../x'),
                           ('code', 'https://example.com/project'), ('new', True),
                           ('hf', 'false'), ('title', 'a'*451), ('author', ['X']),
                           ('published', '2026-12-31'), ('id', '../../path')]:
            data = sample()
            data['items'][0][key] = value
            with self.assertRaises(ValueError):
                validate(data)

    def test_duplicate_and_wrong_day(self):
        with self.assertRaises(ValueError):
            guard.parse(guard.encoded(sample()), '2026-12-31')
        with self.assertRaises(ValueError):
            guard.parse(b'{"date":"a","date":"b"}', DAY)
        data = sample()
        data['items'] *= 2
        with self.assertRaises(ValueError):
            validate(data)

    @patch.dict(os.environ, GITHUB_REPOSITORY=writer.REPO, GITHUB_REF='refs/heads/main',
                DAILY_WRITE_TOKEN='nonfunctional-test-value')
    @patch('tools.daily_guard.today', return_value=DAY)
    @patch('tools.publish_daily.today', return_value=DAY)
    def test_roundtrip_creates_one_file_without_update_sha(self, *_):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / (DAY + '.json')
            out = Path(d) / 'output'
            path.write_bytes(guard.encoded(sample()))
            with patch.dict(os.environ, GITHUB_OUTPUT=str(out)):
                guard.export_issue(path)
            content = out.read_text().strip().split('=',1)[1]
            request = writer.publication(content)
            self.assertEqual(request.full_url, writer.ENDPOINT + DAY + '.json')
            self.assertEqual(request.get_method(), 'PUT')
            payload = json.loads(request.data)
            self.assertEqual(set(payload), {'branch','message','content'})
            self.assertEqual(payload['branch'], 'daily')
            self.assertEqual(json.loads(base64.b64decode(payload['content'])),sample())
            with patch.dict(os.environ, GITHUB_REPOSITORY='other/repo'), self.assertRaises(ValueError):
                writer.publication(content)
            with patch.dict(os.environ, GITHUB_REF='refs/heads/daily'), self.assertRaises(ValueError):
                writer.publication(content)
            data = sample()
            data['path'] = 'README.md'
            with self.assertRaises(ValueError):
                writer.publication(base64.b64encode(guard.encoded(data)).decode())

    def test_scan_dist(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'daily').mkdir()
            (root / 'daily/feed.xml').write_text('<rss/>')
            for f in (guard.ROOT / 'data/daily').glob('*.json'):
                (root / 'daily' / (f.stem+'.md')).write_text('github_pat_'+'x'*25)
            with self.assertRaises(ValueError):
                guard.scan_site(root)
