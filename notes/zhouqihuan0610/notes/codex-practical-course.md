# AI 应用实践：Codex 两课教程

> 从电脑基础配置开始，完成 DeepSeek API 接入和 GitHub Pages 课程发布。

## 目录

1. [实践课一：把 DeepSeek API 接入 Codex](#实践课一把-deepseek-api-接入-codex)
2. [实践课二：用 Codex 制作并发布课程笔记](#实践课二用-codex-制作并发布课程笔记)

---

## 实践课一：把 DeepSeek API 接入 Codex

完成本课后，Codex 会使用 DeepSeek 模型回答“你好”。

> **隐私提醒**：API Key 相当于账号密码。不要把真实 Key 写入公开仓库、截图或聊天记录。本课只使用环境变量名 `DEEPSEEK_API_KEY`。

### 第 1 步：准备电脑和 Codex

1. 准备一台可以联网的 Windows、macOS 或 Linux 电脑。
2. 安装并登录 Codex。
3. 在 Windows PowerShell 中检查 Codex 是否安装：

```powershell
codex --version
```

4. 创建练习目录：

```powershell
mkdir C:\ai-practice
cd C:\ai-practice
```

### 第 2 步：创建 DeepSeek API Key

1. 打开 [DeepSeek 开放平台](https://platform.deepseek.com/)并登录。
2. 进入 **API Keys** 页面，创建一个 Key，例如命名为 `codex-learning`。
3. 复制 Key 并立即保存到密码管理器。
4. 确认账户有余额，并设置合理的消费上限。

### 第 3 步：保存为环境变量

Windows PowerShell 中执行，替换占位符：

```powershell
[Environment]::SetEnvironmentVariable("DEEPSEEK_API_KEY", "你的DeepSeek_API_Key", "User")
```

关闭所有 PowerShell 和 Codex 窗口，再重新打开。只检查变量是否存在：

```powershell
if ($env:DEEPSEEK_API_KEY) { "DeepSeek Key 已加载" } else { "未找到 Key" }
```

macOS/Linux 当前终端可以临时设置：

```bash
export DEEPSEEK_API_KEY="你的DeepSeek_API_Key"
```

### 第 4 步：配置 Codex

打开 Codex 配置文件：

```text
Windows: C:\Users\<你的用户名>\.codex\config.toml
macOS/Linux: ~/.codex/config.toml
```

保留已有内容，加入：

```toml
model = "deepseek-flash"
model_provider = "deepseek"
model_reasoning_effort = "high"

[model_providers.deepseek]
name = "DeepSeek"
base_url = "https://api.deepseek.com"
env_key = "DEEPSEEK_API_KEY"
wire_api = "responses"
requires_openai_auth = false
```

配置中的 `env_key` 只保存变量名，不保存真实 Key。保存后确认文件中没有以 `sk-` 开头的密钥。

### 第 5 步：发送“你好”

重新打开 PowerShell，执行：

```powershell
codex -m deepseek-flash "你好"
```

如果收到“你好！有什么可以帮你？”一类的正常回复，就说明：

- API Key 已创建；
- 环境变量已加载；
- Codex 已选择 DeepSeek 提供商；
- DeepSeek API 可以正常访问。

### 第 6 步：常见问题

| 现象 | 检查方法 |
| --- | --- |
| 找不到 Key | 重新打开终端，检查 `DEEPSEEK_API_KEY` 拼写 |
| 401/403 | 检查 Key 是否有效、账户是否有余额 |
| 404 | 检查模型名、`base_url` 和 `wire_api` |
| 仍要求 OpenAI 登录 | 检查 `model_provider` 和 `requires_openai_auth` |
| 连接超时 | 检查网络、代理和防火墙 |

可以运行：

```powershell
codex doctor --network-only
```

---

## 实践课二：用 Codex 制作并发布课程笔记

完成本课后，会得到一个可以公开访问的 GitHub Pages 课程笔记网址。

> **隐私提醒**：提交到公开仓库前，检查其中没有 API Key、密码、真实邮箱、学号、本机路径、私人截图或未授权的课程资料。

### 第 1 步：创建 GitHub 账号

1. 打开 [GitHub 注册页面](https://github.com/signup)。
2. 填写邮箱、密码和用户名，并完成邮件验证。
3. 登录后开启双重验证。
4. 如果需要隐藏真实邮箱，使用 GitHub 提供的 `noreply` 邮箱。

### 第 2 步：安装 Git

从 [Git 官方下载页面](https://git-scm.com/downloads)安装 Git，重新打开 PowerShell：

```powershell
git --version
```

设置提交者信息：

```powershell
git config --global user.name "你的名称"
git config --global user.email "你的GitHub邮箱或noreply邮箱"
git config --global --list
```

### 第 3 步：创建 GitHub 仓库

1. 登录 GitHub，点击 **+ → New repository**。
2. 仓库名填写 `ai-course-notes`。
3. 选择 **Public**。
4. 可以添加 README，然后点击 **Create repository**。

仓库地址格式：

```text
https://github.com/<你的用户名>/ai-course-notes.git
```

### 第 4 步：让 Codex 创建课程笔记

在电脑上新建 `C:\ai-course-notes`，用 Codex 打开该目录，发送：

```text
请为“人工智能应用课程”制作一个可直接静态部署的中文课程笔记网站。

要求：
1. 创建 index.html、styles.css、notes/course-notes.md 和 README.md；
2. 首页包含课程标题、简介、章节目录、正文和复习区；
3. 正文至少包含智能体、搜索、机器学习、大语言模型和实践项目；
4. 使用响应式布局，手机和电脑都能阅读；
5. 不引用不存在的图片，不加入 API Key、真实姓名、邮箱或本机绝对路径；
6. 写完后检查所有链接和文件路径，并说明如何本地预览。
```

推荐目录结构：

```text
ai-course-notes/
├── index.html
├── styles.css
├── notes/
│   └── course-notes.md
└── README.md
```

### 第 5 步：本地预览和检查

1. 双击 `index.html` 检查页面。
2. 点击目录中的每一个链接。
3. 缩小浏览器窗口，检查手机布局。
4. 人工核对内容，修正 AI 生成的错误。

如果电脑安装了 Python，也可以运行：

```powershell
python -m http.server 8000
```

然后访问 `http://localhost:8000`。

### 第 6 步：检查隐私

```powershell
git status
```

确保没有密钥和私人资料。建议创建 `.gitignore`：

```text
.env
*.key
*.pem
.DS_Store
Thumbs.db
```

### 第 7 步：推送到 GitHub

```powershell
git init
git add .
git commit -m "Add AI course notes"
git branch -M main
git remote add origin https://github.com/<你的用户名>/ai-course-notes.git
git push -u origin main
```

第一次推送时，通过 GitHub Desktop、编辑器登录或 Git Credential Manager 完成授权。不要把账号密码直接写进远程仓库地址。

### 第 8 步：开启 GitHub Pages

1. 打开仓库的 **Settings → Pages**。
2. Source 选择 **Deploy from a branch**。
3. 分支选择 `main`，目录选择 `/ (root)`。
4. 点击 **Save**。
5. 等待 1—3 分钟。

访问地址格式：

```text
https://<你的用户名>.github.io/ai-course-notes/
```

### 第 9 步：以后更新

```powershell
git add .
git commit -m "Update AI course notes"
git push
```

推送后 GitHub Pages 会自动重新发布。页面出现 404 时，检查 `index.html` 是否在根目录、Pages 是否选择 `main` 和 `/ (root)`，以及部署是否完成。
