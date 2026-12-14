# 人工智能课程笔记 

本仓库用于归档人工智能课程的课堂笔记、概念整理、公式推导、代码示例和复习摘要，并通过 Git 管理每次修改的历史版本。

## 网页版课程笔记

[打开《人工智能应用｜第 1、2 讲课程学习笔记》](index.html)

网页包含课程概述、两讲完整笔记、配置示例、Skills 辨析和个人学习小结，支持桌面端与移动端浏览。启用 GitHub Pages 后，可直接通过网页访问。

## 目录结构

- [`index.html`](index.html)：第 1、2 讲课程笔记的可浏览网页版
- [`notes/`](notes/)：按课程日期或主题存放 Markdown 笔记
- [`notes/README.md`](notes/README.md)：课程笔记索引与命名约定
- [`notes/00-课堂笔记模板.md`](notes/00-课堂笔记模板.md)：可复用的课堂笔记模板
- [`notes/2026-12-09-deepseek-api-codex-cli-github-skills.md`](notes/2026-12-09-deepseek-api-codex-cli-github-skills.md)：第 1、2 讲 Markdown 学习笔记

## GitHub Pages

仓库包含 GitHub Actions 部署工作流。`main` 分支更新后，工作流会自动构建并发布网页。发布地址为：

`https://yymmzxf01.github.io/ai-course-notes/`

## 记录约定

1. 文件名采用 `YYYY-MM-DD-主题.md`，例如 `2026-12-07-神经网络基础.md`。
2. 每次课后及时补充课堂要点、疑问和复习摘要。
3. 完成一组相关修改后提交一次，提交信息说明本组变更内容。

## 常用操作

```bash
# 查看修改
git status
git diff

# 提交更新
git add notes/
git commit -m "补充神经网络基础课堂笔记"
git push

# 查看修改历史
git log --oneline -- notes/
```

仓库内容公开可见，请勿提交账号密码、访问令牌或其他敏感信息。
