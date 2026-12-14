---
layout: default
title: AI 应用实操：Codex、API、提示词、GitHub 与 Skill
description: 从注册账号、调用 API、精准提问到用 GitHub 发布作品，把 AI 真正用起来。
section: notes
order: 9
permalink: /notes/08-ai-applications/
---

# AI 应用实操：Codex、API、提示词、GitHub 与 Skill

> 一句话理解：把 AI 用起来，就是把「一个账号、一个接口、一段好问题、一个可分享的作品」串成一条闭环。

这一章不追求深入理论，而是把最常用的应用动作串起来：注册登录 Codex、调用 API、写出更精准的提问、用 GitHub 发布成果，以及用 Skill 给 Codex 装上可复用的工作流。

## 1. Codex 的注册与登录

Codex 是 OpenAI 的编程智能体，可以读写代码、执行命令、查找资料，并在本地完成端到端任务。它属于 ChatGPT 账户体系，**不需要单独注册 Codex 账户**：有一个 ChatGPT Free / Go / Plus / Pro 账户即可使用；也可以用 OpenAI API Key 登录，按 API 额度计费。

### 1.1 两种使用方式

- 桌面或网页应用：安装 ChatGPT 桌面端（macOS 或 Windows），在应用内选择 Codex；或登录网页版后切换到 Codex 工作区。
- 命令行 CLI：适合开发者，直接在终端里操作，轻量、可脚本化。

### 1.2 安装 Codex CLI

Windows PowerShell 可用官方安装脚本：

```powershell
powershell -ExecutionPolicy Bypass -c "irm https://chatgpt.com/codex/install.ps1 | iex"
```

也可以用 npm 安装（需要先装 Node.js）：

```bash
npm install -g @openai/codex
```

macOS 还可以用 Homebrew：

```bash
brew install --cask codex
```

### 1.3 登录与首次运行

```bash
codex --version   # 验证安装成功
codex             # 启动并登录
```

运行 `codex` 后按提示选择登录方式：ChatGPT 账户或 OpenAI API Key。登录后选择一个项目目录，确认在本地（Local）执行，就可以发出第一条消息。

> 提示：访问 chatgpt.com、platform.openai.com 需要稳定的网络环境。登录请使用自己的账户，不要借用他人账户或共享 API Key。

## 2. 调用 API

API 是把模型能力嵌入自己程序的方式。最常用的是 OpenAI 官方 SDK，底层是 HTTP 请求。

### 2.1 获取 API Key

1. 打开 [platform.openai.com/api-keys](https://platform.openai.com/api-keys) 创建密钥。
2. 密钥只在创建时完整显示一次，请立即复制保存。
3. 把密钥放进环境变量，不要写进代码，更不要提交到 Git 仓库。

### 2.2 用 Python 调用（Responses API）

```bash
pip install openai
```

```python
import os
from openai import OpenAI

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

response = client.responses.create(
    model="gpt-6.2-astra",
    input="用一句话写一个关于独角兽的睡前故事。",
)

print(response.output_text)
```

说明：模型名会更新，请以官方文档为准；`responses.create` 是当前推荐的 Responses API 写法。

### 2.3 用 curl 快速测试

```powershell
$env:OPENAI_API_KEY = "sk-你的密钥"

curl.exe https://api.openai.com/v1/responses `
  -H "Authorization: Bearer $env:OPENAI_API_KEY" `
  -H "Content-Type: application/json" `
  -d '{"model":"gpt-6.2-astra","input":"你好，请用一句话介绍你自己。"}'
```

### 2.4 安全与成本

- API Key 等于你的身份和钱包，泄露可能被他人盗用；优先使用环境变量或密钥管理服务。
- 调用按 token 计费，长输入、多轮对话和大量文档都会增加成本。
- 为程序设置调用上限、速率限制、超时与重试，避免失控烧钱。
- 生产环境要脱敏日志，不要把用户隐私直接送入 API。

## 3. 如何简单、精准地提问

好的提问不是堆叠「请你认真、务必准确」这类话，而是减少歧义、补齐上下文、约束输出。

### 3.1 一个实用公式

**角色 + 任务 + 背景/材料 + 步骤/约束 + 输出格式 + 失败处理**

不一定每次都要六项齐全，但任务越复杂，给出的信息越完整越好。

### 3.2 反例与正例

反例：

```text
帮我看看这段代码。
```

正例：

```text
你是 Python 工程师。请审查下面的函数，目标是找出性能问题和潜在 bug。
约束：只基于代码内容判断，不确定的地方明确说「不确定」。
输出：先给一句话结论，再列最多 3 条问题，每条附上所在行号和修改建议。

[在此处粘贴代码]
```

### 3.3 给 Codex 提问的要点

- 说明目标而不是只描述步骤：说「让这个脚本能跨平台运行」，比「你改一下」更有效。
- 给出验收标准：能运行、通过测试、输出符合某个格式。
- 涉及不可逆操作前，先让它复述理解，再动手。
- 分小步推进，每步验证；保留回滚点，例如每个关键步骤前先做一次 git 提交。

### 3.4 迭代收敛

先宽后窄：先给全貌，再针对具体点追问。把回答当作草稿，用「更简洁一点」「加个例子」「改成面向初学者的语气」持续收敛。

## 4. GitHub 的使用

GitHub 是托管代码与文档、协作开发、发布网站的平台。学习笔记放上去，既能版本管理，也方便他人查看和共享。

### 4.1 基本流程

1. 注册 github.com 账户。
2. 创建一个公开（Public）仓库，可以选择初始化 README。
3. 安装 Git，并配置身份：

```bash
git config --global user.name "你的用户名"
git config --global user.email "你的邮箱"
```

常用命令：

```bash
git clone <仓库地址>       # 拉取远程仓库
git status                # 查看改动状态
git add .                 # 暂存所有改动
git commit -m "说明文字"    # 提交
git push                  # 推送到远程
```

### 4.2 用 GitHub Pages 发布网页

- 仓库里的 Markdown 可以由 Jekyll 自动构建成网页，也可以放静态 HTML。
- 本站采用 GitHub Actions：推送到 `main` 分支后自动构建并部署，地址形如 `https://<用户名>.github.io/<仓库名>/`。
- 首次使用需在仓库的 Settings → Pages → Build and deployment 中把 Source 选为 GitHub Actions。

### 4.3 协作与安全

- 用 fork 复制一份到自己的账户，修改后提交 Pull Request 参与他人项目。
- 用 Issue 记录问题，用 README 说明项目用途和用法。
- 不要在公开仓库放密钥、密码、token 和个人隐私数据。

## 5. Skill 与 Codex 联合使用

Skill 是把一类工作流程打包起来、让 Codex 按需加载的「技能包」，适合反复出现的任务。

### 5.1 Skill 是什么

一个 Skill 就是一个目录，核心文件是 `SKILL.md`。它由两部分组成：

- YAML frontmatter：必须包含 `name` 和 `description`，其中 `description` 写清「做什么、什么时候用」。
- Markdown 正文：具体步骤和规则。

Skill 目录里还可以按需附带 `scripts/`（脚本）、`references/`（参考资料）和 `assets/`（资源文件）。

### 5.2 放哪里

- 项目级：`.codex/skills/<技能名>/SKILL.md`，只对当前项目生效。
- 用户级：`~/.codex/skills/<技能名>/SKILL.md`，对所有项目生效。

### 5.3 最小示例

```markdown
---
name: proofread-zh
description: 用户要求校对中文文档、检查错别字和标点、统一用语时使用。
---

按以下步骤校对用户提供的中文文本：
1. 只改错别字、标点和明显语病，不改写作风格。
2. 术语保持统一，首次出现时给出修改建议。
3. 输出修改对照，并简要说明每条修改的原因。
```

使用时可以显式写 `$proofread-zh`，也可以让 Codex 根据 `description` 在合适时自动触发。

### 5.4 让 Skill 更可靠

- `name` 简短且唯一，`description` 明确写出触发场景。
- 把长说明放进 `references/`，`SKILL.md` 只保留入口和核心步骤。
- 把可重复的操作写成 `scripts/`，而不是让人工逐行重打。
- 用示例、验收标准和边界条件减少歧义。

## 6. 一条可复用的上手路径

1. 注册并登录 ChatGPT / Codex。
2. 在平台创建 API Key，跑通第一个「你好」请求。
3. 用「角色 + 任务 + 背景 + 格式 + 约束」重写一个常用提问，比较前后效果。
4. 把项目推到 GitHub，开启 Pages 得到公开链接。
5. 给一个重复任务写 Skill，验证 Codex 能否稳定触发。

上一章：[实践路线与资源](07-practice-roadmap.md) · 返回[学习地图](00-learning-map.md)
