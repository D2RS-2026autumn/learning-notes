# 《人工智能应用》全班学习笔记整理与章节汇总

> 基于本仓库 `notes/` 目录下 **82 位同学、262 份学习笔记文件** 整理归纳（D2RS 2026 秋季课程）。

全班同学的笔记主要围绕**课堂实战操作**（DeepSeek API + Codex 接入、GitHub 协作与 Pages 部署、Skills 封装、深度搜索与课题研究）和**AI 核心理论与工程体系**（AI 基础概念、大模型与提示词、RAG、Agent、评估与安全）两大主线展开，可系统划分为以下 **8 个章节**：

---

## 第一章：AI 基础认知与概念层级
**代表笔记**：`Guoyy-2026/01-人工智能基础.md`、`wds123w/notes/01-foundations.md`、`GPT-design-123/notes/01-人工智能基础与数学直觉.md`、`shenyushan558/notes/01-ai-overview.md`、`awww1233/notes/ai-application-course-notes.md`

### 核心知识点
1. **概念包含关系**：$\text{AI} \supset \text{ML} \supset \text{DL} \supset \text{LLM}$（人工智能 $\supset$ 机器学习 $\supset$ 深度学习 $\supset$ 大语言模型）。
2. **机器学习三/四类基本范式**：
   - **监督学习**：有输入特征（Feature）和标准答案标签（Label），用于分类与回归。
   - **无监督学习**：只有输入数据、无标签，用于聚类、降维与异常检测。
   - **强化学习**：智能体通过与环境交互试错，根据奖励信号优化策略。
3. **训练 vs 推理**：
   - **训练（Training）**：用大量数据调整模型参数以减少误差，成本高、周期长。
   - **推理（Inference）**：使用已训练好的模型处理新输入并输出结果。
4. **过拟合与泛化**：
   - **过拟合（Overfitting）**：模型记住了训练数据中的噪声或细节，导致在训练集表现很好、在未见测试集上表现差。
   - **泛化（Generalization）**：模型在未见过的新数据上仍能保持良好预测或生成能力。
5. **AI 应用不等于聊天框**：课程强调“从会聊天到能干活”，需要将模型能力嵌入真实业务与科研工作流（如结构化抽取、自动化处理、课题调研）。

---

## 第二章：深度搜索与科研文献检索
**代表笔记**：`Persistentxx/第01课-深度搜索.md`、`zuomz/01-课题深度研究-土壤氮循环.md`、`zuomz/02-社会热点剖析-人工智能与乡村教育公平.md`、`4277389/AI Applied Notes.md.txt`、`gs0424/note.md`

### 核心知识点
1. **深度搜索（Deep Research）的本质**：不是随机换关键词，而是围绕研究问题有计划地从多来源获取证据，通过筛选、交叉验证和结构化整理形成可追溯结论。
2. **可执行研究问题的四要素**：研究对象、技术方法、应用场景、时间与证据类型。
3. **五步检索流程**：
   - 拆分核心概念（3–5 个概念）→ 建立中英文同义词/核心词/扩展词/排除词表 → 选择来源层级（综述 → 同行评议论文 → 预印本/会议 → 官方文档/代码 → 原始数据核验）→ 组合布尔检索式（`AND`、`OR`、精确短语 `""`、`site:`、`filetype:`）→ 逐层筛选并做第二来源交叉验证。
4. **常见学术与工程入口**：Google Scholar、CNKI、Web of Science、Scopus、IEEE Xplore、arXiv、PubMed、GitHub。

---

## 第三章：大模型原理与提示词工程（Prompt Engineering）
**代表笔记**：`YWK200476/docs/02-大模型与提示工程.md`、`GPT-design-123/notes/04-大语言模型.md`、`ZhangDiudiu-jfl/notes/02-prompting.md`、`shenyushan558/notes/06-nlp.md`、`wds123w/notes/04-transformer-llm.md`

### 核心知识点
1. **Token 与上下文窗口（Context Window）**：
   - Token 是模型处理文本的基本单位（可能是字、词的一部分或标点）。
   - 上下文窗口决定单次请求能容纳的输入+输出最大总长度。
2. **Transformer 与注意力机制（Attention）**：使模型能并行处理序列并根据上下文动态分配关注权重，但注意力不等于真正理解事实。
3. **关键生成参数**：
   - `temperature`：控制随机性（值越低越确定，适合事实问答/代码；值越高越发散，适合创意写作）。
   - `top_p`（核采样）：从累计概率达到 $p$ 的最高概率候选词中采样，通常与 `temperature` 择一调节。
   - `max_tokens`：限制单次生成最大长度。
   - `seed`：尽量使输出可复现，便于评测对比。
4. **好提示词的六要素**：角色与目标、输入信息/背景、任务步骤、输出格式（如 JSON/Markdown）、约束条件（如信息不足时拒答）、少样本示例（Few-shot）。
5. **常用提示模式**：零样本（Zero-shot）、少样本（Few-shot）、结构化输出（Structured Output）、分步思考（Chain-of-Thought / 可核查步骤摘要）。

---

## 第四章：DeepSeek API 与 Codex 开发接入
**代表笔记**：`xt-xt135/notes.md`、`Guoyy-2026/02-DeepSeek-API.md`、`1w1016/02-API-Key与安全调用.md`、`Zengjia12/content/02-deepseek-codex.md`、`niuyunbo/01-DeepSeek-API配置与Codex搭建职业规划网站.md`、`hz-67/bjj.md`

### 核心知识点
1. **厘清核心概念**：
   - **API Key** 是程序调用远程模型服务的身份凭证，**不能**用于直接登录 ChatGPT 网页端，也不能代替 ChatGPT 账号。
   - **OpenAI 兼容接口**：DeepSeek 提供与 OpenAI 协议兼容的接口，因此只需修改 `base_url` 和模型名即可接入兼容客户端或 SDK。
2. **PowerShell 一键接入 Codex**：
   - 安装 Codex CLI / VS Code 插件并首次启动后，关闭客户端，在 PowerShell 运行官方配置脚本（如 `irm https://cdn.deepseek.com/api-docs/codex-deepseek-setup-en.ps1 | iex`），选择 `deepseek-flash`（速度优先、支持图片）或 `deepseek-v4-pro`（复杂推理），输入 API Key。
   - 配置文件位于 `~/.codex/config.toml` 与 `models.json`，其中 `experimental_bearer_token` 保存密钥，**严禁上传 GitHub**。
3. **密钥安全红线**：
   - 密钥应存放在本地环境变量或 `.env` 文件中，并将 `.env` 加入 `.gitignore`。
   - 严禁把真实 API Key 写进前端代码、README、截图或 Git 提交历史；若怀疑泄露，必须立即在平台**撤销（Revoke）**旧 Key，仅删除文本无效。
4. **高频 HTTP 状态码排查**：`401`（Key 无效/未授权/已撤销）、`400`（请求格式/模型名/参数错误）、`429`（触发限流/配额不足）。

---

## 第五章：Git 版本控制与 GitHub Pages 部署
**代表笔记**：`1w1016/01-GitHub使用教学.md`、`Guoyy-2026/03-GitHub-网页协作.md`、`Zengjia12/content/05-deploy-github.md`、`eeaecae/notes/pages-deploy.md`、`zuomz/03-GitHub使用教程.md`

### 核心知识点
1. **Git vs GitHub**：Git 是本地分布式版本控制工具；GitHub 是基于 Git 的在线代码托管与协作平台。
2. **核心协作概念**：
   - **Repository（仓库）**：存放项目文件及完整版本历史。
   - **Commit（提交）**：一次带说明的修改快照。
   - **Branch（分支）**：与主线（`main`）隔离的独立修改空间，推荐“独立功能分支 + PR”。
   - **Pull Request（PR）**：请求审查并合并分支的修改。
   - **Issue**：用于记录任务、Bug、作业提交与讨论。
   - **Fork vs Clone**：Fork 是在 GitHub 服务端复制他人仓库到自己账号；Clone 是将远程仓库下载到本地电脑。
3. **日常命令与安全规范**：`git clone`、`git switch -c`、`git add`、`git commit`、`git push`；使用 `.gitignore` 忽略本地配置与 `.env` 密钥；命令行推送需使用 Personal Access Token（PAT）或 SSH Key，而非登录密码。
4. **GitHub Pages 静态部署与 404 排查**：在 `Settings → Pages` 开启部署（支持分支或 GitHub Actions），入口文件通常为根目录 `index.html`；出现 404 时依次排查仓库是否公开、Pages Source 分支/目录是否正确、文件名大小写及相对路径问题。

---

## 第六章：Skills 技能封装与任务编排
**代表笔记**：`1w1016/03-Skills与任务编排.md`、`Guoyy-2026/04-Skills与Agent.md`、`eeaecae/notes/skill-deploy.md`、`xt-xt135/notes.md`、`zuomz/作业3.2.md`

### 核心知识点
1. **Skill 的定位**：Skill 不是重新训练模型，而是把“如何做好一类任务”的结构化工作手册、脚本与模板封装成目录，供智能体按需加载。
2. **Skill、Prompt、Tool 的区别**：
   - **Prompt**：单次对话中告诉模型“这次要做什么”。
   - **Tool**：智能体能调用的具体动作或外部能力（如读文件、跑脚本、搜网页）。
   - **Skill**：遇到某类任务时，按什么流程组合 Tool、遵循什么边界与验收标准完成任务。
3. **标准目录结构**：
   - `SKILL.md`（入口文件，必须包含 YAML frontmatter：`name` 与清晰的触发条件 `description`）
   - `references/`（参考规范/文档）、`scripts/`（可执行脚本）、`assets/`（输出模板等静态资源）。
4. **渐进式加载（Progressive Disclosure）**：智能体启动时先读取所有 Skill 的 `name` 和 `description`，匹配当前任务后再加载完整 `SKILL.md` 与所需资源，避免上下文膨胀。
5. **安全边界**：Skill 不会自动授予系统全部权限；使用第三方 Skill（如 SkillsMP）前必须审查其脚本内容，不盲目运行来源不明的脚本。

---

## 第七章：RAG 检索增强生成与 AI Agent
**代表笔记**：`YWK200476/docs/03-RAG检索增强生成.md`、`YWK200476/docs/04-AI-Agent与工具调用.md`、`ZhangDiudiu-jfl/notes/03-rag.md`、`ZhangDiudiu-jfl/notes/04-agents.md`、`shenyushan558/notes/08-agent.md`

### 核心知识点
1. **为什么需要 RAG**：解决大模型参数知识的三大局限——**时效性**（训练截止时间）、**领域性**（缺少私有/课程资料）、**可追溯性**（缺少引用出处）。
2. **RAG 两阶段流程**：
   - **离线入库**：文档解析 → 清洗 → 分块（Chunking，常见策略有固定长度、按段落、按标题层级、滑动窗口、语义分块）→ 向量化（Embedding）→ 存入向量数据库（保留元数据）。
   - **在线检索与生成**：问题理解/改写 → 检索（向量检索擅长语义相似，BM25 关键词检索擅长精确匹配，**混合检索 + RRF 融合**更稳健）→ 重排序（Rerank）→ 组装上下文与引用约束提示词 → 大模型生成。
3. **AI Agent（智能体）与普通问答的区别**：Agent 在目标驱动下执行“理解规划 → 选择工具 → 执行动作 → 观察结果 → 判断是否完成”的多步闭环（需设置最大轮次与终止条件）。
4. **工具调用（Function Calling）与 MCP**：
   - 模型输出结构化的工具名和参数，**真正的权限校验与执行由应用层控制**，而非模型直接操作底层系统。
   - **MCP（Model Context Protocol）**：向 Agent 暴露外部工具与数据源的开放连接协议。
   - **工具设计原则**：单一职责、Schema 参数可验证、最小权限、可重试与幂等性、可观测日志。

---

## 第八章：模型评估、安全隐私与工程化部署
**代表笔记**：`wds123w/notes/06-evaluation-safety.md`、`YWK200476/docs/05-模型评估与安全合规.md`、`YWK200476/docs/06-应用工程化与部署.md`、`ZhangDiudiu-jfl/notes/06-evaluation.md`、`GPT-design-123/notes/06-AI工程评估与安全.md`

### 核心知识点
1. **为什么“看起来不错”不够**：语言流畅不代表事实正确；有效评估需要构建覆盖常见、困难、边界、对抗与长尾样本的**评估集**，并严格**隔离开发集与最终测试集**。
2. **常见评估指标**：
   - 分类：准确率、精确率、召回率、F1（类别不平衡时准确率易误导）。
   - 检索：Recall@K、MRR、NDCG（检索相关不等于生成正确）。
   - 生成与系统：忠实度（Faithfulness）、引用准确率、拒答率、平均延迟与尾延迟（P95/P99）、Token 成本。
3. **模型幻觉（Hallucination）与缓解**：指模型生成与事实或给定上下文不一致的内容。仅靠在提示词里写“不要幻觉”无法根治，应通过提供干净上下文、要求引用原文、调用外部核验、允许模型说“不知道”以及程序校验来降低。
4. **安全风险与分层防护**：
   - 主要风险：**提示词注入**（网页/文档中的恶意指令劫持 Agent）、**越权工具调用**、**隐私泄露**、偏见放大。
   - 防护原则：最小权限、数据脱敏、工具执行前人工确认与可回滚、输入输出过滤与线上监控。
5. **工程化部署优化**：从原型到生产需关注延迟优化（流式输出 Streaming、缓存、小模型路由）与成本控制（精简上下文、按需调用）。
