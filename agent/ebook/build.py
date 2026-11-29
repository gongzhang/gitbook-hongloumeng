#!/usr/bin/env python3
"""Run with: uv run --with pypandoc_binary python agent/ebook/build.py [output.epub] [--chapter 002]"""
from pathlib import Path
import argparse
import pypandoc
import re
import zipfile
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

root = Path(__file__).resolve().parents[2]
parser = argparse.ArgumentParser(description='生成 EPUB 样书')
parser.add_argument('output', nargs='?', help='输出 EPUB 路径')
parser.add_argument('--chapter', type=int, nargs='+', default=[1], help='按顺序输入一个或多个回次，默认 1')
args = parser.parse_args()
chapters = [f'{number:03d}' for number in args.chapter]
sources = [root / f'ch/{chapter}.md' for chapter in chapters]
for source in sources:
    if not source.is_file():
        parser.error(f'章节不存在：{source}')
chapter = '-'.join(chapters)
output = Path(args.output).resolve() if args.output else root / f'tmp/ebook/hongloumeng-{chapter}.epub'
output.parent.mkdir(parents=True, exist_ok=True)
pypandoc.convert_text('\n\n'.join(source.read_text() for source in sources), 'epub3', format='markdown', outputfile=str(output), extra_args=[
    '--lua-filter=' + str(root / 'agent/ebook/annotations.lua'),
    '--css=' + str(root / 'agent/ebook/book.css'),
    '--metadata=title:脂砚斋重评石头记',
    '--metadata=author:曹雪芹',
    '--metadata=lang:zh-CN',
    '--metadata=description:排版样书；脂批原位穿插，朱色相对字号。',
    '--epub-title-page=false',
    '--toc', '--toc-depth=1', '--split-level=1',
])
# 目录保留纯回目；标题内的原位批语仍保留在章节正文中。
with zipfile.ZipFile(output) as epub:
    entries = [(item, epub.read(item.filename)) for item in epub.infolist()]
    title_notes = []
    for item, data in entries:
        if item.filename.endswith('.xhtml') and not item.filename.endswith('nav.xhtml'):
            document = ET.fromstring(data)
            for heading in document.iter('{http://www.w3.org/1999/xhtml}h1'):
                for span in heading.iter('{http://www.w3.org/1999/xhtml}span'):
                    if 'commentary' in span.get('class', '').split():
                        title_notes.append(''.join(span.itertext()))
with zipfile.ZipFile(output, 'w') as epub:
    for item, data in entries:
        if item.filename.endswith('nav.xhtml'):
            text = data.decode('utf-8')
            text = re.sub(r'<span\b[^>]*class="[^"]*\bcommentary\b[^"]*"[^>]*>.*?</span>', '', text, flags=re.S)
            data = text.encode('utf-8')
        elif item.filename.endswith('.ncx'):
            text = data.decode('utf-8')
            for note in title_notes:
                text = text.replace(escape(note), '')
            data = text.encode('utf-8')
        if item.filename.endswith('.xhtml'):
            text = data.decode('utf-8')
            text = re.sub(
                r'(<aside\b[^>]*id="fn([0-9]+)"[^>]*>\s*<p>)',
                lambda m: m[1][:-3] + '<p class="footnote-text" data-note-number="' + m[2] + '" style="font-family: serif; font-size: 0.85em; line-height: 1.5;">',
                text,
            )
            data = text.encode('utf-8')
        epub.writestr(item, data)
print(output)
