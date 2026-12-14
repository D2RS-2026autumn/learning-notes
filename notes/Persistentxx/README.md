# 人工智能应用课程学习笔记

本站包含两个相互独立的栏目：

1. **人工智能笔记**：三份课程原始学习笔记，内容包括深度搜索、DeepSeek API 与 Codex 制作网站、GitHub 入门与协作。
2. **技能学习**：独立的 Python 在线练习栏目，目前试点第4篇“字符串方法”的 4.1～4.10。

网站采用纯静态 HTML、CSS 和 JavaScript，不依赖 npm、Vite、Jekyll 主题或构建步骤。

## 页面结构

```text
ai-notes/
├── index.html
├── notes/
│   ├── 01.html
│   ├── 02.html
│   └── 03.html
├── skills/
│   ├── index.html
│   ├── questions.json
│   ├── runner.js
│   └── pyworker.js
├── assets/
│   ├── style.css
│   └── img/
├── 第01课-深度搜索.md
├── 第02课-DeepSeek-API与Codex制作网站.md
├── 第03课-GitHub入门.md
├── README.md
└── .nojekyll
```

人工智能笔记的 Markdown 文件作为源稿保留在根目录，`notes/` 中是供浏览器阅读的 HTML 版本。技能学习题目保存在 `skills/questions.json`，不会加载在首页或课程笔记中。

## 本地预览

课程笔记可以直接双击根目录的 `index.html`。Python 在线练习需要 Web Worker，因此应通过本地 HTTP 服务器预览：

```powershell
python -m http.server 8000
```

然后打开 `http://localhost:8000/skills/`。

## 技能学习模块

- Python 在 Web Worker 中运行，避免死循环阻塞页面。
- 主线程 10 秒没有收到结果时会终止并重建 Worker。
- CodeMirror 5 提供 Python 代码编辑环境。
- 判题按用例展示输入、期望和实际结果。
- 进度与代码草稿保存在浏览器的 `localStorage` 中。
- Pyodide 0.26.4 从 CDN 加载；课程首页和人工智能笔记页面不会提前加载运行时。

## API Key 与环境变量

笔记和示例中的密钥占位符统一为 `YOUR_API_KEY`，它不是可用凭证。请自己填写环境变量，不要把真实 Key 写入笔记、HTML、JavaScript、截图或 Git 提交。

```powershell
$env:DEEPSEEK_API_KEY = "YOUR_API_KEY"
```

公开静态网站不应直接调用需要私钥的 API；若需要后端请求，应另外部署有密钥保护的服务。

## 发布约束

- 仓库名称：`ai-notes`
- 仓库可见性：公开
- Pages 来源：默认分支 `main` 的根目录
- 不使用自定义域名
- 不使用 `/docs` 子目录
- 不使用 GitHub Actions 部署
- `.nojekyll` 位于仓库根目录
