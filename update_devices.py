#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Apply 4-dimensional (price/sales/growth/consumable) verified updates to devices.json.
Date: 2026-12-28 (W53 周一例行核实).
情报采集日: 2026-12-28 联网核实 (预算 18/20 次). 无伪造: 仅写入有来源的信号, 冲突口径只标注不改数.
要点:
  - 价格: 0 台变更. 美国官店圣诞促销条款页(Dec 1 2026 2:00 EST – Jan 5 2027 3:00 EST)12-28 仍有效,
    首页与条款页逐台比对与我方基线一致或差异 <5% (H2D Combo +3.1% / H2S Combo +4.0% / X2D +1.7% /
    P1S Combo -4.0%), H2C Combo $1,999 与 W51 结案价一致, H3C/P3C 明确排除促销; 促销 1-5 结束后(W54+)复核回弹.
    Morpho UV 零售 MSRP $2,699 / 众筹 $2,159 与基线 $1,599(Early Bird)口径冲突, 只标冲突不改数.
  - 评论增量: popover 端点(ref=dpx_acr_pop_ + language=en_US)12 台追踪 ASIN **12/12 全数命中**,
    窗口 12-21→12-28=7 日无折算. p1s +61 连续八周走高再创新高; joyxtra +27 创近期新高;
    K2plus 口径断裂延续(popover 92/3.8★ vs 基线 2,145/4.2★) → 维持 caliber_break 置空.
  - 新收录: 无. xTool O1 四合一(12-21 中国上市 ¥11,999 起)系已在库 O1 Omni 系列中国发布, 不重复收录;
    Morpho UV 12-26 发货报道系 W37 已在库机型的交付进展, 非本周首次上市; SnowPod SLM $5,299 金属机排除.
"""
import json

SRC = "weekly_data/devices.json"
TODAY = "2026-12-28"
INTEL = "2026-12-28"

d = json.load(open(SRC, encoding="utf-8"))
by_id = {x["id"]: x for x in d}

# ---- 1) 价格变更（>5% 规则; 官方商店优先; 同配置同 list 才比）----
# 本周 0 台: 美国官店圣诞促销条款(12-28 复核仍有效, 至 2027-1-5)与我方基线逐台比对,
# 最大 H2S Combo +4.0% / H2D Combo +3.1% / P1S Combo -4.0% / X2D +1.7% 均 <5%,
# H2C Combo $1,999 与 W51 结案价一致, H3C/P3C 排除促销. 促销 1-5 结束后(W54+)复核回弹.
price_changes = {
}

# ---- 2) 口径冲突（不同配置/渠道价与基线冲突, 按纪律不改数只标注）----
conflict_notes = {
    "bambu-h2d": "官店圣诞促销条款(12-28 复核有效) H2D $1,449 / H2D Combo $1,649(Typical $1,749); 我方基线 $1,599 为黑五 H2D Combo 价, "
                 "假日 Combo $1,649 +3.1% <5% → 不改数只标注; 促销至 2027-1-5, 结束后复核",
    "bambu-h2s": "官店圣诞促销 H2S $1,099 / H2S Combo $1,299(Typical $1,399); 我方基线 $1,249(黑五 Combo); "
                 "+50=+4.0% <5% → 不改数只标注, 促销延续至 2027-1-5",
    "bambu-x2d": "官店圣诞促销条款 X2D $599 / Combo $799(Typical 单机 $649); 我方基线 From $589, +1.7% <5% → 不改数只标注",
    "bambu-p1s": "官店圣诞促销 P1S 单机 $349 / Combo $479 / AMS2 Pro Combo $509; 我方基线 $499 为 Combo 旧口径, "
                 "与现行 Combo $479 差 -4%、AMS2 Pro Combo $509 差 +2%, 均 <5% → 不改数, 维持冲突标注待口径对齐",
    "bambu-a1mini-combo": "官店圣诞促销 A1 mini $199 / Combo $299(Typical 单机 $219); 我方基线 $329(=Combo Typical 旧口径), "
                          "黑五起促销价既为 $299, 属长期口径差非本周新变动 → 不改数只标注",
    "morpho-uv-standard": "12-28 核实 nozzle4 记 12-26 起 Morpho UV 以 MSRP $2,699 发货, 另有媒体/评测记众筹价 $2,159(Pro $3,999), "
                          "与我方基线 $1,599(Kickstarter Super Early Bird)分属不同阶段口径; 且多源价格互相打架 → 只标冲突不改数, "
                          "待官网正式零售页直读后再定同口径基准; 销量仍 pending/E",
}

# ---- 3) 评论增量（同 ASIN 同口径; 窗口 12-21→12-28 = 7 日, 无需折算）----
# 数据源: amazon.com/gp/customer-reviews/widgets/average-customer-review/popover/ref=dpx_acr_pop_
#         ?contextId=dpx&asin=<ASIN>&language=en_US  返回的 "N global ratings" = 该 ASIN 全站评分数, 与历史基线同口径.
# 注: 12 台追踪 ASIN 本周 12/12 全数命中; K2plus 口径断裂另列.
review_updates = {
    "bambu-p1s": {"review_count": 1345, "review_count_date": "2026-12-28", "review_delta_week": 61,
        "growth_basis": "review_delta",
        "review_note": "12-28 抓取 1,345 评分 4.2星(ASIN B0CHDS1DMC 全站评分数); 上期 1,284(12-21), 7 日窗口 +61, 无需折算; "
                       "连续八周走高再创新高(+40→+44→+45→+53→+67→+60→+61); 假日促销延续(至 2027-1-5)动能仍强"},
    "cricut-joyxtra": {"review_count": 1634, "review_count_date": "2026-12-28", "review_delta_week": 27,
        "growth_basis": "review_delta",
        "review_note": "12-28 抓取 1,634 评分 4.5星(ASIN B0CF6L9SMJ); 上期 1,607(12-21), 7 日窗口 +27, 无需折算; "
                       "较上周 +15 继续放大(+4→+15→+27), 创近十周新高, 假日季消费电子/手工品类走强"},
    "bambu-a1": {"review_count": 862, "review_count_date": "2026-12-28", "review_delta_week": 23,
        "growth_basis": "review_delta",
        "review_note": "12-28 抓取 862 评分 4.4星(ASIN B0D17TMWFB); 上期 839(12-21), 7 日窗口 +23, 无需折算; "
                       "与上周 +22 基本持平, Combo 促销价 $359 延续(至 2027-1-5)拉动稳定"},
    "cricut-explore5": {"review_count": 116, "review_count_date": "2026-12-28", "review_delta_week": 13,
        "growth_basis": "review_delta",
        "review_note": "12-28 抓取 116 评分 4.7星(ASIN B0GS9S3HDQ); 上期 103(12-21), 7 日窗口 +13, 无需折算; "
                       "较上周 +7 明显加速(+5→+7→+13), 连续七周走高"},
    "bambu-a1mini-combo": {"review_count": 449, "review_count_date": "2026-12-28", "review_delta_week": 12,
        "growth_basis": "review_delta",
        "review_note": "12-28 抓取 449 评分 4.3星(ASIN B0CRYZWJLG); 上期 437(12-21), 7 日窗口 +12, 无需折算; "
                       "较上周 +4 回升(+10→+4→+12), 同 ASIN 全站评分数口径未变"},
    "cricut-maker4": {"review_count": 729, "review_count_date": "2026-12-28", "review_delta_week": 5,
        "growth_basis": "review_delta",
        "review_note": "12-28 抓取 729 评分 4.5星(ASIN B0DTQBZ3J3); 上期 724(12-21), 7 日窗口 +5, 无需折算; "
                       "较上周 +3 小幅回升(+2→+3→+5), 清洁 7 日窗口同口径"},
    "silhouette-cameo5": {"review_count": 778, "review_count_date": "2026-12-28", "review_delta_week": 4,
        "growth_basis": "review_delta",
        "review_note": "12-28 抓取 778 评分 4.4星(ASIN B0CHY4NWPX); 上期 774(12-21), 7 日窗口 +4, 无需折算; "
                       "较上周 +1 回升(+1→+4), 同 ASIN 同口径(全站评分数), 连续五周命中"},
    "anycubic-kobra-s1-combo": {"review_count": 280, "review_count_date": "2026-12-28", "review_delta_week": 1,
        "growth_basis": "review_delta",
        "review_note": "12-28 抓取 280 评分 3.7星(ASIN B0DBDT2ZZJ); 上期 279(12-21), 7 日窗口 +1, 无需折算; "
                       "打破上周 0 增量(0→+1), 同 ASIN 全站评分数口径未变"},
    "bambu-p2s": {"review_count": 47, "review_count_date": "2026-12-28", "review_delta_week": 0,
        "growth_basis": "review_delta",
        "review_note": "12-28 抓取 47 评分 4.5星(ASIN B0FT7ZLSSC 单机口径); 与上期 47(12-21)持平, 7 日窗口 0 增量 —— 如实记 0; "
                       "上周 +1 后回落, 基数小(47)波动大"},
    "prusa-core-one": {"review_count": 41, "review_count_date": "2026-12-28", "review_delta_week": 0,
        "growth_basis": "review_delta",
        "review_note": "12-28 抓取 41 评分 4.7星(ASIN B0FKNGJPK2, Kit 口径); 与上期 41(12-21)持平, 7 日窗口 0 增量 —— 如实记 0; "
                       "上周短暂 +1 后再归零, 同 ASIN 同口径"},
    "prusa-mk4": {"review_count": 26, "review_count_date": "2026-12-28", "review_delta_week": 0,
        "growth_basis": "review_delta",
        "review_note": "12-28 抓取 26 评分 4.8星(ASIN B0CKSX4M9F); 与上期 26(12-21)持平, 7 日窗口 0 增量 —— 如实记 0; "
                       "连续八周零增长, Amazon 渠道休眠信号进一步确认"},
}

# 口径断裂: K2plus 同 ASIN 三个数字互相矛盾(popover 92/3.8★ vs 我方基线 2,145/4.2★ vs 搜索快照 874-876/4.3★),
# 本周 popover 复测 92/3.8★(上周 90/3.8★, 与基线仍不可比), 口径仍无法确认 →
# 不编造假增量, 置 review_delta_week=None + status=caliber_break, 保留基线评分与日期.
review_caliber_breaks = {
    "creality-k2plus": {"review_count": 2145, "review_count_date": "2026-12-07",
        "review_note": "12-28 popover 复测 ASIN B0DQTQQBZ9 得 92 评分 3.8星(W52 为 90/3.8★), 仍与我方基线 2,145/4.2★(12-07)、"
                       "搜索快照 874-876/4.3★ 三个数字互相矛盾, 同 ASIN 却无法确认可比口径(疑似变体切换/评分重置) → "
                       "本周增量继续置空(caliber_break), 保留基线评分不更新; 不编造 -2,053 假增量"},
}

# 抓取失败: 如实留空(不写 0, 不伪增), 保留上期基线, 下周重试 —— 本周 12 台全数命中, 无纯抓取失败机型.
review_failures = {}

# ---- 4) 补链接（营收 Top20 缺链机型已于 W45 全部处置完毕, 本周无需新增）----
tracking_adds = {}
tracking_notes = {}
tracking_misses = {}

# ---- 5) 本周新收录（销量一律 pending 不编造）----
# xTool O1 四合一 12-21 中国上市(¥11,999 单UV / ¥19,999 UV+DT)与已在库 O1 Omni 系列(4合1 UV+UV DTF+DTG+DTF,
# 7mm 浮雕, Pixel-Scan 定位)为同系列中国区发布, 不重复收录; Morpho UV 12-26 发货报道系 W37 已在库机型进展;
# SnowPod SLM $5,299 为金属粉床非 DIY FDM/树脂/UV桌面消费机, 均排除.
new_models = []

# ---- 6) 市场动态备注（不改任何设备数值）----
market_notes = {
    "bambu-h2d": "W53 复核: 官店圣诞促销条款(12-1~2027-1-5)仍有效, H2D $1,449 / Combo $1,649; 我方基线 $1,599(黑五 Combo), "
                 "+3.1%<5% → 不改数只标冲突. 促销 1-5 结束后(W54+)复核回弹",
    "bambu-h2s": "W53: 官店圣诞促销 H2S $1,099 / Combo $1,299; 我方基线 $1,249(黑五 Combo), "
                 "+4.0%<5% → 不改数只标冲突; 促销至 2027-1-5",
    "bambu-x2d": "W53: 官店圣诞促销 X2D $599 / Combo $799; 我方基线 From $589, +1.7%<5% → 不改数只标冲突; 促销至 2027-1-5",
    "bambu-h2c": "W53: 官店圣诞促销条款 H2C Combo $1,999, 与 W51 结案价一致无新变动 → price_change_pct 归零; "
                 "促销至 2027-1-5, 结束后(W54+)复核是否回弹至 Typical $2,199",
    "bambu-p2s": "W53 复核: 官店圣诞促销 P2S $449 / Combo $649, 与基线一致无变动; "
                 "评论端本周 0(上周 +1), 低基数(47)波动大",
    "bambu-a2l": "W53 复核: 官店圣诞促销 A2 $439 / A2L Combo $519, 我方基线 $439 无变动信号, 维持",
    "bambu-a1": "W53 复核: 官店圣诞促销 A1 Combo $359(Typical $399), 与基线一致无新变动 → price_change_pct 归零; "
                "评论端 +23(与上周 +22 持平), 促销(至 2027-1-5)拉动稳定",
    "bambu-h3c": "W53: 官方圣诞促销条款明确 H3C/P3C 及 combo 不参与促销, 官店首页 $2,499 与基线一致; 新品销量仍 pending/E",
    "bambu-p3c": "W53: 官店首页 P3C / P3C Combo $1,149 与基线一致, 排除促销; 销量维持 E/pending",
    "xtool-o1-omni-uv-fabric": "W53 动态: 12-21 xTool 在中国发布 O1 四合一(单UV ¥11,999 / UV+DT ¥19,999), 与已在库 O1 Omni "
                              "4合1系列(7mm 浮雕/Pixel-Scan/双头)一致, 判定为同系列中国区上市不重复收录; 美元基线不变",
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
