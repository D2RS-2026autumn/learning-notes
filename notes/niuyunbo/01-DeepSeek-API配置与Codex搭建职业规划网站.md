# 第 1 课：用 DeepSeek API 配置 Codex，搭建职业规划网站

> 上课时间：2026-12-11　｜　关键词：DeepSeek API、Codex CLI、编码智能体、职业规划网站

## 一、这节课要解决什么问题

平时用 AI 写代码，大多是在网页对话框里「问一句、复制一段」。这节课换了一种方式：

- 用 **DeepSeek 的 API** 提供模型能力（付费、按 token 计费，但稳定可控）；
- 用 **Codex 这个命令行编码智能体** 去读文件、写文件、跑命令；
- 最后让它从零做出一个能打开的「职业规划网站」。

一句话理解分工：**DeepSeek 是"大脑"，Codex 是"手"**，我们只负责把需求说清楚。

## 二、两个核心概念

**1. DeepSeek API**

DeepSeek 开放平台提供的是**兼容 OpenAI 协议**的接口，所以任何支持「自定义 base_url + API Key」的客户端都能直接接上它，不用改代码逻辑。

常用模型（按课时版本）：

| 模型名 | 特点 | 适用场景 |
| --- | --- | --- |
| `deepseek-chat` | 通用对话/编码，速度快 | 写页面、改代码、日常问答 |
| `deepseek-reasoner` | 推理型，先思考再回答 | 复杂逻辑、方案设计 |

**2. Codex**

OpenAI 出的命令行编码智能体（CLI）。它和普通聊天机器人的区别是：**能直接在当前目录里读写文件、执行命令**，所以适合"给一句话，产出一个项目"。

安装（需要 Node.js 18+）：

```bash
node -v            # 先确认版本 ≥ 18
npm install -g @openai/codex
codex --version    # 验证安装成功
```

## 三、配置步骤（本课重点）

### 1. 拿到 DeepSeek API Key

- 登录 DeepSeek 开放平台 → API Keys → 创建新 Key；
- Key 只显示一次，复制后自己保存好；
- 新账号需要先充值才能调用（按量计费，做课程项目花费很低）。

### 2. 把 Key 放进环境变量

不要把 Key 写死在代码里，用环境变量传：

```bash
# macOS / Linux（临时生效，关闭终端就没了）
export DEEPSEEK_API_KEY="sk-你的key"

# 想长期生效，写进 shell 配置文件
echo 'export DEEPSEEK_API_KEY="sk-你的key"' >> ~/.bashrc && source ~/.bashrc

# Windows PowerShell
$env:DEEPSEEK_API_KEY="sk-你的key"
```

### 3. 改 Codex 配置文件

Codex 的配置文件在 `~/.codex/config.toml`（没有就新建），加一个自定义模型提供方：

```toml
model = "deepseek-chat"
model_provider = "deepseek"

[model_providers.deepseek]
name = "DeepSeek"
base_url = "https://api.deepseek.com/v1"
env_key = "DEEPSEEK_API_KEY"
wire_api = "chat"
```

三个字段最容易出错，逐条说明：

- `base_url` 必须带 `/v1`，写成 `https://api.deepseek.com` 会 404；
- `env_key` 填的是**环境变量名**，不是 Key 本身；
- `wire_api = "chat"` 表示走 OpenAI 的 Chat Completions 协议，DeepSeek 不支持 `responses` 接口，写成 `responses` 会报错。

### 4. 启动并验证

```bash
cd ~/career-site     # 进到空目录（Codex 会以当前目录为工作区）
codex
```

进入交互界面后先问一句「你是谁、现在用的是哪个模型」，能正常回答就说明 API 接通了。

## 四、用 Codex 生成职业规划网站

### 需求怎么描述

第一次的 prompt 建议把**页面结构、风格、技术栈**都说清楚，例如：

```
用纯 HTML + CSS + JavaScript 做一个单页「大学生职业规划」网站，要求：
1. 首屏：标题、一句 slogan、开始测评按钮；
2. 自我认知模块：兴趣/性格/技能的简单问卷，用单选按钮，结果用 JS 计算；
3. 职业推荐模块：根据测评结果推荐 3 个方向，每个方向写岗位职责、所需技能、薪资区间；
4. 学习路径模块：按「入门 → 进阶 → 实战」三阶段给出资源清单；
5. 视觉：浅色背景、卡片式布局、圆角、悬停有轻微上浮，移动端能自适应；
6. 所有代码放在 index.html / style.css / script.js 三个文件里，不引入任何外部框架。
```

要点：**说清楚"给谁用、有哪几块、什么风格、什么技术栈"**，比"帮我做个职业规划网站"效果好得多。

### 迭代修改

第一版出来基本不会一次到位，接着用「小步指令」改，一轮只改一件事：

```
把职业推荐卡片改成两列布局，卡片之间间距 16px
把配色换成深蓝 + 米白，文字对比度提高一点
给问卷加一个"重新测评"按钮，点击后清空所有选择
在首屏加一个平滑滚动，点按钮跳到测评区
```

### 本地预览

```bash
python3 -m http.server 8000    # 然后浏览器打开 http://localhost:8000
```

或者直接双击 `index.html` 也能看（纯静态页面没有跨域问题）。

## 五、踩过的坑（重要）

| 现象 | 原因 | 解决办法 |
| --- | --- | --- |
| 启动就报 401 | Key 没读到 / 复制时多了空格 | `echo $DEEPSEEK_API_KEY` 确认值；重新导出 |
| 报 404 找不到接口 | `base_url` 少了 `/v1` | 改成 `https://api.deepseek.com/v1` |
| 报 unsupported api | `wire_api` 写成了 `responses` | 改成 `wire_api = "chat"` |
| 提示模型不存在 | 模型名写错，或用了没开通的模型 | 用 `deepseek-chat` 试通，再换 `deepseek-reasoner` |
| 连接超时 | 网络访问不了 `api.deepseek.com` | 换网络环境，或确认代理设置 |
| 生成的文件找不到 | Codex 在它自己的工作目录里写文件 | 启动前先 `cd` 到项目目录 |

## 六、这节课的收获

1. 搞懂了「模型 API」和「编码智能体」是两层东西：API 解决"能不能调用模型"，Codex 解决"能不能自动改文件"。
2. 配置的本质只有三件事：**base_url、key、协议类型**，任何 OpenAI 兼容平台都是这个套路（DeepSeek、Kimi、通义等换一下地址和模型名就行）。
3. 写 prompt 的能力直接决定产出质量，需求拆得越细，返工越少。

## 七、课后作业

- 把网站再补一个模块（比如"行业趋势"或"简历建议"）；
- 换 `deepseek-reasoner` 重新生成一遍，比较两个模型在代码质量上的差别；
- 把项目代码整理后提交到第 2 课建立的 GitHub 仓库里。
