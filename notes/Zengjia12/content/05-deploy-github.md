# 把项目推到 GitHub

部署有两层意思：代码能在 GitHub 上看到，别人也能通过网址打开。GitHub Pages 让这两件事一次做完，还免费。

步骤就三步：建仓库、推代码、开 Pages。

## 先建仓库

登录 GitHub，右上角 `+`，选 New repository。

仓库名填 `my-first-project`，全小写，单词之间用连字符。中文和空格在网址里会被转义成一堆百分号，看着难受。

下面几个选项要注意：

- **Public / Private** 选 Public。Private 仓库要付费计划才能用 Pages。
- **Add a README file** 不要勾。
- **Add .gitignore** 选 None，本地已经有了。

不勾 README 的原因：勾了之后 GitHub 会先生成一次提交，你的本地仓库和远程仓库就成了两条没有关系的历史，直接推会被拒绝，提示 `fetch first`。第一次推代码失败，八成是这个原因。

如果已经勾了也没关系，后面有处理办法。

建完页面会显示仓库地址：

```text
https://github.com/你的用户名/my-first-project.git
```

## 关联并推送

在项目目录里，先确认分支名是 `main`（GitHub 默认用 main，老版本 Git 默认是 master）：

```bash
git branch -M main
```

```bash
git remote add origin https://github.com/你的用户名/my-first-project.git
```

看一眼关联对不对：

```bash
git remote -v
```

应该有两行，一行 fetch 一行 push，地址是你的仓库。然后推：

```bash
git push -u origin main
```

`-u` 是记住这次关联，以后直接 `git push` 就行。

## 密码不行了，要用 Token

2021 年 8 月之后 GitHub 关掉了密码认证。推送时弹窗要账号密码，密码那一栏填的不是登录密码，是 Personal Access Token。

生成方法：头像 → Settings → 拉到最底 Developer settings → Personal access tokens → Tokens (classic) → Generate new token。

Note 随便写，Expiration 建议 90 天，权限勾选 `repo` 这一大项。生成后复制，这串 `ghp_` 开头的东西只显示一次。

推送时弹窗，用户名填 GitHub 用户名，密码填这串 Token。

不想每次输，配个凭据缓存：

```bash
# Windows
git config --global credential.helper manager

# macOS
git config --global credential.helper osxkeychain

# Linux，缓存一小时
git config --global credential.helper 'cache --timeout=3600'
```

Token 权限等同于账号，别写进代码，别提交，别发群里。

## 或者用 SSH

嫌 Token 麻烦就配 SSH，一次配好长期有效。

```bash
ssh-keygen -t ed25519 -C "你的邮箱"
```

一路回车，passphrase 可以留空。然后看公钥内容：

```bash
cat ~/.ssh/id_ed25519.pub
```

复制整段，粘到 GitHub → Settings → SSH and GPG keys → New SSH key。

测一下：

```bash
ssh -T git@github.com
```

看到 `Hi 用户名! You've successfully authenticated` 就成了。然后把远程地址换成 SSH 形式：

```bash
git remote set-url origin git@github.com:你的用户名/my-first-project.git
```

之后推送不再要任何验证。

## 开 Pages

代码推上去，仓库里能看到文件了，但还不能用网址访问。要单独开：

进仓库 → Settings → 左边 Pages → Source 选 `Deploy from a branch` → Branch 选 `main`，目录选 `/ (root)` → Save。

等一到三分钟，第一次可能要五分钟。页面顶部会出现你的网址：

```text
https://你的用户名.github.io/my-first-project/
```

刷新这个地址，能打开就成了。以后每次推送到 main，Pages 会自动重新构建，一般一分钟内生效。

首页必须是 `index.html`，没有这个文件访问根路径就是 404。

## 页面打开了但没样式

F12 看 Network，CSS 是 404。

原因是引用路径写成了绝对路径。Pages 的站点在 `/my-first-project/` 这个子路径下，`/css/style.css` 里的斜杠指的是域名根，不是项目根：

```html
<!-- 错 -->
<link rel="stylesheet" href="/css/style.css">

<!-- 对 -->
<link rel="stylesheet" href="css/style.css">
```

全部改成相对路径就好了。

## 以后怎么更新

改完代码，三行：

```bash
git add .
git commit -m "fix: 修正移动端导航遮挡"
git push
```

刷新网页，等一下就能看到。

想确认状态：

```bash
git status          # 哪些文件改了
git log --oneline   # 提交历史
git diff            # 具体改了什么
```

## 几种报错

**`! [rejected] main -> main (fetch first)`**

远程有本地没有的提交，一般是建仓库时勾了 README。

想保留远程内容：

```bash
git pull origin main --allow-unrelated-histories
git push origin main
```

如果你确定远程什么都没有、以本地为准：

```bash
git push -u origin main --force
```

`--force` 会覆盖远程，只在确认远程没东西的时候用。

**`fatal: remote origin already exists`**

已经关联过了。改地址：

```bash
git remote set-url origin 新的仓库地址
```

**`Support for password authentication was removed`**

密码栏填了登录密码，改成 Token。

**`Permission denied (publickey)`**

SSH 公钥没加到 GitHub，或者密钥没配好。

**Pages 一直 404**

按顺序看：Pages 里 Branch 选了没有、顶部有没有显示 "Your site is live"、文件名是不是 `index.html`（大小写敏感，`Index.html` 不算）、仓库是不是 Public、等够五分钟没有、Actions 标签页里有没有构建失败的红色叉。

**提交了不该提交的文件**

`.env` 或 `node_modules` 已经进仓库了，光加 `.gitignore` 没用，Git 已经在跟踪它：

```bash
git rm -r --cached node_modules
git rm --cached .env
git commit -m "chore: 移除误提交的文件"
git push
```

如果泄露的是密钥，删了也不够，历史里还留着。先去平台把那个 Key 吊销，然后考虑用 `git filter-repo` 清理历史。简单点的话，删掉仓库重建。

## 一次记全

```bash
cd D:/code/my-first-project
git init
git branch -M main
git add .
git commit -m "feat: 初始化项目"
git remote add origin https://github.com/用户名/仓库名.git
git push -u origin main
# 然后去 Settings → Pages 开 main 分支
# 访问 https://用户名.github.io/仓库名/
```
