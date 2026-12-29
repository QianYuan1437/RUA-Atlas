"""Collect public paper metadata. Never run code or render markup from feeds."""
import argparse
from datetime import date, datetime, timedelta, timezone
import json
from pathlib import Path
import re
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

if __package__:
    from .weekly import ROOT, REPO, fetch
else:
    from weekly import ROOT, REPO, fetch

CST = timezone(timedelta(hours=8))
HF = 'https://huggingface.co/api/daily_papers'
TOPICS = [
    ('安全与评测', r'\b(?:safety|safe |risk|brak\w*|collision\w*|control barrier|benchmark\w*)', '评测是否把任务完成、碰撞和中断后的恢复分开统计？'),
    ('机器人智能体', r'robot[- ]use|\b\w*rua\b|agentic|robot agents?|tool use', '把外部感知和动作工具拿掉后，模型还能完成哪几步？'),
    ('人形与运动控制', r'humanoid|locomotion|loco.manipulation|whole.body|motion tracking|legged|quadruped', '训练和评测用了哪些机器人？重点看跨地形、未见动作和实机测试。'),
    ('多机协作', r'multi.robot|multi.agent|swarm|collaborative robot', '共享哪些观测？通信延迟或队友变化时是否还能协作？'),
    ('灵巧操作', r'dexter|tactile|grasp|bimanual|in.hand|manipulat|contact.rich', '成功的标准是抓住、放稳还是整段完成？留意新物体上的测试。'),
    ('VLA 与世界模型', r'\bvla[s]?\b|vision.language.action|world (?:action )?model|embodied|robot polic', '比较训练数据、动作频率和未见任务，哪些条件在基线之间保持一致？'),
    ('导航与感知', r'navigation|\bslam\b|odometry|path planning|robot perception', '地图和定位信息来自哪里？换到陌生环境时是否需要重新建图？'),
    ('控制与规划', r'control|trajectory|planning|sim.to.real|reinforcement learning|imitation learning', '控制周期是多少？约束、扰动和计算时间如何影响实际执行？'),
]


def topic(title):
    return next((name for name, pat, _ in TOPICS if re.search(pat, title, re.I)), None)


def links(text):
    out = {}
    for url in re.findall(r'https://[^\s<>|"{}\\]+', text):
        url = url.rstrip('.,;:)]')
        try:
            host = urlsplit(url).netloc.lower()
        except ValueError:
            continue
        if host == 'github.com' and re.fullmatch(r'https://github.com/[\w.-]+/[\w.-]+/?', url):
            out.setdefault('code', url)
        elif host.endswith('.github.io') and re.fullmatch(r'https://[\w.-]+\.github\.io[/\w.-]*', url):
            out.setdefault('project', url)
    return out


def excerpt(summary):
    # Short quoted context only. Keep the full paper linked, not embedded.
    normalized = ' '.join(summary.split())
    for sentence in re.split(r'(?<=[.!?]) +', normalized):
        if 8 <= len(sentence.split()) <= 24 and len(sentence) <= 350 and not re.search(r'[<>]|://', sentence):
            return sentence
    return ''


def papers(raw):
    for entry in ET.fromstring(raw).findall('{*}entry'):
        def field(key):
            return ' '.join(entry.findtext('{*}' + key, '').split())
        uid = field('id').split('/')[-1]
        name = topic(field('title'))
        if not name or not re.fullmatch(r'\d{4}\.\d{4,5}v\d+', uid):
            continue
        quote = excerpt(field('summary'))
        row = dict(id=uid, title=field('title'), published=field('published')[:10],
                   author=field('author/{*}name'), topic=name,
                   **links(field('comment') + ' ' + field('summary')))
        if quote:
            row['excerpt'] = quote
        yield row


def shortlist(rows, hf, seen, today, limit=5):
    candidates = {}
    for row in rows:
        key = row['id'].split('v')[0]
        age = (today - date.fromisoformat(row['published'])).days
        if key in seen or not 0 <= age <= 7 or not row['author']:
            continue
        if key in hf:
            row = {**links(hf[key]), **row, 'hf': True}
        score = (5 * bool(row.get('hf')) + 3 * ('code' in row)
                 + 2 * ('project' in row) + 2 * (row['topic'] in ('机器人智能体', '人形与运动控制'))
                 - 4 * age)
        candidates[key] = score, row
    ordered = [r for _, r in sorted(candidates.values(), key=lambda x: -x[0])]
    selected = []
    for item in ordered:
        if not any(x['topic'] == item['topic'] for x in selected):
            selected.append(item)
    return (selected + [r for r in ordered if r not in selected])[:limit]


def collect(day, archive):
    seen = {p['id'].split('v')[0] for folder in (ROOT / 'data/daily', archive)
            for f in folder.glob('????-??-??.json') if f.stem != str(day)
            for p in json.loads(f.read_text('utf-8'))['items']}
    raw = fetch(search_query='cat:cs.RO', sortBy='submittedDate', sortOrder='descending', max_results=300)
    hf = {}
    try:
        with urlopen(Request(HF, headers={'User-Agent': f'RUA-Atlas/1.0 ({REPO})'}), timeout=20) as response:
            for entry in json.load(response):
                p = entry['paper']
                hf[p['id']] = f"{p.get('githubRepo')} {p.get('projectPage')}"
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print('::warning::Hugging Face unavailable:', type(exc).__name__)
    items = shortlist(papers(raw), hf, seen, day)
    if not items:
        return None
    questions = {name: q for name, _, q in TOPICS}
    for row in items:
        row['question'] = questions[row['topic']]
    return {'date': str(day), 'items': items}


if __name__ == '__main__':
    cli = argparse.ArgumentParser()
    cli.add_argument('--archive', type=Path, required=True)
    args = cli.parse_args()
    day = datetime.now(CST).date()
    args.archive.mkdir(parents=True, exist_ok=True)
    filename = f'{day}.json'
    dst = args.archive / filename
    if dst.exists() or (ROOT / 'data/daily' / filename).exists():
        print('Already archived:', day)
    else:
        try:
            issue = collect(day, args.archive)
        except Exception:
            raise SystemExit('Public metadata unavailable or invalid. No issue written.') from None
        if issue is None:
            print('No new matching papers. Keep the previous edition.')
            raise SystemExit(0)
        dst.write_text(json.dumps(issue, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(day, len(issue['items']), 'papers')
