# 电子书制作

脚本按回次读取 `ch/` 下的 Markdown，生成八十回合订本或选回样书，书名为《脂砚斋重评石头记》。源文件格式遵循 [校对规则](../proofreading-rules.md)。以下命令在仓库根目录执行。

## 构建

生成八十回 EPUB 3 合订本：

```sh
uv run --with pypandoc_binary python agent/ebook/build.py --book
```

输出为 `tmp/ebook/脂砚斋重评石头记.epub`，依次为封面、扉页、前言、戚蓼生序、甲戌本凡例、章回目录、第一至八十回。封面和前言分别取自 `agent/ebook/cover.png` 和 `agent/ebook/foreword.md`。目录直接使用 EPUB 导航页，按正文标题生成，去除批语和脚注标记。回目有改动时同步维护仓库的 `SUMMARY.md` 和 `catalogue.md`。

生成选回样书：

```sh
uv run --with pypandoc_binary python agent/ebook/build.py
```

默认生成第一回；用 `--chapter 002` 指定第二回。输出为 `tmp/ebook/hongloumeng-回次.epub`，也可通过位置参数指定输出路径。

生成第二回并用 calibre 阅读器打开：

```sh
uv run --with pypandoc_binary python agent/ebook/build.py --chapter 002
open tmp/ebook/hongloumeng-002.epub
```

生成前三回合订样书并打开：

```sh
uv run --with pypandoc_binary python agent/ebook/build.py --chapter 001 002 003
open tmp/ebook/hongloumeng-001-002-003.epub
```

多回样书按参数顺序编排，每回独立分章并列入目录。

标题统一为「【第八回】 回目上联 回目下联」这种格式。`build.py` 在调用 Pandoc 前检查源文件首行的一级标题、回次括号及分隔空格；格式错误时停止构建，提示文件、行号、实际标题和要求的格式，由校对阶段修正源文件。检查通过后传入 Pandoc，合订本为各章添加固定跳转标识，正文标题、书内目录及阅读器目录由同一份标题生成；标题内的批语保留在正文，目录中去除。

生成 Kindle AZW3：

```sh
ebook-convert tmp/ebook/hongloumeng-001.epub tmp/ebook/hongloumeng-001.azw3 \
  --disable-font-rescaling --extra-css agent/ebook/kindle.css
```

## 阅读样式

- `annotations.lua` 将源文件中的行内代码批语转换为 `commentary` 样式；`book.css` 控制 EPUB 排版，`kindle.css` 用于 calibre 转换。
- 正文沿用阅读器字体、字号和行距；批语为正文的 `0.85em`，保持原位和【】。
- 异文校注使用 Markdown 脚注，导出为数字上角标；保留 EPUB 3 的 `noteref` / `footnote` 语义供阅读器弹窗使用，保留章末脚注并显示对应编号；Apple Books 按其原生机制隐藏 `aside` 脚注并弹出内容，与朱批分开。
- 脚注正文使用衬线字体、`0.85em` 字号与 `1.5` 行距；章末编号由 CSS `::before` 生成。已实测 Books 弹窗采用正文样式且仅显示原生标题编号，calibre 章末仍显示对应编号。
- 正文首行缩进 `2em`；诗歌整体左缩进 `2em`，与正文首行对齐，随字号缩放。
- 日间深朱色，夜间浅朱色；使用 Apple 官方保色类，避免 Books 夜间主题将朱批变白。
- calibre 转换会展开夜间配色，Kindle 转换时用 `kindle.css` 恢复深朱色，保留相对字号。

## 验证

修改导出脚本或样式后，检查批语内容及原位顺序、诗歌换行，并在阅读器中查看朱批、字号调整和重新分页效果。批语及诗块数量以当前源文件为准。

- 已在 macOS Books 验证夜间朱批、字号放大与重新分页；calibre EPUB 阅读器显示正常，AZW3 转换通过。Kindle 实机效果仍需设备验证。
- 已在 macOS Books 实测第六回数字上角标及点击弹窗，异文内容完整；章末脚注文字由 Books 自动隐藏。calibre 弹窗也已实测，章末保留对应编号。
- 合订样书生成后，对照各回正文标题、EPUB 导航目录（`nav.xhtml`）和 NCX 目录：回次格式、回目文字及顺序一致，目录不混入批语。
- 八十回合订本已通过 EPUBCheck 5.4.0 和 calibre 9.21 书籍检查。macOS 上 calibre 9.18 的 `calibre-debug` 在检查 CSS 时曾多次崩溃。命令行验证优先使用 EPUBCheck，以下命令通过 uv 提供 Java 运行环境。

```sh
uv run --with epubcheck==5.4.0 --with jdk4py python -c '
import sys, jdk4py, epubcheck
epubcheck.const.JAVA = str(jdk4py.JAVA)
sys.exit(not epubcheck.validate(sys.argv[1]))
' 'tmp/ebook/脂砚斋重评石头记.epub'
```

[Apple Books 自定义文字颜色说明](https://help.apple.com/itc/booksassetguide/en.lproj/itc04314e64a.html)
