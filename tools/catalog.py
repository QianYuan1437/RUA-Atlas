"""Generate the linked reading list and versioned BibTeX from data/papers.json."""
import argparse
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'docs'
TOPICS = ['起点','接口与代码','技能与控制','训练','实时系统','记忆与适应','评测']


def build():
    papers = json.loads((ROOT/'data/papers.json').read_text('utf8'))
    lines = ['# 论文与项目索引', '',
             f'收录 {len(papers)} 篇，按问题分组，组内新到旧。日期为 arXiv 首次提交日，链接锁定查阅版本。项目入口包括代码仓库和作者主页。每条末尾的问题是阅读建议。', '',
             '先读 [三篇专题的比较](../guide/compare.md)，或看[筛选与核对范围](method.md)。', '']
    bib = []
    ids = set()
    for p in papers:
        ident, ver = p['id'],p['version']
        if not re.fullmatch(r'\d{4}\.\d{4,5}',ident) or not re.fullmatch('v[1-9][0-9]*',ver) or ident in ids:
            raise ValueError(ident)
        ids.add(ident)
        if p['project'] and urlsplit(p['project']).scheme != 'https':
            raise ValueError(p['project'])
        url = f'https://arxiv.org/abs/{ident}{ver}'
        title = p['title'].replace('η',r'\eta').replace('&',r'\&')
        bib.append('@misc{arxiv' + ident.replace('.', '') + ',\n'
                   '  title = {{' + title + '}},\n'
                   '  author = {' + ' and '.join(p['authors']) + '},\n'
                   '  year = {' + p['published'][:4] + '},\n'
                   '  archivePrefix = {arXiv},\n'
                   '  eprint = {' + ident + ver + '},\n'
                   '  url = {' + url + '}\n}')
    for topic in dict.fromkeys(TOPICS + [p['topic'] for p in papers]):
        group = sorted([p for p in papers if p['topic']==topic],key=lambda p:(p['published'],p['id']),reverse=True)
        if not group:
            continue
        lines.extend([f'## {topic} · {len(group)}', ''])
        for p in group:
            url = 'https://arxiv.org/abs/'+p['id']+p['version']
            links = f"[{p['id']}{p['version']}]({url})"
            if p['project']:
                links += f" · [项目]({p['project']})"
            lines.extend([f"### {p['name']}",'',f"{p['published']} · {links} · {p['authors'][0]}" + (' 等' if len(p['authors'])>1 else ''),'',
                          f"**{p['title']}**",'',p['note']+' '+p['question'],''])
    return {DOC/'reference/papers.md':'\n'.join(lines),ROOT/'data/papers.bib':'\n\n'.join(bib)+'\n'}


def check():
    pins = json.loads((ROOT/'data/upstream.json').read_text('utf8'))
    for source in [ROOT/'README.md', *DOC.rglob('*.md')]:
        if '.vitepress' in source.parts:
            continue
        for link in re.findall(r'\]\(([^)]+)\)',source.read_text('utf8')):
            if not link.startswith(('https:', '#')) and not (source.parent / link.split('#')[0]).is_file():
                raise ValueError(f'{source} -> {link}')
            for repo, sha in pins.values():
                if f'/{repo}/blob/' in link and f'/blob/{sha}/' not in link:
                    raise ValueError(link)


if __name__ == '__main__':
    cli = argparse.ArgumentParser()
    cli.add_argument('--check',action='store_true')
    args = cli.parse_args()
    for path, content in build().items():
        if args.check:
            if path.read_text('utf8') != content:
                raise ValueError(f'{path} needs regeneration')
        else:
            path.write_text(content,'utf8')
    if args.check:
        check()
    print('Catalog OK')
