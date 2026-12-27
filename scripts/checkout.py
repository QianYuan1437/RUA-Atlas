"""Read-only Git checkout of one upstream commit. Does not install or run upstream code."""
import argparse
import json
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parents[1]
pins = json.loads((root / 'data/upstream.json').read_text('utf8'))
cli = argparse.ArgumentParser(description=__doc__)
cli.add_argument('key', choices=pins)
args = cli.parse_args()
repo, sha = pins[args.key]
target = root / 'third_party' / args.key
target.mkdir(parents=True, exist_ok=False)


def git(*args):
    subprocess.run(['git', '-C', str(target), *args], check=True)


git('init')
git('remote', 'add', 'origin', 'https://github.com/' + repo + '.git')
git('fetch', '--depth=1', 'origin', sha)
git('checkout', '--detach', sha)
print(target)
