#!/usr/bin/env python3
"""Static safety acceptance checks for offline HTML skill routing and sample output."""
from pathlib import Path
import re
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parent.parent


class Markup(HTMLParser):
    def error(self, message):
        raise AssertionError(message)


router = (ROOT / 'skills/ui-skills-root/SKILL.md').read_text(encoding='utf-8')
offline = (ROOT / 'skills/offline-html-ui/SKILL.md').read_text(encoding='utf-8')
baseline = (ROOT / 'skills/baseline-ui/SKILL.md').read_text(encoding='utf-8')
readme = (ROOT / 'README.md').read_text(encoding='utf-8')
assert 'offline-html-ui' in router and 'baseline-ui' in router
assert 'Do not load or run `session-reels`' in router
assert 'file://' in offline and 'network' in offline.lower()
assert 'Do not add frameworks' in offline and 'system fonts only' in offline
assert 'npx skills add ary0km/skills --skill offline-html-ui --skill baseline-ui --skill ui-skills-root' in readme
assert 'do not assume Tailwind' in baseline

sample = '''<!doctype html><html lang="zh-Hans"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>离线示例</title><style>:root{font-family:system-ui,sans-serif;color:#233;background:#faf8f4}main{max-width:48rem;margin:auto;padding:2rem}svg{width:4rem;height:4rem}</style></head><body><main><h1>本地页面</h1><p>可离线查看的示例。</p><svg viewBox="0 0 24 24" role="img" aria-label="示意图"><circle cx="12" cy="12" r="9" fill="#456"/></svg></main></body></html>'''
parser = Markup()
parser.feed(sample)
parser.close()
assert '<script' not in sample.lower()
assert not re.search(r'(?i)(?:src|href)=["\\']https?://|@import|url\\(["\\']?https?://|\\b(?:fetch|XMLHttpRequest|WebSocket|EventSource|sendBeacon)\\b', sample)
assert '<svg' in sample and 'aria-label' in sample
print('PASS: routing, offline requirements, sample HTML parsing, and no remote/runtime-network references.')
