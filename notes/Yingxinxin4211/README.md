# 青岚笔记

一个无需注册、可直接访问的个人学习笔记网站。网站采用纯静态 HTML、CSS 与 JavaScript 构建，由 GitHub Pages 免费托管。

## 功能

- 多主题学习笔记与文章详情
- 实时关键词搜索、分类筛选、随机阅读
- 收藏、阅读完成标记与学习进度
- 深浅色主题、移动端响应式布局
- 所有个人偏好仅保存在浏览器本地

## 本地预览

可以直接打开 `index.html`，或在项目目录启动任意静态文件服务器。

## 部署

仓库推送到 `main` 分支后，在 GitHub 的 **Settings → Pages** 中选择 **Deploy from a branch**，分支选择 `main`、目录选择 `/ (root)`。

公开地址：<https://yingxinxin4211.github.io/qinglan-notes/>

## 添加笔记

在 `assets/js/notes.js` 中增加一个笔记对象即可。字段包括标题、摘要、分类、标签、阅读时长和正文内容。
