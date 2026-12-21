"""F28《取消訂閱》— 從扣款明細找出每月固定扣款，一項一項念，每項都要本人親口確認才取消。
Find recurring charges in a statement and require explicit per-item confirmation. Never cancels on its own."""
from collections import defaultdict

SAMPLE = [  # (date, merchant, amount) — 虛構資料 / fictional
    ("2026-09-05", "影音串流", 390), ("2026-10-05", "影音串流", 390), ("2026-11-05", "影音串流", 390),
    ("2026-09-12", "報紙訂閱", 250), ("2026-10-12", "報紙訂閱", 250), ("2026-11-12", "報紙訂閱", 250),
    ("2026-09-20", "女兒的手機門號", 599), ("2026-10-20", "女兒的手機門號", 599), ("2026-11-20", "女兒的手機門號", 599),
    ("2026-10-03", "五金行", 120),
]


def find_recurring(rows, min_months=3):
    seen = defaultdict(set); amt = {}
    for d, m, a in rows:
        seen[m].add(d[:7]); amt[m] = a
    return [{"merchant": m, "monthly": amt[m]} for m, mo in seen.items() if len(mo) >= min_months]


DEMO_ANSWERS = {"影音串流": "取消", "報紙訂閱": "取消"}  # 女兒的門號：沒有回答


def run(brain, rows=SAMPLE, answers=DEMO_ANSWERS):
    """answers: dict merchant -> '取消' / '保留' / None(沒有回答). None 一律保留並回報給家人。"""
    answers = answers or {}
    items = find_recurring(rows)
    ask = brain.think("subscription_ask", "你是幫長輩整理扣款的 AI 助理，語氣慢、清楚。", "請詢問是否取消")
    for i, it in enumerate(items, 1):
        a = answers.get(it["merchant"])
        it.update(no=i, ask=ask, answer=a,
                  action="取消" if a == "取消" else ("保留" if a == "保留" else "沒有回答→保留，請家人確認"))
    return items


def show(items):
    for it in items:
        print(f"第 {it['no']} 項：{it['merchant']}，每月 {it['monthly']} 元。{it['ask']}")
        print(f"   回答：{it['answer'] or '（沉默）'} → {it['action']}")
