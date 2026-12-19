# 仪器分析复习资料

[![许可](https://img.shields.io/badge/许可-CC_BY--NC--SA_4.0-lightgrey.svg)](LICENSE)

吉林大学化学学院仪器分析课程的复习材料。一个大块一个文件夹，里面放这一块的总结。

## 目录

| 路径 | 内容 |
|---|---|
| `光谱\` | 光谱部分总结（第 1、2、3、4、5、7、8 章） |
| `质谱\` | 质谱部分总结（第 18 章） |
| `色谱\` | 色谱部分总结（第 14、15、16 章） |
| `电化学\` | 电化学部分总结（第 9–12 章） |
| `成品PDF\` | 出好的 PDF（不入库） |
| `样卷\` | 仪器分析样卷两套（非真题，用于看题型排布） |

## 下载 PDF

四个部分使用同一规则：讲解版保留正文、讲解和练习；速查版移除全部讲解块和练习块，只保留正文。穿插练习、章末作业、思考题及其答案均随练习块移除。

| 块 | 讲解版 | 速查版 |
|---|---|---|
| 光谱（第 1–5、7、8 章） | [46 页，6.9 MB](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-10/spec-notes.pdf) | [45 页，6.9 MB](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-10/spec-quick.pdf) |
| 色谱（第 14–16 章） | [44 页，3.6 MB](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-10/chrom-notes.pdf) | [23 页，1.7 MB](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-10/chrom-quick.pdf) |
| 电化学（第 9–12 章） | [66 页，4.6 MB](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-10/electro-notes.pdf) | [35 页，3.1 MB](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-10/electro-quick.pdf) |
| 质谱（第 18 章） | [12 页，1.3 MB](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-10/mass-notes.pdf) | [7 页，0.8 MB](https://github.com/hydrogenfluoride233/instrumental-analysis-review/releases/download/2026-12-10/mass-quick.pdf) |

笔记仍在更新。内容有 AI 参与整理，可能有错漏，以课件与教材为准。下载下来的文件名是链接里的英文名。

## 重新生成 PDF

生成工具在 [study-notes-kit](https://github.com/hydrogenfluoride233/study-notes-kit)，需要 Python 3、Node、Microsoft Edge，安装见那边的 `setup.md`。

```powershell
python <study-notes-kit>\toc.py "<绝对路径>\色谱\色谱部分 总结.md" "<绝对路径>\成品PDF\色谱部分 讲解版.pdf" --profile summary
```

速查版加 `--quick`。公式写 LaTeX，物理量斜体、单位正体。

## 授权｜License

| 范围 | 许可 |
|---|---|
| 总结正文、题解与说明文字 | [CC BY-NC-SA 4.0](LICENSE)（署名—非商业性使用—相同方式共享） |
| 插图（各块 `图\` 目录） | 截自课程课件，版权归任课教师，不在本授权范围内 |
| 教材与习题集的题面 | 版权归出版社，不在本授权范围内 |
| 复用时的署名 | 见 [THIRD-PARTY.md](THIRD-PARTY.md) 末节 |

生成 PDF 的工具不在本仓库，见 [study-notes-kit](https://github.com/hydrogenfluoride233/study-notes-kit)。

## 说明

插图裁自课程课件，仅供学习参考；总结里的题面照录教材原文。
