#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Apply 4-dimensional (price/sales/growth/consumable) verified updates to devices.json.
Date: 2026-12-07 (W50 周一例行核实).
情报采集日: 2026-12-07 联网核实 (预算 20/20 次). 无伪造: 仅写入有来源的信号, 冲突口径只标注不改数.
要点:
  - 价格: 0 台变更. W49 预告「促销 12-1 结束后 W50 复核回弹」——本周核实发现促销并未结束:
    泰国授权经销商 End Year Sale 明示延续至 12-25 (Bambu H2C/H2D/H2S 全系 -11~12%);
    官店商品页价格 JS 动态加载 WebFetch 不可读, zh 官方 compare/series 两页价互相打架
    (H2D $1,549 vs $1,729 / H2S $1,099 / H2C $2,199), 与基线不同口径无法确认回弹.
    按「无证据不改数 + 冲突只标注」纪律, 全部维持基线价, 回弹复核再推迟到促销真正结束后.
    a1 Combo W49 记 $359(-10%), 本周促销延续维持 $359, price_change_pct 归零(本周无新变动).
  - 评论增量: popover 端点(ref=dpx_acr_pop_ + language=en_US)12 台追踪 ASIN 本周全部命中——
    maker4/kobra-s1-combo 连续两周失败后本周首次命中, core-one 首次直抓被墙后加 ref 参数重试成功.
    窗口多为 11-30→12-07 = 7 日无需折算; maker4/kobra-s1 基线停在 11-23(上周失败), 14 日窗口折周.
  - 新收录: 无. 本周检索到的 Markforged FX10(工业金属 FFF)/Co Print Quadro(Kickstarter 预售未发货)/
    Bambu S1(3D 扫描仪非打印机)均不符合 DIY 在售收录标准; Prusa CORE One+ INDX 为已收录 core-one 的变体、
    仅见新加坡站 SGD 价口径不同, 不重复收录. P3C(上周收录)本周补发布日期线索至 verified_note.
"""
import json

SRC = "weekly_data/devices.json"
TODAY = "2026-12-07"
INTEL = "2026-12-07"

d = json.load(open(SRC, encoding="utf-8"))
by_id = {x["id"]: x for x in d}

# ---- 1) 价格变更（>5% 规则; 官方商店优先; 同配置同 list 才比）----
# 本周 0 台: W49 预告的促销回弹前提不成立(促销延续至 12-25), 官店价不可读/口径打架, 维持基线.
price_changes = {}

# ---- 2) 口径冲突（不同配置/渠道价与基线冲突, 按纪律不改数只标注）----
conflict_notes = {
    "bambu-p1s": "官店价本周不可读(商品页 JS 动态加载), 沿用 W49 冲突标注: 首页 'P1S Combo' $509 / Typical $579 "
                 "vs 基线 $499(Combo)差 +2% <5% → 按纪律不改数; 基线 $499 与官店现行 Combo 口径长期差 $10, 维持冲突标注待口径对齐",
}

# ---- 3) 评论增量（同 ASIN 同口径; 多数窗口 11-30→12-07 = 7 日, 无需折算）----
# 数据源: amazon.com/gp/customer-reviews/widgets/average-customer-review/popover/ref=dpx_acr_pop_
#         ?contextId=dpx&asin=<ASIN>&language=en_US  返回的 "N global ratings" = 该 ASIN 全站评分数, 与历史基线同口径.
# 注: 直接不带 ref 的端点本周部分触发 'Continue shopping' 机器人墙, 加 ref=dpx_acr_pop_ + contextId=dpx 后全数命中.
review_updates = {
    "bambu-p1s": {"review_count": 1157, "review_count_date": "2026-12-07", "review_delta_week": 53,
        "growth_basis": "review_delta",
        "review_note": "12-07 抓取 1,157 评分 4.2星(ASIN B0CHDS1DMC 全站评分数); 上期基线 1,104(11-30), 7 日窗口 +53, 无需折算; "
                       "连续五周走高(+40→+44→+45→+53), 再创新高; 黑五后促销延续(至 12-25)动能未衰"},
    "bambu-a1": {"review_count": 794, "review_count_date": "2026-12-07", "review_delta_week": 15,
        "growth_basis": "review_delta",
        "review_note": "12-07 抓取 794 评分 4.5星(ASIN B0D17TMWFB); 上期 779(11-30), 7 日窗口 +15; "
                       "较上周 +18 略回落但仍处高位, Combo 促销价 $359 延续(至 12-25)拉动仍在"},
    "cricut-explore5": {"review_count": 91, "review_count_date": "2026-12-07", "review_delta_week": 9,
        "growth_basis": "review_delta",
        "review_note": "12-07 抓取 91 评分 4.6星(ASIN B0GS9S3HDQ); 上期 82(11-30), 7 日窗口 +9; "
                       "较上周 +4 明显加速(+3→+4→+9), 连续四周回升"},
    "cricut-maker4": {"review_count": 719, "review_count_date": "2026-12-07", "review_delta_week": 7.5,
        "growth_basis": "review_delta",
        "review_note": "12-07 抓取 719 评分 4.5星(ASIN B0DTQBZ3J3); 基线 704 停在 11-23(上周抓取失败), "
                       "本窗口 14 日 → +15 折周 +7.5; 连续两周失败后本周首次命中, 基线口径未变(同 ASIN 全站评分数)"},
    "bambu-a1mini-combo": {"review_count": 423, "review_count_date": "2026-12-07", "review_delta_week": 3,
        "growth_basis": "review_delta",
        "review_note": "12-07 抓取 423 评分 4.2星(ASIN B0CRYZWJLG); 上期 420(11-30), 7 日窗口 +3; 与上周 +4 基本持平"},
    "silhouette-cameo5": {"review_count": 770, "review_count_date": "2026-12-07", "review_delta_week": 2,
        "growth_basis": "review_delta",
        "review_note": "12-07 抓取 770 评分 4.4星(ASIN B0CHY4NWPX); 上期 768(11-30), 7 日窗口 +2; "
                       "同 ASIN 同口径(全站评分数), 连续两周命中"},
    "bambu-p2s": {"review_count": 39, "review_count_date": "2026-12-07", "review_delta_week": 2,
        "growth_basis": "review_delta",
        "review_note": "12-07 抓取 39 评分 4.4星(ASIN B0FT7ZLSSC 单机口径); 上期 37(11-30), 7 日窗口 +2; 连续四周 +2, 基数小"},
    "anycubic-kobra-s1-combo": {"review_count": 277, "review_count_date": "2026-12-07", "review_delta_week": 1.5,
        "growth_basis": "review_delta",
        "review_note": "12-07 抓取 277 评分 3.7星(ASIN B0DBDT2ZZJ); 基线 274 停在 11-23(上周抓取失败), "
                       "本窗口 14 日 → +3 折周 +1.5; 连续两周失败后本周首次命中, 同 ASIN 全站评分数口径未变"},
    "cricut-joyxtra": {"review_count": 1588, "review_count_date": "2026-12-07", "review_delta_week": 1,
        "growth_basis": "review_delta",
        "review_note": "12-07 抓取 1,588 评分 4.5星(ASIN B0CF6L9SMJ); 上期 1,587(11-30), 7 日窗口 +1; "
                       "连续三周个位低增量(+1→+2→+1)"},
    "creality-k2plus": {"review_count": 2145, "review_count_date": "2026-12-07", "review_delta_week": 0,
        "growth_basis": "review_delta",
        "review_note": "12-07 抓取 2,145 评分 4.2星(ASIN B0DQTQQBZ9); 与上期 2,145(11-30)持平, 7 日窗口 0 增量 —— 如实记 0; "
                       "黑五及延续促销期均零增量, 与 p1s(+53)反差进一步扩大"},
    "prusa-mk4": {"review_count": 26, "review_count_date": "2026-12-07", "review_delta_week": 0,
        "growth_basis": "review_delta",
        "review_note": "12-07 抓取 26 评分 4.8星(ASIN B0CKSX4M9F); 与上期 26(11-30)持平, 7 日窗口 0 增量 —— 如实记 0; "
                       "连续五周零增长, 建议关注 Amazon 渠道是否休眠"},
    "prusa-core-one": {"review_count": 40, "review_count_date": "2026-12-07", "review_delta_week": 0,
        "growth_basis": "review_delta",
        "review_note": "12-07 抓取 40 评分 4.7星(ASIN B0FKNGJPK2, Kit 口径); 首次直抓被墙, 加 ref 参数重试成功; "
                       "与上期 40(11-30)持平, 7 日窗口 0 增量 —— 如实记 0; 连续五周零增长"},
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
    "bambu-h2d": "W50 促销回弹复核(承接 W49): 泰国授权经销商 End Year Sale 明示延续至 12-25(H2D -11%), "
                 "促销并未按 W49 预期在 12-1 结束; zh 官方 compare 页 $1,549 / series 页 From $1,729 两页打架且均非基线 $1,599 口径, "
                 "官店商品页价 JS 动态加载不可读 → 按纪律不改数, 维持基线 $1,599, 回弹复核推迟至促销真正结束后",
    "bambu-h2s": "W50 促销回弹复核: 经销商 End Year Sale 延续至 12-25(-12%), 促销未结束; zh 官方页 $1,099 与基线 $1,249(促销价)口径不同、"
                 "无 ≥5% 确定性回弹证据 → 维持基线 $1,249, 待促销结束后复核",
    "bambu-h2c": "W50 促销回弹复核: 经销商 End Year Sale 延续至 12-25(-12%); zh 官方 compare/series 两页均 $2,199 与 W49 预告回弹目标一致, "
                 "但官网口径与基线 $1,899(促销价)不一致且商品页价不可读 → 按纪律不改数, 维持 $1,899, 促销结束后再定",
    "bambu-x2d": "W50 复核: 促销延续信号明确(经销商 End Year Sale 至 12-25), 未见确定性回弹证据; 维持基线 From $589, 推迟复核",
    "bambu-p2s": "W50 复核: 促销延续(经销商 End Year Sale 至 12-25), 维持基线 From $449; "
                 "评论端连续四周 +2(12-07 评分数 39), 低基数稳步累积",
    "bambu-a2l": "W50 复核: 官店价本周不可读, 促销窗口与其余机型一致(经销商 End Year Sale 至 12-25), 无变动信号, 维持基线 $439",
    "bambu-a1": "W49 记 Combo $399→$359(-10%, 黑五促销); W50 复核促销延续至 12-25, 维持 $359, 本周相对 W49 无新变动 → price_change_pct 归零; "
                "评论端 +15 仍处高位, 降价拉动延续",
    "bambu-h3c": "W50 情报: H3C 印度 12-02 官宣 ₹3,69,999、预计 12 月中旬开售; 全球 11-24 发布、马来 12 月初开售 RM12,999。 "
                 "美国站基线 $2,499 无变动信号, 维持; 新品销量仍 pending/E",
    "bambu-p3c": "W50 情报补充(上周收录机型): nozzle4.com 机型库记 P3C 上市日 2026-12-01、$1,149 起、状态 Shipping(聚合站单源, 证据强度 C); "
                 "与 W49 观察到的 11-30 官店已挂售相差 1 日, 以官店在售状态为准, 发布日期线索仅作备注; 价格/销量维持",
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
print("Tracking links added: %d -> %s" % (n_track, list(tracking_adds.keys())))
print("Tracking misses noted: %d -> %s" % (len(tracking_misses), list(tracking_misses.keys())))
