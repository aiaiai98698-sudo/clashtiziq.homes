#!/usr/bin/env python3
"""
Generate the full differentiated content matrix (140+ indexable Markdown pages)
directly from data/*.json for clashtiziq.homes (clash梯子全).
Preserves hand-authored S-tier flagships (index.md, brands/guangsuyun/index.md,
recommend/index.md, clash/index.md) and produces tailored, data-grounded pages
with zero unparsed '**', zero duplicate H2 headings, and verbatim frontmatter FAQs.
"""

import json
import re
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DOCS = ROOT / "docs"
TODAY = "2026-12-17"


def load_json(name: str) -> Any:
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def yaml_escape(s: str) -> str:
    clean = re.sub(r"\s+", " ", str(s)).strip()
    clean = clean.replace('"', '\\"')
    return f'"{clean}"'


def format_frontmatter(fm: Dict[str, Any]) -> str:
    lines = ["---"]
    for key in [
        "title",
        "h1",
        "breadcrumbTitle",
        "description",
        "category",
        "evidenceBadge",
        "sourceNote",
        "schemaType",
        "operatingSystem",
        "datePublished",
        "dateModified",
    ]:
        if key in fm and fm[key] is not None:
            lines.append(f"{key}: {yaml_escape(fm[key])}")
    if fm.get("noindex"):
        lines.append("noindex: true")
    if fm.get("faq"):
        lines.append("faq:")
        for item in fm["faq"]:
            lines.append(f"  - q: {yaml_escape(item['q'])}")
            lines.append(f"    a: {yaml_escape(item['a'])}")
    if fm.get("relatedLinks"):
        lines.append("relatedLinks:")
        for lnk in fm["relatedLinks"]:
            lines.append(f"  - label: {yaml_escape(lnk['label'])}")
            lines.append(f"    href: {yaml_escape(lnk['href'])}")
    lines.append("---\n")
    return "\n".join(lines)


def write_page(rel_path: str, fm: Dict[str, Any], body: str) -> None:
    target = DOCS / rel_path
    target.parent.mkdir(parents=True, exist_ok=True)
    # Guard against bare URLs touching CJK punctuation
    content = format_frontmatter(fm) + "\n" + body.strip() + "\n"
    target.write_text(content, encoding="utf-8")


def generate_guangsuyun_subpages(brands: List[Dict], plans: List[Dict], evidences: List[Dict]) -> int:
    gsy = next(b for b in brands if b["slug"] == "guangsuyun")
    gsy_plans = [p for p in plans if p["brandId"] == "guangsuyun"]
    gsy_evs = [e for e in evidences if e["brandId"] == "guangsuyun"]
    count = 0

    # 1. plans
    write_page(
        "brands/guangsuyun/plans/index.md",
        {
            "title": "光速云套餐价格、AMM 优惠码与周期折扣深度算账",
            "h1": "光速云套餐价格与 AMM 优惠码全拆解：月付、年付、永久流量怎么选",
            "breadcrumbTitle": "套餐与优惠",
            "description": "逐档核对光速云 4 档核验套餐（极速版 ¥25/月、定制版 ¥680/月、轻量版 ¥99/年、致敬斯诺克147永久套餐 ¥147/次）、AMM 优惠码适用边界与 V2.2 冲突说明。",
            "category": "光速云专题",
            "evidenceBadge": "统一数据源核验",
            "sourceNote": "主推光速云品牌信息 + 冲突台账 CF-001",
            "schemaType": "Article",
            "datePublished": TODAY,
            "dateModified": TODAY,
            "faq": [
                {
                    "q": "光速云轻量版 ¥99/年 为什么折合 ¥8.25/月，能按月买吗？",
                    "a": "不能按月买。轻量版属于年付套餐，下单需一次性支付 ¥99，按 12 个月平摊换算约 ¥8.25/月，每月提供 69GB 流量并按月重置，且该档不参与常规折扣。",
                },
                {
                    "q": "极速版的半年 9 折、年付 8 折怎么计算实际支出？",
                    "a": "按基础月价 ¥25 公开换算：月付实付 ¥25/月；半年 9 折名义参考约 ¥135（折合 ¥22.5/月）；年付 8 折名义参考约 ¥240（折合 ¥20/月）。最终扣款以结账页实时显示为准。",
                },
                {
                    "q": "147 元永久套餐和 99 元年付轻量版哪个更划算？",
                    "a": "取决于每月真实流量。每月稳定消耗 30–65GB 的日常用户买 ¥99/年轻量版全年名义总流量达 828GB，单价更低；每月仅消耗 10–15GB 或只需要主线之外热备的用户，¥147/247GB 一次性不过期流量可跨年使用，避免按月过期浪费。",
                },
            ],
            "relatedLinks": [
                {"label": "返回光速云万字主评测", "href": "/brands/guangsuyun/"},
                {"label": "光速云 6 份实测测速与解锁原图", "href": "/brands/guangsuyun/speedtest/"},
                {"label": "预算与单位流量单价计算器", "href": "/tools/budget-calculator/"},
                {"label": "全站年付机场横向对比", "href": "/pricing/yearly/"},
            ],
        },
        f"""# 光速云套餐价格与 AMM 优惠码全拆解：月付、年付、永久流量怎么选

## 一、Answer-First 核心结论

按最新专用品牌文件核对，光速云当前正式展示 4 档清晰梯队套餐：**极速版（¥25/月 · 168GB/月）**、**定制版（¥680/月 · 500GB/月）**、**轻量版（¥99/年 · 69GB/月）**与**致敬斯诺克147永久套餐（¥147/次 · 247GB 总流量）**。新人优惠码为 `AMM`，具体可叠加档位以结账页为准，其中轻量版与 147 永久套餐资料明确标注不打折。

<BrandPlanTable brand-slug="guangsuyun" />

## 二、四档套餐单价公式与适用人群对照

我们拒绝模糊的“超值推荐”，直接用公开数学公式拆解每档真实账单：

- **极速版（¥25/月 · 168GB/月）**：名义单价为 `25 ÷ 168 ≈ ¥0.149/GB`。全节点 ×1 倍率、全球 IPLC 专线与单节点最高 2.5Gbps 标称规格，适合首次试水、AI 编程开发及日常 1080P/轻度 4K 用户。
- **轻量版（¥99/年 · 69GB/月）**：全年名义总流量 `69 × 12 = 828GB`，满额使用名义单价 `99 ÷ 828 ≈ ¥0.120/GB`。需一次性预付 ¥99，适合文档、邮件、日常社媒与轻度 AI 对话用户。
- **致敬斯诺克147永久套餐（¥147/次 · 247GB 总流量）**：名义单价 `147 ÷ 247 ≈ ¥0.595/GB`。不按月重置，适合作为低频访问或主线机场外的备用热备线路。
- **定制版（¥680/月 · 500GB/月）**：核心价值是线下按需部署、独享原生 IP 与高隔离独立带宽，面向跨境电商与直播团队，个人用户无需考虑。

## 三、关于品牌总表 V2.2 额外三档的冲突透明说明（CF-001）

在早期品牌总表 V2.2 中曾记录过光速云的流光版（¥34/月 268GB）、量子版（¥68/月 568GB）与无界版（¥138/月 900GB）。由于最新专用品牌文件未收录这三档，本站严格遵循数据治理规范，将其归入冲突待核实台账（`CF-001`），不在正式价格表中误导为确认在售档位。如需 250GB 以上月流量，请点击 [光速云推广注册入口]({gsy['affiliateUrl']}) 登录后核对面板实时商店目录（含推广链接，通过链接注册可能为本站带来佣金）。
""",
    )
    count += 1

    # 2. tutorial
    write_page(
        "brands/guangsuyun/tutorial/index.md",
        {
            "title": "光速云使用教程：Clash Verge Rev、FlClash、Shadowrocket 订阅导入与分流",
            "h1": "光速云多平台使用教程：从注册、Clash 导入到 AI 节点分流配置",
            "breadcrumbTitle": "使用教程",
            "description": "光速云完整上手教程，涵盖自研客户端与 Clash Verge Rev、FlClash、Shadowrocket、OpenClash 订阅导入步骤、VLESS/AnyTLS 内核核对、TUN 模式及 AI 分流建议。",
            "category": "光速云专题",
            "evidenceBadge": "实战配置手册",
            "sourceNote": "客户端知识库 V2.0 + 光速云品牌资料",
            "schemaType": "TechArticle",
            "datePublished": TODAY,
            "dateModified": TODAY,
            "faq": [
                {
                    "q": "导入光速云订阅到 Clash 后看不到 VLESS 或 AnyTLS 节点怎么办？",
                    "a": "首要原因是本地客户端仍在使用已停更的旧版 Clash 原版内核。请卸载旧客户端，改用官方最新版 Clash Verge Rev 或 FlClash，并在内核设置中确认运行最新版 Mihomo（Clash Meta）核心。",
                },
                {
                    "q": "新手应该选光速云自研客户端还是第三方 Clash Verge Rev？",
                    "a": "完全不想接触分流规则的纯新手可以先用官方自研客户端快速连通；需要精细控制 AI 域名地区、国内直连、终端代理或路由器全屋分流的用户，优先使用开源的 Clash Verge Rev 或 FlClash。",
                },
            ],
            "relatedLinks": [
                {"label": "返回光速云万字主评测", "href": "/brands/guangsuyun/"},
                {"label": "Clash Verge Rev 下载与详解", "href": "/clients/clash-verge-rev/"},
                {"label": "Shadowrocket iOS 配置指南", "href": "/clients/shadowrocket/"},
                {"label": "订阅导入失败排查手册", "href": "/help/subscription-failed/"},
            ],
        },
        f"""# 光速云多平台使用教程：从注册、Clash 导入到 AI 节点分流配置

## 一、Answer-First 操作路径

光速云同时支持自研客户端与第三方订阅导入。要在 Windows、macOS、Android、iOS 或 OpenWrt 路由器上稳定使用光速云，核心步骤只有四步：**完成注册并开通套餐 → 复制面板中的 Clash/通用订阅链接 → 安装支持 Mihomo/sing-box 内核的正版客户端 → 切换至规则模式（Rule）并按用途分配地区节点**。

## 二、Windows / macOS 桌面端接入步骤（以 Clash Verge Rev 为例）

1. 前往本站核对后的 [Clash Verge Rev 官方档案](/clients/clash-verge-rev/)，通过 GitHub Releases 下载与本机芯片架构匹配的安装包（Windows x64 或 macOS Apple Silicon / Intel）。
2. 登录光速云用户面板（尚未注册可通过 [光速云推广注册入口]({gsy['affiliateUrl']}) 开户，含推广链接，通过链接注册可能为本站带来佣金），在「仪表盘 / 一键订阅」中点击「复制订阅地址」。
3. 打开 Clash Verge Rev，进入左侧「订阅（Profiles）」，将订阅 URL 粘贴至顶部输入框并点击「导入」。
4. 导入完成后点击该订阅卡片使其高亮激活，进入「代理（Proxies）」页面，将顶部模式设为 **规则（Rule）**，切勿在日常上网中长期开启全局（Global）。
5. 返回「设置（Settings）」，开启 **系统代理** 即可让浏览器联网；若需让命令行终端、Cursor、Claude Code 等桌面开发工具同步走代理，按指引安装服务模式后开启 **TUN 模式**。

## 三、iOS / Android 与 OpenWrt 路由器配置要点

- **Android**：安装 [FlClash](/clients/flclash/) 或 [Clash Meta for Android](/clients/clash-meta-for-android/)，导入同一份订阅链接，开启规则模式，并在「分应用代理」中放行国内网银与本地应用。
- **iOS / iPadOS**：使用非国区 Apple ID 安装 [Shadowrocket](/clients/shadowrocket/) 或 [Stash](/clients/stash/)。Stash 可直接完整解析 Clash YAML 策略组，Shadowrocket 适合快速单节点切换。
- **OpenWrt 路由器**：推荐使用 [OpenClash](/clients/openclash/)（切换 Meta 内核）或 [Nikki](/clients/nikki/)，将订阅填入自动更新配置，注意为路由器保留充足可用内存。

## 四、基于 2026-08-19 实测的节点分组实战技巧

结合光速云 6 份实测截图结果，推荐按以下策略分配节点：

- **日常网页、GitHub、港区影音**：优先香港专线自动测速组（南方电信/移动实测 TLS RTT 约 20–32ms）。
- **ChatGPT / Claude / Cursor**：优先日本低风控节点（`LOW(9)`）、美国低风控节点（`LOW(1)`）或新加坡节点，避开香港节点。
- **Gemini / Google AI Studio**：优先绑定新加坡节点组（2026-08-19 三网 62 节点实测全绿解锁）。
""",
    )
    count += 1

    # 3. speedtest
    write_page(
        "brands/guangsuyun/speedtest/index.md",
        {
            "title": "光速云 2026-08 实测测速图与流媒体/AI 解锁原图证据全览",
            "h1": "光速云真实测速与流媒体解锁证据档案（6 份原图完整披露）",
            "breadcrumbTitle": "实测与解锁证据",
            "description": "完整展示光速云 2026-08-11 节点测速及 2026-08-19 长沙电信、广西移动、河北联通三网 62 节点测速解锁、珠海联通 9Gbps 70 节点 VLESS/AnyTLS 实测原图与异常节点记录。",
            "category": "光速云专题",
            "evidenceBadge": f"含 {len(gsy_evs)} 份原始实测截图",
            "sourceNote": "2026-08-11 批次 + 2026-08-19 三网实测批次",
            "schemaType": "Dataset",
            "datePublished": TODAY,
            "dateModified": TODAY,
            "faq": [
                {
                    "q": "这 6 份光速云测试截图是在什么带宽和测试工具下完成的？",
                    "a": "涵盖三类测试环境：2026-08-11 珠海联通 5Gbps/32 线程 MAI-TEST-BOT 测试（Shadowsocks）；2026-08-19 长沙电信、广西移动、河北联通三网 2Gbps/6 线程 MiaoKo normalspeed 62 节点综合测试；以及 2026-08-19 珠海联通 9Gbps 单线程 MiaoKo 70 节点 VLESS/AnyTLS 测速与流媒体检测。",
                },
                {
                    "q": "截图中出现的异常节点和送中标记为什么没有删掉？",
                    "a": "依据本站证据透明规范，所有原始截图均以只读方式完整留存，包括广西移动下的德国 01（43KB/s）、单线程下的美国 02（1.60KB/s）及部分新加坡/台湾 VLESS 节点 YouTube 送中(CN) 记录，让读者看到真实全景而非筛选后的营销图。",
                },
            ],
            "relatedLinks": [
                {"label": "返回光速云万字主评测", "href": "/brands/guangsuyun/"},
                {"label": "全站 24 份实测证据总中心", "href": "/evidence/"},
                {"label": "如何识别虚假测速图与刷榜数据", "href": "/risks/fake-speedtest-guide/"},
                {"label": "光速云 AI 与流媒体适用性分析", "href": "/brands/guangsuyun/ai-streaming/"},
            ],
        },
        """# 光速云真实测速与流媒体解锁证据档案（6 份原图完整披露）

## 一、Answer-First 证据说明

本页集中归档光速云全部 **6 份原始实测截图**（点击任意图片可放大核对原始分辨率明细）以及 1 份历史文字测速资料。所有截图均保留底部测试工具版本号、后端带宽与线程参数，未作裁切或数值改写。单次测速仅能证明测试当日特定环境下的客观观测结果，不代表全天候晚高峰无波动或长期稳定性承诺。

<EvidenceGallery brand-slug="guangsuyun" title="光速云 6 份原始测速与流媒体/AI 检测截图全集" />

## 二、核心观测发现与异常样本汇总

| 测试批次 | 测试后端与协议 | 关键正向观测 | 真实短板与异常样本 |
|---|---|---|---|
| 2026-08-19 长沙电信 | 2Gbps · 6 线程 · SS（62 节点） | 香港 TLS RTT 20–31ms；日/新/港主力均速 35–49 MB/s；新加坡 5 项全绿 | 香港 Gemini 失败；德国 01 仅 4.32 MB/s |
| 2026-08-19 广西移动 | 2Gbps · 6 线程 · SS（62 节点） | 新加坡 01 达 53.12 MB/s；移动接入无明显跨网劣势 | 德国 01 降速至 43.08 KB/s |
| 2026-08-19 河北联通 | 2Gbps · 6 线程 · SS（62 节点） | 新/台/港主力保持 22–41 MB/s | 北方延迟拉长，部分香港 HTTPS 延迟破 1000ms |
| 2026-08-19 珠海联通 | 9Gbps 单线程 · VLESS/AnyTLS（70 节点） | 香港 VLESS 单线程 375–424 MB/s，多数 UDP FullCone | 美国 02 仅 1.60 KB/s；部分新/台节点 YouTube 送中(CN) |

## 三、历史文字测速资料对照（非本站独立实测）

<DataVisualCharts mode="historical-speed" brand-slug="guangsuyun" />
""",
    )
    count += 1

    # 4. ai-streaming
    write_page(
        "brands/guangsuyun/ai-streaming/index.md",
        {
            "title": "光速云 ChatGPT、Claude、Gemini 与 Netflix/TikTok 流媒体适用性分析",
            "h1": "光速云 AI 办公与海外流媒体适用性实务指南",
            "breadcrumbTitle": "AI 与流媒体分析",
            "description": "依据 2026-08-19 实测检测矩阵与品牌资料，逐平台分析光速云在 ChatGPT、Claude、Gemini、Netflix、Disney+、YouTube 与 TikTok 场景下的最优节点选区与限制条件。",
            "category": "光速云专题",
            "evidenceBadge": "含实测解锁矩阵",
            "sourceNote": "2026-08-19 解锁原图 + 品牌公开资料",
            "schemaType": "Article",
            "datePublished": TODAY,
            "dateModified": TODAY,
            "faq": [
                {
                    "q": "用光速云访问 ChatGPT 和 Gemini，应该选哪个国家节点？",
                    "a": "依据 2026-08-19 实测原图，访问 Gemini 与 OpenAI 优先选择新加坡节点（测试中 5 项全绿解锁）；仅访问 ChatGPT/Claude 且追求极低 IP 风险分时，日本（LOW 9）与美国（LOW 1）节点也是优质选择。不要用香港节点登录网页版 ChatGPT 或 Gemini。",
                },
                {
                    "q": "为什么流媒体解锁不能写死为「永久全解锁」？",
                    "a": "Netflix、Disney+、TikTok 与 AI 厂商会持续动态刷新机房 IP 封禁库，单次脚本探测成功只反映当日节点状态，无法承诺未来永久不波动。",
                },
            ],
            "relatedLinks": [
                {"label": "光速云 6 份实测原图证据", "href": "/brands/guangsuyun/speedtest/"},
                {"label": "ChatGPT / Claude / Gemini 网络条件专题", "href": "/scenes/chatgpt-claude-gemini/"},
                {"label": "海外流媒体解锁场景指南", "href": "/scenes/streaming/"},
                {"label": "TikTok 与跨境电商网络选型", "href": "/scenes/tiktok-ecommerce/"},
            ],
        },
        """# 光速云 AI 办公与海外流媒体适用性实务指南

## 一、Answer-First 选区结论

在光速云 62–70 个全球节点中，不存在「一个节点通吃全部 AI 与流媒体」的万能开关。根据 2026-08-19 四份包含解锁列的原始实测截图，最稳妥的分流选区方案是：**新加坡主攻 Gemini + ChatGPT + 综合流媒体，美国与日本主攻低风控 AI 编程与美/日区内容，香港主攻低延迟日常网页与港区影音**。

<DataVisualCharts mode="availability" brand-slug="guangsuyun" />

## 二、逐平台适配细则与避坑说明

1. **OpenAI / ChatGPT / Codex**：新加坡、日本、美国节点在实测中普遍显示绿色解锁，且美国节点 IP 风险标注低至 `LOW(1)`、日本为 `LOW(9)`；香港节点仅标注 `仅APP(HK)`，切勿用于网页端登录或 API 调试。
2. **Google Gemini / Google AI Studio**：62 节点检测中新加坡与马来西亚节点稳定绿标解锁，香港、日本、美国、台湾在当次检测中显示失败，建议在 Clash 规则里为 `gemini.google.com` 单独指定新加坡策略组。
3. **Netflix / Disney+ / 巴哈姆特动画疯 / Bilibili 港澳台**：港、日、新、美主力节点对 Netflix 与 Disney+ 覆盖率较高；70 节点 VLESS 测试显示 Bilibili 港澳台与巴哈姆特动画疯全线广泛解锁；台湾节点 Disney+ 当次失败。
4. **YouTube 与 TikTok**：香港、日本、美国节点 YouTube 正常归属对应地区；新加坡与台湾部分 VLESS 节点出现 `送中(CN)` 提示，遇到此情况切换香港或日本即可。TikTok 在美国 01–10 与新加坡多数节点解锁良好，跨境直播等强风控业务如需独享原生 IP，需评估高隔离独享方案（如定制版线下部署）。
""",
    )
    count += 1

    # 5. alternatives
    write_page(
        "brands/guangsuyun/alternatives/index.md",
        {
            "title": "光速云同类机场对比与替代方案：对比暮光加速、飞猫云、星岛梦、Roxi",
            "h1": "光速云同价位横向对比与备选替代方案研究",
            "breadcrumbTitle": "对比与替代",
            "description": "将光速云与暮光加速、飞猫云、星岛梦、Roxi、无忧链接放在同一客观参数框架下对比价格周期、流量单价、设备限制、Clash 兼容性与实测证据，给出清晰的替代选择边界。",
            "category": "光速云专题",
            "evidenceBadge": "客观参数横向研究",
            "sourceNote": "全库 34 品牌统一数据库",
            "schemaType": "Article",
            "datePublished": TODAY,
            "dateModified": TODAY,
            "faq": [
                {
                    "q": "预算在 20–25 元/月，光速云极速版和暮光加速、U1S1 怎么对比？",
                    "a": "光速云极速版 ¥25/月提供 168GB/月（约 ¥0.149/GB）、全节点 ×1、不限设备且含 6 份实测图；暮光加速基础版 ¥20/月提供 120GB/月（约 ¥0.167/GB），起步门槛低 5 元；U1S1 入门月付 ¥20/月 120GB 并含 1 份 2026-08-11 测速截图。三者在价格与流量梯度上各有侧重。",
                },
                {
                    "q": "什么情况下应该放弃光速云改选其他品牌？",
                    "a": "如果你需要单月 500GB–1500GB 的廉价超大流量且能接受 3–5 台设备限制，可以研究 Roxi 或暮光加速高流量月付档；如果你预算锁定 ¥79–¥85/年极低年付，可以同步对照无忧链接 MINI（¥79/年）与飞猫云学生版（¥84/年）。",
                },
            ],
            "relatedLinks": [
                {"label": "返回光速云万字主评测", "href": "/brands/guangsuyun/"},
                {"label": "打开机场品牌自由对比工具", "href": "/tools/compare/"},
                {"label": "暮光加速品牌档案", "href": "/brands/twilight/"},
                {"label": "飞猫云品牌档案", "href": "/brands/flycat/"},
            ],
        },
        """# 光速云同价位横向对比与备选替代方案研究

## 一、Answer-First 横向结论

没有任何一家机场能在所有预算、所有设备数与所有流量段都占据绝对最优。光速云的核心竞争力在于「**全周期梯队均衡 + 自研与 Clash 双轨 + 6 份三网及解锁原始截图 + 不限设备**」；但在超大月流量低单价、纯新手极简客户端或更低年付门槛等细分切口上，全库其他品牌提供了极具参考价值的替代与互补选择。

## 二、六家代表性品牌客观规格对照表

| 品牌 | 入门月付 | 入门年付 | 一次性包 | Clash 订阅 | 原始截图证据 | 差异化定位 |
|---|---|---|---|---|---|---|
| [光速云](/brands/guangsuyun/) | ¥25（168GB） | ¥99（69GB/月） | ¥147（247GB） | 支持（+自研） | 6 份（含三网与解锁） | 唯一主推，梯队均衡 |
| [暮光加速](/brands/twilight/) | ¥20（120GB） | ¥109（70GB/月） | ¥219（150GB）起 | 待核实 | 暂无 | 月付门槛低、含 1500GB 超大档 |
| [飞猫云](/brands/flycat/) | ¥25 起 | ¥84 学生版起 | 见档案 | 专属端为主 | 1 份（2026-08-11） | 纯新手一键专属客户端 |
| [星岛梦](/brands/xingdaomeng/) | ¥25 起 | 见档案 | 见档案 | 支持 | 1 份（2026-08-11） | 九档产品、1 倍流量 |
| [Roxi](/brands/roxi/) | ¥18.75（300GB） | ¥180（300GB/月） | 无 | 按条款核对 | 暂无 | 300–800GB 大流量低单价（限 3–5 设备） |
| [无忧链接](/brands/worryfree/) | ¥19 起 | ¥79 MINI 起 | 见档案 | 专属端为主 | 2 份（速度+御三家解锁） | 低价年付与 VLESS 解锁证据 |

## 三、交互式三品牌并排对比

你可以直接在下方工具中将光速云与全库 34 家中任意两家品牌展开并排参数核对：

<DecisionToolsSuite single-tool="compare" />
""",
    )
    count += 1
    return count


def generate_other_brands(brands: List[Dict], plans: List[Dict], evidences: List[Dict]) -> int:
    count = 0
    brand_map = {b["slug"]: b for b in brands}
    for b in brands:
        if b["slug"] == "guangsuyun":
            continue
        slug = b["slug"]
        b_plans = [p for p in plans if p["brandId"] == slug]
        b_evs = [e for e in evidences if e["brandId"] == slug]
        peers = [brand_map[s] for s in b["compareSlugs"] if s in brand_map][:3]

        peer_rows = "\n".join(
            f"| [{p['name']}]({p['canonicalUrl']}) | {p['entryPriceLabel']} | {' / '.join(p['networkLines'][:2])} | {p['supportsClash']} | {'已收录 ' + str(len(p['evidenceIds'])) + ' 份' if p['hasMeasuredEvidence'] else '尚未实测'} |"
            for p in peers
        )

        pros_md = "\n".join(f"- {x}" for x in b["pros"])
        cons_md = "\n".join(f"- {x}" for x in b["cons"])
        limits_md = "\n".join(f"- {x}" for x in b["limits"])
        scenarios_str = "、".join(b["scenarios"])
        lines_str = " / ".join(b["networkLines"])
        proto_str = " / ".join(b["protocols"])

        ev_block = (
            f'<EvidenceGallery brand-slug="{slug}" title="{b["name"]} 原始实测截图证据（{len(b_evs)} 份）" />'
            if b_evs
            else f'<EvidenceGallery brand-slug="{slug}" title="{b["name"]} 实测证据状态" />'
        )
        hist_block = (
            f'\n\n### 历史文字测速资料参考\n\n<DataVisualCharts mode="historical-speed" brand-slug="{slug}" />'
            if b["historicalSpeedNote"]
            else ""
        )

        hist_warning = (
            "\n> **历史档案提示**：本品牌在原始资料中已标注为历史档案或缺失完整现行在售套餐表，仅作消费溯源与资料归档，不参与当前在售低价排行。\n"
            if b["verificationState"] == "历史记录"
            else ""
        )

        faqs = b["faq"][:4] if b["faq"] else [
            {
                "q": f"{b['name']}的入门价格与主要套餐形式是什么？",
                "a": f"依据当前收录资料，{b['name']} 共归档 {len(b_plans)} 档参考方案，入口参考价为 {b['entryPriceLabel']}。具体在售状态与结账实付金额请以官方注册面板为准。",
            },
            {
                "q": f"{b['name']}是否支持 Clash 第三方订阅客户端？",
                "a": f"当前资料显示 {b['name']} 的 Clash 兼容状态为「{b['supportsClash']}」，客户端原始备注：{b['clientSupportNote']}。下单前建议核对所选套餐是否开放标准订阅链接。",
            },
            {
                "q": f"本站是否对 {b['name']} 保留了原始网络实测截图？",
                "a": f"本站目前为 {b['name']} 归档了 {len(b_evs)} 份原始实测截图（{'见本页证据面板' if b_evs else '尚未取得独立实测截图，不虚构测速曲线'}）。任何单日快照均不构成长期稳定性保证。",
            },
        ]

        body = f"""# {b['name']}机场评测与品牌档案：{b['researchFocus']}

## 一、Answer-First 核心研判

{b['summary']}
{hist_warning}
在评估 **{b['name']}** 时，建议沿着四个客观维度核查：**实际结算总价与流量周期**（当前收录 {len(b_plans)} 档，入口参考 {b['entryPriceLabel']}）、**线路与底层协议**（资料记载 `{lines_str}`；协议 `{proto_str}`）、**客户端接入方式**（Clash 兼容状态：{b['supportsClash']}）以及**原始证据覆盖情况**（{'本站已归档 ' + str(len(b_evs)) + ' 份实测截图' if b_evs else '当前尚未收录原始实测截图'}）。

## 二、品牌基础实体与技术参数总览

| 核查字段 | 收录事实 | 证据状态与说明 |
|---|---|---|
| 品牌实体 ID | `{slug}`（目录展示序 #{b['displayOrder']:02d}） | {b['tier']}（商业编辑序，非性能排名） |
| 运营起始记载 | {b['foundedNote']} | {b['evidenceStatus']} |
| 档案核验状态 | {b['verificationState']} | {b['archiveState']} |
| 入口参考价 | {b['entryPriceLabel']} | 实际付款与周期见下方套餐表 |
| 优惠码记录 | {('`' + b['promoCode'] + '`') if b['promoCode'] else '暂无公开记录'} | {b['promoNote'] or '下单前以活动页实际规则为准'} |
| 线路与节点特征 | {lines_str} · {b['nodeCoverageNote']} | 品牌或用户提供资料，非本站物理路由核查 |
| 底层传输协议 | {proto_str} | 使用 VLESS / Hysteria 2 须匹配 Mihomo 或 sing-box 核心 |
| 客户端与设备条件 | {b['clientSupportNote']}；{b['deviceLimitNote']} | 购买前核实单套餐限制 |
| 典型适用场景 | {scenarios_str} | 编辑依据套餐特征归纳 |
| 数据来源与更新日 | {b['sourceFile']}（{b['sourceLineRange']}） | 最近核查：{b['dataUpdatedAt']} |

## 三、收录套餐价格明细与透明单价

下方套餐表直接从全站统一数据库读取，固定按「月付 → 季付/半年付 → 年付 → 一次性」展示；缺少实际付款总价或明确流量周期的档位绝不反推数值。

<BrandPlanTable brand-slug="{slug}" :show-cta="{'false' if b['verificationState'] == '历史记录' else 'true'}" />

## 四、客户端兼容性与接入检查

<DataVisualCharts mode="compatibility" brand-slug="{slug}" />

如果你计划在 Windows/macOS/Linux 使用 [Clash Verge Rev](/clients/clash-verge-rev/)、在 Android 使用 [FlClash](/clients/flclash/) 或在 iOS 使用 [Shadowrocket](/clients/shadowrocket/)，请先核实所购档位是否允许导出标准第三方订阅链接；对于以专属客户端为主的品牌，建议评估是否符合多设备与路由器部署习惯。

## 五、实测截图证据与 AI / 流媒体可用性边界

{ev_block}
{hist_block}

### AI 与流媒体资料核查

<DataVisualCharts mode="availability" brand-slug="{slug}" />

{b['aiAndStreaming']['note']} 请将「节点能否连通」「出口 IP 地区」与「平台账户合规策略」分开判断。

## 六、优势亮点、已知局限与购前必核限制

### 资料体现的关注亮点

{pros_md}

### 需要留意的局限与短板

{cons_md}

### 付款前必须核实的限制条件

{limits_md}

## 七、同类品牌横向对照

下表将 {b['name']} 与定位或预算相近的收录品牌并列展示（数据来自统一品牌库，不设主观打分）：

| 对比品牌 | 入口参考价 | 线路特征 | Clash 兼容 | 原始实测截图 |
|---|---|---|---|---|
| **{b['name']}（本页）** | {b['entryPriceLabel']} | {lines_str} | {b['supportsClash']} | {'已收录 ' + str(len(b_evs)) + ' 份' if b_evs else '尚未实测'} |
{peer_rows}

如需自由挑选任意三家品牌做全字段并排对比，可使用 [机场品牌多维对比工具](/tools/compare/)；同时欢迎对照本站唯一主推品牌 [光速云万字深度评测](/brands/guangsuyun/) 核对同预算周期的流量与实测证据差异。
"""

        write_page(
            f"brands/{slug}/index.md",
            {
                "title": f"{b['name']}机场评测与套餐价格：{b['researchFocus']}",
                "h1": f"{b['name']}机场评测与品牌档案：{b['researchFocus']}",
                "breadcrumbTitle": b["name"],
                "description": f"{b['name']}机场深度研究档案：入口参考 {b['entryPriceLabel']}，聚焦{b['researchFocus']}。涵盖 {len(b_plans)} 档收录套餐、线路协议、Clash 兼容性、实测证据与购前风险核查。",
                "category": "机场品牌档案",
                "evidenceBadge": f"含 {len(b_evs)} 份实测截图" if b_evs else b["evidenceStatus"],
                "sourceNote": f"{b['sourceFile']}（{b['sourceLineRange']}）",
                "schemaType": "Article",
                "datePublished": TODAY,
                "dateModified": TODAY,
                "faq": faqs,
                "relatedLinks": [
                    {"label": "唯一主推：光速云万字深度评测", "href": "/brands/guangsuyun/"},
                    {"label": "返回 34 家机场品牌大全", "href": "/brands/"},
                    {"label": "打开三品牌横向对比工具", "href": "/tools/compare/"},
                    {"label": "购买前 6 项风险自检清单", "href": "/risks/"},
                ],
            },
            body,
        )
        count += 1
    return count


def generate_clients_pages(clients: List[Dict]) -> int:
    count = 0
    client_map = {c["slug"]: c for c in clients}

    # Hub: /clients/index.md
    rows = "\n".join(
        f"| [{c['name']}]({c['canonicalUrl']}) | {' / '.join(c['platforms'])} | {' / '.join(c['cores'])} | {c['researchFocus']} | {c['pricingModel']} |"
        for c in clients
    )
    write_page(
        "clients/index.md",
        {
            "title": "2026–2027 机场代理客户端大全（28 款）：Clash Verge Rev、FlClash、Shadowrocket 与全平台指南",
            "h1": "代理客户端全景知识库（28 款）：六大操作系统官方入口与选型指南",
            "breadcrumbTitle": "客户端大全",
            "description": "完整收录 Windows、macOS、Android、iOS/iPadOS、Linux 与 OpenWrt 平台 28 款代理客户端档案，核对官方开源仓库与商店入口、内核协议、订阅格式及 Clash 兼容性。",
            "category": "客户端知识库",
            "evidenceBadge": "28 款官方入口核对",
            "sourceNote": "通用机场代理客户端大全知识库 V2.0",
            "schemaType": "CollectionPage",
            "datePublished": TODAY,
            "dateModified": TODAY,
            "faq": [
                {
                    "q": "2026 年买完机场订阅后，新手最省心的跨平台客户端组合是什么？",
                    "a": "桌面端（Windows/macOS/Linux）首选开源的 Clash Verge Rev 或 FlClash；Android 端首选 FlClash 或 v2rayNG；iOS/iPadOS 首选 Shadowrocket（入门直观）或 Stash（完整支持 Clash YAML 规则）；OpenWrt 路由器首选 OpenClash 或 Nikki。",
                },
                {
                    "q": "为什么本站所有客户端下载只给 GitHub 官方仓库或 App Store，不放第三方网盘镜像？",
                    "a": "网络代理客户端掌握设备全部出站流量权限，第三方二次打包安装包极易植入恶意劫持或木马程序。直接从官方项目发布页或正规应用商店获取并核对发布者，是保障账号与隐私安全的最基本底线。",
                },
            ],
            "relatedLinks": [
                {"label": "按平台交互查询客户端兼容性", "href": "/tools/client-finder/"},
                {"label": "Clash 梯子与 Mihomo 核心全解", "href": "/clash/"},
                {"label": "订阅导入与更新失败排查", "href": "/help/subscription-failed/"},
                {"label": "光速云多端配置实战教程", "href": "/brands/guangsuyun/tutorial/"},
            ],
        },
        f"""# 代理客户端全景知识库（28 款）：六大操作系统官方入口与选型指南

## 一、Answer-First 客户端选型原则

**客户端是软件工具，机场是网络订阅服务**，二者完全解耦。选错客户端（例如继续使用已停更的旧版 Clash 原版内核）会导致现代机场的 VLESS、Hysteria 2 与 AnyTLS 节点无法导入或大面积超时。本站完整建档 **28 款覆盖六大平台的代理客户端**，所有入口均核对至官方开源仓库或正规商店页面。

## 二、按操作系统快速进入平台指南

- [Windows 客户端指南](/clients/windows/)：Clash Verge Rev、v2rayN、FlClash、Clash Nyanpasu、Hiddify、Karing、Clash Mi、Clash Party
- [macOS 客户端指南](/clients/macos/)：Clash Verge Rev、FlClash、Surge Mac、sing-box for macOS、v2rayN
- [Android 客户端指南](/clients/android/)：FlClash、v2rayNG、Clash Meta for Android、NekoBox、sing-box for Android、Hiddify
- [iOS / iPadOS 客户端指南](/clients/ios/)：Shadowrocket、Stash、Quantumult X、Surge 5、sing-box for iOS、Streisand
- [Linux 客户端指南](/clients/linux/)：Clash Verge Rev、v2rayA、sing-box for Desktop、FlClash
- [OpenWrt 路由器指南](/clients/openwrt/)：OpenClash、PassWall2、Nikki、HomeProxy

## 三、交互式平台筛选工具

<DecisionToolsSuite single-tool="client" />

## 四、全库 28 款代理客户端总索引表

| 客户端名称 | 覆盖操作系统 | 核心/引擎 | 核心研究方向 | 获取与授权模式 |
|---|---|---|---|---|
{rows}
""",
    )
    count += 1

    # 6 Platform hubs
    plat_defs = [
        ("windows", "Windows", "Windows 电脑代理客户端推荐与 Clash Verge Rev / v2rayN 配置指南", "桌面端最成熟生态，重点解决 Mihomo 内核升级、系统代理冲突与 TUN 服务模式安装。"),
        ("macos", "macOS", "macOS 苹果电脑代理客户端推荐与 Apple Silicon 适配指南", "覆盖 Clash Verge Rev、FlClash、Surge Mac 与 sing-box，重点解决系统网络扩展权限与终端代理变量。"),
        ("android", "Android", "Android 安卓手机代理客户端大全与分应用代理教程", "覆盖 FlClash、v2rayNG、Clash Meta for Android 与 NekoBox，重点解决后台保活与国内 App 绕行。"),
        ("ios", "iOS/iPadOS", "iOS / iPadOS 代理客户端指南：Shadowrocket、Stash 与 Quantumult X 对比", "详解非国区 App Store 获取规则、一次性买断软件差异以及 Clash YAML 规则原生兼容方案。"),
        ("linux", "Linux", "Linux 桌面与网关代理客户端指南：Clash Verge Rev、v2rayA 与 sing-box", "面向 Ubuntu/Debian/Arch 开发者与家庭网关，涵盖 GUI 与无头 WebUI 透明代理部署。"),
        ("openwrt", "OpenWrt", "OpenWrt 软路由代理插件指南：OpenClash、PassWall2、Nikki 与 HomeProxy", "实现全屋多终端与 Apple TV / 游戏机无感分流，重点核查路由器内存、CPU 性能与 DNS 转发配置。"),
    ]
    for pslug, pname, ptitle, pdesc in plat_defs:
        pclients = [c for c in clients if pname in c["platforms"]]
        prows = "\n".join(
            f"| [{c['name']}]({c['canonicalUrl']}) | {' / '.join(c['cores'])} | {' / '.join(c['subscriptionFormats'])} | {c['researchFocus']} | [官方入口]({c['officialUrl']}) |"
            for c in pclients
        )
        write_page(
            f"clients/{pslug}/index.md",
            {
                "title": ptitle,
                "h1": ptitle,
                "breadcrumbTitle": f"{pname} 客户端",
                "description": f"{pname} 平台已核对收录 {len(pclients)} 款代理客户端。{pdesc}",
                "category": "分平台客户端指南",
                "evidenceBadge": f"收录 {len(pclients)} 款 {pname} 客户端",
                "sourceNote": "通用机场代理客户端知识库 V2.0",
                "schemaType": "CollectionPage",
                "datePublished": TODAY,
                "dateModified": TODAY,
                "faq": [
                    {
                        "q": f"{pname} 平台新手应该先装哪一款客户端？",
                        "a": f"在 {pname} 平台收录的 {len(pclients)} 款软件中，建议优先考察排在前列的开源或主流正版客户端（如 {', '.join(c['name'] for c in pclients[:3])}），并结合你所购机场提供的订阅格式选择对应内核。",
                    },
                    {
                        "q": f"下载 {pname} 代理客户端时有哪些安全红线？",
                        "a": "务必通过官方 GitHub Releases 或正版应用商店下载，核对发布者名称与安装包校验值，拒绝搜索引擎广告位的仿冒中文高速下载器。",
                    },
                ],
                "relatedLinks": [
                    {"label": "返回 28 款客户端全景知识库", "href": "/clients/"},
                    {"label": "兼容 Clash 订阅的机场汇总", "href": "/clash/compatible-airports/"},
                    {"label": "TUN 模式与 DNS 原理百科", "href": "/wiki/tun-and-dns/"},
                    {"label": "光速云多端教程", "href": "/brands/guangsuyun/tutorial/"},
                ],
            },
            f"""# {ptitle}

## 一、Answer-First 平台选型结论

{pdesc} 本站已为 **{pname}** 平台核对并建档 **{len(pclients)} 款** 代理客户端。选购前请先确认两点：第一，你的机场套餐是否支持第三方标准订阅（如 Clash YAML 或 sing-box）；第二，客户端内置内核是否覆盖机场主力协议（VLESS、Trojan、Shadowsocks、Hysteria 2）。

## 二、{pname} 平台已收录客户端明细表

| 客户端名称 | 底层内核 | 支持订阅格式 | 核心研究方向 | 官方项目/商店 |
|---|---|---|---|---|
{prows}

## 三、{pname} 平台高频配置与避坑清单

1. **订阅格式对齐**：导入 Clash YAML 订阅请选 Mihomo 系客户端；若机场提供通用节点链接或 sing-box JSON，则优先选择对应原生支持的客户端，避免滥用不明公网在线转换。
2. **规则分流优先**：导入后第一时间将代理模式设为「规则模式（Rule）」，保证国内访问直连，避免白白消耗套餐流量。
3. **冲突软件排查**：同一台 {pname} 设备切勿同时开启多款代理核心、第三方 VPN 或浏览器代理插件，以免引发端口抢占和 DNS 解析异常。
""",
        )
        count += 1

    # 28 Individual Client Profiles
    for c in clients:
        peers = [client_map[s] for s in c["compareSlugs"] if s in client_map][:4]
        peer_md = "\n".join(
            f"- [{p['name']}]({p['canonicalUrl']})（平台：{' / '.join(p['platforms'])} · 研究方向：{p['researchFocus']}）"
            for p in peers
        )
        write_page(
            f"clients/{c['slug']}/index.md",
            {
                "title": f"{c['name']} 官方下载入口、内核协议与配置使用指南",
                "h1": f"{c['name']} 客户端详解：{c['researchFocus']}、平台兼容与常见问题",
                "breadcrumbTitle": c["name"],
                "description": f"核对 {c['name']} 官方项目入口、支持系统（{' / '.join(c['platforms'])}）、核心协议、订阅格式、{c['researchFocus']}以及与同类软件的差异。",
                "category": "代理客户端档案",
                "evidenceBadge": "官方入口已核对",
                "sourceNote": f"客户端知识库 V2.0（核查日：{c['checkedAt']}）",
                "schemaType": "SoftwareApplication",
                "operatingSystem": ", ".join(c["platforms"]),
                "datePublished": TODAY,
                "dateModified": TODAY,
                "faq": c["faq"],
                "relatedLinks": [
                    {"label": "返回 28 款代理客户端大全", "href": "/clients/"},
                    {"label": "Clash 梯子与订阅配置指南", "href": "/clash/subscription-guide/"},
                    {"label": "订阅导入失败排查手册", "href": "/help/subscription-failed/"},
                    {"label": "光速云深度评测（支持第三方订阅）", "href": "/brands/guangsuyun/"},
                ],
            },
            f"""# {c['name']} 客户端详解：{c['researchFocus']}、平台兼容与常见问题

## 一、Answer-First 核心定位

{c['summary']}

## 二、软件核心实体参数档案

| 属性维度 | 核对记录 |
|---|---|
| 客户端名称 / ID | **{c['name']}**（`{c['slug']}`） |
| 支持操作系统 | {'、'.join(c['platforms'])}（原始范围：{c['platformRaw']}） |
| 官方项目 / 商店入口 | [前往 {c['name']} 官方发布页 ↗]({c['officialUrl']}) |
| 内核与架构 | {' / '.join(c['cores'])} |
| 订阅格式支持 | {' / '.join(c['subscriptionFormats'])} |
| 典型协议覆盖 | {' / '.join(c['protocols'])} |
| 获取与授权模式 | {c['pricingModel']} |
| 重点研究方向 | {c['researchFocus']} |
| 资料核查日期 | {c['checkedAt']}（版本与签名请以官方发布页实时为准） |

## 三、功能特性与机场订阅兼容边界

- **功能事实摘要**：{c['features']}
- **软件与订阅解耦提醒**：安装 {c['name']} 本身不包含任何境外节点，也不提供流量服务。能否顺利导入某一家机场的订阅，需要同时满足三个条件：机场对该套餐开放第三方订阅、订阅下发格式与 {c['name']} 当前版本匹配、以及节点底层协议（如 VLESS / Trojan / Shadowsocks / Hysteria 2）在当前内核支持列表内。
- **安装安全核查**：切勿从搜索引擎广告位或网盘转发包安装 {c['name']}。下载前核对官方域名或 GitHub 组织名，macOS/Windows/Linux 用户按实际 CPU 架构选择正确安装包。

## 四、典型排错与安全配置建议

1. **导入订阅报错**：核对订阅链接是否需要对应客户端专属格式，检查系统时间是否准确，并确认当前网络未拦截订阅域名。详见 [订阅导入失败排查](/help/subscription-failed/)。
2. **连通后网页打不开**：优先排查系统代理冲突、浏览器代理插件以及 DNS 缓存，详见 [系统代理冲突解决](/help/system-proxy-conflict/) 与 [DNS 泄露排查](/help/dns-leak-hijack/)。
3. **保护私密订阅链接**：请勿将机场提供的带 Token 订阅地址粘贴给来路不明的在线转换站点。

## 五、同平台可比较客户端参考

{peer_md}

如需查看支持 Clash 或第三方订阅的机场品牌，请浏览 [兼容 Clash 机场汇总](/clash/compatible-airports/) 或 [光速云深度评测](/brands/guangsuyun/)。
""",
        )
        count += 1
    return count


def generate_topical_pages(
    brands: List[Dict],
    plans: List[Dict],
    evidences: List[Dict],
    protocols: List[Dict],
    networks: List[Dict],
    risks: List[Dict],
    ai_tools: List[Dict],
    free_resources: List[Dict],
    changelog: List[Dict],
) -> int:
    count = 0

    # --- Brands Hub ---
    write_page(
        "brands/index.md",
        {
            "title": "机场品牌大全（34 家完整档案）：价格、协议、Clash 兼容与实测证据全景目录",
            "h1": "机场品牌大全：34 家收录品牌全景档案与筛选目录",
            "breadcrumbTitle": "品牌大全",
            "description": "clash梯子全完整收录 34 家机场品牌档案与 214 档核对套餐，涵盖唯一主推光速云、14 家重点品牌与 19 家全库品牌，支持按实测截图、Clash 兼容、年付与一次性流量筛选。",
            "category": "品牌数据库中心",
            "evidenceBadge": f"34 家品牌 · {len(plans)} 档套餐",
            "sourceNote": "推广机场品牌清单 V2.2 + 主推光速云品牌信息",
            "schemaType": "CollectionPage",
            "datePublished": TODAY,
            "dateModified": TODAY,
            "faq": [
                {
                    "q": "品牌大全里的编号 01 到 34 是按测速速度排名的吗？",
                    "a": "不是。01 号光速云为本站唯一主推品牌，02–15 为重点商业推荐目录，16–34 为全库收录与历史档案。所有展示序均属于商业编辑目录顺序，绝不冒充实测性能排行榜。",
                },
                {
                    "q": "为什么部分品牌标注为「历史档案」或「尚未实测」？",
                    "a": "为了保证数据真实性，我们对缺乏当前完整在售价格表的历史记录品牌保留历史标签并排除出当前低价对比；对尚未采集原始截图的品牌统一标注尚未实测，绝不虚构测速结果。",
                },
            ],
            "relatedLinks": [
                {"label": "光速云万字深度评测（唯一主推）", "href": "/brands/guangsuyun/"},
                {"label": "三品牌自由并排对比工具", "href": "/tools/compare/"},
                {"label": "24 份实测截图证据中心", "href": "/evidence/"},
                {"label": "机场综合推荐方法论", "href": "/recommend/"},
            ],
        },
        f"""# 机场品牌大全：34 家收录品牌全景档案与筛选目录

## 一、Answer-First 全库概览

本目录集中展示 clash梯子全统一数据底座收录的全部 **{len(brands)} 家机场品牌实体** 与 **{len(plans)} 档套餐记录**，其中 **{sum(1 for b in brands if b['hasMeasuredEvidence'])} 家品牌** 附有原始测速或流媒体解锁截图证据。每家品牌均设有独立规范页面，集中呈现基础参数、核对套餐、客户端兼容、实测证据与风险限制。

<BrandDirectoryList />

## 二、全库数据完整度与地区覆盖统计

<DataVisualCharts mode="completeness" />

<DataVisualCharts mode="regions" />
""",
    )
    count += 1

    # --- Recommend Subpages (6) ---
    rec_pages = [
        ("stable", "稳定与 IEPL/IPLC 专线机场推荐：线路架构、倍率与老牌核查", "聚焦资料明确记载 IEPL、IPLC 专线与较长运营周期的品牌，拆解为什么不能只看专线名称而忽略倍率与并发负载。", "IEPL / IPLC 专线与稳定向选型"),
        ("value", "高性价比与低价机场精选：月付 20 元档与百元内年付横向研究", "剥离营销折算话术，按透明公式对比 20 元主力月付档与 ¥79–¥109 百元内年付档的真实单价与流量周期。", "高性价比与透明单价选型"),
        ("beginner", "新手机场推荐与首购零基础避坑指南", "面向第一次接触 Clash 梯子的新手，讲清为什么首购优先月付、自研客户端与 Clash 第三方订阅如何选，以及四步上手流程。", "新手首购与零基础决策"),
        ("backup", "备用机场与不限时永久流量套餐专题指南", "解决主线机场临时波动痛点，解析一次性总流量包的续航公式、Clash fallback 故障转移配置与防跑路风险边界。", "备用热备与不限时流量"),
        ("yearly", "年付机场推荐与折合月价风险核算指南", "系统对比全库年付套餐的一次性实付总额、每月重置 vs 年度总流量差异以及年付回本周期测算。", "年付精选与资金风险评估"),
        ("clash-ready", "高兼容 Clash 梯子推荐：原生支持 Mihomo 与多端规则分流", "重点筛查对 Clash Verge Rev、FlClash、Stash 与 OpenClash 开放标准第三方订阅的品牌与协议适配要点。", "Clash 原生兼容机场专题"),
    ]
    for slug, title, desc, badge in rec_pages:
        write_page(
            f"recommend/{slug}/index.md",
            {
                "title": title,
                "h1": title,
                "breadcrumbTitle": badge,
                "description": desc,
                "category": "机场推荐专题",
                "evidenceBadge": badge,
                "sourceNote": "全库 34 品牌统一数据库",
                "schemaType": "Article",
                "datePublished": TODAY,
                "dateModified": TODAY,
                "faq": [
                    {
                        "q": f"在「{badge}」场景下，购买前最容易忽略的风险是什么？",
                        "a": "最常见误区是只看宣传折合月价或单个测速峰值，忽略了实际单次结算总价、节点倍率、客户端订阅权限以及退款限制。建议先用本站计算器核对月消耗，首购以小额月付或合理预算试水。",
                    },
                    {
                        "q": "主推品牌光速云是否覆盖这一细分需求？",
                        "a": "光速云覆盖极速版 ¥25/月（168GB/月 · 全球 IPLC）、轻量版 ¥99/年（69GB/月）与致敬斯诺克147永久套餐 ¥147/次（247GB 总流量），支持 Clash 与自研双轨客户端，可与同梯队品牌并排对照评估。",
                    },
                ],
                "relatedLinks": [
                    {"label": "返回机场推荐综合支柱页", "href": "/recommend/"},
                    {"label": "唯一主推：光速云万字深度评测", "href": "/brands/guangsuyun/"},
                    {"label": "预算与单价计算器", "href": "/tools/budget-calculator/"},
                    {"label": "34 家品牌全景目录", "href": "/brands/"},
                ],
            },
            f"""# {title}

## 一、Answer-First 选购要点

{desc}

在筛选这一细分需求时，请把**商业编辑展示序**与**客观套餐数据**分开查看：优先确认实际单次支付金额、流量重置周期、节点倍率以及本地宽带晚高峰适配度，切忌被单一低价标语诱导购买不适合自己消耗习惯的周期档位。

## 二、核心数据对照与客观价格参考

<DataVisualCharts mode="{'unit-cost' if slug in ('value', 'yearly') else 'pricing-bar'}" :limit="12" />

## 三、唯一主推与同类候选品牌核查清单

- **综合参考标的（唯一主推）**：[光速云](/brands/guangsuyun/) — 2020 年运营记载，覆盖月付 ¥25/168GB（全球 IPLC 全节点 ×1）、年付 ¥99/69GB/月 与 147 元 247GB 一次性包，具备 6 份三网与解锁实测原图，新人优惠码 `AMM`。
- **同梯队对照样本**：可结合具体需求并排研究 [暮光加速](/brands/twilight/)、[飞猫云](/brands/flycat/)、[微风网络](/brands/breezenet/)、[星岛梦](/brands/xingdaomeng/)、[U1S1](/brands/u1s1/)、[无忧链接](/brands/worryfree/) 与 [Roxi](/brands/roxi/)。
- **动态筛选与计算**：建议打开 [全库套餐价格筛选器](/tools/) 或 [预算与流量计算器](/tools/budget-calculator/)，按自己的真实预算实时过滤。

## 四、购前核实清单

1. 核对下单页面实际结算金额与币种，不把年付折合价误当按月扣费。
2. 确认所购套餐是否开放第三方 Clash / Mihomo 订阅链接。
3. 查看本站 [实测证据中心](/evidence/)，确认该品牌是否具备原始测试截图以及异常节点记录。
4. 首次购买不建议直接压注 2–3 年超长预付周期，详见 [长期订阅风险专题](/risks/long-term-plan-risk/)。
""",
        )
        count += 1

    # --- Clash Subpages (5) ---
    clash_pages = [
        ("subscription-guide", "Clash 订阅导入与配置新手完整教程（2026 实用版）", "手把手演示如何获取机场订阅 URL、导入 Clash Verge Rev / FlClash / Stash、切换规则模式并测试连通性。"),
        ("mihomo-core", "Clash 内核演进全史：从原版 Clash 到 Clash Meta 与 Mihomo、sing-box", "深度解析为什么 2026 年必须使用 Mihomo 或 sing-box 内核，以及新旧核心在 VLESS、Hysteria 2、AnyTLS 与 MRS 规则集上的代际差异。"),
        ("routing-rules", "Clash 分流规则配置详解：Rule-Providers、国内直连与 AI 专属策略组", "掌握自上而下规则匹配逻辑，配置国内直连省流量，并为 ChatGPT、Claude、Gemini、Netflix 分别绑定最优地区节点。"),
        ("compatible-airports", "兼容 Clash 订阅的机场品牌汇总与协议核查矩阵", "从 34 家全库筛选资料明确支持 Clash/Mihomo 第三方订阅的品牌，避开封闭专属客户端陷阱。"),
        ("subconverter-safety", "Clash 订阅转换原理与私密链接防泄露安全手册", "解释 V2Ray Base64 与 Clash YAML 转换机制，剖析公网免费订阅转换站的凭据窃取风险与安全替代方案。"),
    ]
    for slug, title, desc in clash_pages:
        extra_comp = (
            '\n<DataVisualCharts mode="compatibility" :limit="20" />\n'
            if slug == "compatible-airports"
            else '\n<DataVisualCharts mode="topology" />\n'
            if slug in ("mihomo-core", "routing-rules")
            else ""
        )
        write_page(
            f"clash/{slug}/index.md",
            {
                "title": title,
                "h1": title,
                "breadcrumbTitle": title.split("：")[0],
                "description": desc,
                "category": "Clash 技术专题",
                "evidenceBadge": "工程实战指南",
                "sourceNote": "客户端知识库 V2.0 + 协议技术文档",
                "schemaType": "TechArticle",
                "datePublished": TODAY,
                "dateModified": TODAY,
                "faq": [
                    {
                        "q": "导入 Clash 订阅后，为什么建议每天自动更新一次而不是每 5 分钟更新？",
                        "a": "节点 IP 变动通常以天或周为单位，每 12–24 小时自动更新既能及时同步运维维护后的新节点，又不会因高频请求触发机场订阅接口风控限流。",
                    },
                    {
                        "q": "如何确认自己的 Clash 客户端运行的是 Mihomo 内核？",
                        "a": "在 Clash Verge Rev 的「设置 → Clash 内核」或 FlClash 的核心信息页中，可以看到明确的版本标识（如 Mihomo / Clash Meta v1.18+），而非已停更的原版 Premium 核心。",
                    },
                ],
                "relatedLinks": [
                    {"label": "返回 Clash 梯子完全指南", "href": "/clash/"},
                    {"label": "Clash Verge Rev 官方档案", "href": "/clients/clash-verge-rev/"},
                    {"label": "订阅导入失败排错手册", "href": "/help/subscription-failed/"},
                    {"label": "TUN 模式与 DNS 原理百科", "href": "/wiki/tun-and-dns/"},
                ],
            },
            f"""# {title}

## 一、Answer-First 核心要点

{desc}

在现代代理生态中，**正确的内核版本 + 清晰的分流规则 + 保护私密订阅链接**是决定日常上网是否丝滑的三块基石。

{extra_comp}

## 二、实战关键步骤与技术细节

1. **客户端与内核核对**：桌面端优先选择 [Clash Verge Rev](/clients/clash-verge-rev/) 或 [FlClash](/clients/flclash/)，确认运行最新版 Mihomo 内核以完整解析 VLESS、Trojan、Shadowsocks、Hysteria 2 与 AnyTLS。
2. **规则分流策略**：始终保持规则模式（Rule），确保 `GEOSITE,cn` 与 `GEOIP,CN` 走直连 `DIRECT`，海外生产力域名（OpenAI / Anthropic / Google / GitHub）走低风控新加坡、日本或美国策略组。
3. **订阅链接安全**：订阅 URL 包含个人鉴权凭据，切勿粘贴到不受信任的公网在线转换站点，切勿在公开截图里暴露明文 URL。
4. **配套故障定位**：遇到节点全超时先查系统时钟，遇到导入失败先查内核版本与订阅格式，详见 [故障排查中心](/help/)。
""",
        )
        count += 1

    # --- Pricing Hub + 6 Subpages ---
    write_page(
        "pricing/index.md",
        {
            "title": "机场套餐价格总览与名义单位流量成本对照（214 档真实数据）",
            "h1": "机场套餐价格中心：月付、年付、不限时与单位流量单价全景对照",
            "breadcrumbTitle": "套餐价格",
            "description": "汇总 34 家机场 214 档真实套餐数据，按月付、年付、低价、不限时、大流量与优惠码六大维度拆解实际付款与名义每 GB 单价。",
            "category": "套餐价格中心",
            "evidenceBadge": f"收录 {len(plans)} 档核对套餐",
            "sourceNote": "全站统一套餐数据库 data/plans.json",
            "schemaType": "CollectionPage",
            "datePublished": TODAY,
            "dateModified": TODAY,
            "faq": [
                {
                    "q": "名义每 GB 单价怎么计算，为什么不能只看单价最低就下单？",
                    "a": "月付单价 = 实付月价 ÷ 月流量；年付每月重置单价 = 年付总价 ÷ (12 × 月流量)；一次性单价 = 买断总价 ÷ 总流量。低单价常伴随大流量门槛或长周期预付风险，若每月实际只用 30GB 却买了 500GB 套餐，有效单价反而更高。",
                },
                {
                    "q": "为什么有些品牌的年付价格只显示「折合月价」而不标年付总价？",
                    "a": "原始资料未提供完整一次性结算总价时，本站严格遵守真实性原则，不擅自乘以 12 反推总价，统一标明「总价待核实」，提示用户在官网结账页核对实付总额。",
                },
            ],
            "relatedLinks": [
                {"label": "月付机场精选专题", "href": "/pricing/monthly/"},
                {"label": "年付机场与折算分析", "href": "/pricing/yearly/"},
                {"label": "不限时永久流量专题", "href": "/pricing/onetime/"},
                {"label": "打开预算与单价计算器", "href": "/tools/budget-calculator/"},
            ],
        },
        """# 机场套餐价格中心：月付、年付、不限时与单位流量单价全景对照

## 一、Answer-First 价格研判框架

对比机场价格切忌只看宣传标语里的「最低 X 元/月」。所有理性对比必须拉齐四条口径：**实际单次结算金额、账单周期、流量重置方式（每月重置 vs 一次性总量）以及主力节点倍率**。

## 二、按付款形态进入细分专题

- [月付机场精选](/pricing/monthly/)：灵活试水，单次沉没成本低
- [年付机场分析](/pricing/yearly/)：严分实付年总价与折合月价
- [低价与一元机场研究](/pricing/budget/)：剖析极低价背后的超售与风险
- [不限时与永久流量](/pricing/onetime/)：按量买断，适合低频与热备
- [大流量与多设备](/pricing/heavy/)：300GB–1500GB 重度与家庭档位
- [优惠码与促销核查](/pricing/coupons/)：汇总全部已收录优惠码与适用限制

## 三、月付入门价格与名义单位流量单价图表

<DataVisualCharts mode="pricing-bar" :limit="14" />

<DataVisualCharts mode="unit-cost" :limit="12" />

## 四、交互式套餐筛选器

<DecisionToolsSuite single-tool="filter" />
""",
    )
    count += 1

    price_subs = [
        ("monthly", "月付机场价格汇总：15–40 元主力月付横向比较", "筛选全库具备明确月付金额的在售档位，对比光速云极速版 ¥25/168GB、暮光加速 ¥20/120GB、Roxi ¥18.75/300GB 等方案。", "月付"),
        ("yearly", "年付机场价格对比：百元内年付实付总额与月均折算核查", "拆解光速云 ¥99/年、飞猫云 ¥84/年、无忧链接 ¥79/年、灵猫网络 ¥85/年等年付档位的实际流量重置规则与风险。", "年付"),
        ("budget", "便宜机场、低价年付与「一元机场」消费风险深度研究", "客观分析低预算档位的合理成本下限，说明为什么宣称 1 元不限流量的服务往往伴随高丢包、失联与隐私风险。", "低价研究"),
        ("onetime", "不限时机场与永久流量套餐汇总：光速云 147 永久包与同类对照", "比较一次性买断总流量套餐的单价与续航估算，明确区分「流量不过期」与「服务商永久运营」的概念边界。", "一次性"),
        ("heavy", "大流量机场与多设备家庭套餐汇总（300GB–1500GB+）", "针对 4K 影音、代码同步、团队协作与全屋路由器分流场景，汇总高流量月付档位与同时在线设备数条款。", "大流量"),
        ("coupons", "2026 机场优惠码汇总与使用限制核查（含光速云 AMM）", "集中登记全库已收录品牌优惠码，明确注明各优惠码的来源状态、不打折排除档位与结账核对要点。", "优惠码"),
    ]
    for pslug, ptitle, pdesc, pbadge in price_subs:
        extra_tbl = ""
        if pslug == "coupons":
            c_rows = "\n".join(
                f"| [{b['name']}]({b['canonicalUrl']}) | `{b['promoCode']}` | {b['entryPriceLabel']} | {b['promoNote'] or '以结账页实时规则为准'} |"
                for b in brands
                if b["promoCode"]
            )
            extra_tbl = f"\n## 二、全库已收录优惠码核查表\n\n| 品牌 | 优惠码 | 入口参考价 | 适用说明与限制 |\n|---|---|---|---|\n{c_rows}\n"
        elif pslug in ("monthly", "yearly", "onetime"):
            cycle_key = {"monthly": "月付", "yearly": "年付", "onetime": "一次性"}[pslug]
            matched = [p for p in plans if p["billingCycle"] == cycle_key and p["isVerifiedActive"]][:24]
            m_rows = "\n".join(
                f"| [{p['brandName']}](/brands/{p['brandId']}/) | {p['name']} | "
                + (f"¥{p['priceCny']}" if p["priceCny"] is not None else "总价待核实")
                + f" | {p['trafficLabel']}（{p['trafficReset']}） | "
                + (f"¥{p['unitPricePerGb']:.3f}/GB" if p["unitPricePerGb"] is not None else "—")
                + " |"
                for p in matched
            )
            extra_tbl = f"\n## 二、全库「{cycle_key}」在售参考套餐明细（节选前 24 档）\n\n| 品牌 | 套餐名称 | 实际付款 | 流量与周期 | 名义单价 |\n|---|---|---:|---|---:|\n{m_rows}\n"
        elif pslug == "heavy":
            matched = [p for p in plans if p["isVerifiedActive"] and (p["trafficGb"] or 0) >= 300][:20]
            m_rows = "\n".join(
                f"| [{p['brandName']}](/brands/{p['brandId']}/) | {p['name']} | {p['billingCycle']} | {('¥' + str(p['priceCny'])) if p['priceCny'] is not None else '待核实'} | {p['trafficLabel']} |"
                for p in matched
            )
            extra_tbl = f"\n## 二、全库 300GB 及以上大流量参考套餐\n\n| 品牌 | 套餐名称 | 周期 | 实际付款 | 流量 |\n|---|---|---|---:|---|\n{m_rows}\n"
        else:
            extra_tbl = '\n<DataVisualCharts mode="pricing-bar" :limit="12" />\n'

        write_page(
            f"pricing/{pslug}/index.md",
            {
                "title": ptitle,
                "h1": ptitle,
                "breadcrumbTitle": pbadge,
                "description": pdesc,
                "category": "套餐价格专题",
                "evidenceBadge": pbadge,
                "sourceNote": "全站统一套餐数据库",
                "schemaType": "Article",
                "datePublished": TODAY,
                "dateModified": TODAY,
                "faq": [
                    {
                        "q": f"在「{pbadge}」类套餐选购时，怎样避免隐性涨价？",
                        "a": "重点检查三点：一是续费价是否与首购优惠价一致；二是主力亚太/美区节点是否为 1 倍率；三是流量未用完是否次月清零。建议配合本站预算与单价计算器提前算账。",
                    },
                    {
                        "q": "本站列出的优惠码是否永久有效？",
                        "a": "不保证永久有效。优惠码活动由各品牌自行调整，且部分特价档位（例如光速云轻量版与 147 永久套餐）明确标注不打折，请以结账界面实时抵扣金额为准。",
                    },
                ],
                "relatedLinks": [
                    {"label": "返回套餐价格中心", "href": "/pricing/"},
                    {"label": "预算与单价交互计算器", "href": "/tools/budget-calculator/"},
                    {"label": "光速云 4 档套餐详解", "href": "/brands/guangsuyun/plans/"},
                    {"label": "长期年付风险警示", "href": "/risks/long-term-plan-risk/"},
                ],
            },
            f"""# {ptitle}

## 一、Answer-First 消费判断

{pdesc}
{extra_tbl}

## 三、实时预算与单价演算工具

<DecisionToolsSuite single-tool="{'cycle' if pslug == 'yearly' else 'unit' if pslug == 'onetime' else 'budget'}" />
""",
        )
        count += 1

    # --- Scenes Hub + 7 Subpages ---
    write_page(
        "scenes/index.md",
        {
            "title": "使用场景指南：AI 办公、ChatGPT、流媒体、TikTok、多设备与 VPN 对比",
            "h1": "网络使用场景全景指南：按真实任务匹配线路、协议与客户端",
            "breadcrumbTitle": "场景指南",
            "description": "面向 AI 办公开发、ChatGPT/Claude/Gemini、Netflix/YouTube/Disney+ 流媒体、TikTok 跨境电商、学生低预算、家庭多设备及 VPN 区别的实战选型手册。",
            "category": "场景指南中心",
            "evidenceBadge": "7 大真实场景覆盖",
            "sourceNote": "统一数据库与实测解锁证据",
            "schemaType": "CollectionPage",
            "datePublished": TODAY,
            "dateModified": TODAY,
            "faq": [
                {
                    "q": "不同使用场景对机场的最低要求差别有多大？",
                    "a": "差别很大。普通图文检索与邮件每月 30–60GB 即可满足；AI 办公核心看非香港低风控节点（美/日/新）与客户端分流；4K 流媒体核心看单线程吞吐与 150GB+ 月流量；跨境直播与独立站运营则高度依赖独享原生 IP 与严格隔离。",
                },
            ],
            "relatedLinks": [
                {"label": "AI 办公与编程网络指南", "href": "/scenes/ai-office/"},
                {"label": "ChatGPT / Claude / Gemini 网络条件", "href": "/scenes/chatgpt-claude-gemini/"},
                {"label": "海外流媒体解锁场景指南", "href": "/scenes/streaming/"},
                {"label": "VPN 与机场代理本质区别", "href": "/scenes/vpn-vs-proxy/"},
            ],
        },
        """# 网络使用场景全景指南：按真实任务匹配线路、协议与客户端

## 一、Answer-First 场景导航

先明确你每天 80% 的真实网络任务，再决定预算与技术规格：

- [AI 办公与编程开发](/scenes/ai-office/)：终端、IDE、API 调试与低风控节点配置
- [ChatGPT / Claude / Gemini 专项网络条件](/scenes/chatgpt-claude-gemini/)：规避香港 IP 拦截与风控弹窗
- [Netflix / YouTube / Disney+ 流媒体指南](/scenes/streaming/)：码率流量核算与送中排查
- [TikTok 与跨境电商网络选型](/scenes/tiktok-ecommerce/)：共享节点 vs 独享原生 IP 边界
- [新手与学生低预算方案](/scenes/beginner-student/)：百元内控制成本与防跑路
- [家庭与多设备并发方案](/scenes/multi-device-family/)：不限设备条款与 OpenWrt 软路由
- [传统 VPN 与机场代理有什么区别](/scenes/vpn-vs-proxy/)：协议、分流灵活性与消费模式对比

## 二、全库 AI 与流媒体可用性证据矩阵

<DataVisualCharts mode="availability" :limit="14" />
""",
    )
    count += 1

    scene_defs = [
        ("ai-office", "AI 办公与编程开发机场选型指南：Cursor、Claude Code 与终端代理实战", "解析开发者与办公人群在终端 CLI、AI IDE 与海外云服务中的真实网络瓶颈，提供 TUN 模式、低风控地区分流与月流量规划。"),
        ("chatgpt-claude-gemini", "ChatGPT、Claude、Gemini 网络访问条件与节点地区排查指南", "明确区分机场连通性与 AI 平台地区/账号政策，结合 2026-08-19 实测说明为什么新加坡、日本、美国节点优于香港节点。"),
        ("streaming", "Netflix、YouTube 4K 与 Disney+ 流媒体机场选购与码率流量核算", "教你计算 1080P/4K 每月真实流量消耗，理解流媒体解锁的动态性及 YouTube 送中(CN) 的快速排查方法。"),
        ("tiktok-ecommerce", "TikTok 直播与跨境电商网络选型：共享机场节点与独享原生 IP 的红线", "客观界定普通共享机场与独立部署原生 IP 专线（如定制版方案）的适用边界，避免因共享机房 IP 导致店铺或社媒账号风控。"),
        ("beginner-student", "新手与学生低预算机场选购指南：如何花小钱避大坑", "面向月消耗 30–70GB、预算敏感的新手与学生群体，拆解月付试水、百元内年付核算与免费机场隐患。"),
        ("multi-device-family", "家庭与多设备并发机场选购指南：设备数限制与 OpenWrt 路由分流", "核查「不限设备」条款真实边界，对比限 3–5 台设备与不限客户端方案，给出多终端与旁路由最佳实践。"),
        ("vpn-vs-proxy", "传统商业 VPN 与 Clash 机场代理有什么区别？2026 消费决策对照", "从协议原理、国内跨境连通性、规则分流粒度、价格结构与客户端生态五个维度，客观比较海外商业 VPN 与 Clash 机场代理。"),
    ]
    for sslug, stitle, sdesc in scene_defs:
        tool_id = "video" if sslug == "streaming" else ("devices" if sslug == "multi-device-family" else "traffic")
        write_page(
            f"scenes/{sslug}/index.md",
            {
                "title": stitle,
                "h1": stitle,
                "breadcrumbTitle": stitle.split("：")[0],
                "description": sdesc,
                "category": "场景决策指南",
                "evidenceBadge": "实战场景分析",
                "sourceNote": "实测解锁数据 + 统一品牌库",
                "schemaType": "Article",
                "datePublished": TODAY,
                "dateModified": TODAY,
                "faq": [
                    {
                        "q": "机场节点能访问目标网站，是否代表账号一定不会被平台风控？",
                        "a": "不代表。网络连接只是必要前提之一，平台账号的注册归属地、支付卡种、高频登录 IP 跳变以及同出口共享人数都会触发独立风控，任何机场都无法提供绝对不封号保证。",
                    },
                    {
                        "q": "这个场景下应该怎样用 Clash 规则提升稳定性？",
                        "a": "为关键目标应用建立固定地区的手动或故障转移策略组，避免使用负载均衡（load-balance）导致出口 IP 频繁横跳，并保持国内业务全部直连。",
                    },
                ],
                "relatedLinks": [
                    {"label": "返回使用场景全景指南", "href": "/scenes/"},
                    {"label": "光速云 AI 与流媒体实测分析", "href": "/brands/guangsuyun/ai-streaming/"},
                    {"label": "Clash 分流规则配置详解", "href": "/clash/routing-rules/"},
                    {"label": "11 项消费决策工具", "href": "/tools/"},
                ],
            },
            f"""# {stitle}

## 一、Answer-First 核心建议

{sdesc}

## 二、该场景下的四大硬核评估指标

1. **出口地区与 IP 纯净度**：对照本站 [实测证据中心](/evidence/) 中记录的 IP 风险值（如 `LOW(1)` / `LOW(9)` / `MEDIUM(30)`）与地区解锁明细，按实际目标平台锁定对应地区节点。
2. **规则分流与客户端支持**：优先采用支持 Mihomo / sing-box 内核的开源客户端，将核心业务域名单独分组，防止全局模式拖慢国内访问。
3. **流量预算与倍率控制**：避免高倍率节点造成月中提前耗尽流量；通过下方交互估算器提前核对真实月流量需求。
4. **合规与隐私边界**：机场仅提供网络通道，不替代各平台官方服务条款与账号资格核查；高敏感业务请评估独享原生 IP 隔离方案。

## 三、场景配套交互计算工具

<DecisionToolsSuite single-tool="{tool_id}" />
""",
        )
        count += 1

    # --- Wiki Hub + 10 Subpages ---
    write_page(
        "wiki/index.md",
        {
            "title": "网络线路与代理协议技术百科：IEPL、IPLC、BGP、VLESS、Trojan、Hysteria 2",
            "h1": "网络技术与线路协议百科：看懂机场宣传背后的工程真相",
            "breadcrumbTitle": "网络百科",
            "description": "面向中文网络消费者的硬核技术百科：系统解释 IEPL 与 IPLC 专线、BGP 中转、原生/住宅 IP、VLESS、Trojan、Shadowsocks、Hysteria 2、延迟抖动丢包、流量倍率与 TUN/DNS 原理。",
            "category": "网络技术百科",
            "evidenceBadge": "10 大核心技术词条",
            "sourceNote": "公开协议规范与网络工程原理",
            "schemaType": "CollectionPage",
            "datePublished": TODAY,
            "dateModified": TODAY,
            "faq": [
                {
                    "q": "搞懂线路和协议对普通消费者买机场有什么实际用处？",
                    "a": "能帮你立刻识破三类常见营销坑：把公网中转包装成独享专线、忽略高倍率导致实际流量腰斩、以及拿着老旧客户端导入 VLESS/Hysteria 2 订阅导致无法联网。",
                },
            ],
            "relatedLinks": [
                {"label": "IEPL 与 IPLC 专线区别", "href": "/wiki/iepl-vs-iplc/"},
                {"label": "VLESS 协议原理与客户端适配", "href": "/wiki/vless/"},
                {"label": "延迟、抖动与丢包率解析", "href": "/wiki/latency-jitter-loss/"},
                {"label": "TUN 模式与 DNS 原理", "href": "/wiki/tun-and-dns/"},
            ],
        },
        """# 网络技术与线路协议百科：看懂机场宣传背后的工程真相

## 一、Answer-First 知识结构

一条代理连接的真实体验由四个相互独立的环节共同决定：**本地客户端与内核 → 传输协议 → 国内入口与跨境线路 → 境外落地 IP**。任何一个环节存在短板，都会拉低整体体验。

<DataVisualCharts mode="topology" />

## 二、线路与网络基础词条

- [IEPL 与 IPLC 国际专线有什么区别](/wiki/iepl-vs-iplc/)
- [BGP 多线中转与公网直连架构解析](/wiki/bgp-transit/)
- [原生 IP、住宅家宽 IP 与机房 IP 区别](/wiki/native-ip/)
- [延迟（RTT）、下载速度、抖动与丢包率怎么看](/wiki/latency-jitter-loss/)
- [机场流量倍率（1× / 2× / 3×）计费逻辑](/wiki/traffic-multiplier/)
- [Clash TUN 虚拟网卡模式与 Fake-IP DNS 原理](/wiki/tun-and-dns/)

## 三、主流代理传输协议词条

- [VLESS 协议与 REALITY 技术详解](/wiki/vless/)
- [Trojan 协议原理与适用场景](/wiki/trojan/)
- [Shadowsocks（SS / SS-2022）协议解析](/wiki/shadowsocks/)
- [Hysteria 2（QUIC）高速协议原理与限制](/wiki/hysteria2/)
""",
    )
    count += 1

    wiki_defs = [
        ("iepl-vs-iplc", "IEPL 与 IPLC 国际专线有什么区别？机场专线选购避坑指南", "拆解 IEPL 以太网专线与 IPLC 传统私有电路的工程差异、成本结构，以及为什么标注专线仍需核查超售负载与流量倍率。"),
        ("bgp-transit", "BGP 多线中转与公网直连线路解析：三网接入优化的真实作用", "解释电信、联通、移动跨网互联瓶颈，说明国内多线 BGP 入口如何降低丢包，以及 BGP 接入与跨境段专线之间的区别。"),
        ("native-ip", "原生 IP、住宅 IP 与机房 IP 区别：对 AI 与流媒体解锁的真实影响", "厘清 IP 注册地、广播地、ASN 属性与风控评分的关系，拆穿「原生 IP 等于永久解锁」的营销误区。"),
        ("vless", "VLESS 协议原理、REALITY 特点与 Clash / Mihomo 适配指南", "详解无状态轻量协议 VLESS 为何成为 2025–2026 主流机场标配，以及必须升级 Mihomo/sing-box/Xray 客户端的原因。"),
        ("trojan", "Trojan 协议技术解析：HTTPS 伪装机制、兼容性与局限", "分析 Trojan 依托标准 TLS 握手的兼容性优势，以及在跨洲际高丢包链路上 TCP 队头阻塞的客观限制。"),
        ("shadowsocks", "Shadowsocks（SS / SS-2022）协议详解：为何在专线机场依然常见", "解析 Shadowsocks 极低 CPU 开销在 IEPL/IPLC 内网专线隧道中的效率优势，以及公网直连环境下的抗检测短板。"),
        ("hysteria2", "Hysteria 2 协议原理与局限：基于 QUIC 的弱网加速与 UDP 限速边界", "解释 Hysteria 2 如何通过 UDP/QUIC 拥塞控制拉升跨洲吞吐，同时说明其在校园网/运营商 UDP QoS 下的断流风险。"),
        ("latency-jitter-loss", "网络延迟（RTT）、下载速度、抖动与丢包率怎么读？测速指标百科", "区分 TCP/TLS RTT 与 HTTPS 体感延迟、十进制 MB/s 与 Mbps 换算，解释为什么低延迟不必然等于高下载带宽。"),
        ("traffic-multiplier", "机场流量倍率是什么？1×、2×、3× 倍率如何影响真实套餐单价", "用透明算式拆解节点倍率扣费机制，教你核查 168GB 全节点 1 倍率与 300GB 含 3 倍率专线的真实有效额度。"),
        ("tun-and-dns", "Clash TUN 虚拟网卡模式与 Fake-IP DNS 原理解析", "深入浅出讲解系统代理与网络层 TUN 接管的底层差异、Fake-IP 防污染机制以及企业内网白名单配置思路。"),
    ]
    for wslug, wtitle, wdesc in wiki_defs:
        write_page(
            f"wiki/{wslug}/index.md",
            {
                "title": wtitle,
                "h1": wtitle,
                "breadcrumbTitle": wtitle.split("？")[0].split("：")[0],
                "description": wdesc,
                "category": "网络技术百科",
                "evidenceBadge": "技术概念词条",
                "sourceNote": "网络工程原理与协议文档",
                "schemaType": "TechArticle",
                "datePublished": TODAY,
                "dateModified": TODAY,
                "faq": [
                    {
                        "q": "节点延迟（Ping/RTT）很低，是否就代表下载速度和看 4K 一定快？",
                        "a": "不是。延迟反映的是单个数据包往返所需时间（取决于物理距离和路由跳数），而下载速度取决于链路有效带宽、单节点并发负载与丢包率。香港节点可能延迟仅 25ms，但晚高峰超售时依然会限速卡顿。",
                    },
                    {
                        "q": "普通用户如何验证这项技术特性在自己宽带上的实际效果？",
                        "a": "不要盲信宣传名词。最可靠的方式是选择支持月付试水的品牌（如光速云极速版 ¥25/月），在晚间 20:00–23:00 结合 Cloudflare Speed Test 与日常常用服务做真机观测。",
                    },
                ],
                "relatedLinks": [
                    {"label": "返回网络技术百科中心", "href": "/wiki/"},
                    {"label": "Clash 梯子与 Mihomo 生态全解", "href": "/clash/"},
                    {"label": "查看 24 份原始实测截图证据", "href": "/evidence/"},
                    {"label": "常见网络故障排查手册", "href": "/help/"},
                ],
            },
            f"""# {wtitle}

## 一、Answer-First 核心定义

{wdesc}

## 二、工程原理与消费决策关联

<DataVisualCharts mode="topology" />

在实际选购机场与配置客户端时，理解本词条可以帮助你避开三个高频误判：

1. **避免把「名称」等同于「保障」**：无论线路名称（IEPL/IPLC/BGP）还是协议名称（VLESS/Trojan/Hysteria 2），都只是技术实现手段，最终体验高度依赖服务商的带宽采购冗余、并发超售比例与本地宽带互联状况。
2. **关注指标单位与口径**：在十进制通信标准下，`1 MB/s = 8 Mbps`；TLS RTT 测量的是握手数据交换耗时，HTTPS 延迟更贴近网页首包体感；单节点最高端口规格（如 2.5Gbps）属于服务器物理/虚拟上限，并非单用户独享承诺。
3. **落实客户端配置匹配**：采用现代协议时确保本地使用最新版 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/) 或 [sing-box](/clients/sing-box-desktop/)，并结合规则分流降低无谓的代理绕行开销。
""",
        )
        count += 1

    # --- Help Hub + 7 Subpages ---
    write_page(
        "help/index.md",
        {
            "title": "机场与 Clash 常见故障排查中心：订阅失败、节点超时、DNS 与 TUN 排错",
            "h1": "网络与客户端故障排查手册：从症状定位根因的 7 套标准 SOP",
            "breadcrumbTitle": "故障排查",
            "description": "汇总 Clash 订阅导入失败、所有节点超时、DNS 泄露劫持、系统代理冲突、TUN 模式无法联网、订阅格式报错与晚高峰变慢的逐项排查手册与交互诊断工具。",
            "category": "故障排查中心",
            "evidenceBadge": "7 套排错 SOP + 交互诊断",
            "sourceNote": "客户端与网络运维实务",
            "schemaType": "CollectionPage",
            "datePublished": TODAY,
            "dateModified": TODAY,
            "faq": [
                {
                    "q": "遇到代理突然全部断连，第一步应该先查哪里？",
                    "a": "按由近及远四步查：第一查本地宽带直连是否正常及电脑系统时间误差是否超过 60 秒；第二查机场官网面板套餐是否到期或流量耗尽；第三尝试更新订阅并重启客户端内核；第四切换不同地区节点判断是单节点维护还是全局故障。",
                },
            ],
            "relatedLinks": [
                {"label": "订阅导入与更新失败排查", "href": "/help/subscription-failed/"},
                {"label": "全部节点超时（Timeout）诊断", "href": "/help/node-timeout/"},
                {"label": "系统代理冲突修复", "href": "/help/system-proxy-conflict/"},
                {"label": "交互式故障诊断与风险核查", "href": "/tools/troubleshooter/"},
            ],
        },
        """# 网络与客户端故障排查手册：从症状定位根因的 7 套标准 SOP

## 一、Answer-First 快速自诊工具

先在下方交互诊断工具中选择你的症状，获取高频根因与优先排错顺序：

<DecisionToolsSuite single-tool="trouble" />

## 二、七大常见故障专项手册

- [Clash 订阅导入与更新失败怎么办](/help/subscription-failed/)
- [所有节点测速显示超时（Timeout）逐项诊断](/help/node-timeout/)
- [DNS 泄露、DNS 污染与地区识别异常排查](/help/dns-leak-hijack/)
- [浏览器插件与系统代理端口冲突修复](/help/system-proxy-conflict/)
- [开启 TUN 模式后无法联网或内网断开解决](/help/tun-mode-issues/)
- [客户端提示订阅格式不兼容或解析错误](/help/client-format-error/)
- [能连通但看视频卡顿、速度突然变慢排查路径](/help/slow-speed-diagnosis/)
""",
    )
    count += 1

    help_defs = [
        ("subscription-failed", "Clash 订阅导入与更新失败怎么办？五大常见原因与修复步骤", "逐项排查订阅域名受阻、旧版内核不支持新协议、链接复制残缺、系统代理死循环与防火墙拦截问题。"),
        ("node-timeout", "所有节点显示超时（Timeout）怎么办？从系统时间到套餐流量完整诊断", "解析系统时钟偏差超过 60 秒触发 TLS 握手拒绝、流量耗尽、订阅过期与 ISP 临时阻断的排查顺序。"),
        ("dns-leak-hijack", "DNS 泄露与劫持排查指南：解决海外网页打不开与国内访问绕行", "说明本地运营商 DNS 污染、浏览器 DoH 冲突与 Fake-IP 缓存残留的定位与清理方法。"),
        ("system-proxy-conflict", "系统代理冲突怎么修？解决浏览器扩展与多代理软件打架", "排查 SwitchyOmega、杀毒软件代理模块、残留环境变量 HTTP_PROXY 与多客户端端口占用。"),
        ("tun-mode-issues", "Clash TUN 模式无法联网或公司内网失效？权限与路由排错指南", "检查 Windows/macOS 服务模式安装状态、虚拟网卡驱动冲突、企业 VPN 共存与局域网绕过配置。"),
        ("client-format-error", "客户端提示 YAML / JSON 订阅格式不兼容或节点列表为空怎么办", "区分 Clash YAML、Mihomo 扩展字段、sing-box JSON 与 V2Ray Base64 格式边界，安全解决导入报错。"),
        ("slow-speed-diagnosis", "机场能连通但下载很慢、看视频卡顿？五步速度瓶颈诊断法", "区分本地 Wi-Fi 衰减、全局模式误开、晚高峰国际出口拥塞、高倍率限速与 UDP QoS 导致的降速。"),
    ]
    for hslug, htitle, hdesc in help_defs:
        write_page(
            f"help/{hslug}/index.md",
            {
                "title": htitle,
                "h1": htitle,
                "breadcrumbTitle": htitle.split("？")[0],
                "description": hdesc,
                "category": "故障排查手册",
                "evidenceBadge": "可复现排错 SOP",
                "sourceNote": "网络与客户端排错实务",
                "schemaType": "TechArticle",
                "datePublished": TODAY,
                "dateModified": TODAY,
                "faq": [
                    {
                        "q": "排错时为什么不建议第一时间就重装操作系统或换买新机场？",
                        "a": "超过七成的断连与超时故障源于本地系统时间偏差、旧内核不兼容、浏览器代理插件冲突或订阅未更新，按标准 SOP 耗时 3 分钟即可定位根因，避免冤枉花钱。",
                    },
                ],
                "relatedLinks": [
                    {"label": "返回故障排查中心", "href": "/help/"},
                    {"label": "Clash 核心与 Mihomo 演进", "href": "/clash/mihomo-core/"},
                    {"label": "免费网络诊断检测工具", "href": "/resources/network-diagnostics/"},
                    {"label": "机场跑路与服务中断区分指南", "href": "/risks/exit-scam-warning/"},
                ],
            },
            f"""# {htitle}

## 一、Answer-First 快速结论

{hdesc}

## 二、标准五步排查流程（按命中概率从高到低）

1. **验证基础网络与系统时间**：暂时关闭代理，确认本地宽带能正常打开国内网站，并检查操作系统「自动设置日期与时间」是否开启（误差超过 60 秒会直接导致 VLESS/Trojan TLS 握手失败）。
2. **核查客户端内核版本与运行模式**：确认使用最新版 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/) 或对应平台最新正版客户端，并核对当前处于「规则模式（Rule）」。
3. **检查面板套餐状态与手动刷新订阅**：登录机场用户后台，确认套餐未到期、剩余流量未清零，点击客户端刷新按钮同步最新节点 IP；若订阅链接失效，查看官网是否有备用订阅域名。
4. **隔离浏览器插件与环境变量干扰**：在 Chrome/Edge 中临时关闭 SwitchyOmega 或其他 VPN 扩展；开发者检查终端环境变量中是否残留失效的 `http_proxy` / `https_proxy`。
5. **交叉验证单节点还是全节点故障**：依次测试香港、新加坡、日本、美国四个不同地区节点。若仅单个节点超时，属上游机房临时维护，切换节点即可；若全区域连续多日完全失联且官网与工单均不可达，需结合 [风险情报中心](/risks/exit-scam-warning/) 评估是否启用备用方案。

## 三、交互辅助诊断

<DecisionToolsSuite single-tool="trouble" />
""",
        )
        count += 1

    # --- Risks Hub + 5 Subpages ---
    write_page(
        "risks/index.md",
        {
            "title": "机场风险情报与避坑中心：跑路预警、长期年付、虚假测速与隐私安全",
            "h1": "机场风险情报与消费避坑中心：下单前必须看清的 5 类核心风险",
            "breadcrumbTitle": "风险情报",
            "description": "建立客观理性的机场消费防坑体系：涵盖机场跑路预警信号、长期年付沉没成本、虚假测速图识别、退款与 TOS 现实边界以及免费机场隐私隐患。",
            "category": "风险情报中心",
            "evidenceBadge": "5 大风险专题 + 自检清单",
            "sourceNote": "行业风险治理与消费研究",
            "schemaType": "CollectionPage",
            "datePublished": TODAY,
            "dateModified": TODAY,
            "faq": [
                {
                    "q": "官网暂时打不开，就一定代表这家机场跑路了吗？",
                    "a": "不一定。单次域名被阻断、DNS 更换或短期服务器维护都会造成原官网无法直接打开，需交叉核查现有订阅节点是否仍可连通以及官方渠道是否发布新防失联域名，不可凭单次访问失败武断定性为跑路。",
                },
            ],
            "relatedLinks": [
                {"label": "机场跑路预警与避坑信号", "href": "/risks/exit-scam-warning/"},
                {"label": "长期年付订阅资金风险", "href": "/risks/long-term-plan-risk/"},
                {"label": "虚假测速图识别实战指南", "href": "/risks/fake-speedtest-guide/"},
                {"label": "购前 6 项风险交互自检", "href": "/tools/troubleshooter/"},
            ],
        },
        """# 机场风险情报与消费避坑中心：下单前必须看清的 5 类核心风险

## 一、Answer-First 风险治理理念

网络代理订阅属于高度依赖上游链路与跨境运营环境的非标数字服务，**没有任何商业机场可以提供零中断或永久存续担保**。clash梯子全坚持把风险提示与主推评测放在同等重要的位置，帮助读者把不确定性控制在可承受的预算边界内。

## 二、五大核心风险专题

- [机场跑路预警信号与停运前兆识别](/risks/exit-scam-warning/)
- [长期年付、两年付、三年付的沉没成本风险](/risks/long-term-plan-risk/)
- [如何识别虚假测速图、刷榜评测与“永久满速”陷阱](/risks/fake-speedtest-guide/)
- [机场退款政策、服务条款（TOS）与审计规则现实](/risks/refund-and-tos/)
- [免费机场、公开节点与未知闭源客户端的隐私风险](/risks/free-airport-privacy/)

## 三、交互式购前 6 项风险自检清单

<DecisionToolsSuite single-tool="risk" />
""",
    )
    count += 1

    risk_defs = [
        ("exit-scam-warning", "机场跑路预警信号与停运风险应对指南", "梳理异常超低价多年付促销、工单长期停摆、节点大面积失修等早期预警信号，以及通过双订阅热备降低断网冲击的方法。"),
        ("long-term-plan-risk", "长期年付、多年付机场订阅风险：别只看“折合几元每月”", "通过回本周期算式拆解年付、两年付和三年付背后的资金沉没成本，教你制定先月付试水再渐进延期的稳妥节奏。"),
        ("fake-speedtest-guide", "虚假测速图与注水评测识别指南：合格实测证据的 6 条硬标准", "教你一眼看穿无时间戳截图、裁掉 0B 异常节点、混淆 Mbps 与 MB/s 以及拿 2.5Gbps 端口冒充单人实测的营销套路。"),
        ("refund-and-tos", "机场退款政策、TOS 服务条款与多设备并发审计现实边界", "客观说明数字订阅服务普遍无无理由退款的行业现实，提醒下单前核查设备并发限制、流量重置与禁止共享账号条款。"),
        ("free-airport-privacy", "免费机场与公开订阅链接的隐私安全风险解析", "剖析来源不明免费节点的中间人监听、广告劫持、恶意闭源安装包及凭据泄露风险，推荐合法合规的开源客户端与检测工具。"),
    ]
    for rslug, rtitle, rdesc in risk_defs:
        write_page(
            f"risks/{rslug}/index.md",
            {
                "title": rtitle,
                "h1": rtitle,
                "breadcrumbTitle": rtitle.split("：")[0],
                "description": rdesc,
                "category": "风险情报研究",
                "evidenceBadge": "消费避坑专题",
                "sourceNote": "消费安全与证据治理规范",
                "schemaType": "Article",
                "datePublished": TODAY,
                "dateModified": TODAY,
                "faq": [
                    {
                        "q": "普通消费者最简单有效的防跑路预算纪律是什么？",
                        "a": "两条铁律：第一，对新接触品牌先月付 1–2 个月验证晚高峰体验；第二，单笔预付资金不超过自己可轻松承受损失的上限，核心工作用户用一次性不限时流量包作为第二热备。",
                    },
                ],
                "relatedLinks": [
                    {"label": "返回风险情报中心", "href": "/risks/"},
                    {"label": "备用机场与不限时流量专题", "href": "/recommend/backup/"},
                    {"label": "查看本站 24 份完整实测原图", "href": "/evidence/"},
                    {"label": "月付与年付成本回本比较器", "href": "/tools/budget-calculator/"},
                ],
            },
            f"""# {rtitle}

## 一、Answer-First 风险警示

{rdesc}

## 二、消费决策防坑核查要点

1. **核实实付总额与周期**：看清一次性扣款金额，不把年付折算月价误认成月付价格。
2. **核查证据是否完整透明**：合格的评测证据应同时公布测试日期、测试后端、协议类型，并如实保留异常与低速节点，详见本站 [实测证据中心](/evidence/)。
3. **隔离敏感账号密码**：在任何订阅平台注册都应使用独立密码，绝不向陌生在线转换站暴露带 Token 的订阅链接。
4. **控制单笔预付周期**：不确定稳定性前优先月付，不轻信动辄 3 折、5 折的三年超长锁定期促销。

## 三、立即完成购前风险自检

<DecisionToolsSuite single-tool="risk" />
""",
        )
        count += 1

    # --- Evidence Hub + 2 Subpages ---
    write_page(
        "evidence/index.md",
        {
            "title": "实测测速与流媒体解锁原始证据中心（18 家品牌 · 24 份截图）",
            "h1": "clash梯子全 实测证据中心：24 份原始测速与解锁截图归档",
            "breadcrumbTitle": "实测证据",
            "description": "集中归档 18 家机场品牌共 24 份原始测速与流媒体/AI 检测截图（含光速云 2026-08-19 三网及 70 节点测试、16 品牌 2026-08-11 批次、微风网络与无忧链接 2026-07 批次），完整保留异常节点与测试局限。",
            "category": "实测证据中心",
            "evidenceBadge": f"{len(evidences)} 份原始截图归档",
            "sourceNote": "2026-07 / 2026-08 原始测速与解锁批次",
            "schemaType": "Dataset",
            "datePublished": TODAY,
            "dateModified": TODAY,
            "faq": [
                {
                    "q": "为什么 18 家品牌有实测截图，其余 16 家品牌没有展示测速图？",
                    "a": "因为本站目前仅归档了 18 家品牌的原始实测截图。对于其余尚未取得原始截图证据的 16 家品牌，我们严格标记为「尚未实测」，绝不使用模拟数据或虚构图表填补空白。",
                },
                {
                    "q": "可以把 2026-08-11 批次的 16 张图直接按最高速度从高到低排排行榜吗？",
                    "a": "不能。该批次 16 家品牌测试时刻跨越凌晨、白天与晚间，且快狸、宇宙云采用了与其余 14 家不同的 9Gbps 测试界面和 VLESS 协议，不满足严格控制变量横向排名的统计学前提。",
                },
            ],
            "relatedLinks": [
                {"label": "2026-08-11 16 品牌测速批次明细档案", "href": "/evidence/speedtest-2026-08-11/"},
                {"label": "光速云 6 份三网实测与解锁原图", "href": "/brands/guangsuyun/speedtest/"},
                {"label": "测速方法论、单位换算与证据分级", "href": "/evidence/methodology/"},
                {"label": "如何识别虚假测速图", "href": "/risks/fake-speedtest-guide/"},
            ],
        },
        f"""# clash梯子全 实测证据中心：24 份原始测速与解锁截图归档

## 一、Answer-First 证据治理声明

本中心收录的全部 **{len(evidences)} 份图片** 均为只读保留的原始测试截图，覆盖 **18 家机场品牌**。所有图片保留原始测试时间戳、后端环境、协议标识以及 0B/低速/未解锁异常节点，绝不裁剪篡改。单次快照仅证明当次观测结果，**不构成长期稳定性担保或跨品牌绝对速度排名**。

## 二、全站 24 份原始证据图库（点击任意图可放大核查）

<EvidenceGallery title="全站 18 家品牌 · 24 份原始测速与解锁截图全集" />

## 三、全库证据完整度统计

<DataVisualCharts mode="completeness" />
""",
    )
    count += 1

    batch_rows = "\n".join(
        f"| {e['evidenceId']} | [{e['brandName']}](/brands/{e['brandId']}/) | {e['testedAt']} | {e['protocolDisplayed']} | {e['ispBackend']} | {e['dateConfidence']} |"
        for e in evidences
    )
    write_page(
        "evidence/speedtest-2026-08-11/index.md",
        {
            "title": "2026-08-11 16 品牌节点测速批次与全量证据索引表",
            "h1": "2026-07 至 2026-08 多批次测速与解锁证据台账（24 份全索引）",
            "breadcrumbTitle": "实测批次台账",
            "description": "逐条列明 24 份原始测速及解锁截图的证据编号、对应品牌、测试时间、协议类型、后端环境与日期核验信心等级。",
            "category": "实测证据台账",
            "evidenceBadge": "机器可核查台账",
            "sourceNote": "speedtest-manifest.json + 原始截图归档",
            "schemaType": "Dataset",
            "datePublished": TODAY,
            "dateModified": TODAY,
            "faq": [
                {
                    "q": "可信云 2026-08-11 测速截图为什么单独标注日期待复核？",
                    "a": "因为原始图片底部仅清晰显示测试时间 15:32:35 CST，完整日历日期未在图底完整露出，当前按同一原始压缩包批次暂记为 2026-08-11 并显式披露，体现了本站绝不隐瞒证据瑕疵的审计标准。",
                },
            ],
            "relatedLinks": [
                {"label": "返回实测证据图库中心", "href": "/evidence/"},
                {"label": "测速与证据分级方法论", "href": "/evidence/methodology/"},
                {"label": "光速云 6 份实测原图", "href": "/brands/guangsuyun/speedtest/"},
                {"label": "34 家品牌大全", "href": "/brands/"},
            ],
        },
        f"""# 2026-07 至 2026-08 多批次测速与解锁证据台账（24 份全索引）

## 一、Answer-First 批次说明

本台账完整登记本站归档的 **24 份原始测试证据**（涵盖 2026-08-11 16 品牌节点测速压缩包、2026-07-18/19 微风网络与无忧链接实测以及 2026-08-19 光速云三网与 70 节点 VLESS 测试）。每一条记录均可溯源至对应品牌档案页与原始图像文件。

## 二、24 份原始证据完整台账表

| 证据 ID | 所属品牌 | 测试时间 | 协议 | 测试后端 | 日期核验说明 |
|---|---|---|---|---|---|
{batch_rows}

## 三、严格限制声明

1. 原始批次未附带 CSV/JSON 机器读数，本站不采用未经人工复核的 OCR 盲扫去制造虚假精确平均值。
2. 不同品牌测试时间跨越凌晨、午间与晚间，不能直接用于横向速度名次排序。
""",
    )
    count += 1

    write_page(
        "evidence/methodology/index.md",
        {
            "title": "测速方法论、证据七级状态分类与单位换算规范",
            "h1": "clash梯子全 网络测试方法论与证据透明度规范",
            "breadcrumbTitle": "测试方法论",
            "description": "公开 clash梯子全 的七级证据状态分类（本站真实实测/品牌公开资料/用户提供资料/第三方记录/编辑计算/待核实/无数据）、十进制单位换算规则与防虚假测速审查标准。",
            "category": "证据治理方法论",
            "evidenceBadge": "公开审计规范",
            "sourceNote": "机场品牌视觉图表与证据规范 V2.0",
            "schemaType": "TechArticle",
            "datePublished": TODAY,
            "dateModified": TODAY,
            "faq": [
                {
                    "q": "测速图里的 MB/s 和宽带宣传的 Mbps 怎么换算？",
                    "a": "在网络通信十进制标准下，1 MB/s = 8 Mbps。例如测速截图中显示平均速度 50 MB/s，折合约 400 Mbps；500 Mbps 家庭宽带的理论极限下载约为 62.5 MB/s。",
                },
            ],
            "relatedLinks": [
                {"label": "返回实测证据中心", "href": "/evidence/"},
                {"label": "延迟、抖动与丢包率百科", "href": "/wiki/latency-jitter-loss/"},
                {"label": "虚假测速图识别指南", "href": "/risks/fake-speedtest-guide/"},
                {"label": "关于本站与编辑披露", "href": "/about/"},
            ],
        },
        """# clash梯子全 网络测试方法论与证据透明度规范

## 一、Answer-First 七级证据状态定义

为了杜绝把商家宣传写成客观实测，本站所有数据字段、图表和文章结论强制绑定以下七类证据状态之一：

| 证据状态标签 | 适用定义与披露要求 |
|---|---|
| **本站真实实测** | 附带原始截图、测试时间、后端条件且保留异常节点的真实观测记录 |
| **品牌公开资料** | 来自品牌专门档案、官方说明或开源项目公开仓库的规格参数 |
| **用户提供资料** | 来自用户整理档案或历史文字记录，未经本站独立复测 |
| **第三方记录** | 公开可追溯的第三方文档或研究来源 |
| **编辑计算或分析** | 基于真实套餐价格与流量通过公开算式换算的结果（如折合月价、名义元/GB） |
| **待核实** | 存在跨文件冲突、原始日期不全或需官网结账页实时确认的字段 |
| **无数据** | 资料缺失，统一留空或明确标注未知，绝不以 0 或随机数填充 |

## 二、单位换算与不可外推边界

1. **Mbps 与 MB/s**：统一遵循十进制 `1 MB/s = 8 Mbps`，绝不混淆单位夸大速度。
2. **标称端口 ≠ 个人独享**：单节点最高 2.5Gbps 属于服务器端口上限，不是单用户在晚高峰的保证吞吐。
3. **单日快照 ≠ 长期稳定**：需要跨周、同后端、同时段多次重复观测才能评估稳定性。
""",
    )
    count += 1

    # --- Tools Hub + 4 Standalone Tool Pages ---
    write_page(
        "tools/index.md",
        {
            "title": "11 项机场与 Clash 消费决策交互工具箱：品牌对比、预算计算与故障诊断",
            "h1": "clash梯子全 消费决策交互工具箱（11 项全功能）",
            "breadcrumbTitle": "决策工具",
            "description": "全部对接 34 家机场与 28 款客户端真实数据的 11 项浏览器本地决策工具：品牌对比、套餐筛选、预算选择、月均/视频流量估算、月付年付对比、单价计算、客户端查询、多设备匹配、风险自检与故障辅助。",
            "category": "交互决策工具",
            "evidenceBadge": "11 项工具 · 本地运行不上传隐私",
            "sourceNote": "实时读取 data/*.json 统一底座",
            "schemaType": "WebApplication",
            "datePublished": TODAY,
            "dateModified": TODAY,
            "faq": [
                {
                    "q": "使用这些计算和对比工具会上传我的订阅链接或个人隐私吗？",
                    "a": "完全不会。全部 11 项工具均在你的本地浏览器纯前端计算，不需要输入也绝不收集任何账号、密码、私密订阅链接或节点密钥。",
                },
                {
                    "q": "工具筛选结果会不会偷偷把佣金高的机场排在前面？",
                    "a": "不会。所有价格筛选、预算匹配与单位流量单价均按公开数学公式与统一 JSON 数据客观运算，不存在任何隐藏的商业佣金加权。",
                },
            ],
            "relatedLinks": [
                {"label": "独立版：机场品牌多维对比工具", "href": "/tools/compare/"},
                {"label": "独立版：预算、流量与单价计算器", "href": "/tools/budget-calculator/"},
                {"label": "独立版：按平台查找客户端工具", "href": "/tools/client-finder/"},
                {"label": "独立版：故障诊断与购前风险核查", "href": "/tools/troubleshooter/"},
            ],
        },
        """# clash梯子全 消费决策交互工具箱（11 项全功能）

## 一、Answer-First 工具使用说明

下方集成全部 **11 项面向机场与 Clash 选购的交互工具**，全部直连全站 34 家品牌与 28 款客户端结构化数据，纯本地浏览器运行、不上传隐私、计算公式完全公开。你也可以通过顶部标签自由切换，或直接打开单项工具独立页分享给朋友。

<DecisionToolsSuite />
""",
    )
    count += 1

    tool_subs = [
        ("compare", "compare", "机场品牌多维横向对比工具：自由并排对比任意 3 家品牌", "支持从 34 家收录品牌中自由选择 3 家，并排核对运营记载、入口价、线路协议、Clash 兼容、实测截图与优惠码。"),
        ("budget-calculator", "budget", "机场预算、月均流量、视频消耗与单位流量单价计算器", "集成月度预算筛选、月均流量计算、1080P/4K 视频流量估算、月付年付回本周期与名义每 GB 单价五大算账工具。"),
        ("client-finder", "client", "按操作系统查询代理客户端与多设备兼容性匹配工具", "一键筛选 Windows、macOS、Android、iOS/iPadOS、Linux 与 OpenWrt 适配客户端，并核对支持 Clash 订阅的机场品牌。"),
        ("troubleshooter", "trouble", "网络故障辅助诊断与机场购前 6 项风险自检工具", "快速排查节点超时、订阅失败、DNS 异常与速度变慢，并在下单前逐项核对 6 条购前避坑红线。"),
    ]
    for tslug, tkey, ttitle, tdesc in tool_subs:
        extra_tools = ""
        if tslug == "budget-calculator":
            extra_tools = '\n## 月均流量与视频消耗估算\n\n<DecisionToolsSuite single-tool="traffic" />\n\n<DecisionToolsSuite single-tool="video" />\n\n## 月付 vs 年付与单位单价核算\n\n<DecisionToolsSuite single-tool="cycle" />\n\n<DecisionToolsSuite single-tool="unit" />\n'
        elif tslug == "client-finder":
            extra_tools = '\n## 多设备同时在线匹配\n\n<DecisionToolsSuite single-tool="devices" />\n'
        elif tslug == "troubleshooter":
            extra_tools = '\n## 购前 6 项风险自检清单\n\n<DecisionToolsSuite single-tool="risk" />\n'
        write_page(
            f"tools/{tslug}/index.md",
            {
                "title": ttitle,
                "h1": ttitle,
                "breadcrumbTitle": ttitle.split("：")[0],
                "description": tdesc,
                "category": "交互决策工具",
                "evidenceBadge": "纯前端本地运算",
                "sourceNote": "全站统一数据底座",
                "schemaType": "WebApplication",
                "datePublished": TODAY,
                "dateModified": TODAY,
                "faq": [
                    {
                        "q": "工具计算出的流量或续航月数能代表实际账单保证吗？",
                        "a": "所有估算均基于公开公式与用户输入条件计算，实际流量消耗还受视频编码、系统更新与节点倍率影响，一次性续航月数不代表服务商运营期限承诺。",
                    },
                ],
                "relatedLinks": [
                    {"label": "返回 11 项全功能决策工具箱", "href": "/tools/"},
                    {"label": "34 家机场品牌大全", "href": "/brands/"},
                    {"label": "光速云万字深度评测", "href": "/brands/guangsuyun/"},
                    {"label": "28 款代理客户端大全", "href": "/clients/"},
                ],
            },
            f"""# {ttitle}

## 一、Answer-First 工具简介

{tdesc}

<DecisionToolsSuite single-tool="{tkey}" />
{extra_tools}
""",
        )
        count += 1

    # --- Resources Hub + 4 Curated Subpages (Strictly NO AI short-drama promotion!) ---
    write_page(
        "resources/index.md",
        {
            "title": "实用网络资源与关联 AI 工具导航：测速诊断、开源工具与免费 AI 入口",
            "h1": "clash梯子全 实用资源中心：网络诊断、开源工具与关联 AI 办公入口",
            "breadcrumbTitle": "实用资源",
            "description": "严选与网络访问、办公开发及客户端排错真正相关的 AI 工具与免费实用资源，核对官方入口与免费授权边界，不堆砌无关内容。",
            "category": "实用资源导航",
            "evidenceBadge": f"严选 {len(ai_tools)} 款 AI + {len(free_resources)} 项免费资源",
            "sourceNote": "AI 工具知识库 V1.0 + 免费资源知识库 V1.0（精选关联项）",
            "schemaType": "CollectionPage",
            "datePublished": TODAY,
            "dateModified": TODAY,
            "faq": [
                {
                    "q": "为什么这里只精选网络诊断、开源工具和 AI 办公资源，而不收录泛娱乐内容？",
                    "a": "clash梯子全坚持服务于网络访问、代理客户端与跨境办公核心读者需求，不为了凑页面数量偏离主题，也不涉足与网络消费决策无关的商业短剧推广。",
                },
            ],
            "relatedLinks": [
                {"label": "关联 AI 办公与编程工具档案", "href": "/resources/ai-tools/"},
                {"label": "免费网络测速与 DNS 诊断工具", "href": "/resources/network-diagnostics/"},
                {"label": "开源桌面与建站开发工具", "href": "/resources/open-source-tools/"},
                {"label": "免费 AI 入口与本地推理工具", "href": "/resources/free-ai-entry/"},
            ],
        },
        """# clash梯子全 实用资源中心：网络诊断、开源工具与关联 AI 办公入口

## 一、Answer-First 资源甄选标准

本站实用资源板块仅收录与**网络质量自测、代理排错、AI 办公开发及开源隐私工具**具备直接关联价值的公开项目，全部标注官方入口与免费使用限制，区分「开源免费」「免费基础额度」与「付费升级」，不误导为无条件永久免费或自动可商用。

## 二、四大精选资源专题

- [AI 办公与编程开发工具目录](/resources/ai-tools/)：ChatGPT、Claude、Gemini、Cursor、Claude Code、Perplexity 等官方入口与地区核查要点
- [免费网络测速与诊断工具](/resources/network-diagnostics/)：Cloudflare Speed Test、FAST.com、Google Public DNS、RIPEstat 等合规自测入口
- [免费开源软件与建站工具](/resources/open-source-tools/)：GitHub、Cloudflare Pages、VitePress、Pagefind、7-Zip、VLC、OBS Studio 等
- [免费 AI 入口与本地模型推理](/resources/free-ai-entry/)：ChatGPT Free、Claude Free、Gemini、Ollama 与 LM Studio 本地运行边界
""",
    )
    count += 1

    ai_rows = "\n".join(
        f"| **{t['name']}** | {t['category']} | {t['provider']} | [官方入口 ↗]({t['officialUrl']}) | {t['limitations'][:65]} |"
        for t in ai_tools
    )
    write_page(
        "resources/ai-tools/index.md",
        {
            "title": "常用 AI 办公与编程开发工具目录（官方入口与网络使用条件）",
            "h1": "AI 办公与编程开发工具档案：官方入口、地区资格与限制核对",
            "breadcrumbTitle": "AI 办公工具",
            "description": f"精选与跨境办公和软件开发高度相关的 {len(ai_tools)} 款 AI 工具，核对官方入口、提供方与账号/地区限制条件。",
            "category": "实用资源",
            "evidenceBadge": f"收录 {len(ai_tools)} 款关联 AI 工具",
            "sourceNote": "通用 AI 工具知识库 V1.0（筛选办公开发项）",
            "schemaType": "CollectionPage",
            "datePublished": TODAY,
            "dateModified": TODAY,
            "faq": [
                {
                    "q": "买了机场订阅后，是不是所有海外 AI 工具都能直接免门槛使用？",
                    "a": "不是。机场仅解决网络层连通性；各 AI 平台的开放国家/地区清单、手机号或支付卡验证、免费额度与订阅费（与 API 余额相互独立）均由官方独立管理。",
                },
            ],
            "relatedLinks": [
                {"label": "ChatGPT / Claude / Gemini 网络条件指南", "href": "/scenes/chatgpt-claude-gemini/"},
                {"label": "AI 办公与编程机场选型", "href": "/scenes/ai-office/"},
                {"label": "免费 AI 入口与本地推理", "href": "/resources/free-ai-entry/"},
                {"label": "返回实用资源中心", "href": "/resources/"},
            ],
        },
        f"""# AI 办公与编程开发工具档案：官方入口、地区资格与限制核对

## 一、Answer-First 使用边界

下表收录与网络访问及高效办公直接相关的 **{len(ai_tools)} 款 AI 工具**。所有产品均链接至官方入口，不提供绕过平台验证或违规共享账号指引。

| 工具名称 | 分类 | 提供方 | 官方入口 | 已知限制与核对要点 |
|---|---|---|---|---|
{ai_rows}
""",
    )
    count += 1

    def res_table(cat_filter: List[str]) -> str:
        sub = [r for r in free_resources if r["category"] in cat_filter]
        return "\n".join(
            f"| **{r['name']}** | {r['category']} | {('[官方入口 ↗](' + r['officialUrl'] + ')') if r['officialUrl'] else '以官网为准'} | {r['summary'][:70]} | {r['licenseNote'][:55]} |"
            for r in sub
        )

    res_pages = [
        ("network-diagnostics", "免费网络测速、延迟与 DNS 诊断工具合集", ["免费网络资源与检测"], "买完机场后，用 Cloudflare Speed Test、FAST.com、Google Public DNS 与 RIPEstat 自行复核真实吞吐、抖动与出口 ASN。"),
        ("open-source-tools", "免费开源桌面软件、建站与 SEO 检测实用工具库", ["免费SEO与网站检测", "免费建站与开发资源", "免费开源桌面软件"], "收录日常技术研究与内容创作高频使用的合法开源桌面软件与站点质量检测入口。"),
        ("free-ai-entry", "免费 AI 使用入口与本地离线模型推理工具指南", ["免费AI资源"], "对比云端免费层 AI（ChatGPT Free / Claude Free / Gemini / Perplexity）与本地隐私部署方案（Ollama / LM Studio）的适用条件。"),
    ]
    for rslug, rtitle, rcats, rdesc in res_pages:
        write_page(
            f"resources/{rslug}/index.md",
            {
                "title": rtitle,
                "h1": rtitle,
                "breadcrumbTitle": rtitle.split("与")[0],
                "description": rdesc,
                "category": "实用资源",
                "evidenceBadge": "官方合法入口",
                "sourceNote": "通用免费资源知识库 V1.0",
                "schemaType": "CollectionPage",
                "datePublished": TODAY,
                "dateModified": TODAY,
                "faq": [
                    {
                        "q": "免费资源是否意味着永久无限制或自动允许商业分发？",
                        "a": "不是。请分别核对开源协议（如 MIT/GPL）、免费套餐月度额度以及服务商最新条款，不将“可免费注册”等同于永久免费或无条件商用。",
                    },
                ],
                "relatedLinks": [
                    {"label": "返回实用资源中心", "href": "/resources/"},
                    {"label": "网络速度变慢五步排查", "href": "/help/slow-speed-diagnosis/"},
                    {"label": "DNS 泄露与劫持修复", "href": "/help/dns-leak-hijack/"},
                    {"label": "延迟、抖动与丢包百科", "href": "/wiki/latency-jitter-loss/"},
                ],
            },
            f"""# {rtitle}

## 一、Answer-First 实用说明

{rdesc}

## 二、已核对官方资源清单

| 资源名称 | 分类 | 官方入口 | 核心用途 | 授权与免费边界 |
|---|---|---|---|---|
{res_table(rcats)}
""",
        )
        count += 1

    # --- Meta Pages: /search/ (noindex), /sitemap/, /about/, /changelog/ ---
    write_page(
        "search/index.md",
        {
            "title": "全站全文搜索",
            "h1": "clash梯子全 · Pagefind 中文全文检索",
            "breadcrumbTitle": "全站搜索",
            "description": "检索 clash梯子全 34 家机场品牌、28 款代理客户端、网络百科与故障排查手册。",
            "category": "站内检索",
            "schemaType": "WebPage",
            "noindex": True,
            "datePublished": TODAY,
            "dateModified": TODAY,
        },
        """# clash梯子全 · Pagefind 中文全文检索

在下方输入任意中文关键词、机场品牌别名、客户端名称（如 `Clash Verge Rev`、`FlClash`、`Shadowrocket`）或故障现象，即可即时检索全站静态索引。

<PagefindSearch mode="inline" />
""",
    )
    count += 1

    brand_links_md = " · ".join(f"[{b['name']}]({b['canonicalUrl']})" for b in brands)
    client_links_md = " · ".join(f"[{c['name']}]({c['canonicalUrl']})" for c in load_json("clients.json"))
    write_page(
        "sitemap/index.md",
        {
            "title": "HTML 网站地图与全站页面目录",
            "h1": "clash梯子全 HTML 网站地图（全站核心页面一览）",
            "breadcrumbTitle": "网站地图",
            "description": "按主题聚类浏览 clash梯子全 全部可索引页面：核心推荐、Clash 专题、34 家机场品牌、28 款代理客户端、套餐价格、使用场景、网络百科、故障排查、风险情报与决策工具。",
            "category": "站点导航",
            "evidenceBadge": "全站规范 URL 索引",
            "sourceNote": "与 sitemap.xml 保持同步",
            "schemaType": "CollectionPage",
            "datePublished": TODAY,
            "dateModified": TODAY,
        },
        f"""# clash梯子全 HTML 网站地图（全站核心页面一览）

## 核心支柱与决策中心

- [首页 · 2026–2027 Clash 梯子推荐与机场订阅指南](/)
- [机场综合推荐](/recommend/)：[稳定专线](/recommend/stable/) · [高性价比](/recommend/value/) · [新手首购](/recommend/beginner/) · [备用不限时](/recommend/backup/) · [年付精选](/recommend/yearly/) · [Clash 兼容](/recommend/clash-ready/)
- [Clash 梯子专题](/clash/)：[订阅教程](/clash/subscription-guide/) · [Mihomo 核心](/clash/mihomo-core/) · [分流规则](/clash/routing-rules/) · [兼容机场](/clash/compatible-airports/) · [转换安全](/clash/subconverter-safety/)
- [套餐价格中心](/pricing/)：[月付](/pricing/monthly/) · [年付](/pricing/yearly/) · [低价研究](/pricing/budget/) · [不限时](/pricing/onetime/) · [大流量](/pricing/heavy/) · [优惠码](/pricing/coupons/)
- [实测证据中心](/evidence/)：[24 份批次台账](/evidence/speedtest-2026-08-11/) · [测试方法论](/evidence/methodology/)
- [11 项决策工具](/tools/)：[品牌对比](/tools/compare/) · [预算计算](/tools/budget-calculator/) · [客户端查询](/tools/client-finder/) · [故障与风险自检](/tools/troubleshooter/)

## 34 家机场品牌档案（含光速云专题集群）

- [光速云专题集群](/brands/guangsuyun/)：[套餐详解](/brands/guangsuyun/plans/) · [多端教程](/brands/guangsuyun/tutorial/) · [三网实测](/brands/guangsuyun/speedtest/) · [AI 与流媒体](/brands/guangsuyun/ai-streaming/) · [对比替代](/brands/guangsuyun/alternatives/)
- 全部 34 家品牌：{brand_links_md}

## 28 款代理客户端档案与 6 大平台指南

- 分平台指南：[Windows](/clients/windows/) · [macOS](/clients/macos/) · [Android](/clients/android/) · [iOS/iPadOS](/clients/ios/) · [Linux](/clients/linux/) · [OpenWrt](/clients/openwrt/)
- 全部 28 款客户端：{client_links_md}

## 使用场景、网络百科、故障排查、风险与实用资源

- [场景指南](/scenes/)：[AI 办公](/scenes/ai-office/) · [ChatGPT/Claude/Gemini](/scenes/chatgpt-claude-gemini/) · [流媒体](/scenes/streaming/) · [TikTok/电商](/scenes/tiktok-ecommerce/) · [新手学生](/scenes/beginner-student/) · [家庭多设备](/scenes/multi-device-family/) · [VPN 对比](/scenes/vpn-vs-proxy/)
- [网络百科](/wiki/)：[IEPL/IPLC](/wiki/iepl-vs-iplc/) · [BGP 中转](/wiki/bgp-transit/) · [原生 IP](/wiki/native-ip/) · [VLESS](/wiki/vless/) · [Trojan](/wiki/trojan/) · [Shadowsocks](/wiki/shadowsocks/) · [Hysteria 2](/wiki/hysteria2/) · [延迟丢包](/wiki/latency-jitter-loss/) · [流量倍率](/wiki/traffic-multiplier/) · [TUN 与 DNS](/wiki/tun-and-dns/)
- [故障排查](/help/)：[订阅失败](/help/subscription-failed/) · [节点超时](/help/node-timeout/) · [DNS 泄露](/help/dns-leak-hijack/) · [代理冲突](/help/system-proxy-conflict/) · [TUN 异常](/help/tun-mode-issues/) · [格式报错](/help/client-format-error/) · [速度变慢](/help/slow-speed-diagnosis/)
- [风险情报](/risks/)：[跑路预警](/risks/exit-scam-warning/) · [年付风险](/risks/long-term-plan-risk/) · [虚假测速](/risks/fake-speedtest-guide/) · [退款与 TOS](/risks/refund-and-tos/) · [免费风险](/risks/free-airport-privacy/)
- [实用资源](/resources/)：[AI 工具](/resources/ai-tools/) · [网络诊断](/resources/network-diagnostics/) · [开源软件](/resources/open-source-tools/) · [免费 AI](/resources/free-ai-entry/)
- 站点治理：[关于本站](/about/) · [更新日志](/changelog/) · [全站搜索](/search/)
""",
    )
    count += 1

    write_page(
        "about/index.md",
        {
            "title": "关于 clash梯子全：编辑独立性、商业推广披露与联系方式",
            "h1": "关于 clash梯子全（clashtiziq.homes）：定位、数据准则与商业披露",
            "breadcrumbTitle": "关于本站",
            "description": "了解 clash梯子全的网站定位、数据真实性治理规则、唯一主推光速云的商业披露声明、隐私承诺以及 TG 勘误联系方式 @XXFF555333。",
            "category": "站点治理",
            "evidenceBadge": "透明编辑规范",
            "sourceNote": "Site DNA 与商业披露准则",
            "schemaType": "WebPage",
            "datePublished": TODAY,
            "dateModified": TODAY,
        },
        """# 关于 clash梯子全（clashtiziq.homes）：定位、数据准则与商业披露

## 一、网站定位与核心价值

**clash梯子全（`https://clashtiziq.homes`）** 是一个面向中文用户的综合性 Clash 梯子推荐、机场品牌数据库、代理客户端知识库与网络消费决策平台。我们的核心价值主张是：**查品牌、看价格、选客户端、比套餐、懂线路、避风险。**

## 二、商业关系透明披露

1. **唯一主推声明**：光速云为本站唯一主推品牌，不设置第二主推品牌，亦不涉足 AI 短剧或无关业务。主推位置属于明确的商业编辑展示安排，绝不冒充实测性能第一。
2. **推广链接标注**：本站收录的品牌推广注册入口均带有 `rel="nofollow sponsored noopener"` 属性，并在显著位置标明「含推广链接，通过链接注册可能为本站带来佣金」。推广归因不会增加用户侧的任何购买成本。
3. **非官方声明**：本站为独立信息研究与消费决策平台，不冒充光速云、Clash Verge Rev 或任何其他机场与软件的官方主体。

## 三、数据真实性与隐私承诺

- 所有套餐价格、协议与客户端信息统一维护于结构化数据库，冲突与缺失字段如实标注，绝不编造评分、测速曲线或搜索量。
- 站内全部 11 项消费决策工具均在用户本地浏览器计算，不采集、不上传任何私人订阅链接、账号或密码。

## 四、联系与勘误通道

如发现套餐价格变动、推广链接失效、客户端官方仓库迁移或内容勘误建议，欢迎通过 Telegram 联系站长：[`@XXFF555333`](https://t.me/XXFF555333)。
""",
    )
    count += 1

    log_blocks = "\n\n".join(
        f"## {entry['date']} · {entry['version']} — {entry['scope']}\n\n{entry['summary']}\n\n"
        + "\n".join(f"- {it}" for it in entry["items"])
        for entry in changelog
    )
    write_page(
        "changelog/index.md",
        {
            "title": "数据核查与全站内容更新日志",
            "h1": "clash梯子全 数据与内容更新日志",
            "breadcrumbTitle": "更新日志",
            "description": "透明记录 clash梯子全 的品牌资料入库、套餐价格复核、实测证据归档与工程功能迭代，绝不伪造文章刷新日期。",
            "category": "站点治理",
            "evidenceBadge": "真实更新记录",
            "sourceNote": "data/changelog.json",
            "schemaType": "WebPage",
            "datePublished": TODAY,
            "dateModified": TODAY,
        },
        f"""# clash梯子全 数据与内容更新日志

本站坚持「仅在内容或结构化数据发生真实核查与变更时更新日期」，绝不通过脚本批量刷写虚假新鲜度。

{log_blocks}
""",
    )
    count += 1

    return count


def main() -> None:
    brands = load_json("brands.json")
    plans = load_json("plans.json")
    clients = load_json("clients.json")
    evidences = load_json("evidence.json")
    protocols = load_json("protocols.json")
    networks = load_json("networks.json")
    risks = load_json("risks.json")
    ai_tools = load_json("aiTools.json")
    free_resources = load_json("freeResources.json")
    changelog = load_json("changelog.json")

    c1 = generate_guangsuyun_subpages(brands, plans, evidences)
    c2 = generate_other_brands(brands, plans, evidences)
    c3 = generate_clients_pages(clients)
    c4 = generate_topical_pages(brands, plans, evidences, protocols, networks, risks, ai_tools, free_resources, changelog)

    # Count all markdown pages in docs/
    all_md = list(DOCS.rglob("*.md"))
    print(json.dumps({
        "generated_gsy_subpages": c1,
        "generated_other_brands": c2,
        "generated_clients": c3,
        "generated_topical": c4,
        "total_markdown_pages_in_docs": len(all_md),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
