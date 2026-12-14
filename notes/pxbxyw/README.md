# 知补 AI 学习笔记

一个面向人工智能课程学习的本地优先笔记应用。它把文字笔记、Word/PDF 资料、图片、学习链接与 AI 延伸思考放在同一个工作流里，不需要后端或数据库即可使用。

![知补 AI 学习笔记界面](./docs/preview.png)

## 课程笔记内容

示例笔记已整理为《人工智能应用》课程的七章学习笔记，全部内容都存放在 `js/app.js` 的 `createSeedNotes()` 中，可直接修改正文：

1. **认识 AI**：上下文、token、典型模型选型、预训练 / 微调 / 强化学习三段式训练
2. **深度研究 vs 普通对话**：Agent 内部流程、选型判断、提示词写法、结果验收
3. **Codex 接入 DeepSeek API**：`config.toml` / `models.json` 配置、验证方式、成本与踩坑
4. **为什么在 Codex 里建项目**：项目结构、`AGENTS.md`、与「每次开新对话」的差别
5. **GitHub 入门与作业提交**：课程提交站的 Markdown + PR 规则、front matter 字段、常见错误
6. **部署到 GitHub Pages**：网页上传与 git 两条路径、Actions 配置、404 排查
7. **Skill 能力包**：目录结构、`SKILL.md` 写法、安装位置、用与不用的差别

> 修改 `createSeedNotes()` 后，请同步把 `SEED_VERSION` 加一，浏览器里旧的示例笔记会被替换，自己写的笔记不受影响。

## 功能

- 新建、编辑、搜索、筛选和收藏学习笔记
- 导入 `DOCX`、`PDF`、TXT、Markdown、CSV、JSON 和图片
- 保存附件原文件，并在浏览器内预览图片、PDF 和可提取的文档正文
- 手动补充个人理解、案例、疑问或复习提示
- 接入 OpenAI 兼容接口或 Ollama，为当前笔记生成结构化补充
- 在中文原文、中英逐段对照和 English 翻译学习三种模式间切换
- 英文模式附带关键词解释和复述提示，译文可缓存并重复使用
- 添加课程、论文、视频、工具等学习资料链接
- 深色模式、响应式布局、Markdown 导出和 JSON 数据导出
- PWA 支持，可安装到桌面，离线打开应用壳

![中英双语与翻译学习模式](./docs/language-mode.png)

## 本地运行

项目不需要 `npm install` 或构建步骤。Windows 上可直接运行：

```powershell
powershell -ExecutionPolicy Bypass -File .\serve.ps1
```

然后打开 <http://localhost:4173>。

也可以使用任意静态文件服务器，例如：

```bash
python -m http.server 4173
```

> 直接双击 `index.html` 也能打开界面，但浏览器对 `file://` 页面中的 IndexedDB、Service Worker 和跨域请求限制更多，建议使用本地 HTTP 服务。

## 部署到 GitHub Pages

1. 在 GitHub 创建一个空仓库。
2. 将当前目录推送到 `main` 分支。
3. 打开仓库的 **Settings → Pages**。
4. 在 **Build and deployment** 中将 Source 设为 **GitHub Actions**。
5. 工作流 `Deploy to GitHub Pages` 会自动部署，之后可从 Actions 或 Pages 页面获取访问地址。

示例命令：

```bash
git init
git add .
git commit -m "feat: create AI learning notes app"
git branch -M main
git remote add origin https://github.com/YOUR_NAME/YOUR_REPO.git
git push -u origin main
```

## AI 配置

点击右上角或侧栏的“设置”，选择连接方式：

- **OpenAI 兼容接口**：填写完整的 Chat Completions 地址、模型名和 API Key。
- **Ollama 本地模型**：默认可使用 `http://127.0.0.1:11434/api/chat` 和 `qwen3:8b`。

AI 请求会基于当前笔记正文、标签、正文补充和已提取的附件内容生成结果。生成内容不会自动写入，只有点击“加入内容补充”后才保存。

在笔记详情顶部选择“中英双语”或“English”即可生成翻译学习内容。翻译按段落生成，同时包含关键术语和学习提示；标题或正文修改后，旧译文会自动失效，避免中英文内容不一致。

### 安全说明

这是纯静态项目，API Key 仅保存在当前浏览器的 IndexedDB 中，不会进入仓库或导出的学习数据。但浏览器端调用意味着密钥会存在于客户端，正式上线或多人使用时，建议增加自己的服务端代理来保管密钥并处理鉴权。

## 数据与隐私

笔记、附件和学习链接都存储在浏览器 IndexedDB 中，不会自动上传到任何服务器。

- 清理浏览器站点数据会同时删除笔记，请定期导出学习数据。
- “导出学习数据”包含笔记与附件元数据，不包含附件原文件；附件需要在详情页单独下载。
- OpenAI 兼容接口与 Ollama 是否可访问取决于接口的 CORS 配置。

## 文件支持

| 类型 | 保存 | 页面预览 | 自动提取正文 |
| --- | --- | --- | --- |
| 图片 | 是 | 是 | 不适用 |
| PDF | 是 | 浏览器内置 PDF 预览 | 是 |
| DOCX / RTF | 是 | 提取后的文字 | 是 |
| TXT / MD / CSV / JSON | 是 | 是 | 是 |
| 旧版 DOC | 是 | 下载后打开 | 否 |

Word 与 PDF 的文本提取组件按需从 jsDelivr 加载。网络不可用时，原文件仍会保存在浏览器中，并可正常下载。

## 技术栈

原生 HTML、CSS 和 JavaScript，使用 IndexedDB 持久化数据，无框架、无构建步骤。项目可直接部署到 GitHub Pages。

## License

[MIT](./LICENSE)
