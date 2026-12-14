# 拾课 · 课程笔记

一个无需构建、可直接部署到 GitHub Pages 的课程笔记网站。

## 当前内容

网站目前包含三篇独立笔记：GitHub 的使用教学、人工智能应用笔记和 Skills。内容位于 `notes-data.js`。

## 功能

- 学习台、全部笔记、今日复习三种视图
- 全文搜索、课程筛选、沉浸式阅读页
- 阅读进度、收藏、主题和复习记录本地保存
- 桌面端、平板和手机自适应
- 使用原生 HTML、CSS、JavaScript，无外部依赖

## 本地预览

在本目录打开终端，运行：

```powershell
py -3 -m http.server 8000
```

然后访问 `http://localhost:8000`。

## 修改笔记

所有示例课程、笔记正文和复习卡片都在 `notes-data.js` 中。每个 `notes` 项目对应一篇笔记，可以直接修改标题、摘要、章节和 `sections` 正文。

笔记支持直接分享。网址中的 `?note=笔记ID` 会打开对应笔记，`?view=notes` 和 `?view=review` 会分别打开笔记库与复习页。

## 部署到 GitHub Pages

仓库已经包含 `.github/workflows/pages.yml`，推送到 `main` 分支后会在 GitHub Actions 中自动部署。

首次部署需要在 GitHub 仓库中进入：

1. `Settings` → `Pages`
2. 在 `Build and deployment` 中选择 `GitHub Actions`
3. 等待 Actions 运行完成

网站地址通常是：

```text
https://用户名.github.io/仓库名/
```

本项目是纯静态站，`.nojekyll` 文件已用于避免 Jekyll 处理静态资源。
