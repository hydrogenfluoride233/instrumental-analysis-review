# 仪器分析复习资料

吉林大学化学学院仪器分析课程的复习材料。一个大块一个文件夹，里面放这一块的总结、讲课稿与题单。

## 目录

| 路径 | 内容 |
|---|---|
| `光谱\` | 光谱部分总结（第 1、2、3、4、5、7、8 章） |
| `质谱\` | 质谱部分总结（第 18 章） |
| `色谱\` | 块 1–8 讲课稿与题单、合订本 |
| `电化学\` | 块 1–2 讲课稿与题单（块 3 起在写） |
| `成品PDF\` | 出好的 PDF（不入库） |
| `tools\` | 生成 PDF 用的脚本 |

## 下载 PDF

| 文件 | 内容 | 大小 | SHA-256（前 16 位） |
|---|---|---|---|
| [光谱部分 总结](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-07/spec-summary.pdf) | 第 1、2、3、4、5、7、8 章，40 页 | 6.6 MB | 0a56f6e394f922d0 |
| [质谱部分 总结](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-07/mass-summary.pdf) | 第 18 章，11 页 | 0.9 MB | 5287038bf4109894 |
| [色谱 讲稿与题单](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-07/chroma-notes.pdf) | 块 1–8 | 7.6 MB | 4579a5f724d769f1 |
| [电化学 块1 讲](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-07/electro-b1-lecture.pdf) | 块 1 讲课稿 | 1.9 MB | 9949f972ace670c7 |
| [电化学 块1 题](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-07/electro-b1-problems.pdf) | 块 1 题单 | 246 KB | c559519d8480ba0f |
| [电化学 块2 讲](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-07/electro-b2-lecture.pdf) | 块 2 讲课稿 | 1.8 MB | 7daaf7204a345a86 |
| [电化学 块2 题](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-07/electro-b2-problems.pdf) | 块 2 题单 | 224 KB | ae895542fbe34f34 |

下载下来的文件名是链接里的英文名，内容不受影响；校验值取 SHA-256 前 16 位。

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
