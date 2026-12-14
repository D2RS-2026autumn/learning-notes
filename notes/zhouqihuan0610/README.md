# AI 应用实践：Codex 两课教程

这是一个可直接部署到 GitHub Pages 的中文静态课程网站，只保留两节实践课：

1. 把 DeepSeek API 接入 Codex，并发送“你好”验证回复。
2. 创建 GitHub 账号，用 Codex 制作课程笔记并发布到 GitHub Pages。

## 文件说明

- `index.html`：两课网页版教程
- `styles.css`：页面样式和响应式布局
- `app.js`：移动端目录和阅读进度
- `notes/codex-practical-course.md`：可下载的两课 Markdown 笔记

教程只使用占位符和环境变量名，不包含真实 API Key、个人邮箱或本机配置。

## 本地预览

直接打开 `index.html`，或在目录中运行：

```powershell
python -m http.server 8000
```

然后访问 `http://localhost:8000`。

## 发布到 GitHub Pages

1. 把文件推送到 GitHub 仓库的 `main` 分支。
2. 打开仓库的 **Settings → Pages**。
3. Source 选择 **Deploy from a branch**。
4. 选择 `main` 和 `/ (root)`，保存并等待部署。
