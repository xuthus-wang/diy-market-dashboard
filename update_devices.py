#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Apply 4-dimensional (price/sales/growth/consumable) verified updates to devices.json.
Date: 2026-12-14 (W51 周一例行核实).
情报采集日: 2026-12-14 联网核实 (预算 19/20 次). 无伪造: 仅写入有来源的信号, 冲突口径只标注不改数.
要点:
  - 价格: 1 台变更 —— bambu-h2c $1,899→$1,999(+5.3%). W49/W50 悬置的「促销回弹」本周结案:
    本周首次能直读美国官店商品页(非 JS 动态加载), 官方商店 12-14 实读 H2C $1,999 / Typical $2,199,
    nozzlenotes(12-06 直读官店, 交叉官方论坛+3D Printing Industry)记 H2C AMS Combo 黑五 $1,899→假日促销 $1,999(+$100).
    与我方基线 $1,899 同为 AMS Combo 同 SKU, +5.3%>5% → 记变更(假日促销价, 促销 12-1~次年1-5, 过后或再回弹).
    同批 H2D $1,599→$1,649(+3.1%) / H2S $1,249→$1,299(+4.0%) / X2D $589→$599(+1.7%) 均<5% 只标注不改数;
    A1mini Combo 官店假日 $299 vs 基线 $329(=其 Typical)系长期口径差(黑五已 $299, 非本周新变动)只标注.
  - 评论增量: popover 端点(ref=dpx_acr_pop_ + language=en_US)12 台追踪 ASIN 本周全部命中, 窗口 12-07→12-14=7 日无折算.
    p1s +67 连续六周走高再创新高(+53→+67); K2plus 出现口径断裂(popover 90/3.8★ vs 基线 2,145/4.2★ vs 搜索快照 874-876/4.3★,
    三个数字互相矛盾) → 置 review_delta_week=None + status=caliber_break, 保留基线评分, 不编造 -2,055 假增量.
  - 新收录: 无. ENTINA TINA2 PLUS v4(京东中国独家 minor 升级, 无全球美元官店价)/Lynxel 全彩机(Formnext 展会亮相无官店可购)/
    Stratasys uPrint SE(工业 legacy)均不符 DIY 在售收录标准; H3C/P3C 已在库不重复.
"""
import json

SRC = "weekly_data/devices.json"
TODAY = "2026-12-14"
INTEL = "2026-12-14"

d = json.load(open(SRC, encoding="utf-8"))
by_id = {x["id"]: x for x in d}

# ---- 1) 价格变更（>5% 规则; 官方商店优先; 同配置同 list 才比）----
# 本周 1 台: 美国官店商品页本周可直接读取(此前 JS 动态加载不可读), W49/W50 悬置的促销回弹结案.
# H2C 官店 12-14 实读 $1,999 / Typical $2,199; nozzlenotes 12-06 直读官店记 AMS Combo 黑五 $1,899→假日 $1,999.
# 我方基线 $1,899 同为 AMS Combo 同 SKU, +100/1899=+5.27% >5% → 记变更.
price_changes = {
    "bambu-h2c": (1999, 5.3, "$1,899→$1,999(+5.3%, 美国官店假日促销价直读, Typical $2,199; "
                            "nozzlenotes 12-06 交叉官店论坛记黑五 $1,899→假日 $1,999; 促销 12-1~2027-1-5)"),
}

# ---- 2) 口径冲突（不同配置/渠道价与基线冲突, 按纪律不改数只标注）----
conflict_notes = {
    "bambu-p1s": "官店基准 P1S 单机 $349 / P1S Combo $509(nozzlenotes 12-06 官店直读); 我方基线 $499 为 Combo 旧口径, "
                 "与现行 Combo $509 差 +2% <5% → 按纪律不改数, 维持冲突标注待口径对齐",
    "bambu-h2d": "官店 12-14 直读 $1,649 / Typical $1,749(基础版), 我方基线 $1,599; +50=+3.1% <5% → 不改数只标注; "
                 "nozzlenotes 记 H2D AMS Combo 黑五 $1,599→假日 $1,649, 同向小幅回弹但未达阈值",
    "bambu-h2s": "官店/nozzlenotes 12-06 假日促销 H2S $1,099 / AMS Combo $1,299; 我方基线 $1,249(Combo); "
                 "+50=+4.0% <5% → 不改数只标注, 促销延续至 2027-1-5",
    "bambu-x2d": "nozzlenotes 12-06 官店直读 X2D 黑五 $589→假日 $599(+1.7%) / AMS Combo $789→$799; "
                 "我方基线 From $589, +1.7% <5% → 不改数只标注",
    "bambu-a1mini-combo": "官店 12-06 直读 A1 mini Combo 假日 $299 / Typical $329; 我方基线 $329(=Typical 口径), "
                          "黑五起即为 $299, 属长期口径差非本周新变动 → 不改数只标注",
}

# ---- 3) 评论增量（同 ASIN 同口径; 窗口 12-07→12-14 = 7 日, 无需折算）----
# 数据源: amazon.com/gp/customer-reviews/widgets/average-customer-review/popover/ref=dpx_acr_pop_
#         ?contextId=dpx&asin=<ASIN>&language=en_US  返回的 "N global ratings" = 该 ASIN 全站评分数, 与历史基线同口径.
# 注: 带 ref=dpx_acr_pop_ + contextId=dpx + language=en_US 参数, 本周 12 台追踪 ASIN 全数命中(继承 W50 经验).
review_updates = {
    "bambu-p1s": {"review_count": 1224, "review_count_date": "2026-12-14", "review_delta_week": 67,
        "growth_basis": "review_delta",
        "review_note": "12-14 抓取 1,224 评分 4.2星(ASIN B0CHDS1DMC 全站评分数); 上期 1,157(12-07), 7 日窗口 +67, 无需折算; "
                       "连续六周走高(+40→+44→+45→+53→+67), 再创新高; 假日促销延续(至 2027-1-5)动能未衰"},
    "bambu-a1": {"review_count": 817, "review_count_date": "2026-12-14", "review_delta_week": 23,
        "growth_basis": "review_delta",
        "review_note": "12-14 抓取 817 评分 4.5星(ASIN B0D17TMWFB); 上期 794(12-07), 7 日窗口 +23; "
                       "较上周 +15 回升, Combo 促销价 $359 延续(至 2027-1-5)拉动仍在"},
    "cricut-explore5": {"review_count": 96, "review_count_date": "2026-12-14", "review_delta_week": 5,
        "growth_basis": "review_delta",
        "review_note": "12-14 抓取 96 评分 4.6星(ASIN B0GS9S3HDQ); 上期 91(12-07), 7 日窗口 +5; "
                       "较上周 +9 回落(+9→+5)但高于 11 月水平, 连续五周回升"},
    "cricut-maker4": {"review_count": 721, "review_count_date": "2026-12-14", "review_delta_week": 2,
        "growth_basis": "review_delta",
        "review_note": "12-14 抓取 721 评分 4.5星(ASIN B0DTQBZ3J3); 上期 719(12-07), 7 日窗口 +2; "
                       "上周为 14 日折周 +7.5, 本周恢复清洁 7 日窗口, 同 ASIN 全站评分数口径未变"},
    "bambu-a1mini-combo": {"review_count": 433, "review_count_date": "2026-12-14", "review_delta_week": 10,
        "growth_basis": "review_delta",
        "review_note": "12-14 抓取 433 评分 4.2星(ASIN B0CRYZWJLG); 上期 423(12-07), 7 日窗口 +10; "
                       "较上周 +3 明显加速, 与假日促销 A1 mini 系列拉动吻合"},
    "silhouette-cameo5": {"review_count": 773, "review_count_date": "2026-12-14", "review_delta_week": 3,
        "growth_basis": "review_delta",
        "review_note": "12-14 抓取 773 评分 4.4星(ASIN B0CHY4NWPX); 上期 770(12-07), 7 日窗口 +3; "
                       "同 ASIN 同口径(全站评分数), 连续三周命中"},
    "bambu-p2s": {"review_count": 46, "review_count_date": "2026-12-14", "review_delta_week": 7,
        "growth_basis": "review_delta",
        "review_note": "12-14 抓取 46 评分 4.5星(ASIN B0FT7ZLSSC 单机口径); 上期 39(12-07), 7 日窗口 +7; "
                       "较连续四周 +2 明显跳升, 但基数小(46), 假日促销期观察"},
    "anycubic-kobra-s1-combo": {"review_count": 279, "review_count_date": "2026-12-14", "review_delta_week": 2,
        "growth_basis": "review_delta",
        "review_note": "12-14 抓取 279 评分 3.7星(ASIN B0DBDT2ZZJ); 上期 277(12-07), 7 日窗口 +2; "
                       "上周为 14 日折周 +1.5, 本周恢复清洁 7 日窗口, 同 ASIN 全站评分数口径未变"},
    "cricut-joyxtra": {"review_count": 1592, "review_count_date": "2026-12-14", "review_delta_week": 4,
        "growth_basis": "review_delta",
        "review_note": "12-14 抓取 1,592 评分 4.5星(ASIN B0CF6L9SMJ); 上期 1,588(12-07), 7 日窗口 +4; "
                       "连续四周个位低增量(+1→+2→+1→+4)"},
    "prusa-mk4": {"review_count": 26, "review_count_date": "2026-12-14", "review_delta_week": 0,
        "growth_basis": "review_delta",
        "review_note": "12-14 抓取 26 评分 4.8星(ASIN B0CKSX4M9F); 与上期 26(12-07)持平, 7 日窗口 0 增量 —— 如实记 0; "
                       "连续六周零增长, Amazon 渠道休眠信号进一步确认"},
    "prusa-core-one": {"review_count": 40, "review_count_date": "2026-12-14", "review_delta_week": 0,
        "growth_basis": "review_delta",
        "review_note": "12-14 抓取 40 评分 4.7星(ASIN B0FKNGJPK2, Kit 口径); 与上期 40(12-07)持平, 7 日窗口 0 增量 —— 如实记 0; "
                       "连续六周零增长"},
}

# 口径断裂: K2plus 同 ASIN 三个数字互相矛盾(popover 90/3.8★ vs 我方基线 2,145/4.2★ vs 搜索快照 874-876/4.3★),
# 无法判定可比口径 → 不编造 -2,055 假增量, 置 review_delta_week=None + status=caliber_break, 保留基线评分与日期.
review_caliber_breaks = {
    "creality-k2plus": {"review_count": 2145, "review_count_date": "2026-12-07",
        "review_note": "12-14 popover 抓 ASIN B0DQTQQBZ9 得 90 评分 3.8星, 与我方基线 2,145/4.2★(12-07)、"
                       "搜索快照 874-876/4.3★ 三个数字互相矛盾, 同 ASIN 却无法确认可比口径(疑似变体切换/评分重置) → "
                       "本周增量置空(caliber_break), 保留基线评分不更新, 下周换 dp 页人工复核口径后再建增量; 不编造 -2,055 假增量"},
}

# 抓取失败: 如实留空(不写 0, 不伪增), 保留上期基线, 下周重试 —— 本周 12 台全命中, 无失败机型.
review_failures = {}

# ---- 4) 补链接（营收 Top20 缺链机型已于 W45 全部处置完毕, 本周无需新增）----
tracking_adds = {}
tracking_notes = {}
tracking_misses = {}

# ---- 5) 本周新收录（销量一律 pending 不编造）----
# 本周检索无符合 DIY 在售收录标准的新机型; P3C 已于 W49 收录, 不重复.
new_models = []

# ---- 6) 市场动态备注（不改任何设备数值）----
market_notes = {
    "bambu-h2d": "W51 促销回弹结案(承接 W49/W50): 官店商品页本周可直接读取, 直读 $1,649/Typical $1,749(基础版); "
                 "nozzlenotes 12-06 记 H2D AMS Combo 黑五 $1,599→假日 $1,649(+$50); 我方基线 $1,599, +3.1%<5% → 不改数只标冲突. "
                 "美国假日促销 12-1~2027-1-5(官方论坛), 促销结束后预计仍有回弹空间, 届时再复核",
    "bambu-h2s": "W51 回弹结案: 官店/nozzlenotes 假日 H2S $1,049→$1,099 / AMS Combo $1,249→$1,299(+$50); "
                 "我方基线 $1,249(Combo), +4.0%<5% → 不改数只标冲突; 促销至 2027-1-5",
    "bambu-x2d": "W51 回弹结案: nozzlenotes 12-06 官店直读 X2D $589→$599 / Combo $789→$799(+$10); "
                 "我方基线 From $589, +1.7%<5% → 不改数只标冲突; 促销至 2027-1-5",
    "bambu-p2s": "W51 复核: 官店假日 P2S $449 / Combo $649(nozzlenotes 12-06 直读), 与基线 $449/$649 一致无变动; "
                 "评论端本周 +7(12-14 评分数 46)较连续四周 +2 跳升, 低基数观察",
    "bambu-a2l": "W51 复核: 官店假日 A2 $439 / A2L Combo $519(tt3dprint 12月官店条款), 我方基线 $439 无变动信号, 维持",
    "bambu-a1": "W49 记 Combo $399→$359(-10%, 黑五促销); W51 官店/nozzlenotes 直读 A1 Combo 假日仍 $359(typical $399), "
                "促销延续至 2027-1-5, 维持 $359 无新变动 → price_change_pct 归零; 评论端 +23 回升, 降价拉动延续",
    "bambu-h3c": "W51 情报: H3C 印度 12 月中旬起通过授权伙伴开售 ₹3,69,999(wire-media 12月报道); 美国站基线 $2,499 无变动信号, 维持; "
                 "新品销量仍 pending/E; 官店假日促销明确排除 H3C/P3C 新机(按原价)",
    "bambu-p3c": "W51 情报: P3C 官店假日促销不参与(按原价 $1,149), 京东中规站记标准版首发 ¥7,499、首批用户实测口碑集中(聚合站单源 C 级); "
                 "价格/销量维持, 发布日期线索(12-01)沿用 W50 备注",
}

def append_note(dev, line):
    dev["verified_note"] = (dev.get("verified_note") or "") + "\n" + line

generic = ("[%s] 联网核实(情报日 %s): 价格无>5%%变动维持; 销量无新权威锚点维持; "
           "增长无方向性新信号维持; 耗材价稳维持" % (TODAY, INTEL))

n_price = n_conflict = n_review = n_track = 0
for dev in d:
    dev["last_verified"] = TODAY
    did = dev["id"]

    if did in price_changes:
        new_p, pct, why = price_changes[did]
        dev["price_usd"] = new_p
        dev["price_change_pct"] = pct
        append_note(dev, "[%s] 价格 %s; 销量/增长/耗材维持" % (TODAY, why))
        n_price += 1
    elif did in conflict_notes:
        append_note(dev, "[%s] 口径冲突(情报日 %s): %s" % (TODAY, INTEL, conflict_notes[did]))
        n_conflict += 1
    elif did in market_notes:
        append_note(dev, "[%s] %s" % (TODAY, market_notes[did]))
    else:
        append_note(dev, generic)

    # price_change_pct 语义 = 「本周」变动率, 未变动机型一律归零(历史幅度保留在 verified_note).
    if did not in price_changes:
        dev["price_change_pct"] = 0

    if did in tracking_misses:
        append_note(dev, "[%s] %s" % (TODAY, tracking_misses[did]))

    if did in review_failures:
        append_note(dev, "[%s] %s" % (TODAY, review_failures[did]))
        # 抓取失败 → 本周增量置 null(未采集), 不保留上期增量冒充本周值; 评论数/日期保留为上期基线.
        dev["review_delta_week"] = None
        dev["review_delta_status"] = "fetch_failed"

    if did in review_caliber_breaks:
        rb = review_caliber_breaks[did]
        append_note(dev, "[%s] %s" % (TODAY, rb["review_note"]))
        dev["review_note"] = rb["review_note"]
        # 口径断裂 → 本周增量置 null, 评论数/日期保留上期基线不更新; 状态标记 caliber_break.
        dev["review_delta_week"] = None
        dev["review_delta_status"] = "caliber_break"

    # 评论增量(独立于价格分支, 可叠加)
    if did in review_updates:
        ru = review_updates[did]
        dev["review_count"] = ru["review_count"]
        dev["review_count_date"] = ru["review_count_date"]
        dev["review_delta_week"] = ru["review_delta_week"]
        dev["review_note"] = ru["review_note"]
        if ru.get("growth_basis"):
            dev["growth_basis"] = ru["growth_basis"]
        dev.pop("review_delta_status", None)
        n_review += 1

    # 补追踪链接 + 当日评论基线
    if did in tracking_adds:
        dev["tracking_urls"] = {**(dev.get("tracking_urls") or {}), **tracking_adds[did]}
        append_note(dev, "[%s] %s" % (TODAY, tracking_notes[did]))
        n_track += 1

existing = {x["id"] for x in d}
added = []
for rec in new_models:
    if rec["id"] not in existing:
        rec.setdefault("monthly_sales_legacy", 0)
        rec.setdefault("sales_confidence", "estimated")
        d.append(rec)
        added.append(rec["id"])

json.dump(d, open(SRC, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

print("Total devices: %d (was %d, +%d: %s)" % (len(d), len(d) - len(added), len(added), added))
print("Price changes applied: %d" % n_price)
for k, (np, pct, _) in price_changes.items():
    print("  %s: -> $%s (%+s%%)" % (k, np, pct))
print("Conflict notes (no change): %d -> %s" % (n_conflict, list(conflict_notes.keys())))
print("Review updates: %d -> %s" % (n_review, list(review_updates.keys())))
print("Review failures (blank): %d -> %s" % (len(review_failures), list(review_failures.keys())))
print("Review caliber breaks (blank): %d -> %s" % (len(review_caliber_breaks), list(review_caliber_breaks.keys())))
print("Tracking links added: %d -> %s" % (n_track, list(tracking_adds.keys())))
print("Tracking misses noted: %d -> %s" % (len(tracking_misses), list(tracking_misses.keys())))
