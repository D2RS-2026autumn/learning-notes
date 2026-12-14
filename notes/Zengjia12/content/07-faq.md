# 一些零散问题

这里放那些放在正文里太啰嗦、但又确实会被问到的东西。

## Key 相关

**泄露了怎么办**

马上去 platform.deepseek.com 把那个 Key 删掉，重新生成一个。删除立刻生效，旧 Key 当场作废。

仓库里也要清：

```bash
git rm --cached .env
git commit -m "chore: 移除密钥"
git push
```

但历史里还有。个人项目最快的办法是删仓库重建。如果已经被刷了额度，联系客服说明情况。

真正的预防是别让 Key 出现在前端。所有需要密钥的请求，都走自己的后端中转。

**余额不足会怎样**

接口返回 402 Insufficient Balance。在 Codex 里表现为请求失败。

**一个 Key 能给几个应用用**

技术上不限，按用量计费。建议按用途分开建，一个给 Codex，一个给脚本。出问题好排查，泄露了也只影响一个。

## Codex 相关

**改了 config.toml 没生效**

按这个顺序看：文件是不是在 `~/.codex/config.toml`（用户主目录，不是项目目录）、TOML 语法有没有错（顶层字段写到 section 后面去了）、改完重启客户端没有、启动 banner 上显示的模型是什么。

**想临时换个模型**

用 profile。在 `config.toml` 里加一段：

```toml
[profiles.pro]
model = "deepseek-v4-pro"
model_provider = "deepseek"
model_reasoning_effort = "high"
```

启动时指定：

```bash
codex --profile pro
```

**怎么恢复成官方配置**

跑脚本选第 9 项，或者从 `~/.codex/backup-deepseek/` 里把备份的 `config.toml` 拷回去。

## 部署相关

**Pages 和普通服务器有什么区别**

Pages 只放静态文件，HTML、CSS、JS、图片。没有后端，不能跑 Python 或 Node 的服务端代码，不能连数据库。

需要后端就把前端放 Pages，后端另找地方（云函数、Render、Railway 之类）。

**打开是白屏**

先 F12 看 Console。404 说明路径错，SyntaxError 说明代码有语法错。再看 Network 哪个文件没加载成功。检查引用路径是不是以 `/` 开头的绝对路径。检查文件名大小写，Linux 服务器上 `Style.css` 和 `style.css` 是两个文件。

都排除完，本地起个 http.server 再试一次，排除浏览器缓存。

**每次改动要等一两分钟**

正常。Pages 有构建队列，免费额度下一般一到三分钟。仓库的 Actions 标签页能看构建进度和失败原因。

**能不能用自己的域名**

可以，Settings → Pages → Custom domain 填域名，然后在域名服务商那里加一条 CNAME 指向 `用户名.github.io`。HTTPS 证书 GitHub 自动签。不过自己看看的话没必要折腾。

## 术语

**API Key** — 证明"你是你"的一串密钥，形如 `sk-xxxx`。调用接口都要带它，费用记在账户上。等同密码。

**Token** — 两个意思，容易混。一是 API Key 那串字符；二是模型计费单位，中文一个字大概一到两个 token。看到"上下文 128K"，说的是能一次处理多少 token。

**Responses API** — OpenAI 定义的一套接口协议，支持多轮、工具调用、结构化输出。Codex 用它跟模型通信，DeepSeek 原生支持，所以能直接对接。

**Provider** — 模型提供方。配置里的 `[model_providers.deepseek]` 就是声明一个叫 deepseek 的提供方，给它地址和协议。

**Wire API** — 传输协议的形态。Codex 只认 `responses`，写别的连不上。

**PAT** — Personal Access Token，GitHub 的个人访问令牌，`ghp_` 开头。代替密码做 git 认证，可以设权限范围和过期时间。

**SSH Key** — 一对公私钥。公钥交给 GitHub，私钥留本地，推送时自动验证。配一次长期有效。

**Remote** — 远程仓库，托管在服务器上的副本，默认叫 `origin`。

**Branch** — 分支，同一条时间线上的并行版本。`main` 是主分支。

**Commit** — 提交，一次快照，记录"这一刻所有文件的状态"和一段说明。有哈希值，随时能回到任意一次。

**Staging Area** — 暂存区，`git add` 之后的中间地带。可以挑部分改动提交。

**相对路径 / 绝对路径** — `css/style.css` 从当前位置找，`/css/style.css` 从域名根找。部署到子路径时绝对路径会失效。
