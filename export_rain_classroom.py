#!/usr/bin/env python3
"""
将 quiz-bank.json 验证并导出为长江雨课堂（Rain Classroom）批量导入 Excel（.xlsx）格式。
特点：
1. 严格校验题干、选项、答案与分值一致性；
2. 所有单元格统一使用 DengXian（等线）字体，符合雨课堂导入模板要求；
3. 生成全量题库（80 题）与期末模拟试卷（40 题，100 分）。
"""

import json
import os
import re
import unicodedata
import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill

TYPE_MAP = {
    "single": "单选题",
    "multiple": "多选题",
    "judge": "判断题",
}

HEADERS = [
    "题型",
    "题干",
    "选项A",
    "选项B",
    "选项C",
    "选项D",
    "选项E",
    "选项F",
    "正确答案",
    "解析",
    "难度",
    "分值",
]


def clean_text(text) -> str:
    if text is None:
        return ""
    s = unicodedata.normalize("NFKC", str(text))
    s = s.replace("\u3000", " ").replace("\r\n", "\n")
    s = re.sub(r"[ \t]+", " ", s)
    return s.strip()


def validate_bank(questions: list) -> list:
    errors = []
    seen_ids = set()
    for q in questions:
        qid = q.get("id", "<missing>")
        if qid in seen_ids:
            errors.append(f"{qid}: 重复 ID")
        seen_ids.add(qid)

        qtype = q.get("type")
        if qtype not in TYPE_MAP:
            errors.append(f"{qid}: 未知题型 {qtype}")
            continue

        opts = q.get("options") or {}
        ans = q.get("answer", "")
        if qtype == "single":
            if len(ans) != 1 or ans not in opts:
                errors.append(f"{qid}: 单选题答案 {ans} 无效")
        elif qtype == "multiple":
            if len(ans) < 2 or not set(ans) <= set(opts.keys()):
                errors.append(f"{qid}: 多选题答案 {ans} 无效")
        elif qtype == "judge":
            if ans not in ("正确", "错误"):
                errors.append(f"{qid}: 判断题答案 {ans} 应为 '正确' 或 '错误'")

        if not clean_text(q.get("stem")):
            errors.append(f"{qid}: 题干为空")
        if not clean_text(q.get("analysis")):
            errors.append(f"{qid}: 解析为空")
        if float(q.get("score", 0)) <= 0:
            errors.append(f"{qid}: 分值无效")
    return errors


def export_xlsx(questions: list, out_path: str, sheet_title: str = "试题导入模板"):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = sheet_title

    dengxian = Font(name="DengXian", size=11)
    header_font = Font(name="DengXian", size=11, bold=True)
    header_fill = PatternFill(start_color="E8F0FE", end_color="E8F0FE", fill_type="solid")
    wrap_align = Alignment(vertical="center", wrap_text=True)

    # 写入表头
    for col_idx, h in enumerate(HEADERS, start=1):
        cell = ws.cell(row=1, column=col_idx, value=h)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = wrap_align

    # 写入题目
    for row_idx, q in enumerate(questions, start=2):
        qtype = q["type"]
        opts = q.get("options") or {}
        if qtype == "judge":
            opt_vals = ["正确", "错误", "", "", "", ""]
            ans_val = clean_text(q["answer"])
        else:
            opt_vals = [clean_text(opts.get(chr(65 + i), "")) for i in range(6)]
            ans_val = "".join(sorted(clean_text(q["answer"])))

        row_values = [
            TYPE_MAP[qtype],
            clean_text(q["stem"]),
            *opt_vals,
            ans_val,
            clean_text(q.get("analysis", "")),
            clean_text(q.get("difficulty", "中等")),
            float(q.get("score", 2)),
        ]
        for col_idx, val in enumerate(row_values, start=1):
            cell = ws.cell(row=row_idx, column=col_idx, value=val)
            cell.font = dengxian
            cell.alignment = wrap_align

    # 合理列宽
    widths = [10, 48, 22, 22, 22, 22, 14, 14, 12, 42, 10, 8]
    for col_idx, w in enumerate(widths, start=1):
        col_letter = openpyxl.utils.get_column_letter(col_idx)
        ws.column_dimensions[col_letter].width = w

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    wb.save(out_path)


def build_mock_exam(questions: list) -> list:
    """从 8 个章节中均衡抽取 40 题（100 分）：20 单选(2分) + 10 多选(4分) + 10 判断(2分)"""
    by_ch = {}
    for q in questions:
        by_ch.setdefault(q["chapterId"], []).append(q)

    singles, multiples, judges = [], [], []
    # 每章取 2~3 单选、1~2 多选、1~2 判断
    ch_ids = sorted(by_ch.keys())
    for idx, cid in enumerate(ch_ids):
        qs = by_ch[cid]
        s = [x for x in qs if x["type"] == "single"]
        m = [x for x in qs if x["type"] == "multiple"]
        j = [x for x in qs if x["type"] == "judge"]
        singles.extend(s[: (3 if idx < 4 else 2)])
        multiples.extend(m[: (2 if idx < 2 else 1)])
        judges.extend(j[: (2 if idx < 2 else 1)])

    exam = []
    for x in singles[:20]:
        item = dict(x)
        item["score"] = 2
        exam.append(item)
    for x in multiples[:10]:
        item = dict(x)
        item["score"] = 4
        exam.append(item)
    for x in judges[:10]:
        item = dict(x)
        item["score"] = 2
        exam.append(item)
    return exam


def main():
    with open("quiz-bank.json", "r", encoding="utf-8") as f:
        questions = json.load(f)

    errors = validate_bank(questions)
    if errors:
        raise SystemExit("校验失败:\n" + "\n".join(errors))

    full_path = "exports/长江雨课堂_全量客观题库_80题.xlsx"
    export_xlsx(questions, full_path)

    mock_exam = build_mock_exam(questions)
    total_score = sum(q["score"] for q in mock_exam)
    mock_path = "exports/长江雨课堂_期末模拟试卷_40题_100分.xlsx"
    export_xlsx(mock_exam, mock_path)

    print(f"校验通过！共 {len(questions)} 题")
    print(f"已生成全量题库: {full_path}")
    print(f"已生成模拟试卷: {mock_path} ({len(mock_exam)} 题, 总分 {total_score} 分)")


if __name__ == "__main__":
    main()
