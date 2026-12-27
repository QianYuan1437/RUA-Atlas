"""Create a public reading queue, never executing or embedding remote markup."""
import argparse
from datetime import date, datetime, timedelta, timezone
import json
from pathlib import Path
import re
import time
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

if __package__:
    from .radar import ROOT, QUERY, parse_feed
else:
    from radar import ROOT, QUERY, parse_feed

SEARCH = QUERY[:-1] + ' OR all:"robot use agent" OR all:"agentic robotics" OR all:"robot-use agents")'
TOPIC = re.compile(r'robot[- ]use agents?\b|agentic (?:manipulation|robotics?)\b|agent.robot interface|\b\w*rua\b|robot harness', re.I)
REPO = 'https://github.com/QianYuan1437/RUA-Atlas'


def fetch(**params):
    req = Request('https://export.arxiv.org/api/query?' + urlencode(params),
                  headers={'User-Agent': f'RUA-Atlas/1.0 ({REPO})'})
    for delay in (0, 8, 25, 60):
        if delay:
            time.sleep(delay)
        try:
            with urlopen(req, timeout=60) as stream:
                raw = stream.read()
            if not parse_feed(raw):
                raise ValueError('Empty arXiv response')
            return raw
        except (URLError, TimeoutError, ValueError, ET.ParseError):
            if delay == 60:
                raise


def select(raw, known, first, today):
    result = {}
    entries = parse_feed(raw)
    for row in ET.fromstring(raw).findall('{*}entry'):
        key, ver = row.findtext('{*}id').rsplit('/', 1)[-1].split('v')
        published = date.fromisoformat(row.findtext('{*}published')[:10])
        if key in known or not first <= published <= today:
            continue
        title = entries[key][2]
        abstract = ' '.join(row.findtext('{*}summary', '').split())
        if not TOPIC.search(title + ' ' + abstract):
            continue
        if key not in result or int(ver) > int(result[key]['version'][1:]):
            result[key] = dict(id=key, version='v'+ver, title=title, date=str(published),
                               title_match=bool(TOPIC.search(title)))
    return sorted(result.values(), key=lambda p:(p['date'],p['id']), reverse=True)


def revisions(raw, known):
    entries = parse_feed(raw)
    if known.keys() - entries.keys():
        raise ValueError('Incomplete version check. Keeping last published report.')
    results = []
    for key, previous in known.items():
        version, updated, title = entries[key]
        if int(version[1:]) > int(previous[1:]):
            results.append(dict(id=key, version=version, title=title,
                                previous=previous, date=date.fromisoformat(updated).isoformat()))
    return sorted(results, key=lambda p:p['date'], reverse=True)


def plain(text):
    # Use character entities for Markdown, Vue, and HTML metacharacters.
    return ''.join(c if c.isalnum() or c in ' .,:-' else f'&#{ord(c)};' for c in text)


def render(report):
    rows = report['candidates']
    versions = report['revisions']
    lines = ['# 研究追踪', '',
             f"**{report['first']} 至 {report['date']} · UTC**　新论文候选 {len(rows)} 篇，"
             f"已收录论文待核修订 {len(versions)} 篇。", '',
             '每周一北京时间 08:23 计划更新。按首次提交日筛近 14 天，前后两期有重叠。'
             '标题命中优先，摘要命中供扩展阅读。条目自动筛选，尚未人工评价。', '',
             f'[历次报告]({REPO}/commits/radar/) · [结构化数据]({REPO}/blob/radar/report.json) · '
             f'[运行记录]({REPO}/actions/workflows/radar.yml)', '']
    groups = [('已收录论文的新版本', versions),
              ('标题命中', [p for p in rows if p['title_match']]),
              ('摘要命中', [p for p in rows if not p['title_match']])]
    for name, papers in groups:
        lines.extend([f'## {name} · {len(papers)}', ''])
        if not papers:
            lines.extend(['本期没有符合条件的条目。',''])
        for p in papers:
            uid = p['id'] + p['version']
            label = p.get('previous','')
            if label:
                label += ' → '
            lines.append(f"- {p['date']} · [{label}{uid}](https://arxiv.org/abs/{uid})　{plain(p['title'])}")
        lines.append('')
    lines += ['## 检索范围', '',
              f"本期检查 arXiv cs.RO 关键词检索中最近的 {report['checked']} 条结果（上限 150），"
              f"并逐个核对文献库的 {report['known']} 个 ID。修订版按最后更新日排列，不限 14 天。"
              '检索可能遗漏未使用这些关键词的研究。', '',
              f'[筛选代码]({REPO}/blob/main/tools/weekly.py) · [人工整理文献库]({REPO}/blob/main/docs/reference/papers.md)', '']
    return '\n'.join(lines)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--output', type=Path, default=ROOT/'inbox/weekly')
    args = cli.parse_args()
    today = datetime.now(timezone.utc).date()
    first = today - timedelta(days=13)
    papers = json.loads((ROOT/'data/papers.json').read_text('utf8'))
    known = {p['id']:p['version'] for p in papers}
    raw = fetch(search_query=SEARCH, sortBy='submittedDate', sortOrder='descending', max_results=150)
    candidates = select(raw,known,first,today)
    time.sleep(4)
    updates = revisions(fetch(id_list=','.join(known),max_results=len(known)),known)
    report = dict(date=str(today),first=str(first),checked=len(parse_feed(raw)),known=len(known),
                  candidates=candidates,revisions=updates)
    args.output.mkdir(parents=True,exist_ok=True)
    (args.output/'README.md').write_text(render(report),'utf8')
    (args.output/'report.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n','utf8')
    print(f'{len(candidates)} candidates, {len(updates)} revisions across {len(known)} tracked IDs.')


if __name__ == '__main__':
    main()
