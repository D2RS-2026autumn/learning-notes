# 如何记录笔记

笔记以 Markdown 文件的形式存放在 `docs/notes/` 目录下，按分类整理即可。

## 在网页上直接编辑（推荐）

1. 打开本仓库的 GitHub 页面
2. 进入 `docs/notes/` 目录
3. 点击右上角 **Add file → Create new file**（或点击已有文件的铅笔图标进行编辑）
4. 文件名用英文并以 `.md` 结尾，例如 `prompt-engineering.md`
5. 写完内容后点击 **Commit changes**
6. 稍等约 1 分钟，GitHub Actions 会自动构建并发布，网站随之更新

## 在本地编辑

```bash
# 克隆仓库
git clone https://github.com/<你的用户名>/<仓库名>.git
cd <仓库名>

# 新增或编辑 docs 下的 .md 文件后提交
git add .
git commit -m "新增笔记"
git push
```

## 新增一个分类

1. 在 `docs/notes/` 下新建文件，例如 `docs/notes/computer-vision.md`
2. 在根目录 `mkdocs.yml` 的 `nav` 里加一行：

```yaml
- 计算机视觉: notes/computer-vision.md
```

3. 提交后网站左侧就会多出对应的入口
