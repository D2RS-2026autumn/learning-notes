<div align="center">

# 🧠 AI 研习笔记 · 人工智能与应用

一个面向 **「人工智能与应用」** 学习者的现代化 Markdown 记笔记网站。

单文件实现，零依赖，打开即用，数据本地保存。

[快速开始](#-快速开始) · [功能特性](#-功能特性) · [部署到 GitHub Pages](#-部署到-github-pages) · [License](#-license)

</div>

---

## ✨ 功能特性

- 📝 **笔记管理**：新建、编辑、删除；支持标题、正文、标签、分类、创建/更新时间
- 📖 **Markdown**：编辑/预览切换，支持标题、加粗、斜体、列表、引用、链接、代码块
- 🔍 **检索筛选**：关键词搜索（标题/正文/标签/分类）+ 分类/标签筛选 + 收藏/置顶视图
- ⭐ **收藏 & 置顶**：一键收藏（★）与置顶（📌），置顶笔记优先排序
- ✨ **AI 摘要**（本地模拟）：提取要点、章节与关键词，不调用外部 API
- 💾 **本地持久化**：数据保存于 `localStorage`，刷新不丢失
- 📱 **响应式布局**：桌面三栏，移动端侧栏抽屉式折叠
- 🎨 **现代设计**：深蓝 + 白色 + 浅灰，青色/紫色点缀，卡片式布局

## 🚀 快速开始

无需安装任何依赖：

1. 克隆或下载本项目
2. 双击 `index.html`，或直接拖入浏览器
3. 首次打开即可看到 8 条示例笔记

## 🌐 部署到 GitHub Pages

1. 将本文件夹推送到 GitHub 仓库
2. 进入仓库 **Settings → Pages**
3. **Source** 选择 `Deploy from a branch`，分支选 `main`，目录选 `/ (root)`，点击保存
4. 稍等片刻，即可通过 `https://<用户名>.github.io/<仓库名>/` 访问

> 根目录已放置 `.nojekyll` 文件，可让 GitHub Pages 跳过 Jekyll 处理，直接托管静态文件。

## 🗂️ 项目结构

```
.
├── index.html   # 页面结构 + 样式 + 交互逻辑（单文件）
├── README.md    # 项目说明
├── LICENSE      # MIT 开源协议
└── .nojekyll    # 关闭 GitHub Pages 的 Jekyll 处理
```

## 🔧 技术实现

- 纯原生 **HTML + CSS + JavaScript**，无框架、无构建工具
- 内置 **无依赖的 Markdown 渲染器**（渲染前做 HTML 转义，避免 XSS）
- 图标全部使用 **内联 SVG**，无外部资源，加载不失败
- 数据以 `ai-notes-app-v1` 为键存储于浏览器 `localStorage`

## 💾 数据存储说明

数据保存于浏览器 `localStorage`，键为 `ai-notes-app-v1`，结构如下：

```json
{
  "notes": [{
    "id": "…",
    "title": "…",
    "content": "…",
    "tags": ["…"],
    "category": "…",
    "favorite": false,
    "pinned": false,
    "createdAt": 0,
    "updatedAt": 0
  }],
  "categories": ["人工智能基础", "…"]
}
```

> ⚠️ 清除浏览器站点数据会清空笔记。如需重置示例数据，可在开发者控制台执行
> `localStorage.removeItem('ai-notes-app-v1')` 后刷新页面。

## 📝 内置示例主题

人工智能基础 · 机器学习 · 深度学习 · 自然语言处理 · 计算机视觉 · 大模型应用 · AI 伦理与安全 · 项目实践

## 📄 License

[MIT](./LICENSE) © AI 研习笔记
