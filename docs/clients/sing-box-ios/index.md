---
title: "SFI、sing-box（SFI） 官方下载入口、内核协议与配置使用指南"
h1: "SFI、sing-box（SFI） 客户端详解：Apple官方客户端、配置及分发状态、平台兼容与常见问题"
breadcrumbTitle: "SFI、sing-box（SFI）"
description: "核对 SFI、sing-box（SFI） 官方项目入口、支持系统（iOS/iPadOS）、核心协议、订阅格式、Apple官方客户端、配置及分发状态以及与同类软件的差异。"
category: "代理客户端档案"
evidenceBadge: "官方入口已核对"
sourceNote: "客户端知识库 V2.0（核查日：2026-12-09）"
schemaType: "SoftwareApplication"
operatingSystem: "iOS/iPadOS"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "找不到旧名称的sing-box应用怎么办？"
    a: "先检查项目官方Apple分发文档及当前商店入口；不能仅凭名称安装同名应用，也不建议使用来历不明的安装包。"
  - q: "sing-box for iOS官方下载入口在哪里？"
    a: "本次核对的项目或产品页为https://sing-box.sagernet.org/clients/apple/。应根据实际系统、架构及发行版选择相应入口，安装前核实发布者及文件完整性；本站不提供未经核实的镜像。"
  - q: "sing-box for iOS能使用所有机场套餐吗？"
    a: "不能保证。需要同时核对机场是否提供第三方订阅、具体套餐权限以及sing-box for iOS当前版本支持的格式和协议；仅有品牌宣传或同类软件支持记录时，应保留未知状态。"
relatedLinks:
  - label: "返回 28 款代理客户端大全"
    href: "/clients/"
  - label: "Clash 梯子与订阅配置指南"
    href: "/clash/subscription-guide/"
  - label: "订阅导入失败排查手册"
    href: "/help/subscription-failed/"
  - label: "光速云深度评测（支持第三方订阅）"
    href: "/brands/guangsuyun/"
---

# SFI、sing-box（SFI） 客户端详解：Apple官方客户端、配置及分发状态、平台兼容与常见问题

## 一、Answer-First 核心定位

sing-box for iOS是面向iOS/iPadOS的网络配置与连接管理软件档案。本文重点研究Apple官方客户端、配置及分发状态，并将软件功能与机场服务、实际套餐权益、订阅格式和具体版本条件分别说明。官方Apple平台文档确认SFI/SFM/SFT命名体系；App Store名称与分发渠道可能变化，实际入口需从该文档复核。

## 二、软件核心实体参数档案

| 属性维度 | 核对记录 |
|---|---|
| 客户端名称 / ID | **SFI、sing-box（SFI）**（`sing-box-ios`） |
| 支持操作系统 | iOS/iPadOS（原始范围：iOS/iPadOS） |
| 官方项目 / 商店入口 | [前往 SFI、sing-box（SFI） 官方发布页 ↗](https://sing-box.sagernet.org/clients/apple/) |
| 内核与架构 | sing-box |
| 订阅格式支持 | sing-box JSON |
| 典型协议覆盖 | VLESS / Trojan / Shadowsocks / Hysteria 2 |
| 获取与授权模式 | 开源免费项目（以官方仓库许可为准） |
| 重点研究方向 | Apple官方客户端、配置及分发状态 |
| 资料核查日期 | 2026-12-09（版本与签名请以官方发布页实时为准） |

## 三、功能特性与机场订阅兼容边界

- **功能事实摘要**：官方Apple平台文档确认SFI/SFM/SFT命名体系；App Store名称与分发渠道可能变化，实际入口需从该文档复核。
- **软件与订阅解耦提醒**：安装 SFI、sing-box（SFI） 本身不包含任何境外节点，也不提供流量服务。能否顺利导入某一家机场的订阅，需要同时满足三个条件：机场对该套餐开放第三方订阅、订阅下发格式与 SFI、sing-box（SFI） 当前版本匹配、以及节点底层协议（如 VLESS / Trojan / Shadowsocks / Hysteria 2）在当前内核支持列表内。
- **安装安全核查**：切勿从搜索引擎广告位或网盘转发包安装 SFI、sing-box（SFI）。下载前核对官方域名或 GitHub 组织名，macOS/Windows/Linux 用户按实际 CPU 架构选择正确安装包。

## 四、典型排错与安全配置建议

1. **导入订阅报错**：核对订阅链接是否需要对应客户端专属格式，检查系统时间是否准确，并确认当前网络未拦截订阅域名。详见 [订阅导入失败排查](/help/subscription-failed/)。
2. **连通后网页打不开**：优先排查系统代理冲突、浏览器代理插件以及 DNS 缓存，详见 [系统代理冲突解决](/help/system-proxy-conflict/) 与 [DNS 泄露排查](/help/dns-leak-hijack/)。
3. **保护私密订阅链接**：请勿将机场提供的带 Token 订阅地址粘贴给来路不明的在线转换站点。

## 五、同平台可比较客户端参考

- [Hiddify、Hiddify App](/clients/hiddify/)（平台：Windows / macOS / Android / iOS/iPadOS / Linux · 研究方向：跨平台多协议及配置导入）
- [Karing](/clients/karing/)（平台：Windows / macOS / Android / iOS/iPadOS / Linux · 研究方向：多订阅、路由规则与sing-box生态）
- [Clash Mi](/clients/clash-mi/)（平台：Windows / macOS / Android / iOS/iPadOS / Linux · 研究方向：跨平台Mihomo与YAML配置）
- [Shadowrocket、小火箭](/clients/shadowrocket/)（平台：iOS/iPadOS · 研究方向：Apple设备规则代理、订阅及购买条件）

如需查看支持 Clash 或第三方订阅的机场品牌，请浏览 [兼容 Clash 机场汇总](/clash/compatible-airports/) 或 [光速云深度评测](/brands/guangsuyun/)。
