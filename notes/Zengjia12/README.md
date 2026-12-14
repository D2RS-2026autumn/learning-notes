# AI 应用学习笔记

把 DeepSeek 接进 Codex，写一个能跑的页面，推到 GitHub 上拿到一个能打开的链接。这份笔记记的是这一路的实际步骤。

线上地址：https://zengjia12.github.io/ai-learning-notes/

## 内容

| 章节 | 内容 |
| --- | --- |
| 01 | 开始之前：整体顺序、需要准备的东西 |
| 02 | 环境准备：Node.js、Git、VS Code、终端 |
| 03 | 把 DeepSeek 配进 Codex：一键脚本与手动配置 |
| 04 | 建一个项目：目录结构、本地预览、`git init` |
| 05 | 让 AI 帮改代码：怎么把需求说清楚 |
| 06 | 把项目推到 GitHub：建仓、push、GitHub Pages |
| 07 | Git 常用命令：按场景查 |
| 08 | 零散问题：报错、术语 |

## 实现

纯静态，没有运行时依赖。

- 原生 HTML / CSS / JavaScript，不用框架也不用构建工具
- 内容写在 `content/*.md`，`build.mjs` 编译成 `assets/js/content.js`
- 带深色模式、关键词搜索（`/` 或 `Ctrl+K`）、章节导航、阅读进度、代码块复制
- 移动端可用

## 本地看

直接双击 `index.html`，或者起个服务：

```bash
npx serve .
# 或
python -m http.server 8000
```

## 改内容

编辑 `content/` 下对应的 md 文件，然后重新生成：

```bash
node build.mjs
```

`build.mjs` 支持标题、段落、列表（含任务清单）、表格、代码块、引用、分割线，以及一种提示框写法：

```markdown
::: warn 标题
内容
:::
```

类型有 `tip`、`warn`、`danger`、`info`，不写类型会当普通提示处理。

## 目录

```text
.
├─ index.html              页面骨架
├─ build.mjs               Markdown → content.js
├─ content/                笔记源文件
├─ assets/
│  ├─ css/style.css        样式
│  └─ js/
│     ├─ content.js        自动生成，不要手改
│     └─ app.js            路由、搜索、主题、目录
└─ .gitignore
```

## 部署

已经挂在 GitHub Pages 上，仓库是 https://github.com/Zengjia12/ai-learning-notes 。

以后更新：

```bash
node build.mjs
git add .
git commit -m "docs: 更新笔记"
git push
```
