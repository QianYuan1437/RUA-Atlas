"""Count and compare unique LIBERO initial states without installing a simulator."""
import argparse
import base64
from urllib.error import URLError
from collections import Counter
from itertools import product
import json
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
SCORES = dict(libero_spatial=86.0, libero_object=95.4, libero_goal=66.0, libero_10=51.2)


def values(x):
    if isinstance(x, list):
        return x
    if isinstance(x, int):
        return [x]
    a, b = map(int, x.split('-'))
    if a > b:
        raise ValueError(x)
    return range(a, b+1)


def episodes(cfg):
    rows = cfg['env']
    seen = set()
    for row in rows if isinstance(rows, list) else [rows]:
        for key in product(row['suite'], values(row['task_id']), values(row['trial_id'])):
            if key in seen:
                raise ValueError(f'duplicate {key}')
            seen.add(key)
    return seen


def weighted(counts, scores):
    if not counts or any(v <= 0 for v in counts.values()):
        raise ValueError('empty or invalid suite')
    return sum(n * scores[s] for s, n in counts.items()) / sum(counts.values())


def mixed_group(p, n=8):
    if not 0 <= p <= 1 or n < 1:
        raise ValueError('invalid probability or group size')
    return 1 - p**n - (1-p)**n


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--configs', type=Path, help='local turborua/envs/libero/configs directory')
    args = cli.parse_args()
    repo, sha = json.loads((ROOT / 'data/upstream.json').read_text('utf8'))['turbo']
    base = f'https://raw.githubusercontent.com/{repo}/{sha}/turborua/envs/libero/configs/'
    ids = []
    for name in ['subset_400.json', 'libero_all.json']:
        if args.configs:
            data = (args.configs / name).read_bytes()
        else:
            try:
                with urlopen(base + name, timeout=30) as res:
                    data = res.read()
            except URLError:
                endpoint = f'https://api.github.com/repos/{repo}/contents/turborua/envs/libero/configs/{name}?ref={sha}'
                with urlopen(endpoint, timeout=30) as res:
                    data = base64.b64decode(json.load(res)['content'])
        trials = episodes(json.loads(data))
        ids.append(trials)
        counts = Counter(s for s, _, _ in trials)
        print(name, len(trials), {s:counts[s] for s in SCORES})
        print(f'  Table 1 RL, reweighted only (not measured): {weighted(counts,SCORES):.2f}%')
    print('Subset contained in full:', ids[0] <= ids[1])
    for p in (0.01, 0.2, 0.5):
        print(f'p={p:.0%} -> mixed group of eight: {mixed_group(p):.2%}')


if __name__ == '__main__':
    main()
