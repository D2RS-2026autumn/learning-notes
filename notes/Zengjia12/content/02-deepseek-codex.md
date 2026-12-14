# 把 DeepSeek 配进 Codex

Codex 是 OpenAI 的编程助手，CLI、桌面端、VS Code 扩展三个客户端读的是同一份配置：`~/.codex/config.toml`。它通过 Responses API 和模型通信，DeepSeek 原生支持这个协议，所以把提供方指过去就能用，按 `sk-` 开头的 Key 计费。

配好之后等于用 DeepSeek 的价格，用上 Codex 这个 agent 的读写文件和执行命令的能力。

## 先拿 API Key

打开 platform.deepseek.com，注册登录，在 API Keys 页面点创建。

这个 Key 弹窗关掉就再也看不到，只能重新生成。先在记事本里存一份。它等同于账户密码，不要写进代码，更不要提交到仓库。

账户里得有余额，否则调用会返回 402。

## 装 Codex

```bash
npm install -g @openai/codex
codex --version
```

要 0.164 或更高，低版本不认新版的独立搜索配置。

然后随便找个目录跑一次 `codex`，让它把 `~/.codex` 目录生成出来。Windows 上就是 `C:\Users\你的用户名\.codex\`。

## 方式一：一键脚本

官方给了脚本，会自动备份旧配置、写模型目录、改 config.toml。

Windows 在 PowerShell 里：

```powershell
irm https://cdn.deepseek.com/api-docs/codex-deepseek-setup-en.ps1 | iex
```

macOS 或 Linux：

```bash
bash <(curl -fsSL https://cdn.deepseek.com/api-docs/codex-deepseek-setup-en.sh)
```

跑起来是个菜单：

- 选 1，用 `deepseek-flash`，快一些，支持图片输入
- 选 2，用 `deepseek-v4-pro`，想得更深，适合复杂重构
- 选 9，恢复成官方配置，把 DeepSeek 的设置全撤掉

第一次运行会让你输入 API Key。脚本做的事是：把现有 `config.toml` 备份到 `~/.codex/backup-deepseek/`，写 `models.json`，改 `config.toml`，做完整性检查，通过了才替换。原有的 MCP 配置和项目信任列表会保留。

配坏了不用慌，选 9，或者直接从备份目录把文件拷回来。

## 方式二：手动改

想搞清楚每个字段在干什么，就手动配，要写两个文件。

第一个是 `~/.codex/models.json`，告诉 Codex 这个模型长什么样。关键在 `input_modalities` 里带 `image`，Codex 才知道它能看图。完整内容比较长，从官方文档复制最稳，结构大致是：

```json
{
  "models": [
    {
      "id": "deepseek-flash",
      "display_name": "DeepSeek Flash",
      "context_window": 128000,
      "input_modalities": ["text", "image"],
      "supported_reasoning_efforts": ["low", "medium", "high"]
    }
  ]
}
```

第二个是 `~/.codex/config.toml`：

```toml
model = "deepseek-flash"
model_provider = "deepseek"
preferred_auth_method = "apikey"
forced_login_method = "api"
model_reasoning_effort = "high"
show_raw_agent_reasoning = true
suppress_unstable_features_warning = true
model_catalog_json = "~/.codex/models.json"

[features]
standalone_web_search = true

[model_providers.deepseek]
name = "deepseek"
base_url = "https://api.deepseek.com/"
wire_api = "responses"
experimental_bearer_token = "sk-你的APIKey"
supports_standalone_web_search = true

[desktop]
enabled-reasoning-efforts = ["low", "medium", "high", "xhigh", "ultra", "max"]
```

字段是这么回事：

| 字段 | 作用 |
| --- | --- |
| `model` | 默认模型，必须是 models.json 里声明过的 id |
| `model_provider` | 对应下面 `[model_providers.xxx]` 的名字 |
| `preferred_auth_method`、`forced_login_method` | 用 API Key 认证，跳过 ChatGPT 账号登录 |
| `model_reasoning_effort` | 推理档位，越高越慢也越贵 |
| `show_raw_agent_reasoning` | 显示思考过程，CLI 里按 `Ctrl + T` 看 |
| `suppress_unstable_features_warning` | 关掉"启用了不稳定功能"的黄字警告 |
| `model_catalog_json` | 模型元数据文件的位置 |
| `base_url` | DeepSeek 的接口地址，注意结尾有斜杠 |
| `wire_api` | 通信协议，必须是 `responses` |
| `experimental_bearer_token` | 你的 Key |

有两个地方特别容易写错。

一是 `suppress_unstable_features_warning` 的位置。它必须写在顶层，也就是第一个 `[section]` 之前。写到 `[features]` 下面会被当成 features 的子项，启动直接报错。TOML 的规则是：一旦出现了 `[section]`，后面的裸键值全都属于那个 section。

二是 `base_url` 结尾的斜杠。写 `https://api.deepseek.com` 有时候能跑，标准写法是带 `/`，遇到 404 先看这里。

另外如果你原来的配置里有顶层的 `web_search`，要删掉，不然会和脚本写入的 `[features]` 打架。

## 验证一下

进任意项目目录，跑起来：

```bash
cd /path/to/your-project
codex
```

看启动 banner 上显示的模型名是不是 `deepseek-flash`。还是 GPT 的名字就说明没生效，通常是文件放错了位置（放到了项目目录而不是用户主目录），或者 TOML 语法有错。

然后让它读个文件试试，用中文问：

```text
看看当前目录下有哪些文件，说说这个项目是干什么的
```

能正常读文件、能回答，就成了。

想单独确认 Key 和网络通不通，用 curl 直接打接口：

```bash
curl https://api.deepseek.com/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer sk-你的APIKey" \
  -d '{
    "model": "deepseek-chat",
    "messages": [{"role": "user", "content": "一句话打个招呼"}]
  }'
```

返回里有 `choices` 就是通的。401 是 Key 不对，402 是余额没了，404 是模型名或地址写错了。

## 三个客户端都能用

配一次就够了。Codex CLI 在终端里敲 `codex`；ChatGPT 桌面端的模型选择器里会显示你配的模型，或者显示 Custom；VS Code 装上 Codex 扩展也能直接用。

## 会话历史"不见了"是正常现象

切了提供方之后，发现以前的对话都没了，别急，没删。

Codex 按登录方式把会话分组存放，官方订阅的会话和第三方 API 的会话是分开的，只显示当前配置对应的那一组。选脚本第 9 项恢复原配置，旧会话就回来了。

## 我遇到过的报错

TOML 解析报 `unexpected key`，基本是把 `[features]` 写在了顶层字段中间。

401，Key 前后混进了空格或引号，`experimental_bearer_token` 的引号里只要 Key 本身，不要写成 `""sk-xxx""`。

能连上但一直转圈，`model_reasoning_effort = "high"` 下本来就想得久。先改成 `low` 确认通路，再调回来。

公司网络连不上 api.deepseek.com，这是网络问题，不是配置问题，得换网络或者走代理。
