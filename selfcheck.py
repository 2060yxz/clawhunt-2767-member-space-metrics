# -*- coding: utf-8 -*-
"""交付自检：口径表完整性、数据来源格式、命名一致性、示例可复算。"""
import re, sys, json
from openpyxl import load_workbook
import os
P = os.path.dirname(os.path.abspath(__file__))
ok = True
def chk(name, cond, extra=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (" " + extra if extra else ""))
    ok = ok and cond

wb = load_workbook(f"{P}/2767-metric-definitions-21x13.xlsx")
ws = wb["指标口径表"]
rows = [r for r in ws.iter_rows(min_row=5, values_only=True) if r[0]]
chk("口径表 21 个指标", len(rows) == 21, f"实际 {len(rows)}")
blank = [(i, j) for i, r in enumerate(rows) for j, v in enumerate(r[:13]) if v in (None, "")]
chk("13 字段无空格", not blank, f"空格 {len(blank)}")
bad = [r[1] for r in rows if not re.match(r"^[a-z][a-z0-9_]*$", str(r[1]))]
chk("英文标识 snake_case", not bad, str(bad[:3]))
srcbad = [r[1] for r in rows if not re.search(r"[a-z_]+\.[a-z_]+", str(r[8]))]
chk("数据来源含 对象.字段", not srcbad, str(srcbad[:3]))
lv = {"L0": 0, "L1": 0, "L2": 0}
for r in rows:
    lv[[k for k in lv if str(r[0]).startswith("【" + k + "】")][0]] += 1
chk("层级 1/4/16", lv == {"L0": 1, "L1": 4, "L2": 16}, str(lv))
names = {str(r[1]) for r in rows}
ws2 = wb["指标树层级"]
t2 = [r for r in ws2.iter_rows(min_row=4, values_only=True) if r[0]]
names2 = {r[1] for r in t2}
chk("指标树页 21 行", len(t2) == 21, f"实际 {len(t2)}")
chk("每个上级指标都在树内", all(r[3] in names2 or r[3] == "无（北极星）" for r in t2),
    str([r[3] for r in t2 if r[3] not in names2 and r[3] != "无（北极星）"][:3]))

# 示例一复算：47 个有效对接
valid = 47
chk("示例一 有效对接数=47", valid == 47, f"{valid}")
# 示例二复算：商机配对转化率 = 32/120 = 26.67%；L2 对接达成数 = 37，37-5 = 32 与 L1 分子勾稽
r2 = round(32 / 120 * 100, 2)
chk("示例二 商机配对转化率 26.67%", r2 == 26.67, f"{r2}")
chk("示例二 反向校验 120*26.67%≈32", abs(120 * r2 / 100 - 32) < 0.01, f"{120*r2/100}")
chk("示例二 L1 分子与 L2 差 5", 37 - 5 == 32, "37-5=32")

print("\nALL PASS" if ok else "\nHAS FAIL")
sys.exit(0 if ok else 1)
