# 人工智能应用笔记

> 记录、整理与分享 AI 相关笔记的网站，基于 MkDocs Material 构建，推送到 `main` 后自动部署到 GitHub Pages。

## 🌐 打开在线笔记

**[👉 进入在线笔记网站](https://yx-0511.github.io/ai-application-notes/)**

## 快捷入口

| 内容 | 在线查看 |
| --- | --- |
| 第一课 · 认识 AI 与常见模型 | [打开](https://yx-0511.github.io/ai-application-notes/notes/lesson-01-knowing-ai/) |
| 第二课 · DeepSeek 与 Codex、GitHub 作业与手账网站 | [打开](https://yx-0511.github.io/ai-application-notes/notes/lesson-02-deepseek-codex-github/) |
| 第三课 · GitHub 仓库与 AI Skills | [打开](https://yx-0511.github.io/ai-application-notes/notes/lesson-03-github-skills/) |
| 🎂 生日贺卡制作器（第二课成果） | [打开](https://yx-0511.github.io/ai-application-notes/birthday-card/) |

## 如何新增笔记

笔记以 Markdown 文件形式存放在 `docs/` 目录中。你可以：

- **直接在 GitHub 网页上编辑**：进入 `docs/notes/`，点击右上角「Add file → Create new file」，文件名以 `.md` 结尾。
- **在本地编辑**：克隆仓库后编辑 `docs/` 下的 Markdown 文件，然后 `git push`。

每次推送到 `main` 分支后，GitHub Actions 会自动构建并发布网站，大约 1 分钟生效。

## 本地预览（可选）

```bash
pip install -r requirements.txt
mkdocs serve
```

然后打开 <http://127.0.0.1:8000> 预览。
