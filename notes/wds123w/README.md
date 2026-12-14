# 人工智能学习笔记

一套面向初学者、也方便复习和查阅的中文人工智能笔记。内容从基本概念出发，逐步覆盖机器学习、深度学习、Transformer 与大语言模型、提示词工程、RAG、Agent、评估与安全。

## 在线阅读

正式站点：[https://wds123w.github.io/ai-notes/](https://wds123w.github.io/ai-notes/)

源码仓库：[https://github.com/wds123w/ai-notes](https://github.com/wds123w/ai-notes)

目录和阅读顺序见 [首页](index.md)。

## 内容目录

1. [学习地图](notes/00-learning-map.md)
2. [人工智能基础](notes/01-foundations.md)
3. [机器学习入门](notes/02-machine-learning.md)
4. [深度学习入门](notes/03-deep-learning.md)
5. [Transformer 与大语言模型](notes/04-transformer-llm.md)
6. [提示词、RAG 与 Agent](notes/05-prompt-rag-agent.md)
7. [评估、安全与幻觉](notes/06-evaluation-safety.md)
8. [实践路线与资源](notes/07-practice-roadmap.md)
9. [AI 应用实操：Codex、API、提示词、GitHub 与 Skill](notes/08-ai-applications.md)

## 本地预览

仓库使用 Jekyll 构建静态网站。已安装 Ruby 和 Bundler 时，可以运行：

```powershell
bundle install
bundle exec jekyll serve
```

如果只想阅读内容，直接打开任意 Markdown 文件即可。

## 自动发布

推送到 `main` 分支后，GitHub Actions 会执行 [Pages 工作流](.github/workflows/pages.yml)，自动构建并发布网站。

首次连接仓库后，在 GitHub 仓库中完成一次设置：

1. 打开 **Settings → Pages**。
2. 在 **Build and deployment → Source** 中选择 **GitHub Actions**。
3. 推送一次内容，等待 **Actions** 中的 `Deploy AI Notes` 完成。

## 持续同步

修改 Markdown 后，在 PowerShell 中运行：

```powershell
.\scripts\sync-github.ps1
```

脚本会暂存改动、创建提交并推送到 `origin`。如需定时同步，可在 Windows 任务计划程序中安排这个脚本；但计算机休眠、未联网或 Git 凭据失效时，同步会暂停。

## 参与贡献

欢迎提交问题、勘误和补充内容。引用或转载时请保留来源与署名。详细约定见 [贡献指南](CONTRIBUTING.md)。

## 许可

除非文件内另有说明，本仓库原创笔记采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh-hans) 许可，可自由分享与改编，但需注明来源。
