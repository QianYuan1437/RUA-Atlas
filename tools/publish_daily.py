"""Create one validated, new issue. No update, force push, or caller-chosen path."""
import base64
import json
import os
from urllib.request import build_opener, HTTPRedirectHandler, Request

if __package__:
    from .daily_guard import encoded, parse, require, today
else:
    from daily_guard import encoded, parse, require, today

REPO = 'QianYuan1437/RUA-Atlas'
ENDPOINT = 'https://api.github.com/repos/' + REPO + '/contents/'


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def publication(content):
    require(os.environ.get('GITHUB_REPOSITORY') == REPO and
            os.environ.get('GITHUB_REF') == 'refs/heads/main')
    require(len(content) <= 65536)
    day = today()
    # The destination and date are determined independently of the payload.
    issue = parse(base64.b64decode(content, validate=True), day)
    require('headline' not in issue)
    # The Contents API requires a blob SHA for updates. Omitting it is create-only.
    payload = {'branch': 'daily', 'message': 'Robotics digest ' + day,
               'content': base64.b64encode(encoded(issue)).decode('ascii')}
    return Request(ENDPOINT + day + '.json', headers={
        'Accept': 'application/vnd.github+json',
        'Content-Type': 'application/json',
        'Authorization': 'Bearer ' + os.environ['DAILY_WRITE_TOKEN'],
        'User-Agent': 'RUA-Atlas-daily',
    }, method='PUT', data=json.dumps(payload).encode('ascii'))


if __name__ == '__main__':
    try:
        req = publication(os.environ['DAILY_ISSUE'])
        with build_opener(NoRedirect).open(req, timeout=30) as response:
            require(response.status == 201)
        print('Archived one daily issue')
    except Exception:
        raise SystemExit('Publication rejected or unavailable. No retry or force push.') from None
