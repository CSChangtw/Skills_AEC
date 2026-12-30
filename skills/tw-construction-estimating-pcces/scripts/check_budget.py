#!/usr/bin/env python3
"""公共工程預算書／標單檢核（算術、PCCES 編碼、一致性）。

用法：
  python check_budget.py 詳細價目表.csv [--analysis 單價分析.csv] [--rules 細目碼規則表.csv] [--out 檢核結果.csv]

詳細價目表欄位：項次,項目名稱,單位,數量,單價,複價,編碼
單價分析欄位　：母項編碼,工料名稱,單位,數量,單價,複價,編碼
規則表欄位　　：編碼,名稱,單位（由使用者自工程會 PCCES 網站下載後整理）
輸入可為 .csv（UTF-8）或 .xlsx（需 openpyxl，讀第一張工作表）。不連網。
"""
import argparse, csv, difflib, json, re, sys, unicodedata
from collections import defaultdict
from pathlib import Path

REF = Path(__file__).resolve().parent.parent / "references"
DET = ["項次", "項目名稱", "單位", "數量", "單價", "複價", "編碼"]
ANA = ["母項編碼", "工料名稱", "單位", "數量", "單價", "複價", "編碼"]
RUL = ["編碼", "名稱", "單位"]
# 碼長：工作項目 10；材料 M、雜項 W 為字首＋10；人力 L、機具 E 為字首＋12
LEN_RULE = {"": 10, "M": 11, "W": 11, "L": 13, "E": 13}


def norm(s):
    s = unicodedata.normalize("NFKC", str(s or "")).upper()
    s = s.replace("舖", "鋪").replace("畫設", "劃設").replace("臺", "台")
    return re.sub(r"[\s,，、。．.；;:：]", "", s)


def num(v, where):
    s = str(v if v is not None else "").replace(",", "").strip()
    if s in ("", "-"):
        return None
    try:
        return float(s)
    except ValueError:
        sys.exit(f"錯誤：{where} 無法解析為數字：{v!r}")


def load(path, cols):
    p = Path(path)
    if not p.exists():
        sys.exit(f"錯誤：找不到檔案 {p}")
    if p.suffix.lower() == ".xlsx":
        try:
            import openpyxl
        except ImportError:
            sys.exit("錯誤：讀取 .xlsx 需要 openpyxl，請改存為 UTF-8 CSV")
        it = openpyxl.load_workbook(p, data_only=True, read_only=True).worksheets[0].iter_rows(values_only=True)
        head = [str(h or "").strip() for h in next(it)]
        rows = [dict(zip(head, r)) for r in it if any(c not in (None, "") for c in r)]
    else:
        with open(p, encoding="utf-8-sig", newline="") as f:
            rd = csv.DictReader(f)
            head = [h.strip() for h in rd.fieldnames or []]
            rows = [r for r in rd if any(r.values())]
    miss = [c for c in cols if c not in head]
    if miss:
        sys.exit(f"錯誤：{p.name} 缺少欄位 {miss}；現有欄位 {head}")
    for i, r in enumerate(rows, 2):
        r["_row"] = i
        r["編碼"] = str(r["編碼"] or "").strip().upper()
        for c in ("數量", "單價", "複價"):
            if c in cols:
                r[c] = num(r[c], f"{p.name} 第 {i} 列「{c}」")
    return rows


def chapter(code):
    """回傳章碼；L、E 及格式不明者回傳空字串。"""
    m = re.match(r"^[MW]?(\d{5})", code)
    return m.group(1) if m else ""


def main():
    ap = argparse.ArgumentParser(description="公共工程預算書檢核")
    ap.add_argument("detail")
    ap.add_argument("--analysis")
    ap.add_argument("--rules")
    ap.add_argument("--out")
    ap.add_argument("--tol", type=float, default=1.0, help="算術容許差（元），預設 1")
    a = ap.parse_args()

    det = load(a.detail, DET)
    ana = load(a.analysis, ANA) if a.analysis else []
    chapters = {r["章碼"]: r["章名"] for r in csv.DictReader(open(REF / "chapters.csv", encoding="utf-8"))}
    kws = list(csv.DictReader(open(REF / "chapter_keywords.csv", encoding="utf-8")))
    out = []

    def add(level, kind, code, name, msg, amt=None, where=""):
        out.append(dict(等級=level, 類別=kind, 編碼=code, 名稱=name, 說明=msg, 金額=amt, 位置=where))

    items = [dict(src="明細", where=r["項次"], name=r["項目名稱"], unit=r["單位"], q=r["數量"], p=r["單價"], m=r["複價"], code=r["編碼"]) for r in det]
    items += [dict(src="分析", where=f"{r['母項編碼']}", name=r["工料名稱"], unit=r["單位"], q=r["數量"], p=r["單價"], m=r["複價"], code=r["編碼"]) for r in ana]

    # 1 算術
    for x in items:
        if None not in (x["q"], x["p"], x["m"]) and abs(x["q"] * x["p"] - x["m"]) > a.tol:
            add("錯誤", "算術", x["code"], x["name"], f"{x['q']:g}×{x['p']:g}={x['q']*x['p']:,.2f}，表列 {x['m']:,.2f}", x["m"], x["where"])

    # 2 單價分析閉合
    child = defaultdict(float)
    for r in ana:
        child[str(r["母項編碼"]).strip().upper()] += r["複價"] or 0
    price = {}
    for x in items:
        if x["p"] is not None:
            price.setdefault(x["code"], x["p"])
    for c, s in child.items():
        if c in price and abs(s - price[c]) > a.tol:
            add("錯誤", "分析不閉合", c, "", f"分析合計 {s:,.2f}，引用單價 {price[c]:,.2f}")

    # 以下以不重複編碼處理
    names, units, prices, first, total = defaultdict(dict), defaultdict(set), defaultdict(set), {}, defaultdict(float)
    for x in items:
        c = x["code"]
        if not c:
            add("提醒", "無編碼", "", x["name"], "未編碼，須人工確認是否為費用計算項", x["m"], x["where"])
            continue
        names[c].setdefault(norm(x["name"]), x["name"])
        units[c].add(norm(x["unit"]))
        if x["p"] is not None:
            prices[c].add(x["p"])
        first.setdefault(c, x)
        if x["src"] == "明細":
            total[c] += x["m"] or 0
    n_code = len(first)

    # 3 碼長與字首
    bad_len = 0
    for c, x in first.items():
        pre = c[0] if c[0].isalpha() else ""
        want = LEN_RULE.get(pre)
        if want is None:
            bad_len += 1
            add("錯誤", "字首", c, x["name"], f"字首 {pre} 非 M／W／L／E", total[c] or None, x["where"])
        elif len(c) != want:
            bad_len += 1
            add("錯誤", "碼長", c, x["name"], f"{len(c)} 碼，應為 {want} 碼", total[c] or None, x["where"])

    # 4 章碼
    n_wrong, wrong_amt = 0, 0.0
    for c, x in first.items():
        ch = chapter(c)
        if not ch or c[0] in "LE":
            continue
        if ch not in chapters:
            add("提醒", "章碼未列", c, x["name"], f"{ch} 不在內附共通性章名表，請以官方規則表確認", total[c] or None, x["where"])
        nm = norm(x["name"])
        for k in kws:
            if any(norm(w) in nm for w in k["關鍵詞"].split("|")) and not any(w and norm(w) in nm for w in (k["排除詞"] or "").split("|")):
                ok = k["建議章碼"].split("|")
                if ch not in ok:
                    n_wrong += 1
                    wrong_amt += total[c]
                    sug = "／".join(f"{o} {chapters.get(o, '')}" for o in ok[:3])
                    add("疑義", "章碼與名稱不符", c, x["name"], f"現用 {ch} {chapters.get(ch, '（未列）')}；候選 {sug}", total[c] or None, x["where"])
                break

    # 5 一致性
    for c, ns in names.items():
        if len(ns) > 1:
            add("錯誤", "同碼異名", c, "｜".join(ns.values()), "同一編碼對應不同名稱")
        if len(units[c]) > 1:
            add("錯誤", "同碼異單位", c, first[c]["name"], "、".join(sorted(units[c])))
        if len(prices[c]) > 1:
            add("疑義", "同碼異價", c, first[c]["name"], "單價 " + "、".join(f"{p:g}" for p in sorted(prices[c])))
    byname = defaultdict(set)
    for c, x in first.items():
        byname[(norm(x["name"]), norm(x["unit"]))].add(c)
    for (n, u), cs in byname.items():
        if len(cs) > 1:
            add("疑義", "同名異碼", "／".join(sorted(cs)), first[sorted(cs)[0]]["name"], "單價 " + "、".join(f"{c}={'/'.join(f'{p:g}' for p in sorted(prices[c]))}" for c in sorted(cs)))

    # 6 同一分項內名稱近似（可能重複編列）
    grp = defaultdict(list)
    for r in det:
        grp[str(r["項次"]).rsplit(".", 1)[0]].append(r)
    for g, rs in grp.items():
        for i, x in enumerate(rs):
            for y in rs[i + 1:]:
                nx, ny = norm(x["項目名稱"]), norm(y["項目名稱"])
                if norm(x["單位"]) != norm(y["單位"]) or min(len(nx), len(ny)) < 5:
                    continue
                if nx == ny:
                    add("疑義", "疑似重複編列", f"{x['編碼']}／{y['編碼']}", x["項目名稱"], f"{x['項次']}＝{x['複價'] or 0:,.0f} 與 {y['項次']}＝{y['複價'] or 0:,.0f}", y["複價"], g)

    # 7 單價分析覆蓋
    summ = {"明細列數": len(det), "明細合計": round(sum(r["複價"] or 0 for r in det), 2), "不重複編碼數": n_code,
            "碼長或字首不符": bad_len, "章碼與名稱不符": n_wrong, "章碼與名稱不符之明細金額": round(wrong_amt, 2)}
    if ana:
        cov = [r for r in det if r["編碼"] in child]
        summ["有單價分析之明細列數"] = len(cov)
        summ["有單價分析之金額比例"] = round(sum(r["複價"] or 0 for r in cov) / (summ["明細合計"] or 1), 4)

    # 8 官方規則表比對（定義見 references/pcces-coding-rules.md）
    if a.rules:
        rule = {r["編碼"]: (norm(r["名稱"]), norm(r["單位"])) for r in load(a.rules, RUL)}
        code_ok = {c for c in first if c in rule}
        full_ok = {c for c in code_ok if norm(first[c]["name"]) == rule[c][0] and norm(first[c]["unit"]) == rule[c][1]}
        for c in code_ok - full_ok:
            add("錯誤", "名稱或單位與規則表不符", c, first[c]["name"], f"規則表：{rule[c]}")
        for c in set(first) - code_ok:
            add("錯誤", "規則表無此編碼", c, first[c]["name"], "", total[c] or None)
        summ["編碼正確率"] = round(len(full_ok) / n_code, 4) if n_code else None
        summ["綱要編碼正確率"] = round(len(code_ok) / n_code, 4) if n_code else None
        summ["加權正確率（分母為明細合計）"] = round(sum(total[c] for c in full_ok) / (summ["明細合計"] or 1), 4)
    else:
        summ["編碼正確率"] = "未計算（未提供細目碼規則表）"

    cnt = defaultdict(int)
    for o in out:
        cnt[f"{o['等級']}-{o['類別']}"] += 1
    summ["檢出件數"] = dict(cnt)
    print(json.dumps(summ, ensure_ascii=False, indent=2))
    if a.out:
        with open(a.out, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, ["等級", "類別", "編碼", "名稱", "說明", "金額", "位置"])
            w.writeheader()
            w.writerows(out)
        print(f"已輸出 {len(out)} 筆：{a.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
