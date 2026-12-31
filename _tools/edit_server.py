#!/usr/bin/env python3
"""Local save helper for edit mode (see _includes/edit-mode.html).

Runs next to `jekyll serve`. Edit mode works on whole Markdown blocks:

  POST /source {path, probe}           -> {ok, src, start}
      Finds the source block (paragraph, list item, heading, $$ math block...)
      whose text best matches `probe`, the block's text as the page shows it.
  POST /save {path, start, old, new}   -> {ok, message}
      Replaces that exact source block (an empty `new` deletes it). `old`
      must still be in the file: at `start`, or else exactly once anywhere.

Because the browser edits the source itself (links, **bold**, $$ math and
HTML included), nothing has to be mapped back from rendered text.

Usage: python3 _tools/edit_server.py   (listens on 127.0.0.1:4001)
"""
import difflib
import json
import os
import re
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..'))
PORT = 4001
ALLOWED_ORIGINS = {'http://localhost:4000', 'http://127.0.0.1:4000'}

# Rendered text and source differ in typography and markup; compare both
# after reducing them to the same rough form.
TYPO = str.maketrans({'\u2018': "'", '\u2019': "'", '\u201c': '"', '\u201d': '"', '\u00a0': ' '})
MULTI = [('\u2026', '...'), ('\u2014', '---'), ('\u2013', '--')]
# Markup the page never shows as text: link targets, HTML tags, Liquid, IAL.
HIDDEN = re.compile(r'\]\([^)]*\)|<[^>]*>|\{\{.*?\}\}|\{%.*?%\}|\{:[^}]*\}', re.S)


class Refused(Exception):
    pass


def key(s):
    """Rough comparable form of rendered text (or of plain() output)."""
    s = s.translate(TYPO)
    for a, b in MULTI:
        s = s.replace(a, b)
    s = re.sub(r'[*_`\[\]\\$]', '', s)
    return ' '.join(s.split())


def plain(src):
    """Rough rendered text of a Markdown block."""
    s = HIDDEN.sub(' ', src)
    s = re.sub(r'^\s*(#+|[-*+]|\d+\.|>)\s+', '', s, flags=re.M)
    return key(s)


def body_start(raw):
    m = re.match(r'---\n.*?\n---\n', raw, re.S)
    return m.end() if m else 0


def find_block(raw, probe):
    """(start, src) of the source block whose text best matches probe."""
    base, want = body_start(raw), key(probe)
    if not want:
        raise Refused('Empty block.')
    units = set()
    for pat in (r'(?:[^\n]*\S[^\n]*\n?)+', r'[^\n]*\S[^\n]*'):   # paragraphs, then single lines
        for m in re.finditer(pat, raw[base:]):
            a, b = base + m.start(), base + m.end()
            while b > a and raw[b - 1] == '\n':
                b -= 1
            units.add((a, b))
    scored = [(difflib.SequenceMatcher(None, plain(raw[a:b]), want, autojunk=False).ratio(), a, b) for a, b in units]
    top = max(scored)[0] if scored else 0
    if top < 0.6:
        raise Refused('Could not find this block in the source file.')
    # Among equally good matches prefer the smallest (a list item over its whole list).
    _, a, b = min((u for u in scored if u[0] >= top - 1e-9), key=lambda u: u[2] - u[1])
    return a, raw[a:b]


def replace_block(raw, start, old, new):
    if raw[start:start + len(old)] != old:
        if raw.count(old) != 1:
            raise Refused('The file changed since you opened this block. Reload the page and try again.')
        start = raw.index(old)
    end = start + len(old)
    if new.strip():
        return raw[:start] + new + raw[end:]
    # Empty: delete the block. A line inside a larger block (a list item)
    # goes with its newline only, so the list stays one list; a whole
    # paragraph goes with its surrounding blank lines.
    line_start, line_end = raw[:start].endswith('\n') or start == 0, raw[end:end + 1] in ('\n', '')
    prev_blank = raw[:start].endswith('\n\n') or start == body_start(raw)
    next_blank = raw[end:].startswith('\n\n') or not raw[end:].strip()
    if line_start and line_end and not (prev_blank and next_blank):
        return raw[:start] + raw[end + 1:]
    head, tail = raw[:start].rstrip('\n'), raw[end:].lstrip('\n')
    return head + ('\n\n' + tail if tail else '\n')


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
        if self.path not in ('/source', '/save') or self.headers.get('Origin', '') not in ALLOWED_ORIGINS:
            self._headers(403)
            self.wfile.write(b'{"ok":false,"message":"forbidden"}')
            return
        try:
            body = json.loads(self.rfile.read(int(self.headers.get('Content-Length', 0))))
            path = resolve(body['path'])
            with open(path, encoding='utf-8') as f:
                raw = f.read()
            if self.path == '/source':
                start, src = find_block(raw, body['probe'])
                result = {'ok': True, 'start': start, 'src': src}
            else:
                updated = replace_block(raw, int(body['start']), body['old'], body['new'])
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(updated)
                # savedAt lets the page wait for a Jekyll build newer than this save.
                result = {'ok': True, 'message': 'Saved to ' + body['path'], 'savedAt': time.time()}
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
