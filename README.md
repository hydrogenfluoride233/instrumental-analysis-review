# 仪器分析复习资料

吉林大学化学学院仪器分析课程的复习材料。一个大块一个文件夹，里面放这一块的总结、讲课稿与题单。

## 目录

| 路径 | 内容 |
|---|---|
| `光谱\` | 光谱部分总结、讲稿与题单（第 1、2、3、4、5、7、8 章） |
| `质谱\` | 质谱部分总结、讲稿与题单（第 18 章） |
| `色谱\` | 块 1–8 讲课稿与题单，`合订本.md` 出成一份 PDF |
| `电化学\` | 块 1–10 讲课稿与题单，`合订本.md` 出成一份 PDF |
| `成品PDF\` | 出好的 PDF（不入库） |
| `tools\` | 生成 PDF 用的脚本 |

## 下载 PDF

| 文件 | 内容 | 大小 | SHA-256（前 16 位） |
|---|---|---|---|
| [光谱部分 总结](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-07/spec-summary.pdf) | 第 1、2、3、4、5、7、8 章，40 页 | 6.6 MB | 0a56f6e394f922d0 |
| [光谱部分 讲稿与题单](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-07/spec-notes.pdf) | 第 1、2、3、4、5、7、8 章 + 跨章综合，67 页 | 6.0 MB | e2511e01624ea261 |
| [质谱部分 总结](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-07/mass-summary.pdf) | 第 18 章，11 页 | 0.9 MB | 5287038bf4109894 |
| [质谱部分 讲稿与题单](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-07/mass-notes.pdf) | 第 18 章，13 页 | 1.5 MB | 2b9e7a21efe342b3 |
| [色谱部分 讲稿与题单](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-07/chroma-notes.pdf) | 块 1–8，63 页 | 7.6 MB | 5517ddebc49cd513 |

每块最终发两份：总结、讲稿与题单。缺色谱、电化学的总结，电化学的讲稿与题单待作业题干核完补上。下载下来的文件名是链接里的英文名，内容不受影响；校验值取 SHA-256 前 16 位。

## 重新生成 PDF

需要 Python 3、Node（装 KaTeX）、Microsoft Edge。

```powershell
cd tools\katex
npm install
cd ..\..
python tools\md2pdf.py "光谱\光谱部分 总结.md" "成品PDF\光谱部分 总结.pdf"
```

公式写 LaTeX，物理量斜体、单位正体。要带页码目录时用 `tools\toc.py`，参数与 `md2pdf.py` 相同，输出路径写绝对路径。

## 说明

插图裁自课程课件，仅供学习参考；不含教材原文。
