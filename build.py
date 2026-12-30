# -*- coding: utf-8 -*-
"""合并 bank/*.py 模块题库（或 --from-json），严格校验并打包为 100% 离线单文件 HTML。"""
import importlib.util
import json
import os
import re
import sys
from collections import Counter

DIR = os.path.dirname(os.path.abspath(__file__))
BANK_DIR = os.path.join(DIR, "bank")
Q_PATH = os.path.join(DIR, "questions.json")
TPL_PATH = os.path.join(DIR, "template.html")
OUT_PATH = os.path.join(DIR, "微机原理刷题.html")
PLACEHOLDER = "/*__QUESTIONS_DATA__*/"

MODULE_ORDER = [
    "ch01.py", "ch02.py", "ch03.py", "ch04.py",
    "ch05.py", "ch06.py", "ch07.py", "ch08.py",
    "exam2025.py",
]

REQUIRED_KEYS = {
    "id", "chapter", "chapter_name", "kp_id", "type",
    "tag", "stem", "options", "answer", "explanation", "source",
}
VALID_TYPES = {"single", "judge"}
VALID_TAGS = {"core", "trap", "exam2025"}
VALID_CHAPTERS = {f"ch0{i}" for i in range(1, 9)}


def load_from_bank():
    questions = []
    for fname in MODULE_ORDER:
        path = os.path.join(BANK_DIR, fname)
        if not os.path.exists(path):
            print(f"[ERROR] 缺少题库模块: {path}")
            sys.exit(1)
        spec = importlib.util.spec_from_file_location(fname[:-3], path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        if not hasattr(mod, "QUESTIONS") or not isinstance(mod.QUESTIONS, list):
            print(f"[ERROR] 模块 {fname} 必须导出 QUESTIONS 列表")
            sys.exit(1)
        questions.extend(mod.QUESTIONS)
    # 顺序练习按题号排列，2025 真题另按卷序排列。
    return sorted(questions, key=lambda q: (q["tag"]=="exam2025", q["id"]))


def main():
    from_json = "--from-json" in sys.argv
    if from_json:
        with open(Q_PATH, "r", encoding="utf-8") as f:
            questions = json.load(f)
    else:
        questions = load_from_bank()

    if not isinstance(questions, list) or not questions:
        print("[ERROR] 题库必须是非空 JSON 数组")
        sys.exit(1)

    seen_ids = set()
    seen_stems = {}
    errors = []
    by_ch_core = Counter()
    by_ch_total = Counter()
    by_tag = Counter()
    by_type = Counter()

    for i, q in enumerate(questions):
        if not isinstance(q, dict):
            errors.append(f"#{i}: 题目必须为对象")
            continue
        missing = REQUIRED_KEYS - set(q.keys())
        if missing:
            errors.append(f"#{i} ({q.get('id','?')}): 缺少字段 {sorted(missing)}")
            continue
        if any(not isinstance(q[k], str) or not q[k].strip()
               for k in REQUIRED_KEYS - {"options", "answer"}):
            errors.append(f"#{i}: 文本字段须为非空字符串")
            continue
        qid = q["id"]
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]*", qid) or qid in ("constructor", "prototype"):
            errors.append(f"#{i}: 非法 id {qid}")
        if not q["kp_id"].startswith(q["chapter"] + "-"):
            errors.append(f"{qid}: kp_id 与章节不匹配")
        if qid in seen_ids:
            errors.append(f"#{i}: 重复 id '{qid}'")
        seen_ids.add(qid)

        if q["chapter"] not in VALID_CHAPTERS:
            errors.append(f"{qid}: 非法 chapter '{q['chapter']}'")
        if q["type"] not in VALID_TYPES:
            errors.append(f"{qid}: 非法 type '{q['type']}'")
        if q["tag"] not in VALID_TAGS:
            errors.append(f"{qid}: 非法 tag '{q['tag']}'")

        stem_norm = " ".join(str(q["stem"]).split())
        if stem_norm in seen_stems:
            errors.append(f"{qid}: 与 {seen_stems[stem_norm]} 题干完全重复")
        else:
            seen_stems[stem_norm] = qid

        opts = q["options"]
        if not isinstance(opts, list):
            errors.append(f"{qid}: options 必须是数组")
            continue
        expected_len = 4 if q["type"] == "single" else 2
        if len(opts) != expected_len:
            errors.append(f"{qid}: type={q['type']} 需要 {expected_len} 个选项，实际 {len(opts)}")

        if any(not isinstance(v, str) or not v.strip() for v in opts):
            errors.append(f"{qid}: 选项须为非空字符串")
        elif len(set(v.strip() for v in opts)) != len(opts):
            errors.append(f"{qid}: 存在重复选项")
        if q["type"] == "judge" and opts != ["正确", "错误"]:
            errors.append(f"{qid}: 判断题必须依次为正确、错误")
        ans = q["answer"]
        if type(ans) is not int or not (0 <= ans < len(opts)):
            errors.append(f"{qid}: answer={ans} 越界 (0..{len(opts)-1})")

        if not str(q["source"]).strip():
            errors.append(f"{qid}: source 锚点不能为空")

        by_ch_total[q["chapter"]] += 1
        if q["tag"] != "exam2025":
            by_ch_core[q["chapter"]] += 1
        by_tag[q["tag"]] += 1
        by_type[q["type"]] += 1

    core_total = by_tag["core"] + by_tag["trap"]
    if core_total < 300:
        errors.append(f"日常题总量 {core_total} < 300")
    paper_ids = {q.get("id") for q in questions if isinstance(q, dict) and q.get("tag") == "exam2025"}
    if paper_ids != {f"E25-{n:02d}" for n in range(1,31)}:
        errors.append("2025 真题须保留 E25-01 到 E25-30")
    for ch in sorted(VALID_CHAPTERS):
        if by_ch_core[ch] < 24:
            errors.append(f"{ch} 日常题不足 24 道")

    if errors:
        print(f"[FAIL] 发现 {len(errors)} 个校验错误：")
        for e in errors:
            print("  -", e)
        sys.exit(1)

    with open(TPL_PATH, "r", encoding="utf-8") as f:
        tpl = f.read()
    if tpl.count(PLACEHOLDER) != 1:
        print(f"[ERROR] template.html 需要且仅允许一个占位符 {PLACEHOLDER}")
        sys.exit(1)

    payload = json.dumps(questions, ensure_ascii=False).replace("</", "<\\/")
    html = tpl.replace(PLACEHOLDER, payload, 1)

    if not from_json:
        with open(Q_PATH, "w", encoding="utf-8") as f:
            json.dump(questions, f, ensure_ascii=False, indent=2)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(html)

    print("=== 校验与打包成功 ===")
    print(f"总题数: {len(questions)}（精编 {core_total} + 2025真题 {by_tag['exam2025']}）| 输出: {OUT_PATH} ({len(html.encode('utf-8'))/1024:.1f} KB)")
    print("按标签统计:", dict(sorted(by_tag.items())))
    print("按题型统计:", dict(sorted(by_type.items())))
    print("按章节统计（精编 / 含2025真题）:")
    for ch in sorted(VALID_CHAPTERS):
        print(f"  {ch}: 精编 {by_ch_core[ch]:2d} 题  |  总计 {by_ch_total[ch]:2d} 题")


if __name__ == "__main__":
    main()
