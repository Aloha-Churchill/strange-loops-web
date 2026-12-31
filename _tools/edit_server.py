#!/usr/bin/env python3
"""Local save helper for edit mode (see _includes/edit-mode.html).

Runs next to `jekyll serve`. The page sends the paragraph's text before and
after an edit; this finds the changed words in the page's Markdown source and
replaces only those, so links, bold and other formatting around them survive.

It refuses (and changes nothing) when it can't find the edited words exactly
once, e.g. when the edit touches link text or **bold** markup.

Usage: python3 _tools/edit_server.py   (listens on 127.0.0.1:4001)
"""
import difflib
import json
import os
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..'))
PORT = 4001
ALLOWED_ORIGINS = {'http://localhost:4000', 'http://127.0.0.1:4000'}

# Characters kramdown renders differently from the source, mapped back.
# One-to-one maps keep string positions aligned with the raw file.
ONE_TO_ONE = str.maketrans({'‘': "'", '’': "'", '“': '"', '”': '"', '\n': ' ', ' ': ' '})
MULTI = [('…', '...'), ('—', '---'), ('–', '--')]


def norm_raw(s):
    """Normalise source text without changing its length."""
    return s.translate(ONE_TO_ONE)


def norm_rendered(s):
    """Normalise text taken from the browser so it can be found in the source."""
    s = s.translate(ONE_TO_ONE)
    for a, b in MULTI:
        s = s.replace(a, b)
    return ' '.join(s.split())


class Refused(Exception):
    pass


FORMAT_MSG = ('That part of the paragraph has formatting (a link, bold, math or HTML) '
              'that edit mode can\'t map. Ask Claude to make this change.')
# Markup the page never shows as text: link targets, HTML tags, Liquid. Masked
# (same length) so a search can't land inside a URL or a tag.
MASK = re.compile(r'\]\([^)]*\)|<[^>]*>|\{\{.*?\}\}|\{%.*?%\}', re.S)


def mask(s):
    return MASK.sub(lambda m: '\0' * len(m.group()), s)


def plain(s):
    """Rough rendered text of a Markdown snippet, for finding the right block."""
    s = MASK.sub(' ', s)
    s = re.sub(r'^\s*(#+|[-*+]|\d+\.|>)\s+', '', s, flags=re.M)
    s = re.sub(r'\*\*|__|[*`\[\]\\]', '', s)
    return norm_rendered(s)


def body_start(raw):
    """Offset just past the front matter."""
    m = re.match(r'---\n.*?\n---\n', raw, re.S)
    return m.end() if m else 0


def find_block(raw, old_n):
    """(start, end) of the source block (paragraph or line) that renders as old_n."""
    base = body_start(raw)
    units = []
    for m in re.finditer(r'(?:[^\n]+\n?)+', raw[base:]):      # paragraphs
        units.append((base + m.start(), base + m.end()))
    for m in re.finditer(r'[^\n]+', raw[base:]):                # single lines (list items, captions)
        units.append((base + m.start(), base + m.end()))
    scored = sorted(((difflib.SequenceMatcher(None, plain(raw[a:b]), old_n).ratio(), a, b) for a, b in units), reverse=True)
    if not scored or scored[0][0] < 0.6:
        raise Refused('Could not find this paragraph in the source file. Ask Claude to make this change.')
    # Prefer the smallest unit among equally good matches (a line inside a paragraph).
    best = [u for u in scored if u[0] >= scored[0][0] - 1e-9]
    _, a, b = min(best, key=lambda u: u[2] - u[1])
    return a, b


def apply_edit(raw, old, new):
    """Return raw with the old->new change applied, or raise Refused."""
    old_n, new_n = norm_rendered(old), norm_rendered(new)
    if old_n == new_n:
        raise Refused('Nothing changed.')

    # The changed span: strip the common prefix and suffix.
    p = 0
    while p < min(len(old_n), len(new_n)) and old_n[p] == new_n[p]:
        p += 1
    s = 0
    while s < min(len(old_n), len(new_n)) - p and old_n[-1 - s] == new_n[-1 - s]:
        s += 1
    start, end = p, len(old_n) - s          # old_n[start:end] became new_n[p:len(new_n)-s]
    new_mid = new_n[p:len(new_n) - s]

    a, b = find_block(raw, old_n)
    hay = mask(norm_raw(raw[a:b]))

    def ok(l, r):
        """Context old_n[l:r] pins one spot: once in the paragraph and once in its source."""
        ctx = old_n[l:r]
        return ctx and old_n.count(ctx) == 1 and hay.count(ctx) == 1

    # Grow context around the change until it pins one spot. A side stops
    # growing when it would run into markup the page doesn't show.
    left, right = start, end
    if left == right:                         # pure insertion: need some context
        left, right = max(0, left - 1), min(len(old_n), right + 1)
    if old_n[left:right] and hay.count(old_n[left:right]) == 0:
        raise Refused(FORMAT_MSG)
    left_done = right_done = False
    while not ok(left, right):
        grew = False
        if not left_done and left > 0:
            if hay.count(old_n[left - 1:right]):
                left -= 1; grew = True
            else:
                left_done = True
        if not right_done and right < len(old_n):
            if hay.count(old_n[left:right + 1]):
                right += 1; grew = True
            else:
                right_done = True
        if not grew:
            raise Refused('Edit mode could not pin down which words changed (they repeat or sit next to '
                          'formatting). Ask Claude to make this change.')

    ctx = old_n[left:right]
    pos = a + hay.index(ctx)
    keep_l, keep_r = start - left, right - end
    piece = raw[pos:pos + len(ctx)]
    replacement = piece[:keep_l] + new_mid + piece[len(piece) - keep_r:]
    return raw[:pos] + replacement + raw[pos + len(ctx):]


def resolve(rel):
    path = os.path.realpath(os.path.join(ROOT, rel))
    if not path.startswith(ROOT + os.sep) or not path.endswith(('.md', '.markdown', '.html')):
        raise Refused('Not a page source file: ' + rel)
    if not os.path.isfile(path):
        raise Refused('File not found: ' + rel)
    return path


class Handler(BaseHTTPRequestHandler):
    def _headers(self, code):
        self.send_response(code)
        origin = self.headers.get('Origin', '')
        if origin in ALLOWED_ORIGINS:
            self.send_header('Access-Control-Allow-Origin', origin)
            self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.send_header('Content-Type', 'application/json')
        self.end_headers()

    def do_OPTIONS(self):
        self._headers(204)

    def do_POST(self):
        if self.path != '/save' or self.headers.get('Origin', '') not in ALLOWED_ORIGINS:
            self._headers(403)
            self.wfile.write(b'{"ok":false,"message":"forbidden"}')
            return
        try:
            body = json.loads(self.rfile.read(int(self.headers.get('Content-Length', 0))))
            path = resolve(body['path'])
            with open(path, encoding='utf-8') as f:
                raw = f.read()
            updated = apply_edit(raw, body['old'], body['new'])
            with open(path, 'w', encoding='utf-8') as f:
                f.write(updated)
            result = {'ok': True, 'message': 'Saved to ' + body['path']}
            print('saved', body['path'])
        except Refused as e:
            result = {'ok': False, 'message': str(e)}
        except (KeyError, ValueError) as e:
            result = {'ok': False, 'message': 'Bad request: %s' % e}
        self._headers(200)
        self.wfile.write(json.dumps(result).encode())

    def log_message(self, *args):
        pass


if __name__ == '__main__':
    print('edit server on http://127.0.0.1:%d, writing to %s' % (PORT, ROOT))
    ThreadingHTTPServer(('127.0.0.1', PORT), Handler).serve_forever()
