# 人工智能课程笔记

《人工智能应用》课程的学习笔记项目。所有笔记以 Markdown 形式保存在 `notes/` 目录，源码公开，站点通过 GitHub Pages 发布。

## 在线访问

- 站点地址：部署完成后填写 `https://<GitHub用户名>.github.io/ai-course-notes/`
- 仓库地址：部署完成后填写 `https://github.com/<GitHub用户名>/ai-course-notes`

## 目录结构

```text
ai-course-notes/
├── index.html        # 首页
├── notes.html        # 笔记列表
├── note.html         # 笔记阅读页（?id=笔记ID）
├── config.js         # 站点配置：用户名、仓库名、课程名称
├── assets/
│   ├── style.css     # 样式
│   └── app.js        # 笔记清单、Markdown 渲染、页面逻辑
└── notes/
    ├── *.md          # 各章节笔记源码
    └── _TEMPLATE.md  # 新建笔记模板
```

## 如何新增笔记

1. 复制 `notes/_TEMPLATE.md` 并重命名，例如 `11-new-topic.md`。
2. 按模板填写内容，推荐使用二级标题划分章节。
3. 在 `assets/app.js` 顶部的 `NOTES` 数组中增加一条记录。
4. 提交到 `main` 分支，GitHub Pages 会自动重新发布。

## 本地预览

因为笔记内容通过 `fetch` 加载，需要通过 HTTP 服务访问，不能直接双击打开 HTML：

```bash
cd ai-course-notes
python -m http.server 8000
# 浏览器打开 http://localhost:8000/
```

## GitHub Pages 配置

仓库 **Settings → Pages → Build and deployment**：

- Source：`Deploy from a branch`
- Branch：`main` / `/ (root)`
- 保存后等待部署完成即可通过项目站点地址访问。

## 授权与贡献

本项目用于课程教学与学习交流，欢迎教师和同学通过 Issue 或 Pull Request 补充内容、修正错误。引用外部资料时请注明来源。
