# 临时评审文件

给 Gemini 在 NotebookLM 阅读用的合成文件，每次相关文档或图片更新后重新生成。这里的文件只是阅读副本，正式文件以 `docs/` 与 `design/` 为准。

| 文件 | 内容 | 生成方式 |
| --- | --- | --- |
| `REVIEW-MOCKUPS.pdf` | 全部高保真截图（每页一屏，浅色、深色并排），附编号、画面说明、对应规格书章节，以及字体替代与虚构内容说明 | `python3 tools/build-review-mockups.py` |

文字材料的合集仍是根目录的 `REVIEW-BUNDLE.md`。
