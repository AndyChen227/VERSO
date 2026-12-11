# R3 方向样张

| 文件 | 内容 |
| --- | --- |
| `r3a-fonts.pdf` | R3a 字体对比：三款 OFL 字体同版排出首页、gl-04 展开、字形近观、行尾对齐三种做法、纸色色条，附实测数据 |
| `r3a-*.png` | 上述 PDF 的原图 |
| `r3a-stats.json` | 实测数据：标题行数（353/301pt × 18–20pt）、首屏条数、断词与两端对齐词距 |

生成：`cd tools && npm i && node r3a/build.js && cd .. && python3 tools/r3a/pdf.py`。注意云端没有 SF Pro，界面文字用 Inter 代替；三款衬线字体是真实字体文件（`design/fonts/`）。
