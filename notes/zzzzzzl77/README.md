# 人工智能应用 · 课堂笔记

一份基于课堂记录整理的可视化学习笔记，覆盖 DeepSeek API、Codex CLI、GitHub 仓库与 AI skills。项目采用原生 HTML、CSS 和 JavaScript 编写，不需要安装依赖或构建即可浏览，也可以直接部署到 GitHub Pages。

**在线浏览：** https://zzzzzzl77.github.io/ai-application-notes/  
**GitHub 仓库：** https://github.com/zzzzzzl77/ai-application-notes

![人工智能应用课堂笔记页面预览](assets/preview.png)

## 页面预览

打开 [index.html](index.html) 即可查看在线笔记。网站主要包含：

- 第 1 讲：用 DeepSeek API 配置 Codex，构建职业决策网页
- 第 2 讲：建立 GitHub 仓库，公开归档学习记录
- 课堂概念、操作流程、代码示例、易错点与复盘问题
- 知识串联图、提交检查清单和学习进度
- 全文检索、明暗主题、代码复制与打印版式

## 项目结构

```text
ai-application-notes/
├── index.html                  # GitHub Pages 入口
├── assets/
│   ├── app.js                  # 搜索、主题、进度等交互
│   ├── preview.png             # GitHub README 页面预览
│   └── styles.css              # 全站样式与响应式布局
├── notes/
│   ├── 01-deepseek-codex.md    # 第 1 讲 Markdown 原稿
│   └── 02-github-archive.md    # 第 2 讲 Markdown 原稿
├── SUBMISSION.md               # 作业登记信息填写模板
├── favicon.svg
└── .nojekyll                   # 告诉 GitHub Pages 直接发布静态文件
```

## 本地预览

可以直接双击 `index.html`。如果希望模拟 GitHub Pages 的访问方式，也可以在当前目录启动任意静态文件服务器，例如：

```bash
python -m http.server 8000
```

然后访问 `http://localhost:8000/`。

## 发布到 GitHub Pages

1. 在 GitHub 新建公开仓库，例如 `ai-application-notes`。
2. 将本项目内的文件上传到仓库根目录，而不是再套一层同名文件夹。
3. 打开仓库的 **Settings → Pages**。
4. 在 **Build and deployment** 中选择 **Deploy from a branch**。
5. 分支选择 `main`，目录选择 `/ (root)`，保存。
6. 等待 GitHub 完成部署，访问 `https://<你的用户名>.github.io/ai-application-notes/` 验证页面。

## 作业提交信息

提交前请按 [SUBMISSION.md](SUBMISSION.md) 更新用户名、仓库名称和两个公开链接。仓库链接必须是完整的 GitHub 仓库网址，GitHub Pages 链接必须使用 `github.io` 项目站点形式。

## 内容与隐私

- 笔记中的配置示例只引用环境变量 `DEEPSEEK_API_KEY`，不包含真实密钥。
- 请勿在仓库、Issue、截图中公开 API Key、手机号、私人邮箱或其他敏感数据。
- 网站不加载第三方脚本和字体，不收集访问数据，学习进度仅保存在浏览器本地。

## 特色说明

本项目将课堂内容整理为无需构建的响应式静态笔记站：通过 HTML/CSS/JavaScript 实现全文检索、阅读进度、明暗主题和代码复制；同时保留 Markdown 原稿与作业登记模板，兼顾在线阅读、仓库维护和公开提交。

---

整理于 2026-12-12。内容依据课堂页面与个人复盘整理，用于学习交流。
