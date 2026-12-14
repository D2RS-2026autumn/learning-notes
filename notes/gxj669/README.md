# 知序 · AI 课堂笔记

一个面向人工智能课程学习的本地优先笔记工具。无需安装依赖或配置数据库，打开网页即可记录、整理与复习课堂内容。

## 主要功能

- 新建、编辑、收藏、归档和删除课堂笔记
- 按课程整理，按标题或内容快速搜索
- Markdown 编辑与实时预览
- 自动保存到浏览器本地
- 一键导出、导入 JSON 备份
- 桌面端与移动端自适应布局
- 深浅色图标与系统字体，无外部运行时依赖

## 示例课程内容

- 使用 Codex、DeepSeek 与 GPT 建立 AI 协作学习流程
- 把 GPT 生成的内容整理成 GitHub 项目
- 使用 GitHub Pages 创建供所有人访问的公开网址
- 通过深入提问让 GPT 围绕课题分析、质疑和反思

## 数据说明

笔记默认仅保存在当前浏览器的 `localStorage` 中，不会上传到服务器。公开网页可以被所有人访问，但每个人看到的是自己的本地笔记内容。

更换设备、更换浏览器或清理浏览器数据前，请点击左下角的“导出”备份笔记；在新设备打开网页后，可通过“导入”恢复。

## 本地运行

这是一个纯静态项目，不需要安装依赖。

```bash
python -m http.server 8080
```

随后访问 `http://localhost:8080`。

也可以直接双击 `index.html` 在浏览器中打开。

## GitHub Pages

项目已按 GitHub Pages 静态站点要求配置：

1. 将仓库设为 Public。
2. 在仓库 `Settings` → `Pages` 中选择 `Deploy from a branch`。
3. Branch 选择 `main`，目录选择 `/ (root)`，然后保存。

预期公开地址：

`https://gxj669.github.io/ai-class-notes/`

## 技术栈

- HTML5
- CSS3
- 原生 JavaScript
- localStorage

## 许可

MIT License
