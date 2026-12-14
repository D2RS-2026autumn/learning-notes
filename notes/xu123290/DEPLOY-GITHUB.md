# 把“知野”发布到 GitHub Pages

当前在线地址：https://xu123290.github.io/ai-application-notes/

建议仓库名：`ai-application-notes`

发布完成后，公开地址通常为：

```text
https://你的GitHub用户名.github.io/ai-application-notes/
```

## 方法一：直接在 GitHub 网页上传（最快）

1. 登录 GitHub，打开 [新建仓库](https://github.com/new)。
2. Repository name 填写 `ai-application-notes`。
3. 可见性选择 `Public`。
4. 不需要勾选 README、`.gitignore` 或 License，点击 **Create repository**。
5. 在新仓库页面点击 **Add file → Upload files**。
6. 把这个文件夹中的以下内容拖入上传区域：

   - `index.html`
   - `styles.css`
   - `app.js`
   - `README.md`
   - `DEPLOY-GITHUB.md`
   - `assets` 文件夹
   - `.nojekyll`（如果系统不显示隐藏文件，可以跳过）

7. Commit message 填写 `Create AI application notes website`，点击 **Commit changes**。
8. 打开仓库的 **Settings → Pages**。
9. 在 **Build and deployment** 中选择 **Deploy from a branch**。
10. Branch 选择 `main`，目录选择 `/(root)`，点击 **Save**。
11. 等待约 1–3 分钟，回到 Pages 页面即可看到公开网址。

## 方法二：使用 GitHub Desktop

1. 安装并登录 GitHub Desktop。
2. 选择 **File → Add local repository**，添加当前文件夹。
3. 如果提示这不是 Git 仓库，选择 **create a repository**。
4. 填写仓库名 `ai-application-notes`，提交说明填写 `Create AI application notes website`。
5. 点击 **Commit to main**。
6. 点击 **Publish repository**，取消勾选 Keep this code private。
7. 回到 GitHub 网页，进入 **Settings → Pages**，按上面的第 9–11 步启用 GitHub Pages。

## 发布前检查

- 首页、笔记列表和笔记详情都能打开。
- 新建一条测试笔记后刷新页面，内容仍然存在。
- 手机宽度下没有横向滚动。
- 深色模式切换正常。
- 仓库中没有账号密码、身份证号、未公开实验数据或其他隐私信息。

## 笔记数据说明

网站中的新增和修改只保存在访问者当前浏览器的 `localStorage` 中，不会把私人笔记自动写到 GitHub。

若希望换电脑或长期保存，请使用网站侧栏的 **导出备份** 下载 JSON 文件，到新设备后使用 **导入** 恢复。GitHub 仓库保存的是网站程序和初始课程笔记，浏览器保存的是你后来新增的个人笔记。
