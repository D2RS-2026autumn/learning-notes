# 人工智能应用 · 课程作业笔记

这个仓库用来存放「人工智能应用」课程的上课知识与实践记录，每节课一份笔记，随课程进度持续更新。

**在线阅读：<https://niuyunbo.github.io/ai-course-notes/>**（排版版网页，由 GitHub Pages 发布；仓库里的 `.md` 文件是原始笔记）

## 课程内容

| 课次 | 主题 | 笔记 |
| --- | --- | --- |
| 第 1 课 | 用 DeepSeek API 配置 Codex，从零搭建一个职业规划网站 | [01-DeepSeek-API配置与Codex搭建职业规划网站](01-DeepSeek-API配置与Codex搭建职业规划网站.md) |
| 第 2 课 | 注册、建立并管理自己的 GitHub 仓库 | [02-创建GitHub仓库与笔记管理](02-创建GitHub仓库与笔记管理.md) |

## 仓库结构

```
ai-course-notes/
├── README.md                                  # 仓库说明与目录
├── 01-DeepSeek-API配置与Codex搭建职业规划网站.md
└── 02-创建GitHub仓库与笔记管理.md
```

## 学习小结

- **第 1 课**：搞清楚了「大模型 API + 编码智能体（Agent）」这套组合怎么用——API Key 负责让程序能调用模型，Codex 负责把一句自然语言需求变成能跑起来的项目文件。
- **第 2 课**：GitHub 仓库不只是放代码，也是课程笔记的版本库；用 Markdown 记录、用 commit 留痕，比本地文件夹里堆 Word 文档更好查、更好回溯。

## 后续计划

- 把每节课的实操代码、报错与解决办法补进对应笔记；
- 尝试用 GitHub Pages 把第 1 课的职业规划网站发布成在线页面；
- 给仓库加上 `.gitignore`，把 API Key 之类敏感信息挡在提交之外。

> 说明：笔记中的 API Key、账号等信息一律用占位符表示，不提交真实密钥。
