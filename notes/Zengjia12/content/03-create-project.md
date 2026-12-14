# 建一个项目

这里的"项目"没那么玄，就是三样东西凑齐：一个文件夹、一个能打开的页面、一个 Git 仓库。有了这三样就能改、能提交、能部署。

我拿一个纯静态的页面举例，就是 HTML 加 CSS 加一点 JS，不需要构建工具，双击能开，部署也最简单。

## 建文件夹

```bash
mkdir -p D:/code/my-first-project
cd D:/code/my-first-project
```

也可以直接在资源管理器里新建，然后用 VS Code 打开这个文件夹。推荐后一种，因为接下来所有命令都能在编辑器内置的终端里敲，`` Ctrl + ` `` 调出来，不用来回切窗口。

## 目录长什么样

```text
my-first-project/
├─ index.html
├─ css/
│  └─ style.css
├─ js/
│  └─ main.js
├─ assets/
│  └─ images/
├─ .gitignore
└─ README.md
```

`index.html` 这个名字是约定。浏览器打开文件夹、服务器托管、GitHub Pages 找入口，都是找这个名字。叫 `home.html` 的话，访问根路径直接 404。

## 三个文件

`index.html`：

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>我的第一个项目</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body>
  <h1>Hello, World</h1>
  <p>这是我用 AI 辅助写的第一个页面。</p>
  <button id="btn">点我</button>
  <p id="out"></p>
  <script src="js/main.js"></script>
</body>
</html>
```

`css/style.css`：

```css
body {
  font-family: system-ui, -apple-system, "Microsoft YaHei", sans-serif;
  max-width: 720px;
  margin: 80px auto;
  padding: 0 20px;
  line-height: 1.8;
  color: #1f2430;
}
button {
  padding: 8px 20px;
  border: 1px solid #d0d5e0;
  border-radius: 8px;
  background: #fff;
  cursor: pointer;
}
```

`js/main.js`：

```javascript
const btn = document.getElementById('btn');
const out = document.getElementById('out');

btn.addEventListener('click', () => {
  out.textContent = '按钮被点击了，时间是 ' + new Date().toLocaleTimeString();
});
```

分工很清楚：HTML 管结构，CSS 管长相，JS 管交互。别把样式和脚本全堆进 HTML，读起来痛苦，改起来也痛苦。

## 路径要写相对路径

注意 `<link href="css/style.css">` 这里没有开头的斜杠。

`css/style.css` 和 `./css/style.css` 都行，但 `/css/style.css` 不行。前面加斜杠是绝对路径，从域名根目录开始找。部署到 GitHub Pages 之后，站点在 `/仓库名/` 这个子路径下面，绝对路径会指到域名根，样式直接消失。这是部署完发现"页面变成纯文本"最常见的原因。

## 本地怎么看

三个办法，从省事到规范：

1. 直接双击 `index.html`。能看，但如果页面要读本地 JSON，浏览器会因为跨域策略拦下来。
2. VS Code 装 Live Server，右键选 Open with Live Server，改完自动刷新。
3. 命令行起一个：

```bash
npx serve .
# 或者
python -m http.server 8000
```

然后浏览器打开 `http://localhost:8000`。

## 变成 Git 仓库

```bash
git init
```

当前目录会多一个隐藏的 `.git` 文件夹，项目从此归 Git 管。但这时候还没有任何提交，`git status` 里全是红色的未跟踪文件。

先写 `.gitignore`，把不该进仓库的东西挡在外面：

```bash
node_modules/
dist/
.DS_Store
Thumbs.db
.env
*.log
```

`.env` 这一条必须有。哪天你把 Key 写进了 `.env` 或者前端 JS 里，一提交一推送，等于把密码贴到公告板。GitHub 上有爬虫专门扫 `sk-` 开头的字符串，几分钟内额度就可能被刷光。

原则很简单：前端代码里不放任何密钥，需要调接口就走自己的后端中转。

然后做第一次提交：

```bash
git add .
git commit -m "feat: 初始化项目，完成基础页面"
```

看一眼：

```bash
git log --oneline
git status
```

有一条提交记录、工作区干净，就成了。

## 提交信息别乱写

`git commit -m "改了一下"` 这种，过两周回头看历史完全不知道改了什么。加个前缀会清楚很多：

- `feat:` 新增功能
- `fix:` 修 bug
- `docs:` 改文档
- `style:` 只改格式不动逻辑
- `refactor:` 重构
- `chore:` 杂项，配置和依赖之类

用不用这个规范都行，但至少写清楚"改了什么、为什么改"。
