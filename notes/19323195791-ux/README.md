# 拾章 · 我的学习笔记

一个无需构建、开箱即用的中文个人学习笔记网站。设计参考了 GitHub 上两个公开项目：

- [keyvanakbary/learning-notes](https://github.com/keyvanakbary/learning-notes)：清晰的笔记目录与阅读体验
- [oldwinter/knowledge-garden](https://github.com/oldwinter/knowledge-garden)：数字花园、知识连接与持续生长

本项目是独立实现的原型，仅借鉴信息架构，没有复制参考站点的源码、品牌或文章内容。

## 功能

- 学习概览、本周专注统计和学习路径
- 三节人工智能应用课的学习记录、知识点与课程收获
- 三篇对应课程笔记：人工智能基础、AI 协作开发、GitHub 发布
- 笔记分类、关键词筛选、标签聚合和排序
- 全局搜索与 `Ctrl + K` 快捷键
- 深色 / 浅色主题
- 文章目录、相关笔记和掌握状态
- 浏览器内新建笔记，草稿保存在 `localStorage`
- 手机、平板与桌面端响应式布局

## 本地预览

直接打开 `index.html` 即可。某些浏览器对 `file://` 下的剪贴板接口有限制，完整功能建议使用任意静态服务器访问。

## 添加自己的笔记

打开 `notes-data.js`，在数组最前面添加一条内容：

```js
{
  id: "my-note",
  title: "笔记标题",
  summary: "一句话摘要",
  category: "前端",
  tags: ["JavaScript", "学习"],
  date: "2026-12-07",
  updated: "2026-12-07",
  readTime: 8,
  progress: 30,
  featured: false,
  icon: "JS",
  accent: "coral",
  body: "<p>正文内容</p><h2 id=\"section-one\">小节标题</h2><p>更多内容</p>"
}
```

`accent` 可使用 `coral`、`green`、`blue`、`gold` 或 `purple`。

## 部署

仓库推送至 GitHub 后，在仓库的 **Settings → Pages** 中选择 **Deploy from a branch**，分支设为 `main`，目录设为 `/ (root)`。网站地址通常为：

```text
https://<你的用户名>.github.io/<仓库名>/
```

网站使用相对路径，也可以部署在仓库子路径下。
