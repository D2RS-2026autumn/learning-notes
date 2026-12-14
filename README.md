# 《人工智能应用》学习笔记汇总与在线练习题库

本仓库汇总了 D2RS 2026 秋季课程《人工智能应用》全班同学的学习笔记（位于 `notes/` 目录下），在此基础上整理为 **8 个核心章节**、**可持续更新的客观题库**，并提供**在线刷题/模拟考试网站**与**长江雨课堂 Excel 批量导入题库**。

- **在线练习与导出平台**：https://d2rs-2026autumn.github.io/learning-notes/
- **章节知识汇总文档**：[NOTES-SUMMARY.md](./NOTES-SUMMARY.md)
- **结构化客观题库**：[quiz-bank.json](./quiz-bank.json)（单一真源，支持持续增补）

## 章节划分（共 8 章）

1. **第一章：AI 基础认知与概念层级**
2. **第二章：深度搜索与科研文献检索**
3. **第三章：大模型原理与提示词工程**
4. **第四章：DeepSeek API 与 Codex 开发接入**
5. **第五章：Git 版本控制与 GitHub Pages 部署**
6. **第六章：Skills 技能封装与任务编排**
7. **第七章：RAG 检索增强生成与 AI Agent**
8. **第八章：模型评估、安全隐私与工程化部署**

## 长江雨课堂题库导出

`exports/` 目录中已生成符合长江雨课堂批量导入规范（`DengXian` 字体、标准列名与答案格式）的 `.xlsx` 文件：

- [exports/长江雨课堂_全量客观题库.xlsx](./exports/长江雨课堂_全量客观题库.xlsx)
- [exports/长江雨课堂_期末模拟试卷_40题_100分.xlsx](./exports/长江雨课堂_期末模拟试卷_40题_100分.xlsx)

## 后续新笔记进来时如何更新题库

1. **查看新增/变更笔记**：
   ```bash
   python3 sync_notes.py --scan
   ```
   脚本会对比 `notes-manifest.json`，自动列出 `notes/` 下新增或修改的笔记文件与标题，并检查 `quiz-bank.json` 是否有重复题干。
2. **补充新题目**：
   将新题按标准结构追加到 [quiz-bank.json](./quiz-bank.json)（注意 `id` 唯一、`type` 为 `single`/`multiple`/`judge`）。
3. **一键校验与重建**：
   ```bash
   python3 sync_notes.py --build
   ```
   或直接将更新推送到 `main` 分支，GitHub Actions（[.github/workflows/update-quiz.yml](./.github/workflows/update-quiz.yml)）会自动校验题库、更新 `index.html` 与 `exports/*.xlsx` 并同步发布到 GitHub Pages。
