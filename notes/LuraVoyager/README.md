# 人工智能应用学习手记

一个无需安装依赖、双击即可打开的中文学习笔记网站。网站围绕“概念理解 → SkillHub → 工具协作 → 深入讨论 → 自主拓展 → 发布复盘”组织内容。

![网站桌面端预览](preview-desktop.png)

## 打开网站

直接双击 `index.html`，或在当前目录启动任意静态文件服务器：

```powershell
python -m http.server 8000
```

然后访问 `http://localhost:8000`。

## 主要功能

- 9 个人工智能应用核心概念，支持按类别筛选，并补充“如何工作、具体案例、失效边界”。
- SkillHub 专题：Skill 渐进式披露、目录结构、发布字段、审核与安全边界。
- DeepSeek、Codex 与 GitHub 的职责说明和官方入口。
- 可复制的 DeepSeek、Codex、审稿与 Skill 设计提示词。
- 静态学习闭环、项目发布流程与 GitHub Pages 入口。
- 问题深入讨论范例、自主拓展路线与学习复盘。
- 深浅主题、移动端导航、阅读进度与打印样式。

页面不包含需要手动填写的表单，所有学习内容直接公开展示。

## 在线发布

- 项目仓库：[LuraVoyager/ai-application-learning-notes](https://github.com/LuraVoyager/ai-application-learning-notes)
- 在线站点：[GitHub Pages](https://luravoyager.github.io/ai-application-learning-notes/)

GitHub Pages 从 `main` 分支根目录发布。向 `main` 提交更新后会自动重新部署。

## 内容边界

网站中的讨论方法是学习示例，不替代专业领域判断。引用论文、数据或作品前，请人工核对来源、时效与适用条件。

## 官方资料

- [OpenAI Codex 官方文档](https://developers.openai.com/codex/)
- [DeepSeek 官方网站](https://www.deepseek.com/)
- [GitHub Pages 官方文档](https://docs.github.com/zh/pages)
- [SkillHub 官网](https://skillhub.cn/)
- [SkillHub 使用与发布指南](https://skillhub.cn/tutorials)
- [SkillHub 开源仓库与 Skill 协议](https://github.com/iflytek/skillhub)
