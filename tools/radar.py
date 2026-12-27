"""arXiv Atom inbox. Standard library only. Never modifies curated entries."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
QUERY = 'cat:cs.RO AND (all:"robot-use" OR all:"robot use agents" OR all:"agentic manipulation" OR all:"robot harness" OR all:"agent-robot interface")'


def parse_feed(raw):
    root = ET.fromstring(raw)
    if root.tag != '{http://www.w3.org/2005/Atom}feed':
        raise ValueError('不是 Atom feed')
    result = {}
    for row in root.findall('{*}entry'):
        uid = row.findtext('{*}id', '').rsplit('/', 1)[-1]
        m = re.fullmatch(r'(\d{4}\.\d{4,5})(v\d+)', uid)
        if not m:
            raise ValueError('arXiv 返回异常条目 ' + uid)
        key, version = m.groups()
        title = ' '.join(row.findtext('{*}title', '').split())
        result[key] = (version, row.findtext('{*}updated', '')[:10], title)
    return result


def classify(rows, known):
    for key, (v, date, title) in rows.items():
        if key in known and int(v[1:]) <= int(known[key][1:]):
            continue
        label = '候选' if key not in known else known[key] + ' → ' + v
        yield f'- {date} · {label} · {title} <https://arxiv.org/abs/{key}{v}>'


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--limit', type=int, default=60, choices=range(1, 201), metavar='1..200')
    cli.add_argument('--query', default=QUERY)
    cli.add_argument('--versions', action='store_true', help='核对已收录论文的修订版')
    cli.add_argument('--feed', type=Path, help='读取本地 Atom XML，不访问网络')
    args = cli.parse_args()
    papers = json.loads((ROOT / 'data/papers.json').read_text('utf8'))
    known = {p['id']: p['version'] for p in papers}
    params = (dict(id_list=','.join(known), max_results=len(known)) if args.versions else
              dict(search_query=args.query, sortBy='submittedDate', sortOrder='descending', max_results=args.limit))
    url = 'https://export.arxiv.org/api/query?' + urlencode(params)
    if args.feed:
        raw = args.feed.read_bytes()
    else:
        req = Request(url, headers={'User-Agent': 'RUA-Atlas/1.0 (local reading list)'})
        with urlopen(req, timeout=60) as res:
            raw = res.read()
    rows = parse_feed(raw)
    if args.versions and known.keys() - rows.keys():
        raise ValueError('版本响应不完整，请稍后重试')
    lines = list(classify(rows, known))
    now = datetime.now(timezone.utc)
    folder = ROOT / 'inbox'
    folder.mkdir(exist_ok=True)
    path = folder / (now.strftime('%Y%m%dT%H%M%S%fZ') + '.txt')
    header = ['RUA Atlas / 人工初筛', str(args.feed or url),
              f'本次返回 {len(rows)} 篇，待核对 {len(lines)} 篇。日期为最后修订日。', '']
    path.write_text('\n'.join(header + lines) + '\n', 'utf8')
    print(f'{len(rows)} records, {len(lines)} candidates -> {path}')


if __name__ == '__main__':
    main()
