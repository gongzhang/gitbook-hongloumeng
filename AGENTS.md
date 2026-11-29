# AI 校对与电子书制作

## 工作入口

- 校对章节：先读 `agent/proofreading-rules.md`，遵循文字与格式约定；已核实、容易误改的特殊用字也积累在该文档。
- 查找资料：见 `agent/sources.md`，维护下载地址、版本信息及便于定位的 PDF 页码。
- 校对进度：见 `agent/progress.md`，随实际进度更新。
- 校对完成：按 `agent/review-rules.md` 分批 review，并完成全章检查。
- 制作电子书：见 `agent/ebook/README.md`，维护构建方法、阅读样式和兼容性说明。

## 文件存放

- 可复用的规则和脚本放 `agent/`。
- 可重新下载的完整资料放 `agent/references/`，下载地址记入 `agent/sources.md`。
- 临时文件、截页、证据 PDF 和生成的样书放 `tmp/`。
- `agent/references/` 和 `tmp/` 由 Git 忽略。
