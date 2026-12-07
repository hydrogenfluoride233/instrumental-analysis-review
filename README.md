# 仪器分析复习资料

吉林大学化学学院仪器分析课程的复习材料。每份「X部分 总结」按章整理知识点、公式与易错点；另附分块的讲课稿和题单。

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

电化学讲课稿写到块 2，后面陆续补。下载下来的文件名是上面链接里的英文名，内容不受影响；校验值取 SHA-256 前 16 位。

## 目录

| 路径 | 内容 |
|---|---|
| `光谱部分 总结.md` | 第 1、2、3、4、5、7、8 章 |
| `质谱部分 总结.md` | 第 18 章 |
| `色谱讲课稿/`、`电化学讲课稿/` | 分块讲课稿与题单 |
| `图/` | 课件截图的裁切图 |
| `tools/` | 生成 PDF 用的脚本 |

## 重新生成 PDF

需要 Python 3、Node（装 KaTeX）、Microsoft Edge。

```powershell
cd tools\katex
npm install
cd ..\..
python tools\md2pdf.py "光谱部分 总结.md" "光谱部分 总结.pdf"
```

公式写 LaTeX，物理量斜体、单位正体。目录页码由 `tools/toc.py` 回填。

## 说明

插图裁自课程课件，仅供学习参考；不含教材原文。
