# 环境准备

需要四样东西：Node.js、Git、VS Code、一个终端。Python 等真要用的时候再装，前面用不上。

## Node.js

去 nodejs.org 下 LTS 版本。安装过程里有个"Add to PATH"的勾，默认是勾上的，别手滑取消。取消了之后所有命令都会提示找不到 node，而且你多半会以为是安装没成功，重装一遍还是这样。

装完开一个新的终端窗口再验证。已经开着的窗口读的还是旧的环境变量，敲进去只会得到 command not found。

```bash
node -v
npm -v
```

版本号第一位到 18 以上就够，不用追最新。

## Git

git-scm.com 下载，一路默认选项。

装完先配身份。这步不配，后面第一次提交就会失败，提示 `Please tell me who you are`：

```bash
git config --global user.name "你的名字"
git config --global user.email "你的邮箱@example.com"
```

邮箱最好用 GitHub 注册那个。用别的也能提交，只是在 GitHub 上看作者是灰的，不计入贡献记录。

顺手把换行符处理一下：

```bash
git config --global core.autocrlf true
```

不配这个，Windows 和 Mac 之间来回改同一个文件时，整个文件都会显示成已修改，diff 里全是红绿一片，根本看不出你实际改了什么。

配完看一眼：

```bash
git config --global --list
```

## VS Code

官网下载安装。装完可以补几个扩展，不是必须，但用起来顺手很多：

- Chinese (Simplified)：界面汉化
- Codex 或 Copilot：AI 补全和对话
- GitLens：在编辑器里直接看每行代码是谁改的
- Live Server：右键起本地服务器，改代码自动刷新
- Prettier：保存时自动格式化

Prettier 装完去设置里搜 `format on save`，勾上。缩进不一致的 diff 大部分是这么来的。

## 终端

Windows 上 Git 装完就有 Git Bash，用起来和 macOS 的终端比较接近。PowerShell 也能用，但语法不一样，复制粘贴别人的命令时容易出错：

```bash
# Git Bash / macOS / Linux
ls -la
echo $HOME
```

```powershell
# PowerShell
Get-ChildItem
$env:USERPROFILE
```

这份笔记里的命令默认用第一种写法。用 PowerShell 遇到不认识的命令，换成 Git Bash 试一下。

## 目录放哪

在磁盘上建一个固定目录放代码：

```text
D:\code\
  ├─ homework-01\
  ├─ playground\
  └─ ...
```

别放桌面，也别放"下载"文件夹，更别放 OneDrive 或坚果云这类同步盘。同步盘会在 Git 写入时锁住文件，报 `index.lock` 已存在的错误，这个错误还特别难排查。

## 我这里踩过的

`node` 提示不是内部或外部命令，八成是安装时没勾 Add to PATH。

`git commit` 提示不知道你是谁，是没配 `user.name` 和 `user.email`。

终端里中文变成乱码，是 Windows 的编码问题，执行 `chcp 65001` 切到 UTF-8 就好。
