# 第二课：DeepSeek 与 Codex、GitHub 作业与手账网站

> 把 DeepSeek 与 Codex 联系起来，在 GitHub 注册账号并结合课题完成作业上交，同时搭建一个可展示的手账网站。

## 背景

- 上一课认识了 AI，本课开始动手：让不同 AI 工具协作，并用 GitHub 管理成果、完成作业交付。

## 核心内容

### 1. 把 DeepSeek 与 Codex 联系起来

- DeepSeek：对话与推理能力强，适合查资料、想思路、写文字。
- Codex：OpenAI 的编程智能体，能在电脑里实际执行任务（读写文件、运行命令、部署网站）。
- 联动思路：用 DeepSeek 想方案、出内容，再把需求整理成任务交给 Codex 落地实现。
- 常见做法：把 DeepSeek 的对话结果或需求交给 Codex 执行，让两者分工协作。

### 2. GitHub 注册账号与作业上交

- 注册 GitHub 账号，了解仓库（repository）、提交（commit）、推送（push）等基本概念。
- 结合自己的课题，把作业整理后通过 GitHub 提交：新建仓库 → 上传文件，或用 git 推送。
- 作业形式可以是笔记站点、代码或文档，关键是能在仓库里看到并成功提交。

### 3. 手账网站

- 在已部署的网站（本笔记站点）中设置手账相关内容。
- 目标：做出一个能正常访问、可以展示给大家看的页面。
- 基本步骤：写 Markdown 内容 → 配置导航 → 推送到 GitHub → Actions 自动发布。

## 实践 / 示例

- 在 `docs/notes/` 下新建一个 Markdown 文件，写一段手账内容，提交后查看网站更新。
- 访问 `https://yx-0511.github.io/ai-application-notes/` 确认页面能正常展示。

## 成果：生日贺卡制作网站

把这一课学到的「AI + 网站搭建」能力用起来，做了一个**生日贺卡制作器**：填写收卡人、祝福语和落款，选择主题，实时预览，并下载成高清图片。

<a class="md-button md-button--primary" href="../../birthday-card/index.html" target="_blank" rel="noopener">🎂 打开生日贺卡制作器</a>

> 这个页面用 HTML + Canvas 实现，不依赖外部库。输入内容会实时渲染到贺卡上，点「下载贺卡 PNG」可以保存一张 1800×2400 的图片，适合发微信或打印。

## 我的小结

- 学会了让 DeepSeek 与 Codex 分工协作：DeepSeek 出思路，Codex 动手做。
- 完成 GitHub 注册、结合课题提交作业，并搭出可展示的手账网站。
