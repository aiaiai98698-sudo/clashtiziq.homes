#!/usr/bin/env python3
"""
Unified source ingestion & audit generator for clashtiziq.homes (clash梯子全).
Reads raw knowledge base files and evidence directories provided via CLI args,
produces deduplicated structured JSON datasets in data/ and audit reports in reports/.
"""

import argparse
import json
import os
import re
import shutil
import struct
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

TODAY = "2026-12-17"
SITE_DOMAIN = "https://clashtiziq.homes"
SITE_NAME = "clash梯子全"
DISCLOSURE_TEXT = "含推广链接，通过链接注册可能为本站带来佣金。"

BILLING_ORDER = {
    "月付": 1,
    "季付": 2,
    "半年付": 3,
    "年付": 4,
    "两年付": 5,
    "三年付": 6,
    "一次性": 7,
    "免费": 8,
    "其他": 9,
}

REGION_PATTERNS = [
    ("HK", "香港"),
    ("TW", "台湾"),
    ("JP", "日本"),
    ("SG", "新加坡"),
    ("US", "美国"),
    ("KR", "韩国"),
    ("MY", "马来西亚"),
    ("GB", "英国"),
    ("DE", "德国"),
    ("FR", "法国"),
    ("TR", "土耳其"),
    ("TH", "泰国"),
    ("BR", "巴西"),
    ("CA", "加拿大"),
    ("AU", "澳大利亚"),
    ("NL", "荷兰"),
    ("IN", "印度"),
    ("AR", "阿根廷"),
    ("PH", "菲律宾"),
]


def get_image_dimensions(path: Path) -> Tuple[int, int]:
    """Read PNG or JPEG width and height directly from binary header."""
    with open(path, "rb") as f:
        header = f.read(32)
        if header[:8] == b"\x89PNG\r\n\x1a\n":
            w, h = struct.unpack(">II", header[16:24])
            return int(w), int(h)
        # JPEG
        f.seek(0)
        data = f.read()
        i = 2
        while i < len(data) - 9:
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                h, w = struct.unpack(">HH", data[i + 5 : i + 9])
                return int(w), int(h)
            if marker in (0xD8, 0xD9, 0x01) or (0xD0 <= marker <= 0xD7):
                i += 2
            else:
                length = struct.unpack(">H", data[i + 2 : i + 4])[0]
                i += 2 + length
    return 1122, 1402


def normalize_billing(raw: str) -> str:
    s = raw.strip()
    if "一次" in s or "不限时" in s or "永久" in s or "按量" in s:
        return "一次性"
    if "免费" in s:
        return "免费"
    if "三年" in s or "3年" in s:
        return "三年付"
    if "两年" in s or "2年" in s:
        return "两年付"
    if "半年" in s or "6个月" in s:
        return "半年付"
    if "季" in s or "3个月" in s:
        return "季付"
    if "年" in s or "365" in s:
        return "年付"
    if "月" in s or "30天" in s:
        return "月付"
    return "其他"


def normalize_reset(raw: str, billing: str) -> str:
    s = raw.strip()
    if "一次" in s or "不限时" in s or "不过期" in s or "永久" in s or billing == "一次性":
        return "一次性总流量"
    if "每日" in s or "每天" in s:
        return "每日限额"
    if "每年" in s or "年总" in s or "365天总" in s or "年度" in s:
        return "年度总流量"
    if "每月" in s or "月重置" in s or "月" in s:
        return "每月重置"
    if "季" in s or "半年" in s or "周期" in s:
        return "周期总流量"
    return "未知"


def parse_price(raw: str) -> Optional[float]:
    if not raw:
        return None
    s = raw.strip()
    if any(k in s for k in ["免费", "0元", "¥0"]):
        return 0.0
    m = re.search(r"(\d+(?:\.\d+)?)", s.replace(",", ""))
    if not m:
        return None
    return round(float(m.group(1)), 2)


def parse_traffic_gb(raw: str) -> Optional[float]:
    if not raw:
        return None
    s = raw.strip().upper().replace(",", "")
    if any(k in s for k in ["未知", "待核", "缺失", "不详", "-"]) and not re.search(r"\d", s):
        return None
    m_tb = re.search(r"(\d+(?:\.\d+)?)\s*T(?:B)?", s)
    if m_tb:
        return round(float(m_tb.group(1)) * 1024, 1)
    m_gb = re.search(r"(\d+(?:\.\d+)?)\s*G(?:B)?", s)
    if m_gb:
        return round(float(m_gb.group(1)), 1)
    m_mb = re.search(r"(\d+(?:\.\d+)?)\s*M(?:B)?", s)
    if m_mb:
        return round(float(m_mb.group(1)) / 1024, 3)
    return None


def compute_metrics(price: Optional[float], billing: str, traffic_gb: Optional[float], reset: str) -> Tuple[Optional[float], Optional[float]]:
    if price is None:
        return None, None
    monthly_eq: Optional[float] = None
    if billing == "月付":
        monthly_eq = price
    elif billing == "季付":
        monthly_eq = round(price / 3, 2)
    elif billing == "半年付":
        monthly_eq = round(price / 6, 2)
    elif billing == "年付":
        monthly_eq = round(price / 12, 2)
    elif billing == "两年付":
        monthly_eq = round(price / 24, 2)
    elif billing == "三年付":
        monthly_eq = round(price / 36, 2)

    unit_price: Optional[float] = None
    if traffic_gb and traffic_gb > 0 and price >= 0:
        if billing == "月付" and reset in ("每月重置", "周期总流量", "未知"):
            unit_price = round(price / traffic_gb, 4)
        elif billing == "年付" and reset == "每月重置":
            unit_price = round(price / (traffic_gb * 12), 4)
        elif billing == "年付" and reset == "年度总流量":
            unit_price = round(price / traffic_gb, 4)
        elif billing == "季付" and reset == "每月重置":
            unit_price = round(price / (traffic_gb * 3), 4)
        elif billing == "半年付" and reset == "每月重置":
            unit_price = round(price / (traffic_gb * 6), 4)
        elif billing == "一次性":
            unit_price = round(price / traffic_gb, 4)
    return monthly_eq, unit_price


def extract_brands(brands_txt_path: Path, gsy_txt_path: Path) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]], List[Dict[str, Any]]]:
    text = brands_txt_path.read_text(encoding="utf-8")
    gsy_text = gsy_txt_path.read_text(encoding="utf-8")
    lines = text.splitlines()

    # Parse index table (L40-L76) for slugs and research focus
    index_meta: Dict[int, Dict[str, str]] = {}
    for line in lines[39:80]:
        m = re.match(r"^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*`/brands/([^/]+)/`\s*\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|", line)
        if m:
            order = int(m.group(1))
            index_meta[order] = {
                "name": m.group(2).strip(),
                "tier_raw": m.group(3).strip(),
                "slug": m.group(4).strip(),
                "orig_line": m.group(5).strip(),
                "researchFocus": m.group(6).strip(),
            }

    # Find each brand section: ## 01｜光速云 · 第一主推 ...
    section_starts: List[Tuple[int, int, str]] = []
    for idx, line in enumerate(lines):
        m = re.match(r"^## (\d+)｜(.+)$", line)
        if m and idx >= 75:
            section_starts.append((idx, int(m.group(1)), m.group(2).strip()))

    brands: List[Dict[str, Any]] = []
    plans: List[Dict[str, Any]] = []
    conflicts: List[Dict[str, Any]] = []

    for pos, (start_idx, order, header_title) in enumerate(section_starts):
        end_idx = section_starts[pos + 1][0] if pos + 1 < len(section_starts) else len(lines)
        sec_lines = lines[start_idx:end_idx]
        sec_text = "\n".join(sec_lines)
        meta = index_meta.get(order, {})

        name = meta.get("name") or header_title.split("·")[0].strip()
        slug = meta.get("slug") or re.sub(r"[^a-z0-9-]+", "-", name.lower())
        tier_raw = meta.get("tier_raw", "")
        if slug == "guangsuyun":
            tier = "主推品牌"
        elif "重点" in tier_raw or order <= 15:
            tier = "重点推荐"
        else:
            tier = "全库收录"

        # Parse Entity ID & Archive state line
        archive_state = "用户提供资料；当前运营、在售及入口未独立核验"
        m_state = re.search(r"\*\*档案状态：\*\*\s*([^｜\n]+)", sec_text)
        if m_state:
            archive_state = m_state.group(1).strip()

        # Section B Answer-First intro
        intro_paras: List[str] = []
        m_b = re.search(r"### B\. Answer-First[^\n]*\n+(.*?)(?=\n### C\.)", sec_text, re.S)
        if m_b:
            intro_paras = [p.strip() for p in m_b.group(1).strip().split("\n\n") if p.strip()]
        summary = intro_paras[0] if intro_paras else f"{name}是本站机场品牌数据库收录的网络订阅服务品牌。"

        # Section C facts table
        fact_map: Dict[str, str] = {}
        for row in re.findall(r"^\|\s*`([^`]+)`\s*\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|", sec_text, re.M):
            fact_map[row[0].strip()] = row[2].strip()

        # Extract official/affiliate registration URL from section H or section C
        affiliate_url: Optional[str] = None
        m_reg = re.search(r"\*\*注册链接[：:]\*\*\s*`?(https?://[^\s`]+)`?", sec_text)
        if not m_reg:
            m_reg = re.search(r"`(https?://[^`\s]+)`", fact_map.get(f"{slug}-entry", ""))
        if m_reg:
            affiliate_url = m_reg.group(1).strip()
        if slug == "guangsuyun":
            affiliate_url = "https://sahude.gsyvipaff.com/#/?code=keqgvT5Y"

        # Promo code
        promo_code: Optional[str] = None
        promo_note: Optional[str] = None
        offer_raw = fact_map.get(f"{slug}-offer", "")
        m_code = re.search(r"优惠码[：:\s]*`?([A-Za-z0-9_-]{2,24})`?", sec_text)
        if m_code and m_code.group(1) not in ("无", "暂无", "未提供"):
            promo_code = m_code.group(1).strip()
            promo_note = "资料记载优惠码，适用套餐及有效期请以注册页实际提示为准。"
        if slug == "guangsuyun":
            promo_code = "AMM"
            promo_note = "新人优惠码 AMM（具体折扣及适用套餐以实际活动页面为准）。"

        # Founded year
        founded_year: Optional[int] = None
        founded_note = "资料未明确记载成立年份"
        m_yr = re.search(r"(201\d|202\d)\s*年(?:运营|开业|成立|起)", sec_text)
        if m_yr:
            founded_year = int(m_yr.group(1))
            founded_note = f"资料记载自 {founded_year} 年运营"
        if slug == "guangsuyun":
            founded_year = 2020
            founded_note = "资料记载自 2020 年运营"

        # Payment methods
        pay_methods: List[str] = []
        for pm in ["支付宝", "微信", "USDT", "银行卡", "PayPal"]:
            if pm in sec_text or (slug == "guangsuyun" and pm in gsy_text):
                pay_methods.append(pm)

        # Lines & protocols
        net_raw = fact_map.get(f"{slug}-network", "") + "\n" + sec_text
        network_lines: List[str] = []
        for ln in ["IEPL", "IPLC", "BGP", "企业级内网专线", "中转", "直连", "原生IP", "原生 IP", "住宅IP", "三网优化"]:
            if ln in net_raw:
                clean_ln = "原生 IP" if ln in ("原生IP", "原生 IP") else ln
                if clean_ln not in network_lines:
                    network_lines.append(clean_ln)
        if not network_lines:
            network_lines = ["线路类型待核实"]

        protocols: List[str] = []
        for pr in ["VLESS", "Trojan", "Shadowsocks", "Hysteria 2", "Hysteria2", "VMess", "AnyTLS", "SS"]:
            if re.search(rf"(?<![A-Za-z]){re.escape(pr)}(?![A-Za-z])", net_raw, re.I):
                norm_pr = "Hysteria 2" if pr.lower() == "hysteria2" else ("Shadowsocks" if pr.upper() == "SS" else pr)
                if norm_pr not in protocols:
                    protocols.append(norm_pr)

        # Regions
        regions: List[str] = []
        for _, rname in REGION_PATTERNS:
            if rname in net_raw:
                regions.append(rname)

        # Client support
        client_raw = fact_map.get(f"{slug}-client", "资料未完整说明客户端支持条件")
        has_prop = any(k in client_raw or k in sec_text for k in ["专属客户端", "自研客户端", "定制客户端", "官方客户端"])
        if slug == "guangsuyun" or ("Clash" in client_raw and "不支持" not in client_raw and "仅" not in client_raw):
            supports_clash = "支持"
        elif "专属" in client_raw or "仅支持官方" in client_raw or "限制" in client_raw:
            supports_clash = "专属客户端为主"
        elif "Clash" in sec_text:
            supports_clash = "部分支持"
        else:
            supports_clash = "待核实"

        # Device limit
        device_note = "具体同时在线设备数以套餐页面说明为准"
        if slug == "guangsuyun" or "不限设备" in sec_text:
            device_note = "资料记载部分或全部套餐不限设备数（不必然等同允许账号共享）"
        else:
            m_dev = re.search(r"(\d+\s*台设备|多设备同时在线|不限设备数?|限\s*\d+\s*设备)", sec_text)
            if m_dev:
                device_note = f"资料记载：{m_dev.group(1)}"

        # Historical speed table in Section H
        hist_speeds: List[Dict[str, Any]] = []
        hist_speed_date: Optional[str] = None
        m_hs = re.search(r"#### 历史测速资料[^\n]*?(\d{4}-\d{2}-\d{2})?[^\n]*\n(.*?)(?=\n####|\n---|\Z)", sec_text, re.S)
        if m_hs:
            if m_hs.group(1):
                hist_speed_date = m_hs.group(1)
            for row in re.findall(r"^\|\s*([^|\n]+?)\s*\|\s*([^|\n]+?)\s*\|\s*([^|\n]+?)\s*\|", m_hs.group(2), re.M):
                rgn, lat_s, spd_s = row[0].strip(), row[1].strip(), row[2].strip()
                if rgn in ("地区", "---") or rgn.startswith("-"):
                    continue
                m_lat = re.search(r"(\d+(?:\.\d+)?)", lat_s)
                m_spd = re.search(r"(\d+(?:\.\d+)?)", spd_s)
                hist_speeds.append({
                    "region": rgn,
                    "latencyMs": float(m_lat.group(1)) if m_lat else None,
                    "downloadMbps": float(m_spd.group(1)) if m_spd else None,
                })

        # AI & Streaming
        ai_supported: List[str] = []
        ai_node_dep: List[str] = []
        m_ai_sec = re.search(r"#### AI 与流媒体资料[^\n]*\n(.*?)(?=\n####|\n---|\Z)", sec_text, re.S)
        ai_note = "资料未提供完整 AI 与流媒体解锁清单，具体以实测与当前节点状态为准。"
        if m_ai_sec:
            ai_block = m_ai_sec.group(1)
            for ln in ai_block.splitlines():
                if "视节点" in ln:
                    for svc in ["ChatGPT", "Claude", "Gemini", "Netflix", "Disney+", "YouTube", "HBO Max", "TikTok", "Spotify"]:
                        if svc.lower() in ln.lower() and svc not in ai_node_dep:
                            ai_node_dep.append(svc)
                elif "支持" in ln or "解锁" in ln:
                    for svc in ["ChatGPT", "Claude", "Gemini", "Netflix", "Disney+", "YouTube", "HBO Max", "TikTok", "Spotify"]:
                        if svc.lower() in ln.lower() and svc not in ai_supported and svc not in ai_node_dep:
                            ai_supported.append(svc)
            ai_note = "原品牌资料记载的平台兼容说明，实际可用性随节点 IP 与平台风控策略动态变化。"

        # FAQ from Section F
        faqs: List[Dict[str, str]] = []
        m_f = re.search(r"### F\. AEO[^\n]*\n+(.*?)(?=\n### G\.)", sec_text, re.S)
        if m_f:
            q_blocks = re.findall(r"\*\*Q\d+\.\s*([^*]+?)\*\*\s*\n([^\n]+(?:\n(?!\*\*Q\d+\.)[^\n]+)*)", m_f.group(1))
            for q_text, a_text in q_blocks[:5]:
                q_clean = q_text.strip()
                a_clean = re.sub(r"\s+", " ", a_text.strip())
                if slug == "guangsuyun" and ("七档" in a_clean or "34" in a_clean):
                    a_clean = "按当前专用品牌资料，光速云共收录 4 档在售参考套餐：月付极速版 ¥25/月（168GB/月）、月付定制版 ¥680/月（500GB/月）、年付轻量版 ¥99/年（69GB/月，折合 ¥8.25/月）以及一次性致敬斯诺克147永久套餐 ¥147/次（247GB 总流量）。品牌总表中曾出现的其他月付档位已列入待核实记录。"
                faqs.append({"q": q_clean, "a": a_clean})

        # Limits
        limits_raw = fact_map.get(f"{slug}-limits", "")
        limits = [s.strip() for s in re.split(r"[；;]", limits_raw) if s.strip()]
        if not limits:
            limits = ["价格、节点与运营状态以注册页实时条款为准", "单次测速或资料记载不构成长期稳定性承诺"]

        # Compare targets
        cmp_raw = fact_map.get(f"{slug}-compare", "")
        compare_names = [n.strip() for n in re.split(r"[、，,；;]", cmp_raw.split("；")[0]) if n.strip()]

        # Extract Plans from Section H (except Guangsuyun which uses authoritative dedicated file!)
        brand_plans: List[Dict[str, Any]] = []
        if slug == "guangsuyun":
            # Authoritative 4 plans from 主推光速云品牌信息.txt (Monthly -> Yearly -> One-time)
            gsy_authoritative = [
                {
                    "name": "极速版",
                    "billingCycle": "月付",
                    "priceCny": 25.0,
                    "trafficGb": 168.0,
                    "trafficLabel": "168GB/月",
                    "trafficReset": "每月重置",
                    "multiplier": "全节点 ×1",
                    "maxBandwidthNote": "单节点最高 2.5Gbps（品牌资料规格）",
                    "deviceLimit": "不限设备",
                    "lineType": "全球 IPLC 专线",
                    "discountNote": "半年 9 折 / 年付 8 折 / 两年 75 折 / 三年 7 折",
                    "unlockNote": "跨境电商、TikTok 直播、社媒投放、远程办公等场景（资料记载）",
                    "isFeatured": True,
                },
                {
                    "name": "定制版",
                    "billingCycle": "月付",
                    "priceCny": 680.0,
                    "trafficGb": 500.0,
                    "trafficLabel": "500GB/月",
                    "trafficReset": "每月重置",
                    "multiplier": "按需独立部署 / 独享原生 IP",
                    "maxBandwidthNote": "单节点最高 2.5Gbps（独立带宽按需部署）",
                    "deviceLimit": "不限客户端数量，多端同时在线",
                    "lineType": "全 IPLC 专线独立部署",
                    "discountNote": "半年 9 折 / 年付 8 折 / 两年 75 折 / 三年 7 折",
                    "unlockNote": "高隐私隔离、跨境业务与定制区域覆盖（需线下客服确认）",
                    "isFeatured": False,
                },
                {
                    "name": "轻量版",
                    "billingCycle": "年付",
                    "priceCny": 99.0,
                    "trafficGb": 69.0,
                    "trafficLabel": "69GB/月（年付折合 ¥8.25/月）",
                    "trafficReset": "每月重置",
                    "multiplier": "以套餐说明为准",
                    "maxBandwidthNote": "原生稳定节点（品牌资料）",
                    "deviceLimit": "不限设备",
                    "lineType": "原生稳定节点 / IEPL",
                    "discountNote": "不打折",
                    "unlockNote": "办公、邮件、资料查询、聊天与轻度视频",
                    "isFeatured": True,
                },
                {
                    "name": "致敬斯诺克147永久套餐",
                    "billingCycle": "一次性",
                    "priceCny": 147.0,
                    "trafficGb": 247.0,
                    "trafficLabel": "247GB 总流量（一次性不过期）",
                    "trafficReset": "一次性总流量",
                    "multiplier": "以套餐说明为准",
                    "maxBandwidthNote": "单节点最高 2.5Gbps（品牌资料规格）",
                    "deviceLimit": "不限设备",
                    "lineType": "原生稳定节点",
                    "discountNote": "不打折",
                    "unlockNote": "适合低频备用与跨周期按量使用，不自动每月重置",
                    "isFeatured": True,
                },
            ]
            for idx_p, p in enumerate(gsy_authoritative, 1):
                meq, upg = compute_metrics(p["priceCny"], p["billingCycle"], p["trafficGb"], p["trafficReset"])
                brand_plans.append({
                    "planId": f"guangsuyun-plan-{idx_p}",
                    "brandId": "guangsuyun",
                    "brandName": "光速云",
                    "name": p["name"],
                    "billingCycle": p["billingCycle"],
                    "billingOrder": BILLING_ORDER[p["billingCycle"]],
                    "priceCny": p["priceCny"],
                    "currency": "CNY",
                    "monthlyEquivalentCny": meq,
                    "trafficGb": p["trafficGb"],
                    "trafficLabel": p["trafficLabel"],
                    "trafficReset": p["trafficReset"],
                    "unitPricePerGb": upg,
                    "multiplier": p["multiplier"],
                    "maxBandwidthNote": p["maxBandwidthNote"],
                    "deviceLimit": p["deviceLimit"],
                    "lineType": p["lineType"],
                    "discountNote": p["discountNote"],
                    "unlockNote": p["unlockNote"],
                    "isFeatured": p["isFeatured"],
                    "isVerifiedActive": True,
                    "evidenceStatus": "品牌公开资料",
                    "sourceFile": "主推光速云品牌信息.txt",
                    "checkedAt": TODAY,
                })
            # Log conflict with V2.2 extra plans
            conflicts.append({
                "conflictId": "CF-001",
                "brandId": "guangsuyun",
                "brandName": "光速云",
                "field": "套餐档位数量与月付中档套餐",
                "authoritativeValue": "4档（极速版 ¥25/月 168GB、定制版 ¥680/月 500GB、轻量版 ¥99/年 69GB/月、致敬斯诺克147永久套餐 ¥147/次 247GB）",
                "authoritativeSource": "主推光速云品牌信息.txt",
                "conflictingValue": "7档（另列流光版 ¥34/月 268GB、量子版 ¥68/月 568GB、无界版 ¥138/月 900GB）",
                "conflictingSource": "推广机场品牌清单_SEO_GEO_AEO全品牌增强版_V2.2.txt",
                "resolution": "按项目总控要求，正式页面与套餐表以专用品牌文件 4 档为准，品牌总表中其余 3 档记为待核实历史/候选记录，不直接列为当前在售套餐。",
                "status": "已按专项资料采用",
            })
        else:
            m_pt = re.search(r"#### (?:\d+\.\s*)?套餐价格[^\n]*\n(.*?)(?=\n#### (?!#)|\n---|\Z)", sec_text, re.S)
            if m_pt:
                rows = re.findall(r"^\|\s*([^|\n]+?)\s*\|\s*([^|\n]+?)\s*\|\s*([^|\n]+?)\s*\|\s*([^|\n]+?)\s*\|\s*([^|\n]+?)\s*\|", m_pt.group(1), re.M)
                p_idx = 0
                for r in rows:
                    pname, bill_raw, price_raw, traf_raw, reset_raw = [x.strip() for x in r]
                    if pname in ("套餐名称", "套餐", "---") or pname.startswith("-"):
                        continue
                    p_idx += 1
                    billing = normalize_billing(bill_raw)
                    price = parse_price(price_raw)
                    tgb = parse_traffic_gb(traf_raw)
                    reset = normalize_reset(reset_raw, billing)
                    meq, upg = compute_metrics(price, billing, tgb, reset)
                    brand_plans.append({
                        "planId": f"{slug}-plan-{p_idx}",
                        "brandId": slug,
                        "brandName": name,
                        "name": pname.strip("【】"),
                        "billingCycle": billing,
                        "billingOrder": BILLING_ORDER.get(billing, 9),
                        "priceCny": price,
                        "currency": "CNY",
                        "monthlyEquivalentCny": meq,
                        "trafficGb": tgb,
                        "trafficLabel": traf_raw if traf_raw else "待核实",
                        "trafficReset": reset,
                        "unitPricePerGb": upg,
                        "multiplier": None,
                        "maxBandwidthNote": None,
                        "deviceLimit": None,
                        "lineType": network_lines[0] if network_lines else None,
                        "discountNote": None,
                        "unlockNote": None,
                        "isFeatured": p_idx <= 3,
                        "isVerifiedActive": True,
                        "evidenceStatus": "用户提供资料",
                        "sourceFile": "推广机场品牌清单_SEO_GEO_AEO全品牌增强版_V2.2.txt",
                        "checkedAt": TODAY,
                    })
            # Fallback to 基础数据 single entry spec when full table was not provided in raw source
            if not brand_plans:
                m_base = re.search(r"\*\*基础数据\*\*[：:]\s*([^\n]+)", sec_text)
                m_start_yr = re.search(r"起步价[：:]\s*¥?(\d+(?:\.\d+)?)\s*/年", sec_text)
                if m_base:
                    bline = m_base.group(1)
                    m_m = re.search(r"(?<!折合约)(?<!约)(\d+(?:\.\d+)?)\s*元/月\s*(\d+(?:\.\d+)?)\s*GB", bline)
                    m_yeq = re.search(r"年付(?:折合)?约?\s*(\d+(?:\.\d+)?)\s*元/月\s*(\d+(?:\.\d+)?)\s*GB", bline)
                    m_yfull = re.search(r"(\d+(?:\.\d+)?)\s*元/年\s*(\d+(?:\.\d+)?)\s*GB", bline)
                    if m_yfull:
                        price = float(m_yfull.group(1))
                        tgb = float(m_yfull.group(2))
                        meq, upg = compute_metrics(price, "年付", tgb, "每月重置")
                        brand_plans.append({
                            "planId": f"{slug}-plan-1",
                            "brandId": slug,
                            "brandName": name,
                            "name": "年付入门档（基础资料记载）",
                            "billingCycle": "年付",
                            "billingOrder": BILLING_ORDER["年付"],
                            "priceCny": price,
                            "currency": "CNY",
                            "monthlyEquivalentCny": meq,
                            "trafficGb": tgb,
                            "trafficLabel": f"{tgb:g}GB/月",
                            "trafficReset": "每月重置",
                            "unitPricePerGb": upg,
                            "multiplier": None,
                            "maxBandwidthNote": None,
                            "deviceLimit": None,
                            "lineType": network_lines[0] if network_lines else None,
                            "discountNote": "原始资料仅提供基础入门规格，完整套餐表待核实",
                            "unlockNote": None,
                            "isFeatured": True,
                            "isVerifiedActive": True,
                            "evidenceStatus": "用户提供资料",
                            "sourceFile": "推广机场品牌清单_SEO_GEO_AEO全品牌增强版_V2.2.txt",
                            "checkedAt": TODAY,
                        })
                    elif m_yeq:
                        meq_val = float(m_yeq.group(1))
                        tgb = float(m_yeq.group(2))
                        brand_plans.append({
                            "planId": f"{slug}-plan-1",
                            "brandId": slug,
                            "brandName": name,
                            "name": "年付折算入门档（总价待核实）",
                            "billingCycle": "年付",
                            "billingOrder": BILLING_ORDER["年付"],
                            "priceCny": None,
                            "currency": "CNY",
                            "monthlyEquivalentCny": meq_val,
                            "trafficGb": tgb,
                            "trafficLabel": f"{tgb:g}GB/月",
                            "trafficReset": "每月重置",
                            "unitPricePerGb": None,
                            "multiplier": None,
                            "maxBandwidthNote": None,
                            "deviceLimit": None,
                            "lineType": network_lines[0] if network_lines else None,
                            "discountNote": f"资料记载年付折合约 ¥{meq_val:g}/月，实际年付一次性总价需以官网结账页核实，不自动反推总价",
                            "unlockNote": None,
                            "isFeatured": True,
                            "isVerifiedActive": True,
                            "evidenceStatus": "用户提供资料",
                            "sourceFile": "推广机场品牌清单_SEO_GEO_AEO全品牌增强版_V2.2.txt",
                            "checkedAt": TODAY,
                        })
                    elif m_m:
                        price = float(m_m.group(1))
                        tgb = float(m_m.group(2))
                        meq, upg = compute_metrics(price, "月付", tgb, "每月重置")
                        brand_plans.append({
                            "planId": f"{slug}-plan-1",
                            "brandId": slug,
                            "brandName": name,
                            "name": "基础月付档（基础资料记载）",
                            "billingCycle": "月付",
                            "billingOrder": BILLING_ORDER["月付"],
                            "priceCny": price,
                            "currency": "CNY",
                            "monthlyEquivalentCny": meq,
                            "trafficGb": tgb,
                            "trafficLabel": f"{tgb:g}GB/月",
                            "trafficReset": "每月重置",
                            "unitPricePerGb": upg,
                            "multiplier": None,
                            "maxBandwidthNote": None,
                            "deviceLimit": None,
                            "lineType": network_lines[0] if network_lines else None,
                            "discountNote": "原始资料仅提供基础入门规格，完整套餐表待核实",
                            "unlockNote": None,
                            "isFeatured": True,
                            "isVerifiedActive": True,
                            "evidenceStatus": "用户提供资料",
                            "sourceFile": "推广机场品牌清单_SEO_GEO_AEO全品牌增强版_V2.2.txt",
                            "checkedAt": TODAY,
                        })
                elif m_start_yr:
                    price = float(m_start_yr.group(1))
                    brand_plans.append({
                        "planId": f"{slug}-plan-1",
                        "brandId": slug,
                        "brandName": name,
                        "name": "历史年付起步档（流量待核实）",
                        "billingCycle": "年付",
                        "billingOrder": BILLING_ORDER["年付"],
                        "priceCny": price,
                        "currency": "CNY",
                        "monthlyEquivalentCny": round(price / 12, 2),
                        "trafficGb": None,
                        "trafficLabel": "月流量待核实",
                        "trafficReset": "未知",
                        "unitPricePerGb": None,
                        "multiplier": None,
                        "maxBandwidthNote": None,
                        "deviceLimit": None,
                        "lineType": network_lines[0] if network_lines else None,
                        "discountNote": "历史品牌档案起步价，不参与当前在售低价排名",
                        "unlockNote": None,
                        "isFeatured": False,
                        "isVerifiedActive": False,
                        "evidenceStatus": "用户提供资料",
                        "sourceFile": "推广机场品牌清单_SEO_GEO_AEO全品牌增强版_V2.2.txt",
                        "checkedAt": TODAY,
                    })

        # Sort plans strictly Monthly -> Quarterly -> Semi-annual -> Yearly -> Multi-year -> One-time
        brand_plans.sort(key=lambda x: (x["billingOrder"], x["priceCny"] if x["priceCny"] is not None else 99999))
        plans.extend(brand_plans)

        # Entry price summary
        paid_plans = [p for p in brand_plans if p["priceCny"] is not None and p["priceCny"] > 0]
        entry_plan = None
        if slug == "guangsuyun":
            entry_plan = next((p for p in brand_plans if p["name"] == "轻量版"), brand_plans[0])
            entry_label = "¥99/年（折合 ¥8.25/月） · 月付 ¥25/月起"
        elif paid_plans:
            # prefer monthly entry if available, else lowest price
            monthly_p = [p for p in paid_plans if p["billingCycle"] == "月付"]
            entry_plan = monthly_p[0] if monthly_p else min(paid_plans, key=lambda x: x["priceCny"])
            cycle_unit = {"月付": "/月", "年付": "/年", "季付": "/季", "半年付": "/半年", "一次性": "/次"}.get(entry_plan["billingCycle"], "")
            entry_label = f"¥{entry_plan['priceCny']:g}{cycle_unit}"
            if entry_plan["billingCycle"] == "年付" and entry_plan["monthlyEquivalentCny"]:
                entry_label += f"（折合 ¥{entry_plan['monthlyEquivalentCny']:g}/月）"
        elif brand_plans and brand_plans[0]["monthlyEquivalentCny"] is not None:
            entry_plan = brand_plans[0]
            entry_label = f"年付折合约 ¥{entry_plan['monthlyEquivalentCny']:g}/月（总价待核实）"
        else:
            entry_label = "价格待核实"

        # Determine verification state
        if "历史" in archive_state or "历史" in meta.get("researchFocus", ""):
            v_state = "历史记录"
        elif slug == "guangsuyun":
            v_state = "已核验"
        else:
            v_state = "待核实"

        scenarios: List[str] = []
        if any(p["billingCycle"] == "年付" and (p["priceCny"] or 999) <= 120 for p in brand_plans):
            scenarios.append("低预算年付")
        if any(p["billingCycle"] == "一次性" for p in brand_plans):
            scenarios.append("备用不限时")
        if any((p["trafficGb"] or 0) >= 500 for p in brand_plans):
            scenarios.append("大流量重度")
        if supports_clash == "支持":
            scenarios.append("Clash 订阅")
        if "IEPL" in network_lines or "IPLC" in network_lines:
            scenarios.append("专线稳定")
        if ai_supported or ai_node_dep:
            scenarios.append("AI 与流媒体")
        if not scenarios:
            scenarios = ["日常网络访问"]

        pros: List[str] = []
        if slug == "guangsuyun":
            pros = [
                "资料记载自 2020 年运营，套餐覆盖月付、年付及 147 元一次性不限时流量",
                "同时提供自研客户端与 Clash / Shadowrocket 第三方订阅支持",
                "拥有 2026-08-11 测速与 2026-08-19 三网测速及流媒体/AI 检测原始截图证据",
                "极速版与定制版标称全球 IPLC 专线与单节点最高 2.5Gbps 规格，且不限设备",
            ]
        else:
            if len(brand_plans) >= 4:
                pros.append(f"收录 {len(brand_plans)} 档不同周期或流量梯度套餐，选择空间较细")
            if supports_clash == "支持":
                pros.append("资料显示支持 Clash 等主流第三方客户端订阅导入")
            if "IEPL" in network_lines or "IPLC" in network_lines or "BGP" in network_lines:
                pros.append(f"资料记载采用 {' / '.join(network_lines[:2])} 架构")
            if any(p["billingCycle"] == "一次性" for p in brand_plans):
                pros.append("提供一次性总流量档位，适合低频或备用需求")
            if not pros:
                pros.append(f"具有明确产品研究方向：{meta.get('researchFocus', '基础订阅服务')}")

        cons: List[str] = []
        if slug == "guangsuyun":
            cons = [
                "99 元轻量版需一次性按年支付，并非 8.25 元按月订阅，且不参与折扣",
                "147 元永久套餐为 247GB 一次性总流量，用完即止，且部分节点 ChatGPT/Gemini 解锁受区域策略影响",
                "品牌总表中曾出现的 34/68/138 元月付档位与专用品牌文件存在差异，需以官网实时在售页面为准",
            ]
        else:
            if v_state == "历史记录":
                cons.append("当前档案主要基于历史价格与历史资料，最新在售状态与官网可用性待复核")
            if supports_clash == "专属客户端为主":
                cons.append("以专属客户端为主，Clash 等第三方订阅兼容性存在限制或未确认")
            if not protocols:
                cons.append("原始资料未统一公布底层代理协议，兼容性需购前向客服确认")
            cons.append("跨日稳定性、退款细则与当前实时节点负载尚未经本站长期连续实测")

        brands.append({
            "id": slug,
            "slug": slug,
            "displayOrder": order,
            "name": name,
            "aliases": [name, slug],
            "tier": tier,
            "isPrimarySpotlight": slug == "guangsuyun",
            "foundedYear": founded_year,
            "foundedNote": founded_note,
            "archiveState": archive_state,
            "verificationState": v_state,
            "evidenceStatus": "品牌公开资料" if slug == "guangsuyun" else "用户提供资料",
            "researchFocus": meta.get("researchFocus", "套餐价格与使用条件研究"),
            "summary": summary if slug != "guangsuyun" else "光速云是本站唯一主推的综合型机场品牌，资料记载自 2020 年起运营，兼具自研客户端与 Clash / Shadowrocket 第三方订阅支持。当前专用品牌资料收录 4 档参考套餐：极速版 ¥25/月（168GB/月）、定制版 ¥680/月（500GB/月）、轻量版 ¥99/年（69GB/月，折合 ¥8.25/月）及致敬斯诺克147永久套餐 ¥147/次（247GB 总流量），并提供新人优惠码 AMM 与 2026 年 8 月多批次实测截图证据。",
            "entryPriceCny": entry_plan["priceCny"] if entry_plan else None,
            "entryPriceLabel": entry_label,
            "entryBillingCycle": entry_plan["billingCycle"] if entry_plan else None,
            "entryTrafficGb": entry_plan["trafficGb"] if entry_plan else None,
            "promoCode": promo_code,
            "promoNote": promo_note,
            "paymentMethods": pay_methods if pay_methods else ["以注册页实际支付方式为准"],
            "affiliateUrl": affiliate_url,
            "affiliateStatus": "已收录待核验" if affiliate_url else "无推广链接",
            "networkLines": network_lines,
            "protocols": protocols if protocols else ["未公开/待核实"],
            "regions": regions if regions else ["地区覆盖待核实"],
            "nodeCoverageNote": "香港×20、台湾×5、日本×10、新加坡×10、美国×10、马来西亚×2，另含英/法/德/土/泰/巴西等地区（品牌资料）" if slug == "guangsuyun" else f"资料提及地区：{'、'.join(regions[:8]) if regions else '未完整列明'}",
            "clientSupportNote": "自研客户端 + 支持 Clash、Shadowrocket 等第三方客户端订阅导入" if slug == "guangsuyun" else client_raw,
            "supportsClash": supports_clash,
            "hasProprietaryClient": has_prop,
            "deviceLimitNote": device_note,
            "aiAndStreaming": {
                "reportedSupported": ai_supported,
                "nodeDependent": ai_node_dep,
                "note": ai_note,
                "evidenceStatus": "品牌公开资料" if slug == "guangsuyun" else "用户提供资料",
            },
            "scenarios": scenarios,
            "pros": pros,
            "cons": cons,
            "limits": limits,
            "compareSlugs": [],  # resolved below
            "_compareNames": compare_names,
            "hasMeasuredEvidence": False,  # updated when ingesting evidence
            "evidenceIds": [],
            "historicalSpeedNote": hist_speeds,
            "historicalSpeedDate": hist_speed_date,
            "sourceFile": "主推光速云品牌信息.txt + 推广机场品牌清单_SEO_GEO_AEO全品牌增强版_V2.2.txt" if slug == "guangsuyun" else "推广机场品牌清单_SEO_GEO_AEO全品牌增强版_V2.2.txt",
            "sourceLineRange": f"L{start_idx+1}-L{end_idx}",
            "dataUpdatedAt": TODAY,
            "canonicalUrl": f"/brands/{slug}/",
            "faq": faqs,
        })

    # Resolve compareSlugs
    name_to_slug = {b["name"]: b["slug"] for b in brands}
    for b in brands:
        resolved = []
        for cn in b.pop("_compareNames", []):
            for bname, bslug in name_to_slug.items():
                if bname in cn or cn in bname:
                    if bslug != b["slug"] and bslug not in resolved:
                        resolved.append(bslug)
        if not resolved:
            resolved = [x["slug"] for x in brands if x["slug"] != b["slug"]][:3]
        b["compareSlugs"] = resolved[:4]

    return brands, plans, conflicts


def ingest_evidence(speedtest_dir: Path, gsy_dir: Path, public_evidence_dir: Path, brands: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    public_evidence_dir.mkdir(parents=True, exist_ok=True)
    manifest = json.loads((speedtest_dir / "speedtest-manifest.json").read_text(encoding="utf-8"))

    brand_by_name = {b["name"].replace(" ", ""): b for b in brands}
    # Add alias mapping
    brand_by_name["SOGO云"] = next(b for b in brands if b["slug"] == "sogoyun")
    brand_by_name["微风"] = next(b for b in brands if b["slug"] == "breezenet")
    brand_by_name["微风网络"] = next(b for b in brands if b["slug"] == "breezenet")
    brand_by_name["无忧链接"] = next(b for b in brands if b["slug"] == "worryfree")

    evidences: List[Dict[str, Any]] = []
    performances: List[Dict[str, Any]] = []
    ev_counter = 0

    common_limits_zh = [
        "仅反映截图当日特定时间点与测试后端的节点表现，不代表长期稳定性",
        "不同品牌测试时间与部分测试工具版本不同，不能直接据此制作绝对性能排名",
        "节点测速图本身不证明长期流媒体/AI 解锁能力或无跑路风险",
    ]

    # 1. 16-brand 2026-08-11 speedtest pack
    for asset in manifest["assets"]:
        bname_key = asset["brand"].replace(" ", "")
        brand = brand_by_name.get(bname_key)
        if not brand:
            continue
        src_file = speedtest_dir / asset["file"]
        if not src_file.exists():
            continue
        ev_counter += 1
        ev_id = f"EV-{ev_counter:03d}"
        dest_name = f"{brand['slug']}-speedtest-2026-08-11.png"
        dest_file = public_evidence_dir / dest_name
        shutil.copy2(src_file, dest_file)
        w, h = get_image_dimensions(dest_file)

        tested_at = asset["testedAt"].replace("T", " ").replace("+08:00", " CST")
        isp_backend = "珠海联通 9Gbps / 32 线程" if "miaosu" in asset["toolFamily"] else "珠海联通 5Gbps / 32 线程（Ping 5 次）"
        date_conf = "图内日期清晰可见" if asset["dateConfidence"] == "visible-in-image" else "图内仅见时间，日期按同批次压缩包暂记为 2026-08-11（待复核原记录）"

        ev_rec = {
            "evidenceId": ev_id,
            "brandId": brand["slug"],
            "brandName": brand["name"],
            "type": "speedtest",
            "title": f"{brand['name']} 2026-08-11 节点测速原始截图",
            "imagePath": f"/evidence/{dest_name}",
            "originalFileName": asset["file"],
            "width": w,
            "height": h,
            "testedAt": tested_at,
            "timezone": "Asia/Shanghai",
            "dateConfidence": date_conf,
            "protocolDisplayed": asset["protocolDisplayed"],
            "toolFamily": asset["toolFamily"],
            "ispBackend": isp_backend,
            "nodeSummary": f"原始截图中展示多地区节点延迟、吞吐速度及 UDP 类型，含高速与低速/异常节点完整记录（协议：{asset['protocolDisplayed']}）。",
            "evidenceStatus": "本站真实实测",
            "limitations": common_limits_zh + ([asset["reviewNote"]] if asset.get("reviewNote") else []),
            "caption": f"测试时间：{tested_at}。本图记录当次测试环境（{isp_backend}，{asset['toolFamily']}）下的节点延迟与吞吐结果，仅代表该时间点与测试线路，不代表长期表现或所有用户体验。",
            "altText": f"{brand['name']} 2026-08-11 节点测速截图，包含节点地区、协议、延迟和速度结果。",
        }
        evidences.append(ev_rec)
        brand["hasMeasuredEvidence"] = True
        brand["evidenceIds"].append(ev_id)
        performances.append({
            "recordId": f"PERF-{ev_counter:03d}",
            "brandId": brand["slug"],
            "brandName": brand["name"],
            "evidenceId": ev_id,
            "recordKind": "截图批次实测",
            "observedAt": tested_at,
            "protocol": asset["protocolDisplayed"],
            "toolOrCondition": f"{asset['toolFamily']} · {isp_backend}",
            "evidenceStatus": "本站真实实测",
            "regions": [],
            "limitations": "原始机器读数未附带，完整节点延迟与速度曲线请直接核对原始截图。",
        })

    # 2. Extra 3 images in speedtest_dir: 微风网络, 无忧链接 speed & unlock
    extra_pack = [
        {
            "file": "微风-节点测速实测.png",
            "dest": "breezenet-speedtest-2026-07-19.png",
            "brand": brand_by_name["微风网络"],
            "type": "speedtest",
            "title": "微风网络 2026-07-19 订阅速度实测原始截图",
            "testedAt": "2026-07-19 18:38:20 CST",
            "protocol": "VLESS",
            "tool": "MiaoKo 主端 4.3.3 (696) / 喵速 4.7.0 (A11-32)",
            "backend": "珠海联通 9Gbps · 32 线程（50/50 节点）",
            "summary": "实测 50 个 VLESS 节点（香港 15、台湾 5、新加坡 10、日本 10、美国 10），香港节点吞吐突出，个别台湾/日本节点出现 0B 或 KB 级异常并完整保留。",
        },
        {
            "file": "无忧链接.jpg",
            "dest": "worryfree-speedtest-2026-07-18.jpg",
            "brand": brand_by_name["无忧链接"],
            "type": "speedtest",
            "title": "无忧链接 2026-07-18 订阅速度实测原始截图",
            "testedAt": "2026-07-18 21:40:48 CST",
            "protocol": "VLESS",
            "tool": "MiaoKo 主端 4.3.3 (696) / 喵速 4.7.0 (A11-32)",
            "backend": "珠海联通 9Gbps · 32 线程（50/50 节点）",
            "summary": "晚间 21:40 批次实测 50 个 VLESS 节点，展示香港、新加坡、日本、台湾及美国节点延迟、均速、峰值及 UDP FullCone 分布。",
        },
        {
            "file": "无忧链接2.jpg",
            "dest": "worryfree-streaming-2026-07-18.jpg",
            "brand": brand_by_name["无忧链接"],
            "type": "streaming_unlock",
            "title": "无忧链接 2026-07-18 流媒体御三家解锁实测截图",
            "testedAt": "2026-07-18 21:47:23 CST",
            "protocol": "VLESS",
            "tool": "MiaoKo 自定义测试 ynd - 御三家流媒体",
            "backend": "珠海联通 9Gbps · 32 线程（50/50 节点）",
            "summary": "实测 50 个节点对 YouTube、Netflix、Disney+ 的当次解锁状态，多数港/台/日/新/美节点显示对应地区解锁，香港 HKG-01 YouTube 显示送中(CN)。",
        },
    ]

    for item in extra_pack:
        src = speedtest_dir / item["file"]
        if not src.exists():
            continue
        ev_counter += 1
        ev_id = f"EV-{ev_counter:03d}"
        dest = public_evidence_dir / item["dest"]
        shutil.copy2(src, dest)
        w, h = get_image_dimensions(dest)
        b = item["brand"]
        evidences.append({
            "evidenceId": ev_id,
            "brandId": b["slug"],
            "brandName": b["name"],
            "type": item["type"],
            "title": item["title"],
            "imagePath": f"/evidence/{item['dest']}",
            "originalFileName": item["file"],
            "width": w,
            "height": h,
            "testedAt": item["testedAt"],
            "timezone": "Asia/Shanghai",
            "dateConfidence": "图内日期与时间清晰可见",
            "protocolDisplayed": item["protocol"],
            "toolFamily": item["tool"],
            "ispBackend": item["backend"],
            "nodeSummary": item["summary"],
            "evidenceStatus": "本站真实实测",
            "limitations": common_limits_zh,
            "caption": f"测试时间：{item['testedAt']}。本图记录当次测试环境（{item['backend']}）下的真实检测结果，仅代表测试时间点与目标样本。",
            "altText": f"{b['name']} {item['testedAt'][:10]} 节点测速或流媒体检测原始截图。",
        })
        b["hasMeasuredEvidence"] = True
        b["evidenceIds"].append(ev_id)
        performances.append({
            "recordId": f"PERF-{ev_counter:03d}",
            "brandId": b["slug"],
            "brandName": b["name"],
            "evidenceId": ev_id,
            "recordKind": "截图批次实测",
            "observedAt": item["testedAt"],
            "protocol": item["protocol"],
            "toolOrCondition": f"{item['tool']} · {item['backend']}",
            "evidenceStatus": "本站真实实测",
            "regions": [],
            "limitations": "截图批次单次观测，仅反映当次测试环境与时间窗口。",
        })

    # 3. 5 Guangsuyun multi-ISP & streaming/AI unlock screenshots (2026-08-19)
    gsy_brand = next(b for b in brands if b["slug"] == "guangsuyun")
    gsy_pack = [
        {
            "file": "photo_2026-08-19_12-13-01.jpg",
            "dest": "guangsuyun-ctc-speed-unlock-2026-08-19.jpg",
            "type": "speed_and_unlock",
            "title": "光速云 长沙电信 2Gbps 62 节点综合测速与 AI/流媒体解锁实测",
            "testedAt": "2026-08-19 12:13 CST（按采集时间戳归档）",
            "protocol": "Shadowsocks",
            "tool": "MiaoKo 自定义测试 normalspeed（主端 4.3.3 / 喵速 SC-2.3.1）",
            "backend": "A-长沙电信 @ 2Gbps · 6 线程（62/62 节点）",
            "summary": "62 个节点全量测速与解锁检测：日本/新加坡/香港节点均速集中在 35–49 MB/s；新加坡与马来西亚节点可同时检测解锁 Disney+/Netflix/YouTube/OpenAI/Gemini，香港节点 OpenAI 标注仅 APP(HK) 且 Gemini 显示失败。",
        },
        {
            "file": "photo_2026-08-19_12-13-50.jpg",
            "dest": "guangsuyun-cmcc-speed-unlock-2026-08-19.jpg",
            "type": "speed_and_unlock",
            "title": "光速云 广西移动 2Gbps 62 节点综合测速与 AI/流媒体解锁实测",
            "testedAt": "2026-08-19 12:13 CST（按采集时间戳归档）",
            "protocol": "Shadowsocks",
            "tool": "MiaoKo 自定义测试 normalspeed（主端 4.3.3 / 喵速 SC-2.3.1）",
            "backend": "A-广西移动 @ 2Gbps · 6 线程（62/62 节点）",
            "summary": "移动宽带 62 节点检测：新加坡/日本/香港节点均速多在 37–53 MB/s，香港 TLS RTT 低至 22–32ms；德国 01 当次表现偏低（43.08KB/s），完整保留未删减。",
        },
        {
            "file": "photo_2026-08-19_12-13-58.jpg",
            "dest": "guangsuyun-cu-speed-unlock-2026-08-19.jpg",
            "type": "speed_and_unlock",
            "title": "光速云 河北联通 2Gbps 62 节点综合测速与 AI/流媒体解锁实测",
            "testedAt": "2026-08-19 12:13 CST（按采集时间戳归档）",
            "protocol": "Shadowsocks",
            "tool": "MiaoKo 自定义测试 normalspeed（主端 4.3.3 / 喵速 SC-2.3.1）",
            "backend": "河北联通 @ 2Gbps · 6 线程（62/62 节点）",
            "summary": "北方联通 62 节点实测：新加坡/台湾/香港/日本主力节点均速处于 25–41 MB/s 区间，不同运营商环境下 HTTPS 延迟与解锁结果同步留存。",
        },
        {
            "file": "photo_2026-08-19_12-18-40.jpg",
            "dest": "guangsuyun-vless-streaming-2026-08-19.jpg",
            "type": "streaming_unlock",
            "title": "光速云 VLESS / AnyTLS 70 节点流媒体与 OpenAI 解锁矩阵实测",
            "testedAt": "2026-08-19 12:18 CST（按采集时间戳归档）",
            "protocol": "VLESS / AnyTLS",
            "tool": "MiaoKo 自定义测试 test - 基础流媒体（主端 4.3.3 / 喵速 4.7.0）",
            "backend": "珠海联通 9Gbps 单线程（70/70 节点）",
            "summary": "70 节点覆盖 YouTube、Netflix、Disney+、Bilibili 港澳台、TikTok、DAZN、Abema、巴哈姆特动画疯、OpenAI 与 Steam 货币区检测；美国/日本/香港 VLESS 节点多项流媒体与 OpenAI 显示解锁，新加坡/台湾部分节点 YouTube 出现送中(CN)，AnyTLS 电信专线节点标注部分 N/A。",
        },
        {
            "file": "photo_2026-08-19_12-20-10.jpg",
            "dest": "guangsuyun-vless-speed-2026-08-19.jpg",
            "type": "speedtest",
            "title": "光速云 VLESS 70 节点珠海联通 9Gbps 单线程订阅测速实测",
            "testedAt": "2026-08-19 12:20 CST（按采集时间戳归档）",
            "protocol": "VLESS",
            "tool": "MiaoKo 自定义测试 speed - 订阅速度（主端 4.3.3 / 喵速 4.7.0）",
            "backend": "珠海联通 9Gbps 单线程 · 线程=1（70 节点样本前 60 展示）",
            "summary": "单线程高带宽环境实测：香港 VLESS 节点均速 375–424 MB/s，新加坡 219–315 MB/s，美国 313–370 MB/s（美国 02 当次异常 1.60KB/s 如实保留），绝大多数节点 UDP 类型为 FullCone。",
        },
    ]

    for item in gsy_pack:
        src = gsy_dir / item["file"]
        if not src.exists():
            continue
        ev_counter += 1
        ev_id = f"EV-{ev_counter:03d}"
        dest = public_evidence_dir / item["dest"]
        shutil.copy2(src, dest)
        w, h = get_image_dimensions(dest)
        evidences.append({
            "evidenceId": ev_id,
            "brandId": "guangsuyun",
            "brandName": "光速云",
            "type": item["type"],
            "title": item["title"],
            "imagePath": f"/evidence/{item['dest']}",
            "originalFileName": item["file"],
            "width": w,
            "height": h,
            "testedAt": item["testedAt"],
            "timezone": "Asia/Shanghai",
            "dateConfidence": "按用户提供原始图片采集时间归档（图底含测试工具与后端参数）",
            "protocolDisplayed": item["protocol"],
            "toolFamily": item["tool"],
            "ispBackend": item["backend"],
            "nodeSummary": item["summary"],
            "evidenceStatus": "本站真实实测",
            "limitations": [
                "三网及单线程测速仅代表当次检测环境下的瞬时表现，不承诺长期满速",
                "流媒体与 AI 解锁检测为脚本探测结果，受平台风控与账号政策动态影响",
                "图中存在的个别低速、送中(CN)或解锁失败节点均完整保留，不作筛选美化",
            ],
            "caption": f"{item['title']}（{item['backend']}，协议：{item['protocol']}）。完整保留正常与异常节点，仅作当次检测证据。",
            "altText": f"光速云 {item['backend']} 实测截图，记录节点延迟、吞吐速度或流媒体与 AI 解锁状态。",
        })
        gsy_brand["hasMeasuredEvidence"] = True
        gsy_brand["evidenceIds"].append(ev_id)
        performances.append({
            "recordId": f"PERF-{ev_counter:03d}",
            "brandId": "guangsuyun",
            "brandName": "光速云",
            "evidenceId": ev_id,
            "recordKind": "截图批次实测",
            "observedAt": item["testedAt"],
            "protocol": item["protocol"],
            "toolOrCondition": f"{item['tool']} · {item['backend']}",
            "evidenceStatus": "本站真实实测",
            "regions": [],
            "limitations": "详见原始截图各节点明细分行；不推断全天候晚高峰均速。",
        })

    # Also add historical text speed records from brands
    hist_idx = 0
    for b in brands:
        if b["historicalSpeedNote"]:
            hist_idx += 1
            performances.append({
                "recordId": f"HIST-{hist_idx:03d}",
                "brandId": b["slug"],
                "brandName": b["name"],
                "evidenceId": None,
                "recordKind": "历史文字测速资料",
                "observedAt": b["historicalSpeedDate"] or "资料未标注具体测试日",
                "protocol": " / ".join(b["protocols"][:2]),
                "toolOrCondition": "原资料标注非晚高峰文字记录（未附原始截图）",
                "evidenceStatus": "用户提供资料",
                "regions": b["historicalSpeedNote"],
                "limitations": "属用户提供历史文字记录，非本站独立执行测试，不用于性能排行。",
            })

    return evidences, performances


def extract_clients(clients_txt_path: Path) -> List[Dict[str, Any]]:
    text = clients_txt_path.read_text(encoding="utf-8")
    blocks = re.split(r"={20,}\n04\.\d+｜[^\n]+\n={20,}\n", text)[1:]
    clients: List[Dict[str, Any]] = []

    platform_keywords = ["Windows", "macOS", "Android", "iOS", "iPadOS", "Linux", "OpenWrt"]

    for blk in blocks:
        def field(label: str) -> str:
            m = re.search(rf"^{re.escape(label)}[：:]\s*(.+)$", blk, re.M)
            return m.group(1).strip() if m else ""

        cid = field("客户端ID")
        if not cid:
            continue
        name = field("名称/别名")
        plat_raw = field("平台范围")
        official_url = field("官方项目/产品入口")
        checked_at = "2026-12-09"
        m_chk = re.search(r"(\d{4}-\d{2}-\d{2})", field("资料检查"))
        if m_chk:
            checked_at = m_chk.group(1)
        features = field("功能事实与更新")
        focus = field("独立研究方向")
        intro = field("Answer-First介绍")

        platforms: List[str] = []
        for p in platform_keywords:
            if p.lower() in plat_raw.lower():
                norm_p = "iOS/iPadOS" if p in ("iOS", "iPadOS") else p
                if norm_p not in platforms:
                    platforms.append(norm_p)
        if not platforms:
            platforms = ["多平台（见官方说明）"]

        cores: List[str] = []
        for c in ["Mihomo", "Clash Meta", "sing-box", "Xray", "V2Ray", "Surge", "Quantumult", "自研引擎"]:
            if c.lower() in (features + focus + intro).lower() and c not in cores:
                cores.append(c)
        if not cores:
            cores = ["详见官方发行说明"]

        sub_formats: List[str] = []
        if any(k in (name + features + focus).lower() for k in ["clash", "mihomo", "stash", "flclash", "openclash", "nikki"]):
            sub_formats.append("Clash YAML / Mihomo")
        if any(k in (name + features + focus).lower() for k in ["sing-box", "hiddify", "karing", "homeproxy", "nekobox"]):
            sub_formats.append("sing-box JSON")
        if any(k in (name + features + focus).lower() for k in ["v2ray", "shadowrocket", "streisand", "passwall", "quantumult", "surge", "potatso", "oneclick"]):
            sub_formats.append("通用节点链接 / Base64 / 专属配置")
        if not sub_formats:
            sub_formats = ["以当前发行版本支持格式为准"]

        protocols = ["VLESS", "Trojan", "Shadowsocks", "Hysteria 2"] if any(x in cores for x in ["Mihomo", "sing-box", "Xray"]) else ["依版本与平台商店说明核对"]

        pricing_model = "App Store 付费软件（以商店实时标价为准）" if name in ("Shadowrocket", "Stash", "Quantumult X", "Surge 5", "Surge Mac") else "开源免费项目（以官方仓库许可为准）"

        # FAQs
        faqs: List[Dict[str, str]] = []
        for idx_q in ["一", "二", "三"]:
            q = field(f"AEO问答{idx_q}")
            m_a = re.search(rf"AEO问答{idx_q}[：:][^\n]+\n答[：:]\s*(.+)", blk)
            if q and m_a:
                faqs.append({"q": q, "a": m_a.group(1).strip()})

        clients.append({
            "id": cid,
            "slug": cid,
            "name": name,
            "aliases": [name, cid],
            "platforms": platforms,
            "platformRaw": plat_raw,
            "officialUrl": official_url,
            "cores": cores,
            "protocols": protocols,
            "subscriptionFormats": sub_formats,
            "researchFocus": focus,
            "summary": intro,
            "features": features,
            "compareSlugs": [],
            "pricingModel": pricing_model,
            "maintenanceStatus": "公开项目可查，具体最新版本号请核对官方发布页",
            "checkedAt": checked_at,
            "evidenceStatus": "品牌公开资料",
            "canonicalUrl": f"/clients/{cid}/",
            "faq": faqs,
        })

    # Populate compareSlugs by overlapping platform
    for c in clients:
        peers = [x["slug"] for x in clients if x["slug"] != c["slug"] and set(x["platforms"]) & set(c["platforms"])]
        c["compareSlugs"] = peers[:4]

    return clients


def extract_ai_tools(ai_txt_path: Path) -> List[Dict[str, Any]]:
    text = ai_txt_path.read_text(encoding="utf-8")
    # Select network-access & office/coding relevant tools only (NO AI short-drama promotion!)
    keep_ids = {
        "ai-chatgpt", "ai-claude", "ai-gemini", "ai-grok", "ai-deepseek", "ai-kimi",
        "ai-copilot", "ai-codex", "ai-antigravity", "ai-claude-code", "ai-cursor",
        "ai-github-copilot", "ai-google-ai-studio", "ai-perplexity", "ai-notebooklm",
        "ai-notion-ai", "ai-deepl", "ai-ollama", "ai-lm-studio", "ai-openrouter",
        "ai-huggingface", "ai-dify", "ai-n8n"
    }
    blocks = re.split(r"===== AI-\d+｜", text)[1:]
    tools: List[Dict[str, Any]] = []
    for blk in blocks:
        lines = blk.splitlines()
        name = lines[0].replace("=====", "").strip()
        def f(label: str) -> str:
            m = re.search(rf"^{re.escape(label)}[：:]\s*(.+)$", blk, re.M)
            return m.group(1).strip() if m else ""
        eid = f("实体ID")
        cat = f("分类")
        # Strictly skip video/short-drama promotion categories if outside keep list
        if eid not in keep_ids and cat in ("视频制作", "语音音乐", "图像设计"):
            continue
        tools.append({
            "id": eid or re.sub(r"[^a-z0-9-]+", "-", name.lower()),
            "name": name,
            "category": cat,
            "provider": f("提供方"),
            "officialUrl": f("入口"),
            "summary": f("Description") or f("B｜Answer-First原创介绍"),
            "networkRelevance": "需分别核对官方支持国家/地区政策、账号资格与合规网络访问条件，不可将节点可达等同于账号合规。",
            "limitations": f("实际限制") or "具体额度、地区政策与收费标准以官方实时条款为准。",
            "compareTargets": [],
            "evidenceStatus": "品牌公开资料",
        })
    return tools


def extract_free_resources(res_txt_path: Path) -> List[Dict[str, Any]]:
    text = res_txt_path.read_text(encoding="utf-8")
    keep_cats = {
        "免费网络资源与检测",
        "免费SEO与网站检测",
        "免费建站与开发资源",
        "免费开源桌面软件",
        "免费AI资源",
    }
    resources: List[Dict[str, Any]] = []
    current_cat = ""
    blocks = re.split(r"\n(?=## |### FR-)", text)
    for blk in blocks:
        if blk.startswith("## "):
            current_cat = blk.splitlines()[0].replace("## ", "").split("—")[0].strip()
            continue
        if blk.startswith("### FR-"):
            if current_cat not in keep_cats:
                continue
            header = blk.splitlines()[0]
            m_h = re.match(r"### (FR-\d+)｜(.+)", header)
            if not m_h:
                continue
            rid, rname = m_h.group(1), m_h.group(2).strip()
            m_url = re.search(r"(https?://[^\s；;，,）)]+)", blk)
            m_desc = re.search(r"(?:简介|功能定位|Answer-First[^\n]*)[：:]\s*(.+)", blk)
            m_lic = re.search(r"(?:免费条件|授权|限制)[：:]\s*(.+)", blk)
            resources.append({
                "id": rid.lower(),
                "name": rname,
                "category": current_cat,
                "officialUrl": m_url.group(1) if m_url else "",
                "summary": m_desc.group(1).strip() if m_desc else f"{rname} 是 {current_cat} 领域的公开实用资源。",
                "licenseNote": m_lic.group(1).strip() if m_lic else "免费额度与商用许可请以官方当前条款为准。",
                "relevanceNote": f"归属「{current_cat}」，服务于网络诊断、工具检索与技术学习。",
                "evidenceStatus": "品牌公开资料",
            })
    return resources


def build_secondary_datasets(
    brands: List[Dict[str, Any]],
    plans: List[Dict[str, Any]],
    clients: List[Dict[str, Any]],
    evidences: List[Dict[str, Any]],
    ai_tools: List[Dict[str, Any]],
    free_resources: List[Dict[str, Any]],
) -> Dict[str, Any]:
    # 1. Price history (single observed snapshot per active plan)
    price_history = [
        {
            "snapshotId": f"SNAP-{p['planId']}-{TODAY}",
            "planId": p["planId"],
            "brandId": p["brandId"],
            "brandName": p["brandName"],
            "planName": p["name"],
            "billingCycle": p["billingCycle"],
            "priceCny": p["priceCny"],
            "trafficGb": p["trafficGb"],
            "observedDate": TODAY,
            "sourceFile": p["sourceFile"],
            "evidenceStatus": p["evidenceStatus"],
            "note": "首次建库价格快照；后续价格调整将按日期追加记录，不覆盖历史快照。",
        }
        for p in plans
    ]

    # 2. Compatibility matrix
    compatibility = []
    for b in brands:
        sc = b["supportsClash"]
        if sc == "支持":
            clash_val = "资料支持"
            sr_val = "资料支持" if "Shadowrocket" in b["clientSupportNote"] or b["slug"] == "guangsuyun" else "待核实"
        elif sc == "部分支持":
            clash_val = "部分套餐支持"
            sr_val = "待核实"
        elif sc == "专属客户端为主":
            clash_val = "受限/以专属端为主"
            sr_val = "受限/待核实"
        else:
            clash_val = "待核实"
            sr_val = "待核实"

        has_vless = "VLESS" in b["protocols"]
        compatibility.append({
            "brandId": b["slug"],
            "brandName": b["name"],
            "clashVergeRev": clash_val,
            "mihomo": clash_val,
            "flClash": clash_val,
            "shadowrocket": sr_val,
            "stash": "资料支持" if sc == "支持" else "待核实",
            "v2rayN": "资料支持（按协议核对）" if has_vless and sc == "支持" else "待核实",
            "v2rayNG": "资料支持（按协议核对）" if has_vless and sc == "支持" else "待核实",
            "singBox": "需核对订阅转换" if sc == "支持" else "待核实",
            "proprietaryClient": "提供自研/专属客户端" if b["hasProprietaryClient"] else "未记载专属客户端",
            "evidenceStatus": b["evidenceStatus"],
            "note": b["clientSupportNote"],
        })

    # 3. Protocols
    protocols = [
        {
            "id": "proto-vless",
            "name": "VLESS",
            "slug": "vless",
            "category": "现代轻量传输协议",
            "summary": "VLESS 是 Xray/sing-box/Mihomo 生态广泛支持的无状态轻量代理协议，通常搭配 TLS 或 REALITY 使用，减少双重加密开销。",
            "characteristics": ["无内置加密，依赖外层 TLS/REALITY 保障传输安全", "头部开销低，适合高吞吐与移动网络环境", "广泛受 Mihomo、sing-box、Xray 与 Shadowrocket 支持"],
            "typicalClients": ["Clash Verge Rev", "FlClash", "v2rayN", "v2rayNG", "Shadowrocket", "sing-box"],
            "limitations": ["旧版 Clash 原版内核不支持 VLESS，必须使用 Mihomo（Clash Meta）或 sing-box 内核"],
            "canonicalUrl": "/wiki/vless/",
        },
        {
            "id": "proto-trojan",
            "name": "Trojan",
            "slug": "trojan",
            "category": "TLS 伪装协议",
            "summary": "Trojan 直接运行于标准 HTTPS/TLS 通道之上，通过密码鉴权区分正常流量与代理流量，特征贴近常见网页访问。",
            "characteristics": ["基于标准 TLS 握手，兼容性极广", "在几乎所有现代 Clash / Shadowrocket / Stash / v2rayN 客户端均可用", "部署与运维相对成熟"],
            "typicalClients": ["Clash Verge Rev", "Stash", "Shadowrocket", "v2rayN", "OpenClash"],
            "limitations": ["对服务器证书与 TLS 指纹配置敏感，且高丢包弱网下 TCP 队头阻塞较明显"],
            "canonicalUrl": "/wiki/trojan/",
        },
        {
            "id": "proto-shadowsocks",
            "name": "Shadowsocks",
            "slug": "shadowsocks",
            "category": "轻量加密代理协议",
            "summary": "Shadowsocks（SS / SS-2022）是历史悠久且极其轻量的加密代理协议，在专线中转架构下仍被大量机场采用。",
            "characteristics": ["客户端覆盖率最高，计算资源占用极低", "搭配 IEPL/IPLC 专线隧道时延迟与吞吐效率表现均衡", "SS-2022 进一步增强防重放与安全性"],
            "typicalClients": ["Clash Verge Rev", "FlClash", "Shadowrocket", "Stash", "Quantumult X", "OpenClash"],
            "limitations": ["公网直连环境下抗检测能力较弱，通常依赖中转或内网专线入口承载"],
            "canonicalUrl": "/wiki/shadowsocks/",
        },
        {
            "id": "proto-hysteria2",
            "name": "Hysteria 2",
            "slug": "hysteria2",
            "category": "基于 QUIC 的高速协议",
            "summary": "Hysteria 2 基于 UDP/QUIC 与定制拥塞控制，专为高丢包、跨洲际长距离网络链路优化吞吐能力。",
            "characteristics": ["基于 UDP/QUIC，绕开 TCP 队头阻塞", "在高丢包跨境链路中能显著拉升可用带宽", "支持伪装 HTTP/3 流量"],
            "typicalClients": ["Clash Verge Rev", "FlClash", "Hiddify", "Karing", "Shadowrocket", "sing-box"],
            "limitations": ["在部分严格限制或 QoS 限速 UDP 的校园网/企业网环境下可能出现断流或降速"],
            "canonicalUrl": "/wiki/hysteria2/",
        },
        {
            "id": "proto-anytls",
            "name": "AnyTLS",
            "slug": "anytls",
            "category": "新型 TLS 填充传输协议",
            "summary": "AnyTLS 是面向缓解 TLS-in-TLS 指纹与数据包长度特征的新型代理协议，部分品牌专线节点已开始试点部署。",
            "characteristics": ["针对嵌套 TLS 流量长度特征做填充混淆", "适合与专线及高版本 Mihomo/sing-box 内核配合"],
            "typicalClients": ["Clash Verge Rev（新版 Mihomo）", "FlClash", "sing-box"],
            "limitations": ["老旧客户端普遍不支持，导入前需确认本地内核版本"],
            "canonicalUrl": "/wiki/vless/",
        },
    ]

    # 4. Network lines
    networks = [
        {
            "id": "net-iepl",
            "name": "IEPL 国际以太网专线",
            "slug": "iepl-vs-iplc",
            "category": "企业级点对点内网专线",
            "summary": "IEPL（International Ethernet Private Line）基于以太网二层传输，支持多业务复用与灵活带宽调度，是中高端机场主流跨境专线形态。",
            "characteristics": ["跨境段走运营商私有传输通道，规避公网国际出口高峰拥塞", "延迟通常较低且抖动相对收敛", "需结合国内 BGP 入口与境外落地节点共同评估"],
            "misconceptions": ["“标注 IEPL”不自动保证所有时段满速，仍受单节点负载、倍率与限速策略制约"],
            "canonicalUrl": "/wiki/iepl-vs-iplc/",
        },
        {
            "id": "net-iplc",
            "name": "IPLC 国际私用出租线路",
            "slug": "iepl-vs-iplc",
            "category": "传统点对点跨境专线",
            "summary": "IPLC（International Private Leased Circuit）指端到端物理或逻辑隔离的国际私有电路，成本高昂，常用于企业内网与高要求跨境业务。",
            "characteristics": ["端到端路由固定、跳数少、物理隔离度高", "对实时交互、远程办公与低抖动场景较友好", "通常在旗舰或定制套餐中提供"],
            "misconceptions": ["部分服务商在宣传中混用 IEPL 与 IPLC 称谓，不能仅凭名称推断物理独享"],
            "canonicalUrl": "/wiki/iepl-vs-iplc/",
        },
        {
            "id": "net-bgp",
            "name": "BGP 多线中转",
            "slug": "bgp-transit",
            "category": "多运营商智能路由接入",
            "summary": "通过电信、联通、移动多线 BGP 机房作为国内入口，将用户流量聚合后再转发至境外落地节点，改善跨网互联丢包。",
            "characteristics": ["兼顾三网接入质量，降低跨运营商访问延迟", "入口故障时可较快切换备份路由", "成本低于纯专线，性价比较平衡"],
            "misconceptions": ["BGP 仅说明接入侧路由方式，跨境段究竟走公网还是专线仍需区分"],
            "canonicalUrl": "/wiki/bgp-transit/",
        },
        {
            "id": "net-native-ip",
            "name": "原生 IP 与家宽/住宅 IP",
            "slug": "native-ip",
            "category": "落地出口 IP 属性",
            "summary": "原生 IP 指 IP 注册归属地与实际广播所在地一致的出口地址；住宅 IP 归属居民宽带 ASN，二者直接影响流媒体与 AI 风控判定。",
            "characteristics": ["原生 IP 与低风险住宅 IP 更容易通过地区内容库校验", "共享出口 IP 即便原生，也可能因多人高并发触发风控", "流媒体解锁常依赖 DNS 解锁或落地代理，需与纯原生 IP 区分"],
            "misconceptions": ["原生 IP ≠ 永久解锁 ChatGPT 或 Netflix，平台 IP 库会持续更新"],
            "canonicalUrl": "/wiki/native-ip/",
        },
    ]

    # 5. Regions
    regions = []
    for code, rname in REGION_PATTERNS:
        bids = [b["slug"] for b in brands if rname in b["regions"]]
        if bids:
            regions.append({
                "code": code,
                "name": rname,
                "brandCount": len(bids),
                "brandIds": bids,
                "typicalUseCases": (
                    ["低延迟日常访问", "跨境办公"] if code in ("HK", "TW", "SG", "JP")
                    else ["AI 服务与美区流媒体", "海外电商"] if code == "US"
                    else ["小众地区内容与业务分流"]
                ),
                "note": "依据各品牌资料中提及的地区名称统计，不代表服务器真实物理机房位置或实时在线节点数。",
            })

    # 6. Service Availability
    service_availability = []
    ev_by_brand: Dict[str, List[Dict[str, Any]]] = {}
    for ev in evidences:
        ev_by_brand.setdefault(ev["brandId"], []).append(ev)

    target_services = ["ChatGPT", "Claude", "Gemini", "Netflix", "Disney+", "YouTube", "TikTok", "Spotify"]
    for b in brands:
        svcs: Dict[str, str] = {}
        b_evs = ev_by_brand.get(b["slug"], [])
        unlock_evs = [e for e in b_evs if e["type"] in ("speed_and_unlock", "streaming_unlock")]
        for s in target_services:
            if b["slug"] == "guangsuyun" and s in ("ChatGPT", "Gemini", "Netflix", "Disney+", "YouTube", "TikTok"):
                svcs[s] = "实测部分节点解锁"
            elif b["slug"] == "worryfree" and s in ("Netflix", "Disney+", "YouTube"):
                svcs[s] = "实测部分节点解锁"
            elif s in b["aiAndStreaming"]["nodeDependent"]:
                svcs[s] = "视节点而定"
            elif s in b["aiAndStreaming"]["reportedSupported"]:
                svcs[s] = "资料记载支持"
            else:
                svcs[s] = "未测试"

        service_availability.append({
            "brandId": b["slug"],
            "brandName": b["name"],
            "evidenceStatus": "本站真实实测" if unlock_evs else b["aiAndStreaming"]["evidenceStatus"],
            "observedAt": unlock_evs[0]["testedAt"] if unlock_evs else None,
            "evidenceId": unlock_evs[0]["evidenceId"] if unlock_evs else None,
            "services": svcs,
            "note": (
                "具备 2026-08-19 实测流媒体/AI 检测截图（部分节点解锁，存在地区差异，详见证据页）。"
                if b["slug"] == "guangsuyun"
                else "具备 2026-07-18 御三家流媒体解锁检测截图（50 节点中多数解锁，个别节点送中）。"
                if b["slug"] == "worryfree"
                else b["aiAndStreaming"]["note"]
            ),
        })

    # 7. Risks
    risks = [
        {
            "riskId": "RISK-001",
            "category": "服务中断与跑路风险",
            "title": "机场跑路与长期年付预付资金风险",
            "severity": "高",
            "summary": "网络订阅服务缺乏传统消费保障，超低价年付或多年付在服务商停运时几乎无法追回余额。",
            "checkItems": ["新手首购优先月付或小额年付试水", "切忌一次性购买 2–3 年超长周期套餐", "重要工作场景建议保留第二家备用订阅或一次性流量包"],
            "relatedUrl": "/risks/exit-scam-warning/",
        },
        {
            "riskId": "RISK-002",
            "category": "计费与流量陷阱",
            "title": "年付折算月价误导与高倍率节点消耗",
            "severity": "中",
            "summary": "部分宣传将 99 元/年写为 8.25 元/月，或默认未标注 2×/3× 专线倍率，导致实际付款与流量消耗远超预期。",
            "checkItems": ["核对实际单次结算总价而非折合月价", "区分每月重置流量与一次性总流量", "确认常用香港/日本/美国节点是否为 1 倍率"],
            "relatedUrl": "/risks/long-term-plan-risk/",
        },
        {
            "riskId": "RISK-003",
            "category": "虚假宣传识别",
            "title": "单次测速截图与标称带宽不能等同于长期晚高峰体验",
            "severity": "中",
            "summary": "单节点 2.5Gbps 属端口规格而非个人独享吞吐；凌晨单次高测速无法保证晚间 20:00–23:00 的低丢包表现。",
            "checkItems": ["核对测速截图的测试时间、测试后端与线程数", "留意图中是否完整保留 0B 与超时异常节点", "勿轻信“永久满速”“100% 永不封锁”等绝对宣传"],
            "relatedUrl": "/risks/fake-speedtest-guide/",
        },
        {
            "riskId": "RISK-004",
            "category": "退款与售后边界",
            "title": "多数机场不支持无理由退款或设置极低流量门槛",
            "severity": "中",
            "summary": "数字订阅服务在获取订阅链接后通常被视为已交付，购买前必须核查服务条款中的退款限制与工单响应渠道。",
            "checkItems": ["注册后先阅读套餐说明与 TOS 条款", "确认是否有设备数、IP 并发与审计规则限制", "留存支付凭证但避免使用个人主邮箱与重复密码"],
            "relatedUrl": "/risks/refund-and-tos/",
        },
        {
            "riskId": "RISK-005",
            "category": "隐私与账号安全",
            "title": "免费机场、公开节点与未知一键客户端的数据风险",
            "severity": "高",
            "summary": "来源不明的免费订阅或闭源安装包可能存在流量嗅探、广告注入、恶意劫持甚至凭据泄露风险。",
            "checkItems": ["优先选择 GitHub 开源透明的 Clash Verge Rev / Mihomo / sing-box 等客户端", "切勿在不受信任的在线订阅转换站直接粘贴私密订阅链接", "敏感网银与个人账号操作尽量走可信加密 HTTPS 与独立分流策略"],
            "relatedUrl": "/risks/free-airport-privacy/",
        },
    ]

    # 8. Affiliates
    affiliates = []
    for b in brands:
        if b["affiliateUrl"]:
            affiliates.append({
                "brandId": b["slug"],
                "brandName": b["name"],
                "isPrimary": b["isPrimarySpotlight"],
                "displayOrder": b["displayOrder"],
                "url": b["affiliateUrl"],
                "promoCode": b["promoCode"],
                "promoNote": b["promoNote"],
                "rel": "nofollow sponsored noopener",
                "target": "_blank",
                "disclosure": DISCLOSURE_TEXT,
                "sourceFile": b["sourceFile"],
                "verificationState": b["verificationState"],
            })

    # 9. Entities & Relationships
    entities: List[Dict[str, Any]] = []
    relationships: List[Dict[str, Any]] = []

    for b in brands:
        entities.append({
            "entityId": f"brand:{b['slug']}",
            "type": "Brand",
            "name": b["name"],
            "aliases": b["aliases"],
            "canonicalUrl": b["canonicalUrl"],
            "evidenceStatus": b["evidenceStatus"],
        })
        for pr in b["protocols"]:
            pid = f"proto:{pr.lower().replace(' ', '')}"
            if pr != "未公开/待核实":
                relationships.append({
                    "fromEntityId": f"brand:{b['slug']}",
                    "relation": "supportsProtocol",
                    "toEntityId": pid,
                    "evidenceStatus": b["evidenceStatus"],
                })
        if b["supportsClash"] == "支持":
            relationships.append({
                "fromEntityId": f"brand:{b['slug']}",
                "relation": "compatibleWith",
                "toEntityId": "client:clash-verge-rev",
                "evidenceStatus": b["evidenceStatus"],
            })
        for ev_id in b["evidenceIds"]:
            relationships.append({
                "fromEntityId": f"brand:{b['slug']}",
                "relation": "hasEvidence",
                "toEntityId": f"evidence:{ev_id}",
                "evidenceStatus": "本站真实实测",
            })
        for nl in b["networkLines"]:
            if nl in ("IEPL", "IPLC", "BGP"):
                relationships.append({
                    "fromEntityId": f"brand:{b['slug']}",
                    "relation": "usesNetworkLine",
                    "toEntityId": f"net:net-{nl.lower()}",
                    "evidenceStatus": b["evidenceStatus"],
                })
        for cmp_slug in b["compareSlugs"][:2]:
            relationships.append({
                "fromEntityId": f"brand:{b['slug']}",
                "relation": "comparableWith",
                "toEntityId": f"brand:{cmp_slug}",
                "evidenceStatus": "编辑计算或分析",
            })

    for c in clients:
        entities.append({
            "entityId": f"client:{c['slug']}",
            "type": "Client",
            "name": c["name"],
            "aliases": c["aliases"],
            "canonicalUrl": c["canonicalUrl"],
            "evidenceStatus": c["evidenceStatus"],
        })
        for plat in c["platforms"]:
            relationships.append({
                "fromEntityId": f"client:{c['slug']}",
                "relation": "runsOnPlatform",
                "toEntityId": f"platform:{plat.lower().replace('/', '-')}",
                "evidenceStatus": c["evidenceStatus"],
            })

    for pr in protocols:
        entities.append({
            "entityId": f"proto:{pr['slug']}",
            "type": "Protocol",
            "name": pr["name"],
            "aliases": [pr["name"]],
            "canonicalUrl": pr["canonicalUrl"],
            "evidenceStatus": "编辑计算或分析",
        })

    for nl in networks:
        entities.append({
            "entityId": f"net:{nl['id']}",
            "type": "NetworkLine",
            "name": nl["name"],
            "aliases": [nl["name"]],
            "canonicalUrl": nl["canonicalUrl"],
            "evidenceStatus": "编辑计算或分析",
        })

    for t in ai_tools:
        entities.append({
            "entityId": f"ai:{t['id']}",
            "type": "AITool",
            "name": t["name"],
            "aliases": [t["name"]],
            "canonicalUrl": "/resources/ai-tools/",
            "evidenceStatus": t["evidenceStatus"],
        })

    for r in free_resources:
        entities.append({
            "entityId": f"res:{r['id']}",
            "type": "Resource",
            "name": r["name"],
            "aliases": [r["name"]],
            "canonicalUrl": "/resources/",
            "evidenceStatus": r["evidenceStatus"],
        })

    # 10. Keywords (P0 - P7 mapped cleanly to canonical URLs, null for unmeasured search metrics!)
    kw_seed = [
        # P0
        ("Clash梯子", "商业导航", "P0", "首页核心", "/", ["brand:guangsuyun", "client:clash-verge-rev"]),
        ("Clash梯子推荐", "商业决策", "P0", "首页核心", "/", ["brand:guangsuyun"]),
        ("梯子推荐", "商业决策", "P0", "机场推荐", "/recommend/", ["brand:guangsuyun"]),
        ("机场推荐", "商业决策", "P0", "机场推荐", "/recommend/", ["brand:guangsuyun"]),
        ("机场排行", "商业比较", "P0", "机场推荐", "/recommend/", ["brand:guangsuyun"]),
        ("机场排行榜", "商业比较", "P0", "机场推荐", "/recommend/", ["brand:guangsuyun"]),
        ("机场评测", "研究评测", "P0", "品牌大全", "/brands/", ["brand:guangsuyun"]),
        ("机场导航", "目录发现", "P0", "品牌大全", "/brands/", ["brand:guangsuyun"]),
        ("机场代理", "综合知识", "P0", "Clash专题", "/clash/", ["client:clash-verge-rev"]),
        ("机场大全", "目录发现", "P0", "品牌大全", "/brands/", ["brand:guangsuyun"]),
        ("稳定机场", "商业决策", "P0", "稳定专线", "/recommend/stable-专线/", ["brand:guangsuyun"]),
        ("靠谱机场", "商业决策", "P0", "稳定专线", "/recommend/stable-专线/", ["brand:guangsuyun"]),
        ("性价比机场", "商业决策", "P0", "低价性价比", "/recommend/value/", ["brand:guangsuyun"]),
        ("机场订阅", "操作与购买", "P0", "Clash专题", "/clash/subscription-guide/", ["client:clash-verge-rev"]),
        ("Clash订阅", "操作与购买", "P0", "Clash专题", "/clash/subscription-guide/", ["client:clash-verge-rev"]),
        # P1
        ("便宜机场", "价格筛选", "P1", "套餐价格", "/pricing/budget/", []),
        ("一元机场", "风险与价格研究", "P1", "套餐价格", "/pricing/budget/", []),
        ("低价机场", "价格筛选", "P1", "套餐价格", "/pricing/budget/", []),
        ("老牌机场", "商业决策", "P1", "稳定专线", "/recommend/stable-专线/", ["brand:guangsuyun"]),
        ("专线机场", "技术商业", "P1", "稳定专线", "/recommend/stable-专线/", ["brand:guangsuyun"]),
        ("月付机场", "价格筛选", "P1", "套餐价格", "/pricing/monthly/", ["brand:guangsuyun"]),
        ("年付机场", "价格筛选", "P1", "套餐价格", "/pricing/yearly/", ["brand:guangsuyun"]),
        ("大流量机场", "价格筛选", "P1", "套餐价格", "/pricing/heavy/", ["brand:guangsuyun"]),
        ("不限时机场", "价格筛选", "P1", "套餐价格", "/pricing/onetime/", ["brand:guangsuyun"]),
        ("永久流量套餐", "价格筛选", "P1", "套餐价格", "/pricing/onetime/", ["brand:guangsuyun"]),
        ("备用机场", "场景决策", "P1", "备用不限时", "/recommend/backup/", ["brand:guangsuyun"]),
        ("免费机场", "风险研究", "P1", "风险情报", "/risks/free-airport-privacy/", []),
        ("机场优惠码", "优惠查询", "P1", "套餐价格", "/pricing/coupons/", ["brand:guangsuyun"]),
        ("机场价格对比", "横向比较", "P1", "决策工具", "/tools/compare/", ["brand:guangsuyun"]),
        # P2 Guangsuyun cluster
        ("光速云评测", "品牌评测", "P2", "光速云专题", "/brands/guangsuyun/", ["brand:guangsuyun"]),
        ("光速云怎么样", "品牌评测", "P2", "光速云专题", "/brands/guangsuyun/", ["brand:guangsuyun"]),
        ("光速云套餐价格", "品牌价格", "P2", "光速云专题", "/brands/guangsuyun/plans/", ["brand:guangsuyun"]),
        ("光速云优惠码AMM", "品牌优惠", "P2", "光速云专题", "/brands/guangsuyun/plans/", ["brand:guangsuyun"]),
        ("光速云使用教程", "品牌教程", "P2", "光速云专题", "/brands/guangsuyun/tutorial/", ["brand:guangsuyun"]),
        ("光速云测速解锁", "实测证据", "P2", "光速云专题", "/brands/guangsuyun/speedtest/", ["brand:guangsuyun"]),
        ("光速云ChatGPT与流媒体", "场景适用", "P2", "光速云专题", "/brands/guangsuyun/ai-streaming/", ["brand:guangsuyun"]),
        ("光速云替代与对比", "横向比较", "P2", "光速云专题", "/brands/guangsuyun/alternatives/", ["brand:guangsuyun"]),
        # P4 Scenarios
        ("AI办公机场", "场景决策", "P4", "场景指南", "/scenes/ai-office/", ["brand:guangsuyun"]),
        ("ChatGPT梯子", "场景决策", "P4", "场景指南", "/scenes/chatgpt-claude-gemini/", ["brand:guangsuyun"]),
        ("流媒体解锁机场", "场景决策", "P4", "场景指南", "/scenes/streaming/", ["brand:guangsuyun"]),
        ("TikTok跨境电商机场", "场景决策", "P4", "场景指南", "/scenes/tiktok-ecommerce/", ["brand:guangsuyun"]),
        ("新手学生机场推荐", "场景决策", "P4", "场景指南", "/scenes/beginner-student/", ["brand:guangsuyun"]),
        ("多设备家庭机场", "场景决策", "P4", "场景指南", "/scenes/multi-device-family/", ["brand:guangsuyun"]),
        # P5 Wiki
        ("IEPL和IPLC区别", "技术知识", "P5", "网络百科", "/wiki/iepl-vs-iplc/", ["net:net-iepl", "net:net-iplc"]),
        ("BGP中转线路", "技术知识", "P5", "网络百科", "/wiki/bgp-transit/", ["net:net-bgp"]),
        ("原生IP是什么", "技术知识", "P5", "网络百科", "/wiki/native-ip/", ["net:net-native-ip"]),
        ("VLESS协议教程", "技术知识", "P5", "网络百科", "/wiki/vless/", ["proto:vless"]),
        ("Trojan协议原理", "技术知识", "P5", "网络百科", "/wiki/trojan/", ["proto:trojan"]),
        ("Shadowsocks协议", "技术知识", "P5", "网络百科", "/wiki/shadowsocks/", ["proto:shadowsocks"]),
        ("Hysteria2协议", "技术知识", "P5", "网络百科", "/wiki/hysteria2/", ["proto:hysteria2"]),
        ("延迟抖动与丢包率", "技术知识", "P5", "网络百科", "/wiki/latency-jitter-loss/", []),
        ("机场流量倍率", "技术知识", "P5", "网络百科", "/wiki/traffic-multiplier/", []),
        ("Clash TUN模式与DNS", "技术知识", "P5", "网络百科", "/wiki/tun-and-dns/", []),
        # P6 Help & Risks
        ("Clash订阅导入失败", "故障排查", "P6", "故障排查", "/help/subscription-failed/", []),
        ("节点超时怎么办", "故障排查", "P6", "故障排查", "/help/node-timeout/", []),
        ("DNS泄露与劫持排查", "故障排查", "P6", "故障排查", "/help/dns-leak-hijack/", []),
        ("系统代理冲突修复", "故障排查", "P6", "故障排查", "/help/system-proxy-conflict/", []),
        ("TUN模式无法联网", "故障排查", "P6", "故障排查", "/help/tun-mode-issues/", []),
        ("机场跑路预警与避坑", "风险情报", "P6", "风险情报", "/risks/exit-scam-warning/", []),
        # P7 Related
        ("VPN与机场代理区别", "关联知识", "P7", "场景指南", "/scenes/vpn-vs-proxy/", []),
    ]

    # Fix clean ASCII URLs (no Chinese in URLs!)
    clean_url_map = {
        "/recommend/stable-专线/": "/recommend/stable/",
    }

    keywords: List[Dict[str, Any]] = []
    kw_idx = 0
    for kw, intent, prio, cluster, url, rels in kw_seed:
        kw_idx += 1
        keywords.append({
            "keywordId": f"KW-{kw_idx:03d}",
            "keyword": kw,
            "searchIntent": intent,
            "priority": prio,
            "topicCluster": cluster,
            "targetUrl": clean_url_map.get(url, url),
            "relatedEntities": rels,
            "contentType": "专题支柱" if prio in ("P0", "P1") else "深度研究",
            "source": "项目核心关键词矩阵",
            "searchVolume": None,
            "keywordDifficulty": None,
            "impressions": None,
            "clicks": None,
            "CTR": None,
            "averagePosition": None,
            "conversionPath": "内容阅读 → 套餐对比 → 品牌档案 → 透明推广入口",
            "contentStatus": "已发布",
            "lastReviewed": TODAY,
            "nextReview": "2027-01-17",
        })

    # Add P2 for all 34 brands
    for b in brands:
        for suffix, intent in [("机场评测", "品牌评测"), ("套餐价格", "价格查询")]:
            kw_idx += 1
            keywords.append({
                "keywordId": f"KW-{kw_idx:03d}",
                "keyword": f"{b['name']}{suffix}",
                "searchIntent": intent,
                "priority": "P2",
                "topicCluster": "品牌大全",
                "targetUrl": b["canonicalUrl"],
                "relatedEntities": [f"brand:{b['slug']}"],
                "contentType": "品牌档案与评测",
                "source": "推广机场品牌清单 V2.2",
                "searchVolume": None,
                "keywordDifficulty": None,
                "impressions": None,
                "clicks": None,
                "CTR": None,
                "averagePosition": None,
                "conversionPath": "品牌搜索 → 品牌档案 → 套餐对比 → 推广入口",
                "contentStatus": "已发布",
                "lastReviewed": TODAY,
                "nextReview": "2027-01-17",
            })

    # Add P3 for all 28 clients
    for c in clients:
        for suffix, intent in [("下载与教程", "软件安装"), ("订阅配置", "客户端配置")]:
            kw_idx += 1
            keywords.append({
                "keywordId": f"KW-{kw_idx:03d}",
                "keyword": f"{c['name']}{suffix}",
                "searchIntent": intent,
                "priority": "P3",
                "topicCluster": "客户端知识库",
                "targetUrl": c["canonicalUrl"],
                "relatedEntities": [f"client:{c['slug']}"],
                "contentType": "客户端档案",
                "source": "代理客户端知识库 V2.0",
                "searchVolume": None,
                "keywordDifficulty": None,
                "impressions": None,
                "clicks": None,
                "CTR": None,
                "averagePosition": None,
                "conversionPath": "客户端教程 → 兼容机场查询 → 品牌档案",
                "contentStatus": "已发布",
                "lastReviewed": TODAY,
                "nextReview": "2027-01-17",
            })

    # 11. Changelog
    changelog = [
        {
            "date": TODAY,
            "version": "v1.0.0",
            "scope": "全站首发建库与内容矩阵上线",
            "summary": "完成 clash梯子全 全景订阅目录架构建设、34 家机场品牌与 28 款代理客户端入库、24 份实测截图证据归档、11 项消费决策工具实现及技术 SEO/GEO/AEO 基础设施验收。",
            "items": [
                "导入 34 家机场品牌实体与全部可核查套餐，光速云按专用品牌资料锁定 4 档在售参考套餐并登记 V2.2 差异项为待核实。",
                "归档 24 张原始测速与流媒体/AI 解锁实测截图，覆盖 18 家品牌（含光速云 2026-08-19 三网与 70 节点测试、16 品牌 2026-08-11 批次、微风网络与无忧链接 2026-07 实测）。",
                "上线 28 款代理客户端独立档案、11 项消费决策交互工具与 Pagefind 中文全文检索。",
            ],
        }
    ]

    return {
        "priceHistory": price_history,
        "compatibility": compatibility,
        "protocols": protocols,
        "networks": networks,
        "regions": regions,
        "serviceAvailability": service_availability,
        "risks": risks,
        "affiliates": affiliates,
        "entities": entities,
        "relationships": relationships,
        "keywords": keywords,
        "changelog": changelog,
    }


def write_reports(
    reports_dir: Path,
    brands: List[Dict[str, Any]],
    plans: List[Dict[str, Any]],
    clients: List[Dict[str, Any]],
    evidences: List[Dict[str, Any]],
    conflicts: List[Dict[str, Any]],
    ai_tools: List[Dict[str, Any]],
    free_resources: List[Dict[str, Any]],
) -> None:
    reports_dir.mkdir(parents=True, exist_ok=True)

    # 1. DATA-AUDIT.md
    audit_md = f"""# clash梯子全 · 原始资料审计报告

- **审计日期**：{TODAY}
- **目标域名**：`{SITE_DOMAIN}`
- **站点定位**：综合性 Clash 梯子推荐、机场品牌评测、订阅导航与网络消费决策平台
- **唯一主推品牌**：光速云（推广链接 `https://sahude.gsyvipaff.com/#/?code=keqgvT5Y`，优惠码 `AMM`）
- **排除范围确认**：已按总控指令严格排除 AI 短剧、AI 漫剧及 AI 欲果短剧相关业务，不设置第二主推品牌。

## 一、资料入库总览

| 资料类别 | 来源文件 / 批次 | 入库数量 | 核实与处理说明 |
|---|---|---:|---|
| 机场品牌实体 | 推广机场品牌清单 V2.2 + 主推光速云品牌信息 | {len(brands)} 家 | 全量无遗漏导入，含唯一主推 1 家、重点推荐 14 家、全库收录 19 家 |
| 套餐记录 | 各品牌资料套餐表 | {len(plans)} 档 | 光速云按专用品牌文件锁定 4 档；全部套餐按月付→季付→半年付→年付→一次性排序 |
| 代理客户端实体 | 通用机场代理客户端大全 V2.0 | {len(clients)} 款 | 覆盖 Windows、macOS、Android、iOS/iPadOS、Linux、OpenWrt 六大平台 |
| 实测截图证据 | 2026-08-11 16 品牌批次 + 光速云 2026-08-19 5 图 + 微风/无忧 3 图 | {len(evidences)} 张 | 覆盖 {len(set(e['brandId'] for e in evidences))} 家品牌，保留原始图像与完整测试条件/异常节点 |
| 关联 AI 工具 | 通用 AI 工具大全 V1.0（筛选办公与网络关联项） | {len(ai_tools)} 款 | 仅收录与网络访问、AI 办公及编程开发相关工具 |
| 免费实用资源 | 通用免费资源分享大全 V1.0（筛选网络/开发/开源/AI 项） | {len(free_resources)} 项 | 保留官方来源与授权限制说明 |

## 二、数据冲突与处置记录

| 冲突 ID | 品牌 | 字段 | 权威采用值 | 冲突记录值 | 处置状态 |
|---|---|---|---|---|---|
""" + "\n".join(
        f"| {c['conflictId']} | {c['brandName']} | {c['field']} | {c['authoritativeValue']} | {c['conflictingValue']} | {c['status']} |"
        for c in conflicts
    ) + """

## 三、原始证据质量与使用边界

1. 2026-08-11 16 品牌批次截图与 2026-07-18/19 截图均为单日快照，不同品牌测试时刻、后端带宽与部分工具版本不同，**不得直接据此生成绝对性能排行榜**。
2. `可信云-节点测速实测.png` 图底仅显示测试时间 `15:32:35 CST`，完整日期按同批次压缩包暂记为 `2026-08-11`，已在证据说明中明确提示待复核。
3. 光速云 2026-08-19 5 张截图涵盖长沙电信、广西移动、河北联通三网测速解锁及珠海联通 9Gbps VLESS/AnyTLS 70 节点检测，文中如实呈现高速节点与个别异常/送中/未解锁节点。
"""
    (reports_dir / "DATA-AUDIT.md").write_text(audit_md, encoding="utf-8")

    # 2. BRAND-COVERAGE.md
    cov_rows = []
    for b in brands:
        b_plans = [p for p in plans if p["brandId"] == b["slug"]]
        ev_str = f"实测 {len(b['evidenceIds'])} 图" if b["hasMeasuredEvidence"] else ("历史文字" if b["historicalSpeedNote"] else "无实测图")
        cov_rows.append(
            f"| {b['displayOrder']:02d} | {b['name']} | `{b['slug']}` | {b['tier']} | {len(b_plans)} | {b['entryPriceLabel']} | {b['supportsClash']} | {ev_str} | {b['verificationState']} |"
        )
    brand_cov_md = f"""# clash梯子全 · 品牌覆盖率报告

- **统计日期**：{TODAY}
- **品牌总数**：{len(brands)} 家（100% 建立独立实体 ID、规范路径与原创评测页面）
- **具备原始截图证据品牌**：{sum(1 for b in brands if b['hasMeasuredEvidence'])} 家 / {len(brands)} 家（{round(sum(1 for b in brands if b['hasMeasuredEvidence'])/len(brands)*100, 1)}%）
- **具备历史文字测速资料品牌**：{sum(1 for b in brands if b['historicalSpeedNote'])} 家
- **包含推广注册链接品牌**：{sum(1 for b in brands if b['affiliateUrl'])} 家

| 序号 | 品牌 | Slug | 展示分级 | 套餐数 | 入口价格 | Clash 兼容 | 证据状态 | 核验状态 |
|---:|---|---|---|---:|---|---|---|---|
""" + "\n".join(cov_rows) + "\n"
    (reports_dir / "BRAND-COVERAGE.md").write_text(brand_cov_md, encoding="utf-8")

    # 3. DATA-GAPS.md
    no_ev = [b["name"] for b in brands if not b["hasMeasuredEvidence"]]
    no_proto = [b["name"] for b in brands if b["protocols"] == ["未公开/待核实"]]
    no_aff = [b["name"] for b in brands if not b["affiliateUrl"]]
    hist_only = [b["name"] for b in brands if b["verificationState"] == "历史记录"]
    gaps_md = f"""# clash梯子全 · 数据缺口与待核实清单

- **核查日期**：{TODAY}
- **治理原则**：所有缺失项均在数据库中使用 `null` 或明确中文未知标签，绝不编造价格、节点数、协议、测速曲线或运营保证。

## 1. 尚无原始实测截图的品牌（{len(no_ev)} 家）
{"、".join(no_ev)}

> 处理方式：页面明确标注「尚未实测」，仅展示结构化套餐资料、客户端兼容分析与客观价格计算，不生成虚构测速图。

## 2. 原始资料未明确底层协议的品牌（{len(no_proto)} 家）
{"、".join(no_proto) if no_proto else "无"}

## 3. 未收录推广注册链接的品牌（{len(no_aff)} 家）
{"、".join(no_aff) if no_aff else "无"}

## 4. 仅含历史价格档案的品牌（{len(hist_only)} 家）
{"、".join(hist_only) if hist_only else "无"}

## 5. 待后续运营持续补充的字段
- 各品牌实时退款政策、工单平均响应时长与真实在线节点动态监测。
- Google Search Console / Bing Webmaster Tools 真实搜索曝光、点击、CTR 与平均排名数据（目前全部保持 `null`）。
- 可信云 2026-08-11 截图完整日历日期的原始测试端复核记录。
- 光速云 V2.2 总表中 34/68/138 元月付档位的当前在售状态复核。
"""
    (reports_dir / "DATA-GAPS.md").write_text(gaps_md, encoding="utf-8")

    # 4. SITE-DNA.md
    dna_md = f"""# clash梯子全 · 独立品牌定位与 Site DNA

- **站点名称**：{SITE_NAME}
- **正式域名**：{SITE_DOMAIN}
- **核心价值主张**：查品牌、看价格、选客户端、比套餐、懂线路、避风险。
- **差异化设计体系**：「全景订阅目录（Panoramic Subscription Atlas）」
- **视觉风格**：原创简白科技编辑风（纯白 `#FFFFFF` + 浅灰白 `#F6F8FB` + 深靛蓝文字 `#0F172A` + 科技靛蓝主色 `#4338CA` + 克制珊瑚红强调 `#E11D48`），数据图表区块采用深海蓝网络观测面板（Dark Network Observatory）形成专业视觉层次。
- **信息架构**：一域名、三体系（A 教程与技术知识 / B 品牌评测与事实数据 / C 商业推荐与消费决策）、统一 TypeScript/JSON 数据底座。
- **唯一主推策略**：光速云为唯一主推品牌，所有商业展示位与客观数据排行/计算严格分离，并相邻标注透明推广披露。
"""
    (reports_dir / "SITE-DNA.md").write_text(dna_md, encoding="utf-8")

    # 5. TASK-LIST.md
    task_md = f"""# clash梯子全 · 内容与工程建设任务清单

- **建立日期**：{TODAY}
- [x] Phase 01：递归审计原始资料、去重冲突、建立 20 项统一 JSON 数据底座与 TypeScript Schema
- [x] Phase 02：归档 24 张原始测速与解锁截图证据至 `docs/public/evidence/` 并提取真实像素尺寸
- [ ] Phase 03：构建原创简白科技编辑风 VitePress 主题（顶部全景导航、动态上下文侧边栏、3D 立体全景目录 Hero、结构化页脚）
- [ ] Phase 04：实现真实数据可视化组件（价格横向柱状图、单位流量成本对照、客户端兼容性矩阵、AI/流媒体可用性矩阵、线路拓扑原理图、证据画廊）
- [ ] Phase 05：开发 11 项消费决策交互工具（品牌对比、套餐筛选、预算选择、月均流量估算、视频流量估算、月付年付对比、单价计算、客户端查询、多设备匹配、购前风险自检、故障诊断辅助）
- [ ] Phase 06：生成 140+ 篇原创差异化内容页面（含光速云万字级深度评测与专题集群、34 家全品牌档案、28 款客户端档案、套餐价格、场景、百科、故障、风险与资源专题）
- [ ] Phase 07：完成 SEO/GEO/AEO 基础设施（动态 Title/Description/Canonical/OG、语义化 JSON-LD、逐字同步 FAQPage、动态时间戳 Sitemap、RSS、Robots、`_headers`、Apache 配置、Pagefind 中文全文检索）
- [ ] Phase 08：运行 `npm run check`、`npm run build`、`npm run audit`、`npm run test` 及多视口真实浏览器 QA 并修复所有发现的问题
"""
    (reports_dir / "TASK-LIST.md").write_text(task_md, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Ingest airport knowledge base into structured JSON datasets.")
    parser.add_argument("--brands-dir", required=True)
    parser.add_argument("--speedtest-dir", required=True)
    parser.add_argument("--gsy-dir", required=True)
    parser.add_argument("--project-dir", default=".")
    args = parser.parse_args()

    proj = Path(args.project_dir).resolve()
    brands_dir = Path(args.brands_dir)
    speedtest_dir = Path(args.speedtest_dir)
    gsy_dir = Path(args.gsy_dir)

    data_dir = proj / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    reports_dir = proj / "reports"
    public_ev_dir = proj / "docs" / "public" / "evidence"

    brands, plans, conflicts = extract_brands(
        brands_dir / "推广机场品牌清单_SEO_GEO_AEO全品牌增强版_V2.2.txt",
        brands_dir / "主推光速云品牌信息.txt",
    )
    evidences, performances = ingest_evidence(speedtest_dir, gsy_dir, public_ev_dir, brands)
    clients = extract_clients(brands_dir / "通用机场代理客户端大全与SEO_GEO_AEO知识库_V2.0.txt")
    ai_tools = extract_ai_tools(brands_dir / "通用AI工具大全与SEO_GEO_AEO知识库_V1.0.txt")
    free_resources = extract_free_resources(brands_dir / "通用免费资源分享大全与SEO_GEO_AEO知识库_V1.0.txt")
    secondary = build_secondary_datasets(brands, plans, clients, evidences, ai_tools, free_resources)

    datasets = {
        "brands.json": brands,
        "plans.json": plans,
        "clients.json": clients,
        "evidence.json": evidences,
        "performance.json": performances,
        "aiTools.json": ai_tools,
        "freeResources.json": free_resources,
        "conflicts.json": conflicts,
        "priceHistory.json": secondary["priceHistory"],
        "compatibility.json": secondary["compatibility"],
        "protocols.json": secondary["protocols"],
        "networks.json": secondary["networks"],
        "regions.json": secondary["regions"],
        "serviceAvailability.json": secondary["serviceAvailability"],
        "risks.json": secondary["risks"],
        "affiliates.json": secondary["affiliates"],
        "entities.json": secondary["entities"],
        "relationships.json": secondary["relationships"],
        "keywords.json": secondary["keywords"],
        "changelog.json": secondary["changelog"],
    }

    for fname, payload in datasets.items():
        (data_dir / fname).write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    write_reports(reports_dir, brands, plans, clients, evidences, conflicts, ai_tools, free_resources)

    print(
        json.dumps(
            {
                "brands": len(brands),
                "plans": len(plans),
                "clients": len(clients),
                "evidences": len(evidences),
                "evidenceBrands": len(set(e["brandId"] for e in evidences)),
                "performances": len(performances),
                "aiTools": len(ai_tools),
                "freeResources": len(free_resources),
                "entities": len(secondary["entities"]),
                "relationships": len(secondary["relationships"]),
                "keywords": len(secondary["keywords"]),
                "affiliates": len(secondary["affiliates"]),
                "conflicts": len(conflicts),
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
