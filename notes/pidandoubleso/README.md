# AI 应用开发学习笔记

这是一份“人工智能应用”课程学习笔记，梳理了从创建 DeepSeek API、连接 Codex，到使用 GitHub 提交作业并发布公开网页的完整流程。

## 网页内容

- DeepSeek API Key 的创建与安全保存
- 使用环境变量和 Codex 自定义模型供应商配置
- GitHub 账号注册与上节课作业提交
- 使用 Codex 生成单页学习笔记网页
- 使用 GitHub Pages 公开发布
- 提交前检查清单

## 本地预览

直接双击 `index.html`，或在项目目录启动一个静态文件服务器。

## GitHub Pages 发布

1. 在 GitHub 新建一个 **Public** 仓库。
2. 上传本目录全部文件，确保 `index.html` 位于仓库根目录。
3. 打开仓库的 **Settings → Pages**。
4. 在 **Build and deployment** 中选择 **Deploy from a branch**。
5. 选择 `main` 分支和 `/(root)` 目录，点击 **Save**。
6. 等待部署完成后访问：

   `https://你的用户名.github.io/仓库名/`

## 安全说明

不要将 DeepSeek API Key、GitHub 密码、访问令牌或个人隐私信息写入网页或提交到仓库。
