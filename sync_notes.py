#!/usr/bin/env python3
"""
增量同步与题库维护脚本：
1. --scan  : 扫描 notes/ 目录，与 notes-manifest.json 对比，列出新增或修改的笔记文件及其主题摘要，并检查 quiz-bank.json 完整性与重复题。
2. --build : 校验 quiz-bank.json，重新生成 index.html（含最新统计与内嵌兜底数据）和 exports/*.xlsx，并更新 notes-manifest.json。
3. 默认同时执行 --scan 与 --build。
"""

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import unicodedata
from html.parser import HTMLParser

MANIFEST_PATH = "notes-manifest.json"
QUIZ_PATH = "quiz-bank.json"
NOTES_DIR = "notes"


class _TitleParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_tag = None
        self.title = ""
        self.headings = []
        self.buf = ""

    def handle_starttag(self, tag, attrs):
        if tag in ("title", "h1", "h2"):
            self.in_tag = tag
            self.buf = ""

    def handle_endtag(self, tag):
        if tag == self.in_tag:
            txt = " ".join(self.buf.split())
            if tag == "title" and not self.title:
                self.title = txt
            elif txt:
                self.headings.append(txt)
            self.in_tag = None

    def handle_data(self, data):
        if self.in_tag:
            self.buf += data


def file_sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def extract_meta(path: str) -> dict:
    ext = os.path.splitext(path)[1].lower()
    title = ""
    headings = []
    if ext in (".md", ".txt", ".html", ".htm"):
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
        if ext in (".html", ".htm"):
            p = _TitleParser()
            p.feed(content)
            title = p.title
            headings = p.headings[:5]
        else:
            hs = [l.strip() for l in content.splitlines() if l.strip().startswith("#")]
            headings = [h.lstrip("# ").strip() for h in hs[:5]]
            if headings:
                title = headings[0]
    return {
        "sha256": file_sha256(path),
        "size": os.path.getsize(path),
        "title": title[:80],
        "headings": headings,
    }


def scan_notes() -> tuple[dict, list, list]:
    old_manifest = {}
    if os.path.exists(MANIFEST_PATH):
        with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
            old_manifest = json.load(f)

    current = {}
    students = set()
    for root, _, files in os.walk(NOTES_DIR):
        for fn in sorted(files):
            path = os.path.join(root, fn).replace("\\", "/")
            parts = path.split("/")
            if len(parts) >= 2:
                students.add(parts[1])
            current[path] = extract_meta(path)

    added = [p for p in sorted(current) if p not in old_manifest]
    modified = [
        p for p in sorted(current)
        if p in old_manifest and current[p]["sha256"] != old_manifest[p]["sha256"]
    ]
    return {"students": len(students), "files": len(current), "manifest": current}, added, modified


def check_quiz_duplicates(questions: list) -> list:
    seen = {}
    dups = []
    for q in questions:
        norm = unicodedata.normalize("NFKC", q.get("stem", ""))
        norm = re.sub(r"[\s，。、；：？！,.;:?!\"'“”''（）()《》\-—]", "", norm).lower()
        fp = hashlib.md5(norm.encode("utf-8")).hexdigest()
        if fp in seen:
            dups.append((seen[fp], q.get("id")))
        else:
            seen[fp] = q.get("id")
    return dups


def main():
    parser = argparse.ArgumentParser(description="同步学生笔记并重建题库与雨课堂导出")
    parser.add_argument("--scan", action="store_true", help="仅扫描新增/变更笔记并检查题库")
    parser.add_argument("--build", action="store_true", help="重建 index.html、exports/*.xlsx 与 manifest")
    args = parser.parse_args()

    do_scan = args.scan or (not args.scan and not args.build)
    do_build = args.build or (not args.scan and not args.build)

    info, added, modified = scan_notes()
    if do_scan:
        print(f"当前 notes/ 共 {info['students']} 位同学、{info['files']} 份文件。")
        print(f"新增文件: {len(added)} 份 | 修改文件: {len(modified)} 份")
        for p in added[:20]:
            m = info["manifest"][p]
            print(f"  + [新增] {p} ({m['size']}B) | {m['title']}")
        if len(added) > 20:
            print(f"  ... 其余 {len(added) - 20} 份新增文件已省略")
        for p in modified[:20]:
            m = info["manifest"][p]
            print(f"  ~ [修改] {p} ({m['size']}B) | {m['title']}")

        with open(QUIZ_PATH, "r", encoding="utf-8") as f:
            qs = json.load(f)
        dups = check_quiz_duplicates(qs)
        if dups:
            print(f"警告：发现 {len(dups)} 组疑似重复题干: {dups}", file=sys.stderr)
        else:
            print(f"题库检查：{len(qs)} 道题目，无重复题干。")

    if do_build:
        with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
            json.dump(info["manifest"], f, ensure_ascii=False, indent=2)
        subprocess.run([sys.executable, "export_rain_classroom.py"], check=True)
        subprocess.run([sys.executable, "build_practice_html.py"], check=True)
        print("同步与构建完成！notes-manifest.json、index.html 与 exports/*.xlsx 已全部更新。")


if __name__ == "__main__":
    main()
