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
| [光谱部分 总结](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-08/spec-summary.pdf) | 第 1、2、3、4、5、7、8 章，含作业与思考题解答，45 页 | 6.4 MB | 85e02d2aacb8b438 |
| [光谱部分 讲稿与题单](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-08/spec-notes.pdf) | 第 1、2、3、4、5、7、8 章 + 跨章综合，67 页 | 6.0 MB | 30395714055f4646 |
| [质谱部分 总结](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-08/mass-summary.pdf) | 第 18 章，含作业与思考题解答，10 页 | 1.5 MB | fbfd2e709c944f44 |
| [质谱部分 讲稿与题单](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-08/mass-notes.pdf) | 第 18 章，13 页 | 1.5 MB | b92f73777b5550d7 |
| [色谱部分 讲稿与题单](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-08/chroma-notes.pdf) | 块 1–8，63 页 | 7.5 MB | aef264ade04cfb24 |
| [电化学部分 讲稿与题单](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-08/electro-notes.pdf) | 块 1–10，76 页 | 8.0 MB | eb0aaa82c000b3dc |

每块最终发两份：总结、讲稿与题单。目前缺色谱、电化学的总结，等复习完一遍再补。下载下来的文件名是链接里的英文名，内容不受影响；校验值取 SHA-256 前 16 位。

## 重新生成 PDF

需要 Python 3、Node（装 KaTeX）、Microsoft Edge。

```powershell
cd tools\katex
npm install
cd ..\..
python tools\md2pdf.py "光谱\光谱部分 总结.md" "成品PDF\光谱部分 总结.pdf"
```

公式写 LaTeX，物理量斜体、单位正体。要带页码目录时用 `tools\toc.py`，参数与 `md2pdf.py` 相同，输出路径写绝对路径。

## 使用许可

本仓库的文字（讲稿、题单、总结）以 [CC BY-NC-SA 4.0](LICENSE) 授权：可以自由复制、修改、再分发，但要署名、不能用于商业用途、改编后的作品也要用同样的协议。

插图截自课程课件，版权归任课教师；总结里的作业题、思考题照录教材题面；两者的来源与处理见 [THIRD-PARTY](THIRD-PARTY.md)，不在本仓库授权的范围内。

## 说明

插图裁自课程课件，仅供学习参考；总结里的题面照录教材原文。
