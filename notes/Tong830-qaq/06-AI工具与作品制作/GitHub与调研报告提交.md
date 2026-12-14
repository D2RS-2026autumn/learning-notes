# GitHub 与调研报告提交

## 学习目标

- 理解 Git 与 GitHub 的区别。
- 用 Git 保存调研报告和项目文件的版本。
- 用 GitHub 仓库提交作业并共享结果。
- 让读者能从仓库首页快速理解报告内容。

## Git 与 GitHub

- **Git**：安装在电脑上的版本管理工具，记录文件每次变化。
- **GitHub**：托管 Git 仓库的在线平台，用于备份、分享和协作。

## 调研报告建议结构

```text
research-report/
├── README.md              # 报告导航与摘要
├── report/
│   ├── 调研报告.md
│   └── 调研报告.pdf
├── data/
│   └── README.md          # 数据来源、许可和字段说明
├── images/
└── references.md          # 来源与引用
```

报告正文应包含研究问题、背景、方法、数据或资料来源、主要发现、分析、结论和局限。使用 AI 辅助写作时，按课程要求披露工具和用途。

## 一次完整提交流程

### 1. 在 GitHub 创建仓库

选择仓库名称和可见性。若课程要求公开提交，可添加简短的 README 说明作业主题。

### 2. 在本地初始化 Git

```bash
git init
git status
```

### 3. 检查文件

确认没有密码、个人隐私、未授权数据或过大的临时文件。使用 `.gitignore` 排除不需要提交的内容。

### 4. 暂存并提交

```bash
git add README.md report references.md
git commit -m "docs: add research report"
```

`git add` 后建议再次运行 `git status`，确认实际暂存的文件符合预期。

### 5. 连接远程仓库并推送

将 `<repository-url>` 替换为 GitHub 仓库地址：

```bash
git remote add origin <repository-url>
git branch -M main
git push -u origin main
```

如果远程仓库已有文件，先按课程指引拉取或使用 GitHub Desktop 等图形工具处理。

### 6. 提交前检查

- [ ] 仓库首页可以看到作业标题和摘要。
- [ ] README 中的报告链接能够打开。
- [ ] PDF 或 Markdown 格式可以正常阅读。
- [ ] 图片、表格和引用完整。
- [ ] 数据来源与使用许可清楚。
- [ ] 私密信息和无关文件没有被上传。
- [ ] Git 提交信息能说明本次修改。
- [ ] 仓库链接或 Pull Request 链接已按课程要求提交。

## 常用命令

```bash
git status                  # 查看当前修改
git diff                    # 查看尚未暂存的具体修改
git log --oneline           # 查看提交历史
git pull                    # 获取远程更新
git push                    # 推送本地提交
```

## 复盘

- 仓库地址：
- 调研报告主题：
- 完成了哪些版本的修改：
- 遇到的主要问题：
- 下次需要改进的地方：

