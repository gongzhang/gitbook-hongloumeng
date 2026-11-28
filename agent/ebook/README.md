# 第一回样书

生成 EPUB：

```sh
uv run --with pypandoc_binary python agent/ebook/build.py
```

默认输出 `tmp/ebook/hongloumeng-001.epub`，也可在命令末尾指定输出路径。

生成 Kindle AZW3：

```sh
ebook-convert tmp/ebook/hongloumeng-001.epub tmp/ebook/hongloumeng-001.azw3 \
  --disable-font-rescaling --extra-css agent/ebook/kindle.css
```

- 正文沿用阅读器字体、字号和行距；批语为正文的 `0.85em`，保持原位和【】。
- 日间深朱色，夜间浅朱色；使用 Apple 官方保色类，避免 Books 夜间主题将朱批变白。
- calibre 转换会展开夜间配色，Kindle 转换时用 `kindle.css` 恢复深朱色，保留相对字号。
- 已在 macOS Books 验证夜间朱批、字号放大与重新分页；calibre EPUB 阅读器显示正常，AZW3 转换通过。Kindle 实机效果仍需设备验证。
- EPUB 导出核对了 180 条批语及 9 个诗块，XML 可解析；未运行 EPUBCheck。

[Apple Books 自定义文字颜色说明](https://help.apple.com/itc/booksassetguide/en.lproj/itc04314e64a.html)
