# AI 应用课 · 学习笔记

一套面向人工智能应用课程的中文学习站，重点覆盖 DeepSeek API 接入 Codex、GitHub 仓库应用、Skill 技能，以及 AI 应用设计与生产化。

## 内容

- DeepSeek API Key 接入 Codex
- 官方一键配置、模型选择与恢复流程
- API Key 安全与常见故障排查
- GitHub 仓库、分支、提交与 Pull Request
- GitHub Pages 静态站点部署
- Skill 安装、调用与 `SKILL.md` 编写
- 应用基础与场景判断
- 提示工程与结构化输出
- 模型参数与可靠 API 调用
- RAG 检索增强
- Agent 与工具设计
- 多模态应用
- 离线、在线评测
- 生产化架构与安全
- 课程项目路线

页面内置章节搜索、学习进度、明暗主题、命令复制、架构选择器、知识自测、打印/PDF 和 Markdown 笔记下载。

## 官方参考

- [DeepSeek 接入 Codex](https://api-docs.deepseek.com/zh-cn/quick_start/agent_integrations/codex/)
- [DeepSeek API Key](https://platform.deepseek.com/api_keys)
- [OpenAI Skills](https://github.com/openai/skills)
- [GitHub Pages](https://docs.github.com/pages)

## 本地预览

项目是纯静态站点，无构建依赖。可直接打开 `index.html`，或在本目录启动任意静态文件服务器。

```powershell
# 如果本机安装了 Python
python -m http.server 8000
```

访问 `http://localhost:8000`。

## 部署到 GitHub Pages

仓库内置 `.github/workflows/pages.yml`。首次部署时：

1. 在 GitHub 仓库打开 **Settings → Pages**。
2. 将 **Build and deployment → Source** 设为 **GitHub Actions**。
3. 推送到 `main` 分支，等待 Pages 工作流完成。

站点地址通常为：

```text
https://<github-username>.github.io/<repository-name>/
```

## 文件结构

```text
.
├── .github/workflows/pages.yml
├── .nojekyll
├── index.html
├── styles.css
├── app.js
├── notes.md
└── README.md
```

## 许可

内容与代码使用 MIT License。
