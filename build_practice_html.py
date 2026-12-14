#!/usr/bin/env python3
"""Generate self-contained index.html from quiz-bank.json and notes/ stats."""
import json
import os

with open("quiz-bank.json", "r", encoding="utf-8") as f:
    QUESTIONS = json.load(f)

student_dirs = [d for d in os.listdir("notes") if os.path.isdir(os.path.join("notes", d))] if os.path.isdir("notes") else []
file_count = sum(len(files) for _, _, files in os.walk("notes")) if os.path.isdir("notes") else 0
META = {"students": len(student_dirs), "files": file_count}

CHAPTERS = [
    {
        "id": "ch01",
        "title": "第一章：AI 基础认知与概念层级",
        "sources": "Guoyy-2026、wds123w、GPT-design-123、shenyushan558、awww1233",
        "points": [
            "概念包含关系：AI ⊃ ML ⊃ DL ⊃ LLM",
            "机器学习范式：监督学习（分类/回归）、无监督学习（聚类/降维）、强化学习（奖励试错）",
            "训练（调参）vs 推理（应用）、过拟合 vs 泛化能力",
            "AI 应用不等于聊天框：把模型嵌入可验证的工作流"
        ]
    },
    {
        "id": "ch02",
        "title": "第二章：深度搜索与科研文献检索",
        "sources": "Persistentxx、zuomz、4277389、gs0424",
        "points": [
            "可执行研究问题四要素：对象、方法、场景、时间与证据类型",
            "五步流程：概念拆分 → 同义/核心/扩展/排除词表 → 来源分层 → 布尔检索式 → 交叉验证",
            "常用检索语法：AND / OR / 精确短语 \"\" / site: / filetype:",
            "文献阅读顺序：综述 → 高被引经典论文 → 近两年最新论文 → 具体案例"
        ]
    },
    {
        "id": "ch03",
        "title": "第三章：大模型原理与提示词工程",
        "sources": "YWK200476、GPT-design-123、ZhangDiudiu-jfl、shenyushan558、wds123w",
        "points": [
            "Token 与上下文窗口（Context Window）、Transformer 自注意力机制与并行计算",
            "核心参数：temperature（随机性）、top_p（核采样）、max_tokens、seed",
            "好提示词六要素：角色目标、输入信息、任务步骤、输出格式、约束条件（允许拒答）、示例",
            "常用模式：零样本、少样本（Few-shot）、结构化 JSON 输出、分步思考"
        ]
    },
    {
        "id": "ch04",
        "title": "第四章：DeepSeek API 与 Codex 开发接入",
        "sources": "xt-xt135、Guoyy-2026、1w1016、Zengjia12、niuyunbo、hz-67",
        "points": [
            "API Key 是程序调用凭证，不能直接登录 ChatGPT；DeepSeek 提供 OpenAI 兼容接口",
            "PowerShell 一键配置 Codex：deepseek-flash / deepseek-v4-pro，共用 ~/.codex/config.toml",
            "密钥安全红线：放 .env/.gitignore，绝不进前端或 Git；泄露后必须立即撤销（Revoke）",
            "高频状态码排查：401（Key 无效/撤销）、400（参数/模型名错误）、429（限流/配额不足）"
        ]
    },
    {
        "id": "ch05",
        "title": "第五章：Git 版本控制与 GitHub Pages 部署",
        "sources": "1w1016、Guoyy-2026、Zengjia12、eeaecae、zuomz",
        "points": [
            "Git（本地版本控制）vs GitHub（在线托管与协作平台）",
            "核心概念：Repository、Commit、Branch、Pull Request（PR）、Issue、Fork vs Clone",
            "HTTPS 推送需使用 Personal Access Token（PAT）或 SSH，不可用网页登录密码",
            "GitHub Pages 入口为 index.html；404 排查分支、目录、大小写、Actions 状态与仓库公开性"
        ]
    },
    {
        "id": "ch06",
        "title": "第六章：Skills 技能封装与任务编排",
        "sources": "1w1016、Guoyy-2026、eeaecae、xt-xt135、zuomz",
        "points": [
            "Skill vs Prompt vs Tool：Skill 是封装流程、工具边界与验收标准的可复用工作手册",
            "标准目录：SKILL.md（含 YAML frontmatter: name + description）+ references/ + scripts/ + assets/",
            "渐进式加载（Progressive Disclosure）：先读元数据匹配，再按需加载完整内容",
            "安全原则：Skill 不自动授予系统最高权限，使用第三方 Skill 前必须审查脚本"
        ]
    },
    {
        "id": "ch07",
        "title": "第七章：RAG 检索增强生成与 AI Agent",
        "sources": "YWK200476、ZhangDiudiu-jfl、shenyushan558",
        "points": [
            "RAG 解决大模型三大局限：时效性、领域性、可追溯性",
            "离线入库（解析→清洗→分块→向量化→入库）+ 在线阶段（混合检索向量+BM25→重排序→生成）",
            "Agent 闭环：目标→规划→选工具→执行→观察；Function Calling 由应用层控制权限与校验",
            "MCP（Model Context Protocol）开放工具连接协议；生产优先“固定工作流 + 局部智能”"
        ]
    },
    {
        "id": "ch08",
        "title": "第八章：模型评估、安全隐私与工程化部署",
        "sources": "wds123w、YWK200476、ZhangDiudiu-jfl、GPT-design-123",
        "points": [
            "评估集需覆盖常见/边界/对抗/长尾样本，并隔离开发集与最终测试集",
            "指标：Recall@K、MRR、NDCG（检索）；精确率/召回率/F1（类别不平衡）；忠实度与引用准确率",
            "幻觉缓解：外部检索 + 允许拒答 + 引用原文 + 程序校验（仅靠“不要幻觉”无效）",
            "分层安全防护：防范提示词注入、越权工具调用与隐私泄露；流式输出与缓存优化延迟和成本"
        ]
    }
]

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>《人工智能应用》课程知识汇总 · 在线练习与雨课堂导出平台</title>
<script src="https://cdn.jsdelivr.net/npm/xlsx@0.18.5/dist/xlsx.full.min.js"></script>
<style>
  :root {
    --bg: #f4f7fb;
    --card: #ffffff;
    --text: #0f172a;
    --muted: #64748b;
    --border: #e2e8f0;
    --primary: #2563eb;
    --primary-soft: #eff6ff;
    --ok: #16a34a;
    --ok-bg: #dcfce7;
    --err: #dc2626;
    --err-bg: #fee2e2;
    --warn: #d97706;
    --warn-bg: #fef3c7;
    --shadow: 0 4px 20px rgba(15, 23, 42, 0.06);
  }
  * { box-sizing: border-box; }
  body {
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "PingFang SC", "Microsoft YaHei", sans-serif;
    background: var(--bg);
    color: var(--text);
    line-height: 1.6;
  }
  header {
    background: linear-gradient(135deg, #1e3a8a 0%, #2563eb 60%, #0ea5e9 100%);
    color: #fff;
    padding: 24px 20px 20px;
    box-shadow: 0 4px 16px rgba(37, 99, 235, 0.2);
  }
  .container { max-width: 1200px; margin: 0 auto; padding: 0 18px; }
  .header-top { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 14px; }
  h1 { margin: 0; font-size: 22px; font-weight: 700; }
  .subtitle { font-size: 13px; opacity: 0.9; margin-top: 4px; }
  .nav-tabs { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 18px; }
  .tab-btn {
    border: 1px solid rgba(255,255,255,0.3);
    background: rgba(255,255,255,0.12);
    color: #fff;
    padding: 8px 16px;
    border-radius: 999px;
    cursor: pointer;
    font-size: 14px;
    font-weight: 600;
    transition: all 0.15s;
  }
  .tab-btn:hover { background: rgba(255,255,255,0.22); }
  .tab-btn.active { background: #fff; color: #1e3a8a; border-color: #fff; }
  main { padding: 22px 0 48px; }
  .panel { display: none; }
  .panel.active { display: block; }
  .stats-row {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
    gap: 12px;
    margin-bottom: 18px;
  }
  .stat-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 14px 16px;
    box-shadow: var(--shadow);
  }
  .stat-num { font-size: 24px; font-weight: 700; color: var(--primary); }
  .stat-lbl { font-size: 12px; color: var(--muted); }
  .card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 18px 20px;
    box-shadow: var(--shadow);
    margin-bottom: 16px;
  }
  .chapter-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(340px, 1fr));
    gap: 16px;
  }
  .chapter-card h3 { margin: 0 0 6px; font-size: 16px; color: #1e3a8a; }
  .chapter-src { font-size: 12px; color: var(--muted); margin-bottom: 10px; }
  .chapter-pts { margin: 0; padding-left: 18px; font-size: 13.5px; }
  .chapter-pts li { margin-bottom: 5px; }
  .chapter-actions { margin-top: 12px; display: flex; gap: 8px; flex-wrap: wrap; }

  .toolbar {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    align-items: center;
    margin-bottom: 16px;
  }
  select, .btn {
    padding: 8px 13px;
    border-radius: 9px;
    border: 1px solid var(--border);
    font-size: 13.5px;
    background: #fff;
    color: var(--text);
  }
  .btn { cursor: pointer; font-weight: 600; transition: all 0.15s; }
  .btn:hover { border-color: #94a3b8; }
  .btn-primary { background: var(--primary); color: #fff; border-color: var(--primary); }
  .btn-primary:hover { background: #1d4ed8; }
  .btn-success { background: #059669; color: #fff; border-color: #059669; }
  .btn-success:hover { background: #047857; }
  .btn-warn { background: #d97706; color: #fff; border-color: #d97706; }
  .btn-sm { padding: 5px 10px; font-size: 12.5px; }

  .badge {
    display: inline-block;
    padding: 2px 9px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 600;
    margin-right: 6px;
  }
  .b-single { background: #dbeafe; color: #1e40af; }
  .b-multiple { background: #f3e8ff; color: #6b21a8; }
  .b-judge { background: #fef3c7; color: #92400e; }
  .b-diff { background: #f1f5f9; color: #475569; }
  .b-ch { background: #ecfeff; color: #155e75; }

  .q-stem { font-size: 16px; font-weight: 600; margin: 12px 0 14px; }
  .options { display: flex; flex-direction: column; gap: 9px; }
  .opt-item {
    display: flex;
    align-items: flex-start;
    gap: 10px;
    padding: 11px 14px;
    border: 1.5px solid var(--border);
    border-radius: 10px;
    cursor: pointer;
    transition: all 0.12s;
    background: #fff;
  }
  .opt-item:hover { border-color: #93c5fd; background: #f8fafc; }
  .opt-item.selected { border-color: var(--primary); background: var(--primary-soft); }
  .opt-item.correct { border-color: var(--ok); background: var(--ok-bg); }
  .opt-item.wrong { border-color: var(--err); background: var(--err-bg); }
  .opt-key {
    min-width: 26px; height: 26px;
    border-radius: 50%;
    background: #f1f5f9;
    display: inline-flex; align-items: center; justify-content: center;
    font-weight: 700; font-size: 13px;
  }
  .opt-item.selected .opt-key { background: var(--primary); color: #fff; }
  .opt-item.correct .opt-key { background: var(--ok); color: #fff; }
  .opt-item.wrong .opt-key { background: var(--err); color: #fff; }

  .analysis-box {
    margin-top: 14px;
    padding: 12px 14px;
    border-radius: 10px;
    background: #f8fafc;
    border-left: 4px solid var(--primary);
    font-size: 13.5px;
  }
  .analysis-box.ok { border-left-color: var(--ok); background: #f0fdf4; }
  .analysis-box.err { border-left-color: var(--err); background: #fef2f2; }

  .exam-layout { display: grid; grid-template-columns: 260px 1fr; gap: 16px; align-items: start; }
  @media (max-width: 820px) { .exam-layout { grid-template-columns: 1fr; } }
  .sheet-grid { display: grid; grid-template-columns: repeat(5, 1fr); gap: 6px; margin-top: 10px; }
  .sheet-num {
    padding: 6px 0;
    text-align: center;
    border: 1px solid var(--border);
    border-radius: 7px;
    cursor: pointer;
    font-size: 12.5px;
    font-weight: 600;
    background: #fff;
  }
  .sheet-num.done { background: var(--primary-soft); border-color: var(--primary); color: var(--primary); }
  .sheet-num.cur { outline: 2px solid #0f172a; }
  .sheet-num.ok { background: var(--ok-bg); border-color: var(--ok); color: var(--ok); }
  .sheet-num.err { background: var(--err-bg); border-color: var(--err); color: var(--err); }
  .timer { font-size: 20px; font-weight: 700; color: var(--primary); font-variant-numeric: tabular-nums; }
  .tip-box {
    background: #fffbeb;
    border: 1px solid #fde68a;
    border-radius: 10px;
    padding: 12px 14px;
    font-size: 13px;
    color: #78350f;
    margin-bottom: 14px;
  }
</style>
</head>
<body>
<header>
  <div class="container">
    <div class="header-top">
      <div>
        <h1>《人工智能应用》课程知识汇总与在线题库平台</h1>
        <div class="subtitle" id="header-subtitle">汇总自全班学习笔记 · 加载中…</div>
      </div>
      <div>
        <button class="btn btn-success" onclick="exportRainClassroom('all')">导出全量题库 (.xlsx)</button>
      </div>
    </div>
    <div class="nav-tabs">
      <button class="tab-btn active" data-tab="chapters">1. 章节知识汇总</button>
      <button class="tab-btn" data-tab="practice">2. 在线刷题练习</button>
      <button class="tab-btn" data-tab="exam">3. 模拟考试 (100分)</button>
      <button class="tab-btn" data-tab="export">4. 长江雨课堂导出</button>
    </div>
  </div>
</header>

<main class="container">
  <!-- Panel 1: Chapters -->
  <section id="panel-chapters" class="panel active">
    <div class="stats-row">
      <div class="stat-card"><div class="num stat-num" id="stat-students">82</div><div class="stat-lbl">位同学笔记仓库</div></div>
      <div class="stat-card"><div class="num stat-num" id="stat-chapters">8</div><div class="stat-lbl">个核心知识章节</div></div>
      <div class="stat-card"><div class="num stat-num" id="stat-total-q">80</div><div class="stat-lbl" id="stat-q-breakdown">道客观题</div></div>
      <div class="stat-card"><div class="num stat-num" id="stat-wrong-q">0</div><div class="stat-lbl">当前错题本数量</div></div>
    </div>
    <div class="chapter-grid" id="chapter-grid"></div>
  </section>

  <!-- Panel 2: Practice -->
  <section id="panel-practice" class="panel">
    <div class="card toolbar">
      <select id="p-chapter">
        <option value="all" id="p-all-opt">全部章节</option>
      </select>
      <select id="p-type">
        <option value="all">全部题型</option>
        <option value="single">单选题</option>
        <option value="multiple">多选题</option>
        <option value="judge">判断题</option>
      </select>
      <label style="font-size:13px;display:flex;align-items:center;gap:4px;cursor:pointer;">
        <input type="checkbox" id="p-only-wrong" /> 只练错题
      </label>
      <label style="font-size:13px;display:flex;align-items:center;gap:4px;cursor:pointer;">
        <input type="checkbox" id="p-shuffle" /> 随机乱序
      </label>
      <button class="btn btn-primary btn-sm" onclick="startPractice()">应用筛选</button>
      <button class="btn btn-sm" onclick="clearWrongBook()" style="margin-left:auto;">清空错题本</button>
    </div>
    <div id="practice-area"></div>
  </section>

  <!-- Panel 3: Mock Exam -->
  <section id="panel-exam" class="panel">
    <div class="card toolbar" id="exam-toolbar">
      <span><strong>期末模拟试卷</strong>（共 40 题，满分 100 分：20 单选×2分 + 10 多选×4分 + 10 判断×2分，限时 45 分钟）</span>
      <button class="btn btn-primary" onclick="startExam()">重新随机组卷</button>
      <button class="btn btn-success" onclick="exportRainClassroom('exam')">导出本套模拟卷 (.xlsx)</button>
      <button class="btn btn-warn" id="btn-submit-exam" onclick="submitExam()" style="margin-left:auto;">交卷并评分</button>
    </div>
    <div id="exam-result-banner" class="card" style="display:none;"></div>
    <div class="exam-layout">
      <div class="card">
        <div style="display:flex;justify-content:space-between;align-items:center;">
          <span style="font-size:13px;color:var(--muted);">剩余时间</span>
          <span class="timer" id="exam-timer">45:00</span>
        </div>
        <div style="font-size:13px;color:var(--muted);margin-top:8px;" id="exam-progress">已答 0 / 40 题</div>
        <div class="sheet-grid" id="exam-sheet"></div>
      </div>
      <div id="exam-q-area"></div>
    </div>
  </section>

  <!-- Panel 4: Export -->
  <section id="panel-export" class="panel">
    <div class="card">
      <h2 style="margin-top:0;">导出为长江雨课堂（Rain Classroom）批量导入格式</h2>
      <div class="tip-box">
        <strong>导入步骤提示：</strong><br />
        1. 点击下方按钮下载生成的 <code>.xlsx</code> 文件（表头严格对齐雨课堂标准列：<code>题型 / 题干 / 选项A~F / 正确答案 / 解析 / 难度 / 分值</code>，字体统一为 <code>DengXian</code>）。<br />
        2. 登录长江雨课堂网页版（<code>changjiang.yuketang.cn</code>）→ 左侧【资源库】→【试卷库】→ 新建试卷 →【批量导入】→ 选择【Excel 导入】上传即可。<br />
        3. 若在离线无 CDN 环境下无法加载 SheetJS，系统会自动降级导出 UTF-8 BOM CSV 文件，或直接使用仓库 <code>exports/</code> 目录中预生成的 <code>.xlsx</code> 文件。
      </div>
      <div class="toolbar">
        <select id="exp-chapter">
          <option value="all">全部章节</option>
        </select>
        <select id="exp-type">
          <option value="all">全部题型</option>
          <option value="single">仅单选题</option>
          <option value="multiple">仅多选题</option>
          <option value="judge">仅判断题</option>
        </select>
        <button class="btn btn-primary" onclick="exportRainClassroom('filter')">导出筛选题库 (.xlsx)</button>
        <button class="btn btn-success" id="btn-export-all" onclick="exportRainClassroom('all')">导出全部题库 (.xlsx)</button>
        <button class="btn btn-warn" onclick="exportRainClassroom('exam')">导出当前模拟试卷 40 题 (.xlsx)</button>
      </div>
      <div id="export-preview" style="font-size:13px;color:var(--muted);"></div>
    </div>
  </section>
</main>

<script>
const META = __META_JSON__;
const CHAPTERS = __CHAPTERS_JSON__;
let QUESTIONS = __QUESTIONS_JSON__;

const TYPE_LABEL = { single: "单选题", multiple: "多选题", judge: "判断题" };
const TYPE_BADGE = { single: "b-single", multiple: "b-multiple", judge: "b-judge" };

let wrongBook = new Set(JSON.parse(localStorage.getItem("d2rs_wrong_book") || "[]"));
function saveWrongBook() {
  localStorage.setItem("d2rs_wrong_book", JSON.stringify([...wrongBook]));
  document.getElementById("stat-wrong-q").textContent = wrongBook.size;
}
saveWrongBook();

// Tab switching
document.querySelectorAll(".tab-btn").forEach(btn => {
  btn.addEventListener("click", () => {
    document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
    document.querySelectorAll(".panel").forEach(p => p.classList.remove("active"));
    btn.classList.add("active");
    document.getElementById("panel-" + btn.dataset.tab).classList.add("active");
  });
});

function switchTab(name) {
  document.querySelector(`.tab-btn[data-tab="${name}"]`).click();
}

const pChapterSel = document.getElementById("p-chapter");
const expChapterSel = document.getElementById("exp-chapter");
const chGrid = document.getElementById("chapter-grid");

function renderDashboard() {
  const totalQ = QUESTIONS.length;
  const sCnt = QUESTIONS.filter(q => q.type === "single").length;
  const mCnt = QUESTIONS.filter(q => q.type === "multiple").length;
  const jCnt = QUESTIONS.filter(q => q.type === "judge").length;

  document.getElementById("header-subtitle").textContent =
    `汇总自全班 ${META.students} 位同学、${META.files} 份学习笔记 · ${CHAPTERS.length} 大章节 · ${totalQ} 道客观题 · 支持长江雨课堂 Excel 批量导入`;
  document.getElementById("stat-students").textContent = META.students;
  document.getElementById("stat-chapters").textContent = CHAPTERS.length;
  document.getElementById("stat-total-q").textContent = totalQ;
  document.getElementById("stat-q-breakdown").textContent = `道客观题（单选${sCnt}/多选${mCnt}/判断${jCnt}）`;
  document.getElementById("p-all-opt").textContent = `全部章节（${totalQ} 题）`;
  document.getElementById("btn-export-all").textContent = `导出全部 ${totalQ} 题 (.xlsx)`;

  pChapterSel.length = 1;
  expChapterSel.length = 1;
  chGrid.innerHTML = "";

  CHAPTERS.forEach(ch => {
    pChapterSel.add(new Option(ch.title, ch.id));
    expChapterSel.add(new Option(ch.title, ch.id));

    const count = QUESTIONS.filter(q => q.chapterId === ch.id).length;
    const card = document.createElement("div");
    card.className = "card chapter-card";
    card.innerHTML = `
      <h3>${ch.title}</h3>
      <div class="chapter-src">代表笔记：${ch.sources} · 共 ${count} 道练习题</div>
      <ul class="chapter-pts">${ch.points.map(p => `<li>${p}</li>`).join("")}</ul>
      <div class="chapter-actions">
        <button class="btn btn-primary btn-sm" onclick="practiceChapter('${ch.id}')">练习本章题目</button>
        <button class="btn btn-sm" onclick="exportChapter('${ch.id}')">导出本章 (.xlsx)</button>
      </div>
    `;
    chGrid.appendChild(card);
  });
}

function practiceChapter(chId) {
  pChapterSel.value = chId;
  document.getElementById("p-type").value = "all";
  document.getElementById("p-only-wrong").checked = false;
  switchTab("practice");
  startPractice();
}

function exportChapter(chId) {
  expChapterSel.value = chId;
  document.getElementById("exp-type").value = "all";
  exportRainClassroom("filter");
}

// Practice Mode
let pList = [];
let pIdx = 0;
let pAnswers = {}; // id -> { selected: Set/str, submitted: bool }

function startPractice() {
  const ch = pChapterSel.value;
  const tp = document.getElementById("p-type").value;
  const onlyWrong = document.getElementById("p-only-wrong").checked;
  const shuffle = document.getElementById("p-shuffle").checked;

  pList = QUESTIONS.filter(q => {
    if (ch !== "all" && q.chapterId !== ch) return false;
    if (tp !== "all" && q.type !== tp) return false;
    if (onlyWrong && !wrongBook.has(q.id)) return false;
    return true;
  });
  if (shuffle) {
    pList = [...pList].sort(() => Math.random() - 0.5);
  }
  pIdx = 0;
  pAnswers = {};
  renderPractice();
}

function renderPractice() {
  const area = document.getElementById("practice-area");
  if (!pList.length) {
    area.innerHTML = `<div class="card">当前筛选条件下暂无题目（若勾选了“只练错题”，说明错题本为空 🎉）。</div>`;
    return;
  }
  const q = pList[pIdx];
  const st = pAnswers[q.id] || { selected: [], submitted: false };
  const opts = q.type === "judge" ? { A: "正确", B: "错误" } : q.options;

  let optsHtml = Object.entries(opts).map(([k, v]) => {
    const isSel = st.selected.includes(k);
    let cls = "opt-item";
    if (st.submitted) {
      const correctKeys = q.type === "judge" ? (q.answer === "正确" ? ["A"] : ["B"]) : q.answer.split("");
      if (correctKeys.includes(k)) cls += " correct";
      else if (isSel) cls += " wrong";
    } else if (isSel) {
      cls += " selected";
    }
    return `<div class="${cls}" onclick="selectPracticeOpt('${k}')">
      <span class="opt-key">${k}</span>
      <span>${v}</span>
    </div>`;
  }).join("");

  let analysisHtml = "";
  if (st.submitted) {
    const isOk = checkAnswer(q, st.selected);
    analysisHtml = `<div class="analysis-box ${isOk ? "ok" : "err"}">
      <strong>${isOk ? "✅ 回答正确！" : "❌ 回答错误！"}</strong>
      正确答案：<strong>${q.answer}</strong><br/>
      <div style="margin-top:6px;"><strong>解析：</strong>${q.analysis}</div>
    </div>`;
  }

  area.innerHTML = `
    <div class="card">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;">
        <div>
          <span class="badge ${TYPE_BADGE[q.type]}">${TYPE_LABEL[q.type]}</span>
          <span class="badge b-diff">${q.difficulty}</span>
          <span class="badge b-ch">${q.chapter}</span>
        </div>
        <div style="font-size:13px;color:var(--muted);">第 ${pIdx + 1} / ${pList.length} 题（${q.id}）</div>
      </div>
      <div class="q-stem">${q.stem}</div>
      <div class="options">${optsHtml}</div>
      ${analysisHtml}
      <div style="display:flex;gap:10px;margin-top:16px;flex-wrap:wrap;">
        <button class="btn" onclick="prevPractice()" ${pIdx === 0 ? "disabled" : ""}>上一题</button>
        ${q.type === "multiple" && !st.submitted ? `<button class="btn btn-primary" onclick="submitPractice()">确认提交多选</button>` : ""}
        <button class="btn btn-primary" onclick="nextPractice()" ${pIdx === pList.length - 1 ? "disabled" : ""}>下一题</button>
      </div>
    </div>
  `;
}

function checkAnswer(q, selectedArr) {
  if (!selectedArr || !selectedArr.length) return false;
  if (q.type === "judge") {
    const picked = selectedArr[0] === "A" ? "正确" : "错误";
    return picked === q.answer;
  }
  return [...selectedArr].sort().join("") === q.answer.split("").sort().join("");
}

function selectPracticeOpt(key) {
  const q = pList[pIdx];
  const st = pAnswers[q.id] || { selected: [], submitted: false };
  if (st.submitted) return;
  if (q.type === "multiple") {
    const idx = st.selected.indexOf(key);
    if (idx >= 0) st.selected.splice(idx, 1);
    else st.selected.push(key);
    pAnswers[q.id] = st;
    renderPractice();
  } else {
    st.selected = [key];
    st.submitted = true;
    pAnswers[q.id] = st;
    if (checkAnswer(q, st.selected)) wrongBook.delete(q.id);
    else wrongBook.add(q.id);
    saveWrongBook();
    renderPractice();
  }
}

function submitPractice() {
  const q = pList[pIdx];
  const st = pAnswers[q.id];
  if (!st || !st.selected.length) return alert("请至少选择一个选项");
  st.submitted = true;
  if (checkAnswer(q, st.selected)) wrongBook.delete(q.id);
  else wrongBook.add(q.id);
  saveWrongBook();
  renderPractice();
}

function prevPractice() { if (pIdx > 0) { pIdx--; renderPractice(); } }
function nextPractice() { if (pIdx < pList.length - 1) { pIdx++; renderPractice(); } }
function clearWrongBook() { wrongBook.clear(); saveWrongBook(); startPractice(); }

// Mock Exam Mode (40 questions, 100 pts)
let examList = [];
let examIdx = 0;
let examAnswers = {};
let examSubmitted = false;
let examTimerId = null;
let examSeconds = 45 * 60;

function generateExamPaper() {
  const singles = QUESTIONS.filter(q => q.type === "single").sort(() => Math.random() - 0.5).slice(0, 20).map(q => ({...q, score: 2}));
  const multiples = QUESTIONS.filter(q => q.type === "multiple").sort(() => Math.random() - 0.5).slice(0, 10).map(q => ({...q, score: 4}));
  const judges = QUESTIONS.filter(q => q.type === "judge").sort(() => Math.random() - 0.5).slice(0, 10).map(q => ({...q, score: 2}));
  return [...singles, ...multiples, ...judges];
}

function startExam() {
  examList = generateExamPaper();
  examIdx = 0;
  examAnswers = {};
  examSubmitted = false;
  examSeconds = 45 * 60;
  document.getElementById("exam-result-banner").style.display = "none";
  document.getElementById("btn-submit-exam").disabled = false;
  if (examTimerId) clearInterval(examTimerId);
  examTimerId = setInterval(() => {
    if (examSubmitted) return;
    examSeconds--;
    const m = String(Math.floor(examSeconds / 60)).padStart(2, "0");
    const s = String(examSeconds % 60).padStart(2, "0");
    document.getElementById("exam-timer").textContent = `${m}:${s}`;
    if (examSeconds <= 0) submitExam();
  }, 1000);
  renderExam();
}

function renderExam() {
  const answeredCount = Object.values(examAnswers).filter(a => a && a.length).length;
  document.getElementById("exam-progress").textContent = `已答 ${answeredCount} / ${examList.length} 题`;

  const sheet = document.getElementById("exam-sheet");
  sheet.innerHTML = examList.map((q, i) => {
    let cls = "sheet-num";
    if (i === examIdx) cls += " cur";
    const ans = examAnswers[q.id] || [];
    if (examSubmitted) {
      cls += checkAnswer(q, ans) ? " ok" : " err";
    } else if (ans.length) {
      cls += " done";
    }
    return `<div class="${cls}" onclick="jumpExam(${i})">${i + 1}</div>`;
  }).join("");

  const q = examList[examIdx];
  const sel = examAnswers[q.id] || [];
  const opts = q.type === "judge" ? { A: "正确", B: "错误" } : q.options;

  const optsHtml = Object.entries(opts).map(([k, v]) => {
    const isSel = sel.includes(k);
    let cls = "opt-item";
    if (examSubmitted) {
      const correctKeys = q.type === "judge" ? (q.answer === "正确" ? ["A"] : ["B"]) : q.answer.split("");
      if (correctKeys.includes(k)) cls += " correct";
      else if (isSel) cls += " wrong";
    } else if (isSel) {
      cls += " selected";
    }
    return `<div class="${cls}" onclick="selectExamOpt('${k}')">
      <span class="opt-key">${k}</span>
      <span>${v}</span>
    </div>`;
  }).join("");

  let analysisHtml = "";
  if (examSubmitted) {
    const isOk = checkAnswer(q, sel);
    analysisHtml = `<div class="analysis-box ${isOk ? "ok" : "err"}">
      <strong>${isOk ? "✅ 得分 +" + q.score : "❌ 得 0 分"}</strong> · 正确答案：<strong>${q.answer}</strong>
      <div style="margin-top:6px;"><strong>解析：</strong>${q.analysis}</div>
    </div>`;
  }

  document.getElementById("exam-q-area").innerHTML = `
    <div class="card">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;">
        <div>
          <span class="badge ${TYPE_BADGE[q.type]}">${TYPE_LABEL[q.type]}（${q.score} 分）</span>
          <span class="badge b-ch">${q.chapter}</span>
        </div>
        <div style="font-size:13px;color:var(--muted);">第 ${examIdx + 1} / ${examList.length} 题</div>
      </div>
      <div class="q-stem">${q.stem}</div>
      <div class="options">${optsHtml}</div>
      ${analysisHtml}
      <div style="display:flex;gap:10px;margin-top:16px;">
        <button class="btn" onclick="jumpExam(${examIdx - 1})" ${examIdx === 0 ? "disabled" : ""}>上一题</button>
        <button class="btn btn-primary" onclick="jumpExam(${examIdx + 1})" ${examIdx === examList.length - 1 ? "disabled" : ""}>下一题</button>
      </div>
    </div>
  `;
}

function jumpExam(i) {
  if (i >= 0 && i < examList.length) {
    examIdx = i;
    renderExam();
  }
}

function selectExamOpt(k) {
  if (examSubmitted) return;
  const q = examList[examIdx];
  const cur = examAnswers[q.id] || [];
  if (q.type === "multiple") {
    const idx = cur.indexOf(k);
    if (idx >= 0) cur.splice(idx, 1);
    else cur.push(k);
    examAnswers[q.id] = cur;
  } else {
    examAnswers[q.id] = [k];
  }
  renderExam();
}

function submitExam() {
  if (examSubmitted) return;
  examSubmitted = true;
  clearInterval(examTimerId);
  document.getElementById("btn-submit-exam").disabled = true;

  let score = 0, correctCnt = 0;
  examList.forEach(q => {
    if (checkAnswer(q, examAnswers[q.id] || [])) {
      score += q.score;
      correctCnt++;
    } else {
      wrongBook.add(q.id);
    }
  });
  saveWrongBook();

  const banner = document.getElementById("exam-result-banner");
  banner.style.display = "block";
  banner.innerHTML = `
    <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;">
      <div>
        <strong style="font-size:18px;color:var(--primary);">模拟考试成绩：${score} / 100 分</strong>
        <span style="margin-left:12px;font-size:14px;">答对 ${correctCnt} / ${examList.length} 题（错题已自动加入错题本）</span>
      </div>
      <button class="btn btn-primary btn-sm" onclick="startExam()">再考一次</button>
    </div>
  `;
  renderExam();
}

// Rain Classroom Excel Exporter
function exportRainClassroom(mode) {
  let list = [];
  let filename = "长江雨课堂_学习笔记客观题库.xlsx";
  if (mode === "all") {
    list = QUESTIONS;
    filename = `长江雨课堂_全量客观题库_${QUESTIONS.length}题.xlsx`;
  } else if (mode === "exam") {
    list = examList.length ? examList : generateExamPaper();
    filename = "长江雨课堂_模拟考试试卷_40题_100分.xlsx";
  } else {
    const ch = expChapterSel.value;
    const tp = document.getElementById("exp-type").value;
    list = QUESTIONS.filter(q => (ch === "all" || q.chapterId === ch) && (tp === "all" || q.type === tp));
    filename = `长江雨课堂_筛选题库_${list.length}题.xlsx`;
  }

  if (!list.length) return alert("当前筛选条件下没有可导出的题目！");

  const rows = [
    ["题型", "题干", "选项A", "选项B", "选项C", "选项D", "选项E", "选项F", "正确答案", "解析", "难度", "分值"]
  ];
  list.forEach(q => {
    const isJudge = q.type === "judge";
    const opts = isJudge ? { A: "正确", B: "错误" } : (q.options || {});
    const ans = isJudge ? q.answer : q.answer.split("").sort().join("");
    rows.push([
      TYPE_LABEL[q.type],
      q.stem,
      opts.A || "",
      opts.B || "",
      opts.C || "",
      opts.D || "",
      opts.E || "",
      opts.F || "",
      ans,
      q.analysis || "",
      q.difficulty || "中等",
      Number(q.score || 2)
    ]);
  });

  if (typeof XLSX !== "undefined") {
    const ws = XLSX.utils.aoa_to_sheet(rows);
    ws["!cols"] = [
      { wch: 10 }, { wch: 48 }, { wch: 22 }, { wch: 22 }, { wch: 22 }, { wch: 22 },
      { wch: 12 }, { wch: 12 }, { wch: 12 }, { wch: 40 }, { wch: 10 }, { wch: 8 }
    ];
    // Set DengXian font metadata where supported
    Object.keys(ws).forEach(addr => {
      if (addr[0] !== "!" && ws[addr]) {
        ws[addr].s = { font: { name: "DengXian", sz: 11 } };
      }
    });
    const wb = XLSX.utils.book_new();
    XLSX.utils.book_append_sheet(wb, ws, "试题导入模板");
    XLSX.writeFile(wb, filename);
    document.getElementById("export-preview").textContent = `已导出 ${filename}（共 ${list.length} 题）。`;
  } else {
    // Fallback to UTF-8 BOM CSV
    const csv = rows.map(r => r.map(v => `"${String(v).replace(/"/g, '""')}"`).join(",")).join("\r\n");
    const blob = new Blob(["\uFEFF" + csv], { type: "text/csv;charset=utf-8;" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = filename.replace(/\.xlsx$/, ".csv");
    a.click();
    document.getElementById("export-preview").textContent = `离线模式下已导出 CSV 格式（${list.length} 题）。`;
  }
}

async function initApp() {
  if (location.protocol.startsWith("http")) {
    try {
      const res = await fetch("./quiz-bank.json?t=" + Date.now());
      if (res.ok) {
        const live = await res.json();
        if (Array.isArray(live) && live.length) QUESTIONS = live;
      }
    } catch (e) {}
  }
  renderDashboard();
  startPractice();
  startExam();
}
initApp();
</script>
</body>
</html>
"""

html = HTML_TEMPLATE.replace("__META_JSON__", json.dumps(META, ensure_ascii=False))
html = html.replace("__CHAPTERS_JSON__", json.dumps(CHAPTERS, ensure_ascii=False))
html = html.replace("__QUESTIONS_JSON__", json.dumps(QUESTIONS, ensure_ascii=False))

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

redirect_html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<meta http-equiv="refresh" content="0; url=./" />
<title>跳转中…</title>
</head>
<body>
<p>正在跳转到学习笔记与在线练习平台：<a href="./">点击进入</a></p>
</body>
</html>
"""
with open("practice.html", "w", encoding="utf-8") as f:
    f.write(redirect_html)

print(f"Generated index.html ({len(html)} bytes, {len(QUESTIONS)} questions) and practice.html redirect")
