# applicableai.notes

一份内容优先的 Codex 学习笔记。它把产品入口、任务表达、代码修改、测试验证、仓库定制与团队协作整理成可搜索的静态文档。

## 功能

- 22 篇中文 Codex 学习笔记，覆盖开始、工作流、定制、团队与排障。
- 左侧主题目录与同页正文阅读，保持内容优先。
- `⌘/Ctrl + K` 或 `/` 全文搜索。
- 上一篇、下一篇、文章目录与原文主题筛选。
- 深浅主题、键盘导航、窄屏布局与无后端静态部署。

## 本地预览

这个站点不依赖构建工具。直接打开 `index.html` 即可浏览；如果浏览器限制本地文件能力，可在项目目录启动任意静态服务器。

例如电脑已安装 Python：

```bash
python -m http.server 8080
```

然后访问 `http://localhost:8080`。

## 发布到 GitHub Pages

1. 在 GitHub 创建一个空仓库，默认分支设为 `main`。
2. 把本项目全部文件提交并推送到该仓库。
3. 打开仓库的 `Settings → Pages`，将 Source 设为 `GitHub Actions`。
4. 推送到 `main` 后，工作流 `.github/workflows/deploy-pages.yml` 会自动发布站点。

如果仓库名为 `owner.github.io`，地址通常为 `https://owner.github.io/`；其他仓库通常为 `https://owner.github.io/repository/`。

## 内容边界

本项目聚焦可迁移的 Codex 使用方法。产品功能、界面、套餐与权限会持续变化，涉及具体能力时请以 [OpenAI 官方 Codex 文档](https://developers.openai.com/codex/) 和当前产品界面为准。

## 技术说明

- 原生 HTML、CSS 与 JavaScript，无运行时依赖。
- 深浅主题偏好保存在浏览器本地。
- `data.js` 是全部学习笔记的内容源，可直接编辑扩展。
