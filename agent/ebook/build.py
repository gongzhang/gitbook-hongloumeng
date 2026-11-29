#!/usr/bin/env python3
"""Run with: uv run --with pypandoc_binary python agent/ebook/build.py [output.epub] [--chapter 002]"""
from pathlib import Path
import argparse
import pypandoc

root = Path(__file__).resolve().parents[2]
parser = argparse.ArgumentParser(description='生成单回 EPUB 样书')
parser.add_argument('output', nargs='?', help='输出 EPUB 路径')
parser.add_argument('--chapter', type=int, default=1, help='回次，默认 1')
args = parser.parse_args()
chapter = f'{args.chapter:03d}'
source = root / f'ch/{chapter}.md'
if not source.is_file():
    parser.error(f'章节不存在：{source}')
output = Path(args.output).resolve() if args.output else root / f'tmp/ebook/hongloumeng-{chapter}.epub'
output.parent.mkdir(parents=True, exist_ok=True)
pypandoc.convert_file(str(source), 'epub3', format='markdown', outputfile=str(output), extra_args=[
    '--lua-filter=' + str(root / 'agent/ebook/annotations.lua'),
    '--css=' + str(root / 'agent/ebook/book.css'),
    '--metadata=title:脂砚斋重评石头记',
    '--metadata=author:曹雪芹',
    '--metadata=lang:zh-CN',
    '--metadata=description:单回排版样书；脂批原位穿插，朱色相对字号。',
    '--epub-title-page=false',
    '--toc', '--toc-depth=1', '--split-level=1',
])
print(output)
