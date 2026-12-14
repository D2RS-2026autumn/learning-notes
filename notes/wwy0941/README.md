# 人工智能应用笔记

一份由真实对话、研究文件与海报成品整理而成的单页笔记，包含五个板块：

- 线上网站：https://wwy0941.github.io/ai-application-notes/
- GitHub 仓库：https://github.com/wwy0941/ai-application-notes

1. 在 Windows 中将 DeepSeek 模型 API 接入 ChatGPT / Codex
2. 湖北磷石膏人工土壤生态修复计划
3. 下载、安装与应用 Codex Skills
4. 使用技能与不使用技能的小王子阅读海报对比
5. 本次“整理并部署 GitHub”的对话记录

## 本地预览

在项目根目录运行：

```powershell
python -m http.server 8000
```

然后打开：

```text
http://localhost:8000
```

不要直接双击 `index.html` 后再判断下载链接或浏览器安全策略，建议始终通过本地 HTTP 服务预览。

## GitHub Pages 发布

1. 创建一个公开 GitHub 仓库，例如 `ai-application-notes`。
2. 推送本仓库的 `main` 分支。
3. 打开仓库的 **Settings → Pages**。
4. 在 **Build and deployment** 中选择 **Deploy from a branch**。
5. 分支选择 `main`，目录选择 `/ (root)`，保存。
6. 等待 Actions / Pages 完成部署。

本仓库带有 `.nojekyll`，用于避免 GitHub Pages 的 Jekyll 处理影响静态资源。

## 文件结构

```text
.
├─ index.html
├─ styles.css
├─ script.js
├─ assets/
│  ├─ tutorial/
│  ├─ research/
│  ├─ posters/
│  └─ downloads/
├─ .nojekyll
└─ README.md
```

## 内容说明

- DeepSeek 与 Skills 教程按 Windows 场景补写，配置字段与入口以官方文档为基准。
- 磷石膏板块保留两份原始 DOCX，网页提供结构化的研究摘要与来源列表。
- 海报板块展示版本 A（使用技能）与版本 B（不使用技能）的高清原图，并明确标记尺寸、制作路径和差异。
- 发布内容不包含 API Key、隐藏推理或原始工具日志。

## 主要来源

- [DeepSeek：接入 Codex](https://api-docs.deepseek.com/zh-cn/quick_start/agent_integrations/codex/)
- [DeepSeek：Responses API](https://api-docs.deepseek.com/zh-cn/api/create-response/)
- [OpenAI Codex：Skills](https://developers.openai.com/codex/skills)
- [Agent Skills Specification](https://agentskills.io/specification)
- [生态环境部：HJ 1415—2025](https://www.mee.gov.cn/ywgz/fgbz/bz/bzwb/gthw/gtfwwrkzbz/202506/W020250610357238541210.pdf)
