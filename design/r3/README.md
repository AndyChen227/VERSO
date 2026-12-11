# R3 方向样张

| 文件 | 内容 |
| --- | --- |
| `r3a-fonts.pdf` | R3a 字体对比：三款 OFL 字体同版排出首页、gl-04 展开、字形近观、行尾对齐三种做法、纸色色条，附实测数据 |
| `r3a-*.png` | 上述 PDF 的原图 |
| `r3b-directions.pdf` | R3b 方向样张：A 单栏 vs B 左时间栏，Source Serif 4，浅色/深色、首页/展开/标签/平淡日，附实测数据 |
| `r3b-*.png`、`r3b-stats.json` | 上述 PDF 的原图与数据；模板在 `src/r3b.template.html` |
| `r3b2-directions.pdf` | R3b 第二轮：A′（单栏修订版）vs C（居中报头 + 展开专栏框），回应 Gemini 评审，含报头大字号压力测试与两端对齐词距数据 |
| `r3b2-*.png`、`r3b2-stats.json` | 上述 PDF 的原图与数据 |
| `r3b2-marker.pdf` | 方向 C 展开标记五种做法对比（D-27） |
| `r3a-stats.json` | 实测数据：标题行数（353/301pt × 18–20pt）、首屏条数、断词与两端对齐词距 |

生成：`cd tools && npm i && node r3a/build.js && cd .. && python3 tools/r3a/pdf.py`。注意云端没有 SF Pro，界面文字用 Inter 代替；三款衬线字体是真实字体文件（`design/fonts/`）。

R3b 生成：`cd tools && node r3b/build.js && cd .. && python3 tools/r3b/pdf.py`。

R3b 第二轮生成：`cd tools && node r3b/build2.js && cd .. && python3 tools/r3b/pdf2.py`。
