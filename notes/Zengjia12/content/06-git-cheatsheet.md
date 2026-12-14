# Git 常用命令

按场景记比按字母顺序背有用。下面都是"我想做某件事，敲什么"。

## 每天都用的

```bash
git status              # 我现在什么状态，迷路了就敲它
git add .               # 改动加入暂存区
git commit -m "说明"    # 提交
git push                # 推到远程
git pull                # 拉远程更新
```

`git status` 是安全词。不知道发生了什么的时候先敲它，它会告诉你哪些文件动了、在哪个分支、有没有冲突。

## 提交前发现改错了

还没 `git add`，改动只在工作区：

```bash
git restore 文件名
git restore .          # 全部丢弃，不可恢复
```

老写法是 `git checkout -- 文件名`，还能用，但新版本推荐 restore。

已经 add 了但还没 commit：

```bash
git restore --staged 文件名
```

只是从暂存区撤出来，改动还在。

已经 commit 了但还没 push：

```bash
git reset --soft HEAD~1     # 撤销提交，改动留在暂存区
git reset --mixed HEAD~1    # 撤销提交，改动留在工作区
git reset --hard HEAD~1     # 撤销提交并丢弃改动
```

已经 push 出去了就别 reset，会破坏远程历史。用反向提交：

```bash
git revert 提交哈希
```

## 看看改了什么

```bash
git diff                  # 工作区 vs 暂存区
git diff --staged         # 暂存区 vs 上次提交
git diff HEAD             # 工作区 vs 上次提交
git log --oneline -10     # 最近十条
git log --oneline --graph # 带分支线
git show 提交哈希          # 某次提交的具体改动
```

## 分支

```bash
git branch                # 列出本地分支
git checkout -b 新分支名   # 建一个并切过去
git switch 分支名          # 切换
git merge 分支名           # 把某分支合并到当前
git branch -d 分支名       # 删除已合并的分支
```

改大功能之前开个分支是好习惯，改坏了切回 main，不用慌。

## 远程

```bash
git remote -v                     # 看地址
git remote add origin 地址         # 添加
git remote set-url origin 新地址   # 改地址
git remote remove origin          # 删除
git push -u origin main           # 首次推送并建立跟踪
git pull origin main              # 拉取并合并
git fetch origin                  # 只拉不合并，更安全
```

## 文件已经在仓库里，想让它被忽略

加 `.gitignore` 对已跟踪的文件无效，要先从索引里拿掉：

```bash
git rm --cached 文件名
git rm -r --cached 目录名
git commit -m "chore: 停止跟踪 xxx"
```

文件本身还在磁盘上，只是 Git 不再管它。

## 改了文件名大小写没生效

Windows 上 Git 默认忽略大小写变化：

```bash
git mv 旧名 新名
```

或者关掉忽略：

```bash
git config core.ignorecase false
```

## 冲突

`git pull` 或 `merge` 之后提示 CONFLICT，文件里会出现这样的标记：

```text
<<<<<<< HEAD
你的改动
=======
别人的改动
>>>>>>> origin/main
```

打开文件，手动决定留哪部分，把 `<<<<<<<`、`=======`、`>>>>>>>` 这三行删掉，保存，然后：

```bash
git add 冲突文件
git commit
```

不想处理了，退回合并之前：

```bash
git merge --abort
```

## 提交信息写错了（还没 push）

```bash
git commit --amend -m "新的说明"
```

这会改写提交哈希。已经 push 过的话需要 force push，个人仓库无所谓，多人协作要小心。

## 看某行代码是谁写的

```bash
git blame 文件名
```

每行前面带提交哈希、作者、时间。排查"这行为什么这么写"的时候很有用。

## 历史太乱，想推倒重来

个人项目的粗暴做法：

```bash
rm -rf .git
git init
git branch -M main
git add .
git commit -m "feat: 重新初始化"
git remote add origin 地址
git push -u origin main --force
```

这会永久丢掉所有历史。只在个人项目、确定不需要回溯的时候用。

## 四个区域

```text
工作区            暂存区            本地仓库          远程仓库
(你的文件)  --add-->  (index)  --commit-->  (.git)  --push-->  (GitHub)
              <--restore--        <--reset--         <--pull--
```

文件改了在**工作区**，`git status` 显示红色。`git add` 之后进**暂存区**，显示绿色。`commit` 之后进**本地仓库**，有历史记录了。`push` 之后到**远程**，别人能看见。

把这四个格子想清楚，上面那些命令就不用背了，无非是在格子之间搬东西。
