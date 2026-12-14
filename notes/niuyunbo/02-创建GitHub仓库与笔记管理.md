# 第 2 课：创建 GitHub 仓库，把笔记管起来

> 上课时间：2026-12-11　｜　关键词：GitHub、Repository、Markdown、Git、Commit

## 一、为什么要用 GitHub 管笔记

- **版本留痕**：每次修改都有记录，写错了能翻回上一版；
- **云端备份**：换电脑、重装系统都不丢；
- **可分享**：把链接发给老师、同学就能看，不用发压缩包；
- **能升级**：笔记仓库以后可以接 GitHub Pages 直接变成网站。

和"本地文件夹里堆一堆 Word"相比，核心差别是：**GitHub 记的是"每次改了什么"，而不是只留最后一个版本**。

## 二、注册与登录

1. 打开 `github.com`，点右上角 **Sign up**；
2. 填写邮箱、密码、用户名（用户名会成为仓库地址的一部分，尽量用英文/数字，起名别太随意）；
3. 邮箱收验证码并完成验证；
4. 登录后建议立刻做两件事：**开启两步验证（2FA）**、**完善头像和简介**。

## 三、新建仓库（Repository）

路径：右上角 `+` → **New repository**

需要填/选的几项：

| 选项 | 说明 | 本次选择 |
| --- | --- | --- |
| Repository name | 仓库名，英文短横线分隔 | `ai-course-notes` |
| Description | 一句话说明用途 | 人工智能应用课程笔记 |
| Public / Private | 公开 / 私有 | 笔记公开，方便分享 |
| Add a README file | 是否自动生成说明文件 | 勾选 |
| .gitignore | 忽略规则模板 | None（本项目无依赖） |
| Choose a license | 开源协议 | 可选 MIT |

点 **Create repository**，仓库就建好了。地址形如：

```
https://github.com/你的用户名/ai-course-notes
```

## 四、仓库目录怎么设计

笔记仓库最怕"什么都往里扔"，一开始定好结构：

```
ai-course-notes/
├── README.md                  # 仓库说明 + 课程目录（相当于首页）
├── 01-xxx.md                  # 每节课一个 Markdown 文件
├── 02-xxx.md
└── assets/                    # 图片、截图（可选）
```

命名约定（自己保持一致就行）：

- 课次放前面，`01-`、`02-`，文件按名字排序就是上课顺序；
- 用短横线连接，不用空格，避免链接里出现 `%20`；
- 文件名直接写这节课的主题，以后检索靠名字就能找到。

## 五、两种上传笔记的方式

### 方式一：网页端直接写（新手最快）

1. 进入仓库，点 **Add file** → **Create new file**；
2. 文件名写 `03-xxx.md`；
3. 下面文本框直接写 Markdown，上方有 **Preview** 可以看效果；
4. 页面底部填写提交说明（例如 `docs: 新增第 3 课笔记`），点 **Commit changes**。

如果要一次传多个已有文件：**Add file** → **Upload files**，把文件拖进页面即可（支持一次传多个，算一次 commit）。

### 方式二：本地 Git 提交（进阶，推荐长期用）

```bash
# 1. 克隆仓库到本地
git clone https://github.com/你的用户名/ai-course-notes.git
cd ai-course-notes

# 2. 首次使用先配置身份（只需一次）
git config --global user.name "你的名字"
git config --global user.email "你的邮箱"

# 3. 修改/新增笔记后
git status                    # 看改了哪些文件
git add .                     # 加入暂存区
git commit -m "docs: 新增第 2 课笔记"
git push                      # 推送到 GitHub
```

第一次 `push` 会要求认证。GitHub 已经不支持用账号密码推送，需要用 **Personal Access Token（PAT）**：Settings → Developer settings → Personal access tokens → 生成 token，勾选 `repo` 权限，推送时把 token 当密码粘贴。

## 六、Markdown 常用语法速查

```markdown
# 一级标题
## 二级标题
**加粗**  *斜体*  `行内代码`
- 无序列表
1. 有序列表
> 引用
[链接文字](https://example.com)
![图片说明](assets/xxx.png)
```

代码块用三个反引号包起来，并标注语言（`bash`、`python`、`html`），GitHub 会自动高亮：

````markdown
```bash
npm install -g @openai/codex
```
````

## 七、几个实用习惯

1. **commit 说明写清楚**：`docs: 新增第 2 课笔记` 比 `update` 有用得多。常用前缀：`docs`（文档）、`feat`（新功能）、`fix`（修错误）。
2. **一节课一次提交**：粒度清晰，出问题好回退。
3. **敏感信息绝不提交**：API Key、密码、身份证号都不进仓库。万一提交了，删掉文件也没用（历史里还在），要在平台侧把 Key 作废重发。
4. **用 Issue 记待办**：想到"第 1 课的网站还没加移动端适配"，开个 Issue，做完关闭，比记在脑子里靠谱。
5. **README 当目录**：每加一节课，回来在 README 表格里补一行链接。

## 八、这次的落地成果

- 建好仓库 `ai-course-notes`，公开可访问；
- 仓库里已有：`README.md`（说明 + 目录）、第 1 课笔记、第 2 课笔记（就是本篇）；
- 后续每节课按同样格式追加，README 同步更新。

## 九、课后作业

- 在仓库里加一个 `assets/` 文件夹，把第 1 课网站的页面截图放进去，并在笔记里引用；
- 用本地 clone → commit → push 的流程提交一次修改，感受和网页端的差别；
- 尝试给仓库开启 GitHub Pages，把第 1 课的网站发布成在线链接。
