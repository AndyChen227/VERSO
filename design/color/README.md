# 配色研究

| 文件 | 内容 |
| --- | --- |
| `color-study.pdf` | 配色对比：方向 C 版式下的多套配色，浅色/深色、展开、标签、True Tone 粗略模拟，附对比度 |
| `K*-*.png`、`contrast.json` | 上述 PDF 的原图与对比度数据 |

色值在 `tools/color/palettes.json`（K0 现行，K1–K4 Claude 方案；Gemini 方案以 G 开头原样加入）。
生成：`cd tools && node color/build.js && cd .. && python3 tools/color/pdf.py`。
