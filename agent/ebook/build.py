#!/usr/bin/env python3
"""Run with: uv run --with pypandoc_binary python agent/ebook/build.py [output.epub]"""
from pathlib import Path
import sys
import pypandoc

root = Path(__file__).resolve().parents[2]
output = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else root / 'tmp/ebook/hongloumeng-001.epub'
output.parent.mkdir(parents=True, exist_ok=True)
pypandoc.convert_file(str(root / 'ch/001.md'), 'epub3', format='markdown', outputfile=str(output), extra_args=[
    '--lua-filter=' + str(root / 'agent/ebook/annotations.lua'),
    '--css=' + str(root / 'agent/ebook/book.css'),
    '--metadata=title:脂砚斋重评石头记',
    '--metadata=author:曹雪芹',
    '--metadata=lang:zh-CN',
    '--metadata=description:第一回排版样书；脂批原位穿插，朱色相对字号。',
    '--epub-title-page=false',
    '--toc', '--toc-depth=1', '--split-level=1',
])
print(output)
