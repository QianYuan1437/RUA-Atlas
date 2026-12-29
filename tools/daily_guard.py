"""Fail closed on unsafe issues. Never log fields from a paper or credentials."""
import argparse
import base64
from datetime import date, datetime, timedelta, timezone
import json
import os
from pathlib import Path
import re
import subprocess
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
MAX_BYTES = 48 * 1024
DAY = re.compile(r'[0-9]{4}-[0-9]{2}-[0-9]{2}')
SENSITIVE = re.compile(
    r'github_pat_[\w-]{15,}|gh[pousr]_[A-Za-z0-9]{20,}|sk-[a-z0-9_-]{20,}|'
    r'hf_[a-z0-9]{16,}|AIza[\w-]{30,}|(?:AKIA|ASIA)[A-Z0-9]{16}|'
    r'-----BEGIN [A-Z ]*PRIVATE KEY-----|xox[baprs]-[\w-]{10,}|'
    r'eyJ[\w-]{8,}\.[\w-]{10,}\.[\w-]{8,}|'
    r'(?:authorization\s*[:=]\s*|(?:bearer|basic)\s+)[\w.+/=-]{12,}|'
    r'(?:api[_-]?key|password|client[_-]?secret|access[_-]?token|private[_-]?key|'
    r'github[_-]?token|secret[_-]?key)["\x27 ]{0,4}\s*[:=]\s*["\x27]?[\w/+.-]{6,}|'
    r'https?://[^/\s<>]{1,150}@|[A-Z]:[\\/]Users[\\/]|/(?:home|Users)/[\w.-]+/',
    re.I | re.ASCII)
UNSAFE = re.compile(r'[\x00-\x1f\x7f-\x9f<>\u200b-\u200f\u202a-\u202e\u2066-\u2069\ufeff]|'
                    r'://|www\.|\b(?:javascript|file|mailto):|\bdata:[a-z]+/|[\w.+-]+@[\w.-]+\.\w+', re.I)
LABEL = r'[a-zA-Z0-9][a-zA-Z0-9-]{0,38}'
CODE = re.compile(r'https://github\.com/' + LABEL + r'/[a-zA-Z0-9_.-]{1,100}/?')
PROJECT = re.compile(r'https://' + LABEL + r'\.github\.io(?:/[a-zA-Z0-9_.-]{1,100})*/?')
LEGACY = 'https://blog.yanghai.xyz/RoboNCAP-Project/'
META = {'id', 'title', 'published', 'author', 'topic', 'question'}
DETAIL = {'heading', 'body'}
LIMITS = dict(excerpt=360, headline=120, intro=600, title=450, author=140, topic=40, heading=130,
              body=800, question=360)


def today():
    return datetime.now(timezone(timedelta(hours=8))).date().isoformat()


def require(ok):
    if not ok:
        raise ValueError('Daily publication policy rejected input')


def check_public(value):
    normalized = unicodedata.normalize('NFKC', value)
    require(not SENSITIVE.search(normalized))


def unique(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs))
    return result


def text_fields(row):
    for k, v in row.items():
        if k in LIMITS:
            require(type(v) is str and 0 < len(v.strip()) <= len(v) <= LIMITS[k])
            norm = unicodedata.normalize('NFKC', v)
            check_public(norm)
            require(not UNSAFE.search(norm))
            require(not re.search(r'ignore (?:all |any )?(?:prior|previous) instructions|'
                                  r'忽略(?:上述|之前|此前|以上)(?:所有)?指令', norm, re.I))


def parse(raw, day):
    require(len(raw) <= MAX_BYTES and DAY.fullmatch(day))
    stamp = date.fromisoformat(day)
    issue = json.loads(raw.decode('utf-8'), object_pairs_hook=unique)
    require(type(issue) is dict and issue.get('date') == day)
    enriched = 'headline' in issue
    require(not enriched or day == '2026-12-29')
    expected = {'date', 'items'} | ({'headline', 'intro'} if enriched else set())
    require(set(issue) == expected)
    text_fields(issue)
    rows = issue['items']
    require(type(rows) is list and 1 <= len(rows) <= 5)
    seen = set()
    for row in rows:
        required = META | (DETAIL if enriched else set())
        require(type(row) is dict and required <= set(row) <= required | {'hf', 'code', 'project', 'excerpt'})
        require(type(row.get('hf', False)) is bool)
        require(type(row['id']) is str and re.fullmatch(r'[0-9]{4}\.[0-9]{4,5}v[1-9][0-9]{0,3}', row['id']))
        key = row['id'].partition('v')[0]
        require(key not in seen)
        seen.add(key)
        require(type(row['published']) is str and DAY.fullmatch(row['published']))
        require(0 <= (stamp - date.fromisoformat(row['published'])).days <= 7)
        text_fields(row)
        for k, pattern in [('code', CODE), ('project', PROJECT)]:
            if k not in row:
                continue
            v = row[k]
            require(type(v) is str and len(v) <= 280)
            check_public(v)
            old = day == '2026-12-29' and key == '2612.44596' and k == 'project' and v == LEGACY
            require((old or pattern.fullmatch(v)) and not {'.','..'}.intersection(v.split('/')))
    return issue


def encoded(issue):
    return (json.dumps(issue, ensure_ascii=False, indent=2, allow_nan=False) + '\n').encode()


def import_archive(folder):
    # Read only regular blobs. Never check out a branch containing untrusted data.
    def git(*args):
        return subprocess.check_output(['git', *args], stderr=subprocess.DEVNULL)
    folder.mkdir(parents=True, exist_ok=True)
    tree = git('ls-tree', '-lz', 'refs/remotes/origin/daily')
    for entry in tree.split(b'\0'):
        if not entry:
            continue
        meta, _, filename = entry.partition(b'\t')
        mode, kind, oid, size = meta.split()
        name = filename.decode('ascii', 'ignore')
        if not filename.isascii() or not DAY.fullmatch(name[:-5]) or not name.endswith('.json'):
            continue
        if (ROOT / 'data/daily' / name).is_file() and folder.resolve() == (ROOT / 'data/daily').resolve():
            continue  # Reviewed seed issues take precedence.
        try:
            require(mode == b'100644' and kind == b'blob' and int(size) <= MAX_BYTES)
            require(name[:-5] <= today())
            data = parse(git('cat-file', 'blob', oid.decode()), name[:-5])
            (folder / name).write_bytes(encoded(data))
        except (ValueError, TypeError, RecursionError):
            # A bad issue must not prevent the independent weekly report from deploying.
            print('::warning::Rejected unsafe daily edition ' + name)


def scan_site(folder):
    for path in (ROOT / 'data/daily').glob('*.json'):
        parse(path.read_bytes(), path.stem)
        require((folder / 'daily' / (path.stem + '.md')).is_file())
    count = 0
    for f in folder.rglob('*'):
        require(not f.is_symlink())
        if f.is_file() and f.suffix.lower() in {'.html','.js','.mjs','.json','.xml','.md','.map','.txt','.css','.svg'}:
            check_public(f.read_text('utf-8'))
            count += 1
    require(count and (folder / 'daily/feed.xml').is_file())
    print('Checked', count, 'published files')


def export_issue(path):
    require(path.name == today() + '.json' and path.is_file() and not path.is_symlink())
    issue = parse(path.read_bytes(), today())
    require('headline' not in issue)
    raw = encoded(issue)
    require(len(raw) <= MAX_BYTES)
    with open(os.environ['GITHUB_OUTPUT'], 'a', encoding='ascii') as f:
        print('issue=' + base64.b64encode(raw).decode(), file=f)


if __name__ == '__main__':
    cli = argparse.ArgumentParser()
    cli.add_argument('operation', choices=['import','export','scan'])
    cli.add_argument('path', type=Path)
    args = cli.parse_args()
    try:
        {'import': import_archive, 'export': export_issue, 'scan': scan_site}[args.operation](args.path)
    except Exception:
        raise SystemExit('Daily checks failed. No untrusted contents logged.') from None
