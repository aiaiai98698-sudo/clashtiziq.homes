---
title: "Clash 梯子与 Mihomo 生态全解：订阅原理、核心演进、分流规则与安全实务"
h1: "Clash 梯子完全指南：订阅架构、Mihomo 内核演进与规则分流实务"
breadcrumbTitle: "Clash 梯子专题"
description: "系统讲解 Clash 梯子的完整技术体系：从原版 Clash 归档到 Mihomo（Clash Meta）与 sing-box 生态演进、YAML 订阅结构、生产级 Mihomo 配置模板、Fake-IP DNS、TUN 虚拟网卡、兼容机场筛选与订阅转换安全边界。"
category: "Clash 技术与订阅支柱"
evidenceBadge: "技术原理与 28 款客户端实务"
sourceNote: "代理客户端知识库 V2.0 + 34 家品牌兼容矩阵 + 官方开源项目技术资料"
schemaType: "TechArticle"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "Clash 原版已经停止维护了吗，现在电脑和手机应该用哪款 Clash 客户端？"
    a: "是的，原版 Clash 内核以及 Clash for Windows、ClashX 等经典图形端早已归档停止更新，且原版内核不支持 VLESS、Hysteria 2 与 AnyTLS 等现代协议。目前桌面端（Windows、macOS、Linux）主流开源继任者是以 Mihomo 为核心的 Clash Verge Rev、FlClash、Clash Nyanpasu 与 Clash Party（原 Mihomo Party）；Android 端常用 FlClash 与 Clash Meta for Android；iOS 端可使用兼容 Clash YAML 的 Stash、Clash Mi 或 Potatso。"
  - q: "什么是 Clash 订阅链接，为什么导入后有时会提示解析失败？"
    a: "Clash 订阅链接是机场服务器按请求动态返回的一份 YAML 配置文件 URL，内部包含代理节点参数、策略组与分流规则。导入失败常见于五类原因：本地内核过旧无法识别 VLESS 或 Hysteria 2 字段、当前网络屏蔽了订阅拉取域名、误将 V2Ray Base64 节点列表直接当作 Clash YAML 导入、链接末尾夹带多余空格或中文提示语，以及设备系统时间偏差或旧代理端口残留导致 HTTPS 握手失败。"
  - q: "规则模式（Rule）、全局模式（Global）和直连模式（Direct）日常该选哪一个？"
    a: "绝大多数日常办公与浏览场景都应当长期保持在规则模式（Rule）。规则模式会让微信、支付宝、国内网银、国内音视频平台与企业内网直连本地宽带，仅将海外域名与需要代理的目标送往节点，既避免国内服务降速或风控异常，又能防止机场套餐流量被国内高清视频与系统更新白白耗尽。"
  - q: "系统代理（System Proxy）和 TUN 模式有什么本质区别？"
    a: "系统代理只在操作系统中注册本地 HTTP 与 SOCKS5 监听端口，依赖浏览器等应用主动读取并遵守该设置，对命令行工具、游戏客户端、部分容器与 UWP 应用往往无效；TUN 模式则在系统网络栈创建虚拟网卡，从三层与四层直接接管全部流量并执行分流，适合开发者、终端与全应用接管场景，但需要管理员或系统服务权限且对 DNS 配置更敏感。"
  - q: "在网上随便找一个免费在线订阅转换网站把 V2Ray 转成 Clash 安全吗？"
    a: "存在明显的凭据泄露与流量盗刷风险。机场订阅链接本质上带有完整的账户鉴权令牌，提交给来路不明的第三方公网订阅转换服务器意味着对方可以明文记录订阅地址、重放流量，甚至在返回的 YAML 中暗中插入恶意节点或劫持分流规则。应优先使用机场原生 Clash 订阅、客户端原生解析能力或仅监听本机的自建转换容器。"
  - q: "为什么客户端里看到的节点延迟很低，实际打开网页或播放视频依然很慢？"
    a: "客户端节点列表显示的延迟通常是单次 HTTP/HTTPS URL-Test 握手响应耗时，只代表控制面首包到达快慢，并不能等同于晚高峰持续吞吐带宽、丢包率或单线程下载速率。跨洲链路抖动、出口 IP 拥塞、节点倍率限速以及本地 DNS 解析偏离，都可能导致低延迟但实际加载缓慢。"
  - q: "为什么不建议把 ChatGPT、Claude 或网银放进 load-balance 负载均衡策略组？"
    a: "负载均衡会将同一用户的并发请求分散到多个不同出口 IP 的节点。对于 OpenAI、Anthropic、PayPal、海外银行及流媒体风控系统而言，短时间内来自多个不同自治系统或地区的频繁跳变极易触发会话失效、人机验证甚至账号封禁。这类高风控业务应绑定 select 手动固定节点组或低切换频率的 fallback 故障转移组。"
  - q: "Mihomo 内核与 sing-box 内核有什么关系，普通用户该怎么选？"
    a: "两者是并行发展的现代开源代理内核，并非上下代替代关系。Mihomo（原 Clash Meta）完整延续 Clash YAML 配置体系与策略组生态，拥有最丰富的桌面与路由图形客户端及现成机场订阅；sing-box 采用结构化 JSON 配置与统一架构，在低内存设备与跨平台原生客户端（如 Karing、Hiddify、SFI/SFA/SFM、HomeProxy）中表现突出。新手直接消费机场 YAML 订阅优先选 Mihomo 系客户端。"
  - q: "所有标榜支持全平台使用的机场都提供 Clash 订阅链接吗？"
    a: "不是。在本站归档的 34 家机场品牌资料中，多家主打专属一键登录客户端的品牌明确不提供第三方订阅链接，或仅在部分套餐与一次性档位开放 Clash 订阅。购买前必须核查该品牌对应套餐是否下发标准 Clash/Mihomo 订阅 URL，切勿凭全平台宣传语默认兼容。"
  - q: "Clash 客户端免费开源，为什么还要单独购买机场订阅服务？"
    a: "Clash Verge Rev、FlClash、Clash Meta for Android 等开源客户端只是本地运行的分流与协议执行软件，不包含任何境外服务器、跨境专线或带宽流量。用户需要另行获取合法合规的服务器节点或机场订阅服务，再将订阅配置导入客户端运行，软件工具与网络线路服务属于完全独立的两层。"
relatedLinks:
  - label: "Clash 订阅导入与配置新手完整教程"
    href: "/clash/subscription-guide/"
  - label: "Clash 内核演进：Mihomo、Clash Meta 与 sing-box 区别"
    href: "/clash/mihomo-core/"
  - label: "Clash 分流规则（Rules / Rule-Providers）详解"
    href: "/clash/routing-rules/"
  - label: "资料明确支持 Clash 订阅的机场品牌汇总"
    href: "/clash/compatible-airports/"
  - label: "订阅转换原理与私密链接安全防护"
    href: "/clash/subconverter-safety/"
  - label: "桌面端首选：Clash Verge Rev 官方档案"
    href: "/clients/clash-verge-rev/"
---

# Clash 梯子完全指南：订阅架构、Mihomo 内核演进与规则分流实务

## 一、Answer-First：读懂 Clash 梯子背后的三层技术架构

中文用户在检索 Clash 梯子、Clash 订阅、Clash 配置怎么写时，最容易犯的认知错误就是把「网络线路服务」「底层代理引擎」和「桌面或手机图形界面」混为一谈。只要把这三层彻底拆开，90% 以上的购买踩坑、订阅报错、协议不兼容和山寨软件陷阱都会迎刃而解。

1. **订阅服务层（机场服务商或自建节点**）：负责维护国内入口服务器、跨境传输链路（如 IEPL、IPLC 内网专线或 BGP 多线中转）以及境外落地出口节点，按月付、年付或一次性流量包提供服务，并向用户下发包含节点参数与鉴权凭据的订阅 URL。在本站收录的 [34 家机场品牌大全](/brands/) 中，唯一主推品牌 [光速云](/brands/guangsuyun/) 明确同时提供自研客户端与 Clash、Shadowrocket 等第三方客户端订阅支持，而部分其他品牌则仅提供封闭专属客户端。
2. **核心引擎层（Proxy Core）**：负责解析 YAML 或 JSON 配置文件、执行协议加解密握手、维护 DNS 缓存与 Fake-IP 映射表、按照规则表执行流量分流的后台核心程序。原版 Clash 归档后，当前 Clash 生态的事实标准引擎是 **Mihomo**（原 Clash Meta）；与其并行发展的另一大现代跨平台核心则是 **sing-box**。
3. **图形客户端层（GUI Client**）：把命令行核心引擎封装成可视化软件，提供订阅拉取、节点延迟探测、托盘切换、覆写脚本注入、连接日志查看和系统代理/TUN 一键开关。例如桌面端的 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)、[Clash Nyanpasu](/clients/clash-nyanpasu/)、[Clash Party](/clients/clash-party/)，移动端的 [Clash Meta for Android](/clients/clash-meta-for-android/)、[Clash Mi](/clients/clash-mi/)、[Stash](/clients/stash/)，以及路由器端的 [OpenClash](/clients/openclash/) 与 [Nikki](/clients/nikki/)。

可以用一句话界定三者边界：**开源 Clash 客户端本身完全免费且不含任何节点，机场订阅提供的是可被核心引擎读取的线路配置与流量额度，只有当客户端版本、核心协议能力与机场下发格式三者精准对齐时，整套系统才会稳定工作。**

### 1.1 本专题与五个子页的内容边界声明

为了避免重复堆砌信息并帮助你直达所需工程文档，本专题 6 篇页面采用严格的职责分工：

| 页面路径 | 定位层级 | 本页负责的核心问题 | 不重复展开的边界 |
|---|---|---|---|
| [Clash 梯子完全指南](/clash/)（当前页） | L1 总控中枢 | 三层技术架构全景、六大平台客户端选型总览、完整生产级 Mihomo YAML 基准模板、系统代理与 TUN 机制对比、全局选型决策树与排错红线 | 不逐屏演示各平台按钮点击步骤，不罗列全部 34 家机场逐条审计表 |
| [Clash 订阅导入新手完整教程](/clash/subscription-guide/) | L2 操作落地 | 订阅 URL 识别、四大终端手把手导入流程、Clash Verge Rev Merge 与 JavaScript 覆写脚本实战、首连五步验收清单 | 不展开内核代码历史与全量协议演进细节 |
| [Clash 内核演进与 Mihomo 全史](/clash/mihomo-core/) | L2 引擎底层 | 原版 Clash → Clash Meta → Mihomo 与 sing-box / Xray 架构对比、MRS 与 SRS 编译机制、TUN 协议栈与嗅探参数调优、28 款客户端与内核映射 | 不展开机场购买评测与订阅转换安全攻防 |
| [Clash 分流规则配置详解](/clash/routing-rules/) | L2 规则工程 | 规则自上而下匹配原理、`no-resolve` 与 DNS 防泄露、MRS/YAML `rule-providers`、AI 与流媒体策略组工程模板、覆写注入脚本 | 不展开零基础软件安装与机场套餐价格对比 |
| [兼容 Clash 订阅的机场品牌汇总](/clash/compatible-airports/) | L2 采购核查 | 全库 34 家机场 Clash/Mihomo 兼容四级审计总表、专属端限制拆解、双机场 `proxy-providers` 故障转移配置、购前五步验证法 | 不展开单个协议加密数学原理 |
| [订阅转换原理与私密链接安全手册](/clash/subconverter-safety/) | L2 安全防护 | Base64 / Clash YAML / sing-box JSON 格式映射、公网免费转换站威胁模型、本机 Docker 自建 Subconverter 与 Sub-Store 方案、链接泄露应急处置 | 不展开客户端日常 UI 配置教学 |

---

## 二、生态断代史：为什么 2026 年必须彻底淘汰原版 Clash

在真实的技术支持案例中，超过一半的「导入订阅报错」「所有节点显示超时」「明明买了专线却连不上」都源自同一个历史遗留问题：用户从搜索引擎广告位下载了早已停止维护的原版 Clash（如 Clash for Windows 0.20.x 或 ClashX 老版本），却试图导入 2025–2026 年部署新协议的机场订阅。

2023 年 11 月，原版 Clash 核心仓库及主流衍生图形端陆续归档停更。此后出现了两个截然相反的走向：一方面，开源社区在 Clash Meta 基础上重塑出持续迭代的 **Mihomo** 生态与 **sing-box** 生态；另一方面，中文搜索结果前排迅速被大量冒牌「Clash 官网」「Clash 中文版免费下载」网站占据，这些仿冒页面要么提供陈旧内核，要么在安装包中夹带广告插件甚至窃取剪贴板与浏览器 Cookie 的恶意程序。

继续使用原版 Clash 核心会立刻撞上四道技术硬墙：

1. **协议代际断层**：在 [本站代理协议百科](/wiki/) 追踪的五大主流协议中，**VLESS**（搭配 TLS 或 REALITY）、**Hysteria 2**（基于 UDP/QUIC 拥塞控制）以及部分专线节点开始试点的 **AnyTLS**，原版 Clash 内核一概不支持。在本站收录的机场资料里，包括 [光速云](/brands/guangsuyun/)、[微风网络](/brands/breezenet/)、[极连云](/brands/jilianyun/)、[速界](/brands/speedworld/)、[光年梯](/brands/guangnianti/)、[一翻云](/brands/yifanyun/) 在内的大量品牌均已标注 VLESS 或 Hysteria 2 协议。一旦用老内核读取新订阅，轻则节点直接被静默丢弃，重则整个配置文件因未知字段解析失败而拒绝启动。
2. **规则集性能与内存瓶颈**：老旧原版配置动辄内嵌数万条明文 `DOMAIN-SUFFIX` 与 `IP-CIDR` 文本规则，启动加载缓慢且在低内存路由器上极易触发内存溢出。现代 Mihomo 引入了二进制预编译的 **MRS 规则集**（Mihomo Rule Set），检索耗时与内存占用大幅降低，且支持自动定期更新远程规则库。
3. **DNS 与协议嗅探能力不足**：现代流媒体与 AI 平台广泛启用 HTTP/3（QUIC）与加密客户端问候（ECH）。Mihomo 内核内置增强型 `sniffer` 流量嗅探、DoH/DoQ/DoH3 加密 DNS 并发查询、`nameserver-policy` 按域名分流解析以及更精细的 `fake-ip-filter` 过滤机制，这些关键能力在老内核中均处于缺失或残缺状态。
4. **本地接口与运行时安全隐患**：原版图形端长期停留在不再更新的 Electron 与系统组件版本上，若开启局域网共享或外部控制端口却未设置 `secret` 鉴权密钥，极易暴露本地代理控制面。

更完整的内核架构对比与迁移路线，请进一步阅读 [Clash 内核演进全史：从原版 Clash 到 Mihomo 与 sing-box](/clash/mihomo-core/)。

### 2.1 六大平台现代 Clash / Mihomo 生态客户端全景表

以下客户端名称、平台覆盖与官方项目入口均严格核对自本站 28 款客户端资料库（仅指向官方 GitHub 仓库、官方分发文档或 Apple App Store 正版页，不收录任何第三方搬运镜像）：

| 操作系统平台 | 优先考察客户端（站内档案） | 底层内核或格式特性 | 官方项目核验入口 | 典型定位与注意边界 |
|---|---|---|---|---|
| Windows / macOS / Linux | [Clash Verge Rev](/clients/clash-verge-rev/) | Mihomo · Clash YAML | [GitHub 官方仓库](https://github.com/clash-verge-rev/clash-verge-rev) | 桌面主力开源图形端，支持系统代理、TUN 服务模式、Merge 与 JS 全局覆写 |
| Windows / macOS / Android / Linux | [FlClash](/clients/flclash/) | ClashMeta / Mihomo · Clash YAML | [GitHub 官方仓库](https://github.com/concord-net/FlClash) | 跨桌面与 Android 的统一界面方案；原仓库已跳转至 `concord-net/FlClash`，注意核对迁移后签名 |
| Windows / macOS / Linux | [Clash Nyanpasu](/clients/clash-nyanpasu/) | 多内核架构 · Clash YAML | [GitHub 官方仓库](https://github.com/LibNyanpasu/clash-nyanpasu) | 偏重桌面配置增强与配置链管理，具体内核资产以发行页为准 |
| Windows / macOS / Linux | [Clash Party](/clients/clash-party/) | Mihomo 系 · Clash YAML | [GitHub 官方仓库](https://github.com/mihomo-party-org/clash-party) | 原名 Mihomo Party，已更名为 Clash Party；升级或照旧教程操作前应先备份配置 |
| Windows / macOS / Android / iOS / Linux | [Clash Mi](/clients/clash-mi/) | Mihomo · Clash YAML | [GitHub 官方仓库](https://github.com/KaringX/clashmi) | 全五平台覆盖的 Mihomo 系客户端，与同作者的 sing-box 系 [Karing](/clients/karing/) 属不同软件实体 |
| Windows / macOS / Android / iOS / Linux | [Karing](/clients/karing/) | sing-box · 兼容 Clash YAML 与 sing-box JSON | [GitHub 官方仓库](https://github.com/KaringX/karing) | 适合希望一套软件同时消费 Clash 订阅与 sing-box 规则的跨平台用户 |
| Android | [Clash Meta for Android](/clients/clash-meta-for-android/) | Clash Meta · Clash YAML | [GitHub 官方仓库](https://github.com/MetaCubeX/ClashMetaForAndroid) | Android 规则隧道客户端，官方包名 `com.github.metacubex.clash.meta`，切勿与停更旧版混同 |
| iOS / iPadOS | [Stash](/clients/stash/) | Stash 引擎 · Clash YAML 风格 | [App Store 产品页](https://apps.apple.com/us/app/stash-rule-based-proxy/id1596063349) | 付费软件，高度兼容 Clash 风格规则、策略组与覆写，但部分 Mihomo 新字段仍需按版本核对 |
| iOS / iPadOS | [Potatso](/clients/potatso/) | 商店资料标注兼容 Mihomo | [App Store 产品页](https://apps.apple.com/us/app/potatso/id1239860606) | 已由早期旧协议描述演进为标注兼容 Mihomo，注意商店内含订阅或买断收费模式 |
| iOS / iPadOS | [Shadowrocket](/clients/shadowrocket/) | 通用节点与规则引擎 | [App Store 产品页](https://apps.apple.com/us/app/shadowrocket/id932747118) | 俗称小火箭，面向通用订阅与规则管理，不附送任何节点，适合机场不发纯 Clash YAML 时的兜底 |
| OpenWrt 路由器 | [OpenClash](/clients/openclash/) | Mihomo · Clash YAML | [GitHub 官方仓库](https://github.com/vernesong/OpenClash) | OpenWrt 生态最成熟的 Clash 透明代理插件，部署前需核对 CPU 架构、固件与内存余量 |
| OpenWrt 路由器 | [Nikki](/clients/nikki/) | Mihomo · Clash YAML | [GitHub 官方仓库](https://github.com/nikkinikki-org/OpenWrt-nikki) | 新一代轻量 Mihomo 透明代理，官方明确要求 OpenWrt 不低于 24.10、Linux 内核不低于 5.13 及 `firewall4` |

> [!WARNING]
> **安装安全红线**：若你在 Android 端搜索旧教程提到的 [NekoBox for Android](/clients/nekobox-android/)，请注意该原仓库已于 2026-11-21 归档，且原资料明确警示其同名 Google Play 版本曾被第三方控制。任何时候都不要凭应用商店同名搜索盲装代理软件，务必对照 [28 款客户端官方大全](/clients/) 核验发布者与包名。

---

## 三、数据流拓扑与生产级 Mihomo YAML 基准配置拆解

理解 Clash 梯子最好的方式，不是背诵零散名词，而是跟踪一个 HTTP/HTTPS 或 UDP 数据包从你本机应用程序出发，经过本地入站、DNS 解析、流量嗅探、规则引擎、策略组调度，最终经由加密出站抵达目标服务器的完整生命周期。

<DataVisualCharts mode="topology" />

### 3.1 完整可复用的 Mihomo 生产级 YAML 基准骨架

下面是一份面向现代 Mihomo 内核的完整、可直接参考或拆解覆写的工程级配置模板。它涵盖了 `mixed-port`、高性能网络调优、`sniffer` 协议嗅探、`tun` 虚拟网卡、防污染 Fake-IP DNS 与精细化 `fake-ip-filter`、三类核心策略组（`select` / `url-test` / `fallback`），以及基于 MRS 规则集的标准化分流框架（占位节点参数请替换为你从机场获取的真实配置，切勿直接填入来路不明的公开节点）：

```yaml
# ==============================================================================
# Mihomo (Clash Meta) 生产级工程基准配置骨架
# 适用：Clash Verge Rev / FlClash / Clash Party / OpenClash / Nikki
# 说明：如使用机场远程订阅，建议通过客户端「Merge 覆写」或「JS 脚本」注入
#       dns / tun / sniffer / rules 区块，而非手改会被覆盖的原始订阅文件。
# ==============================================================================

mixed-port: 7897               # 单端口同时监听 HTTP 与 SOCKS5 本地代理
allow-lan: false               # 仅允许本机连接；如要给同局域网手机/游戏机共享再改为 true
bind-address: "127.0.0.1"      # 绑定回环地址，防止公网或不可信局域网扫描端口
mode: rule                     # 日常固定 rule；排查规则漏网时才临时切 global
log-level: warning             # 日常 warning 降噪，排错时可临时切 info 或 debug
ipv6: false                    # 绝大多数场景建议关闭本地代理侧 IPv6 以避免分流绕过或慢回退

# 性能与连接体验优化
unified-delay: true            # 统一延迟测算，消除不同协议握手轮次造成的虚高延迟偏差
tcp-concurrent: true           # 对多 IP 域名启用 TCP 并发建连，显著降低弱网首包等待
find-process-mode: strict      # 进程匹配模式（桌面端可用 strict，路由器网关端改 off）
global-client-fingerprint: chrome  # 为支持 uTLS 的节点统一模拟常见浏览器 TLS 指纹

# 控制面板安全（切勿在公网 IP 上无密码暴露 external-controller）
external-controller: 127.0.0.1:9097
secret: "replace-with-strong-random-token"

# 状态持久化：重启后记住你手动选中的节点，并缓存 Fake-IP 映射
profile:
  store-selected: true
  store-fake-ip: true

# 流量嗅探：在 TUN 或代理接管裸 IP 连接时，从 TLS SNI / HTTP Host / QUIC 中还原真实域名
sniffer:
  enable: true
  force-dns-mapping: true
  parse-pure-ip: true
  override-destination: true
  sniff:
    HTTP:
      ports: [80, 8080-8880]
      override-destination: true
    TLS:
      ports: [443, 8443]
    QUIC:
      ports: [443, 8443]
  skip-domain:
    - "Mijia Cloud"
    - "+.push.apple.com"
    - "+.lan"

# TUN 虚拟网卡配置（需要管理员权限或 Clash Verge Rev 服务模式）
tun:
  enable: false                # 默认关闭，需要全应用/终端/游戏接管时在客户端一键开启
  stack: mixed                 # mixed 兼顾 TCP 吞吐性能与 UDP 兼容稳定性
  auto-route: true
  auto-detect-interface: true
  strict-route: true           # 防止 Windows/macOS 多网卡场景出现流量绕过泄漏
  dns-hijack:
    - "any:53"
    - "tcp://any:53"
  mtu: 1400                    # 适当低于 1500，降低 PPPOE 与加密隧道叠加导致的分片丢包

# DNS 核心模块：Fake-IP 防污染 + 国内海外分流解析 + 内网与特殊服务白名单
dns:
  enable: true
  cache-algorithm: arc
  listen: 127.0.0.1:1053
  ipv6: false
  respect-rules: true          # 让 DNS 上游查询也遵守分流规则，杜绝经本地直连查询海外域名
  enhanced-mode: fake-ip
  fake-ip-range: 198.18.0.1/16
  fake-ip-filter-mode: blacklist
  fake-ip-filter:
    - "*.lan"
    - "*.local"
    - "localhost.ptlogin2.qq.com"
    - "+.msftconnecttest.com"
    - "+.msftncsi.com"
    - "ntp.*.com"
    - "time.*.com"
    - "+.srv.nintendo.net"
    - "+.stun.playstation.net"
    - "xbox.*.microsoft.com"
    - "+.battlenet.com.cn"
    - "+.weixin.qq.com"
    - "+.alipay.com"
    - "*.corp.example.internal"  # 企业内网域名务必加入白名单，确保获取真实内网 IP
  default-nameserver:
    - 223.5.5.5
    - 119.29.29.29
  proxy-server-nameserver:
    - https://dns.alidns.com/dns-query
    - https://doh.pub/dns-query
  nameserver:
    - https://dns.alidns.com/dns-query
    - https://doh.pub/dns-query
  fallback:
    - https://1.1.1.1/dns-query
    - https://dns.google/dns-query
  fallback-filter:
    geoip: true
    geoip-code: CN
    ipcidr:
      - 240.0.0.0/4
      - 0.0.0.0/32

# 节点清单（示例占位，实际由机场订阅下发或通过 proxy-providers 自动拉取）
proxies:
  - name: "香港 IEPL 01 [x1]"
    type: vless
    server: hk01.example.net
    port: 443
    uuid: 00000000-0000-0000-0000-000000000001
    network: tcp
    tls: true
    udp: true
    servername: hk01.example.net
    client-fingerprint: chrome

  - name: "新加坡 IEPL 01 [x1]"
    type: vless
    server: sg01.example.net
    port: 443
    uuid: 00000000-0000-0000-0000-000000000002
    network: tcp
    tls: true
    udp: true
    servername: sg01.example.net
    client-fingerprint: chrome

  - name: "备用节点-日本 01"
    type: hysteria2
    server: jp-backup.example.net
    port: 443
    password: "example-password"
    sni: jp-backup.example.net
    skip-cert-verify: false

# 策略组：将手动选择、自动择优与故障转移按业务风险分层组合
proxy-groups:
  - name: "🚀 日常代理"
    type: select
    proxies:
      - "⚡ 自动择优"
      - "🛡️ 主备故障转移"
      - "香港 IEPL 01 [x1]"
      - "新加坡 IEPL 01 [x1]"
      - DIRECT

  - name: "🤖 AI 办公专线"
    type: select               # 高风控 AI 业务禁止使用 load-balance，优先锁定固定区域节点
    proxies:
      - "新加坡 IEPL 01 [x1]"
      - "备用节点-日本 01"
      - "🚀 日常代理"

  - name: "⚡ 自动择优"
    type: url-test
    url: "https://www.gstatic.com/generate_204"
    interval: 300              # 每 5 分钟探测一次即可，过短会耗电并触发风控
    tolerance: 50              # 仅当新节点比当前快 50ms 以上才切换，避免频繁抖动切线
    proxies:
      - "香港 IEPL 01 [x1]"
      - "新加坡 IEPL 01 [x1]"

  - name: "🛡️ 主备故障转移"
    type: fallback             # 严格按顺序保底，主节点彻底不可用才自动切到备用机场节点
    url: "https://www.gstatic.com/generate_204"
    interval: 180
    proxies:
      - "香港 IEPL 01 [x1]"
      - "备用节点-日本 01"

  - name: "🐟 漏网之鱼"
    type: select
    proxies:
      - "🚀 日常代理"
      - DIRECT

# 远程规则集（推荐优先采用二进制 MRS 格式，解析快且内存占用极低）
rule-providers:
  private_domain:
    type: http
    behavior: domain
    format: mrs
    url: "https://testingcf.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/private.mrs"
    path: ./ruleset/private_domain.mrs
    interval: 86400
  cn_domain:
    type: http
    behavior: domain
    format: mrs
    url: "https://testingcf.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/cn.mrs"
    path: ./ruleset/cn_domain.mrs
    interval: 86400
  cn_ip:
    type: http
    behavior: ipcidr
    format: mrs
    url: "https://testingcf.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geoip/cn.mrs"
    path: ./ruleset/cn_ip.mrs
    interval: 86400
  openai:
    type: http
    behavior: domain
    format: mrs
    url: "https://testingcf.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/openai.mrs"
    path: ./ruleset/openai.mrs
    interval: 86400
  anthropic:
    type: http
    behavior: domain
    format: mrs
    url: "https://testingcf.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/anthropic.mrs"
    path: ./ruleset/anthropic.mrs
    interval: 86400

# 分流规则（严格遵循自上而下首次命中即终止原则）
rules:
  - RULE-SET,private_domain,DIRECT
  - IP-CIDR,10.0.0.0/8,DIRECT,no-resolve
  - IP-CIDR,172.16.0.0/12,DIRECT,no-resolve
  - IP-CIDR,192.168.0.0/16,DIRECT,no-resolve
  - RULE-SET,openai,🤖 AI 办公专线
  - RULE-SET,anthropic,🤖 AI 办公专线
  - RULE-SET,cn_domain,DIRECT
  - RULE-SET,cn_ip,DIRECT,no-resolve
  - MATCH,🐟 漏网之鱼
```

### 3.2 五大核心模块的工程关键点解析

即便你不打算手写整份 YAML，读懂上述配置中的五个核心区块也能让你在面对任何故障时精准下手：

1. **端口与监听边界（`mixed-port` 与 `bind-address`**）：`mixed-port` 合并了传统 HTTP 与 SOCKS5 双端口，同一监听端口能通过首字节探测自动识别客户端发起的是 HTTP 代理请求、HTTP `CONNECT` 隧道还是 SOCKS5 握手（包括 `UDP ASSOCIATE` 转发），从而大幅简化终端环境变量（如 `HTTP_PROXY`、`HTTPS_PROXY`、`ALL_PROXY`）与开发工具配置。如果电脑连接的是咖啡馆、机场、酒店或校园公共 Wi-Fi，务必保持 `allow-lan: false` 且 `bind-address: "127.0.0.1"`，否则同一二层广播域内的其他设备可以直接扫描并借用你的本地代理端口免费消耗付费套餐流量，甚至通过无密码暴露的外部控制接口篡改你的分流规则或读取正在访问的域名列表。只有在家庭可信局域网内确实需要给电视、Switch 或手机提供代理中转时，才临时开启 `allow-lan: true` 并配合系统防火墙仅放行内网网段。
2. **DNS 解析双模式与防回环机制（Fake-IP 与 Redir-Host**）：DNS 是决定能否顺畅访问海外服务与国内 CDN 是否被导偏的隐形枢纽。在 Fake-IP 模式下，内核拦截本机 DNS 查询后直接从 `198.18.0.1/16` 保留段分配一个虚拟 IP 并在内存中建立「虚拟 IP → 真实域名」的双向映射表，应用层拿到虚拟 IP 立即发起建连，核心接管连接后还原真实域名并直接交给境外落地节点完成远端解析。这样做既彻底消灭了本地运营商 DNS 污染，又省去了一次本地跨境 DNS 往返，首次建连速度明显优于传统方案；同时开启 `profile.store-fake-ip: true` 可以在客户端重启后保留最近映射，避免浏览器缓存旧虚拟地址导致的短暂断流。但它也有明确副作用：如果忘记将公司内网域名、校园网认证门户、国内网银安全控件、Apple 推送服务和联机游戏 STUN 服务器写入 `fake-ip-filter`，这些依赖真实 IP 校验或直连内网通信的程序就会发生断连或提示环境异常。此外，现代 Mihomo 配置中 `proxy-server-nameserver` 与 `respect-rules: true` 同样不可或缺：前者专门用于解析机场节点本身域名（防止解析机场入口地址时走入代理死循环），后者确保 `nameserver` 与 `fallback` 发起的加密 DNS 请求本身也受分流规则约束，避免海外 DoH 域名经国内宽带直连而超时或暴露解析行为。Redir-Host 模式则先通过本地配置的加密 DoH/DoQ 服务器并发查询真实 IP，再结合 `GEOIP` 判断走向，兼容某些对虚拟 IP 极度敏感的老旧内网客户端，但首次建连耗时略高于 Fake-IP 且对上游 DNS 配置严谨度要求更高。完整底层原理解析见 [TUN 模式与 DNS 专题](/wiki/tun-and-dns/)。
3. **节点协议与字段健康度（`proxies`**）：节点列表中的每一项都精确定义了客户端与远端服务器建立加密隧道的参数。`udp: true` 开关决定该节点是否允许承载 UDP 报文，若关闭会导致 HTTP/3（QUIC）、实时语音通话、视频会议与部分联机服务退化甚至失败；`skip-cert-verify` 在正规部署中应尽可能保持 `false` 以确保标准 TLS 证书链校验生效，防止路径上的中间人证书替换，仅在明确确认自有服务器使用自签证书且知晓风险时才斟酌调整；`client-fingerprint`（如 `chrome`、`firefox`、`safari`）利用 uTLS 库模拟常见浏览器的 TLS ClientHello 握手特征，降低被中间件误判为非标流量的概率。需要反复强调的是：**客户端列表里看到的延迟数字只是基于探测目标（常见为 `generate_204`）的单次 HTTP 响应耗时，受当前瞬时抖动和探测节点缓存影响很大，绝不能把单次测出的低延迟绿色数值等同于全天晚高峰的持续带宽或零丢包体验**。
4. **策略组防抖与风控隔离（`proxy-groups`**）：策略组是 Clash 区别于简易单节点连接工具的核心优势。使用 `url-test` 自动测速择优时，一定要同时配置合理的 `interval`（建议 300 秒左右）和 `tolerance` 容差阈值（如 50 毫秒）：没有容差保护时，两个延迟相近的节点会因为十几毫秒的自然网络波动来回切换，直接打断正在进行的 SSH 会话、Git 大仓库推送、远程桌面或 AI 长文本流式输出。使用 `fallback` 故障转移组时，核心会严格按列表从上到下锁定第一个健康节点，只有当主节点连续探测超时才会无缝切入第二个备用节点，非常适合将「主机场常规月付节点」与「第二家不限时备用流量节点」编排成高可用主备通道。至于 `load-balance` 负载均衡，仅适用于下载开源镜像或分布式爬虫等无状态并发场景，严禁把 ChatGPT、Claude、Gemini、银行、PayPal 或流媒体登录账号放进负载均衡组。详细实战配置可参阅 [ChatGPT、Claude 与 Gemini 场景指南](/scenes/chatgpt-claude-gemini/) 和 [Clash 分流规则详解](/clash/routing-rules/)。
5. **规则优先级与 `no-resolve` 机制（`rules`**）：所有分流规则严格执行「自上而下首次命中即停止」原则。绝大多数配置故障源于两类疏忽：第一是把宽泛规则写在了精细规则前面（例如把 `GEOIP,CN,DIRECT` 放在了特定海外服务域名之前，或者误把某条通配规则前置，导致后方的 AI 专属分流永远没有机会被匹配）；第二是在 `IP-CIDR`、`GEOIP` 或 IP 类 `RULE-SET` 后遗漏了 `no-resolve` 标记。一旦遗漏，当请求目标是一个尚未在本地解析的陌生海外域名时，引擎为了判断它是否属于某个国内 IP 段，不得不先在本地触发一次 DNS 解析，这不仅拖慢建连速度，还会制造本地 DNS 泄露风险。将精确域名规则置于前部，并在所有 IP 段规则末尾附加 `no-resolve`，是生产级配置必须遵守的工程纪律。

---

## 四、协议层与传输特征全景：Clash / Mihomo 如何承载五大现代协议

很多用户以为「只要都是 Clash 订阅，导入后体验就只看机场快不快」，但在工程实践中，底层代理协议与传输层封装方式直接决定了你的连接在校园网、企业防火墙、移动蜂窝弱网以及高丢包跨洲链路中的存活率与吞吐上限。结合本站 [代理协议百科](/wiki/) 资料库，当前 Mihomo 生态重点承载以下五类协议：

| 协议名称 | 协议类别与核心特征 | 典型适配客户端 | 优势适用场景 | 已知技术局限与排错要点 |
|---|---|---|---|---|
| [VLESS](/wiki/vless/) | 现代无状态轻量协议，本身不做冗余二次加密，依赖外层 TLS 或 REALITY 保障机密性与抗特征识别 | Clash Verge Rev、FlClash、v2rayN、v2rayNG、Shadowrocket、sing-box | 搭配 IEPL/IPLC 专线或直连 REALITY 时的全天候主力选择，CPU 开销低，移动端更省电 | 原版 Clash 内核完全不支持，必须使用 Mihomo 或 sing-box 核心；对设备系统时间同步敏感 |
| [Trojan](/wiki/trojan/) | 直接寄生于标准 HTTPS/TLS 通道，通过握手首包密码鉴权区分合法代理流量与普通 Web 请求 | Clash Verge Rev、Stash、Shadowrocket、v2rayN、OpenClash | 跨客户端兼容覆盖面极广，企业防火墙仅放行 443 端口 TCP 流量时穿透表现成熟 | 对服务端证书链与 SNI 配置敏感；在跨洲高丢包弱网下易受 TCP 队头阻塞影响 |
| [Shadowsocks](/wiki/shadowsocks/) | 历史最悠久且最轻量的流式/AEAD 加密协议（含增强防重放的 SS-2022 变体） | Clash Verge Rev、FlClash、Shadowrocket、Stash、Quantumult X、OpenClash | 搭配企业级内网专线（IEPL/IPLC）中转入口时加密开销极低、延迟表现均衡 | 公网直连环境下抗流量特征分析能力较弱，极度依赖中转或内网专线入口承载；SS-2022 需较新内核支持 |
| [Hysteria 2](/wiki/hysteria2/) | 基于 UDP/QUIC 与定制暴力拥塞控制算法的高速传输协议，支持伪装 HTTP/3 流量 | Clash Verge Rev、FlClash、Hiddify、Karing、Shadowrocket、sing-box | 跨洲际长距离（如美西、欧洲）高延迟高丢包链路中显著拉升单线程可用吞吐 | 在严格限制或对 UDP 施加猛烈 QoS 限速的校园网、政企内网或部分宽带环境下易断流降速 |
| AnyTLS | 面向缓解 TLS-in-TLS 嵌套数据包长度特征的新型填充传输协议 | 新版 Mihomo（Clash Verge Rev）、FlClash、sing-box | 部分品牌专线节点试点部署，用于改善嵌套 TLS 握手与包长指纹特征 | 老旧客户端与未及时升级的内核普遍不支持，导入出现字段报错时须先升级核心版本 |

### 4.1 不同网络环境下的协议组合建议

1. **家庭千兆光纤或企业专线宽带（低丢包、稳定 TCP 环境**）：首选基于 IEPL 或 IPLC 专线的 VLESS、Trojan 或 Shadowsocks 节点。在低丢包条件下，TCP 承载的加密隧道能保持极低抖动，适合远程会议、SSH 终端交互与实时 AI 对话，且几乎不会触发运营商针对大流量 UDP 的限速策略。
2. **跨洲直连或高丢包弱网（如酒店公共 Wi-Fi、跨境高峰期公网链路**）：如果机场同时提供 Hysteria 2 节点，可以在常规 TCP 节点出现网页加载缓慢或视频缓冲转圈时，手动切换至 Hysteria 2 组对比观察。由于 QUIC 在传输层以独立流方式复用数据包，单包丢失不会卡住整个连接队列，但务必留意是否遇到校园网封禁 UDP 443 端口。
3. **仅放行标准 80/443 端口的严苛办公内网**：优先测试采用标准 TLS 443 端口的 VLESS 或 Trojan 节点，并确保配置中的 `client-fingerprint` 设置为常见浏览器指纹。若内网存在深度包检测或强制透明 HTTP 代理，切勿盲目开启 TUN 覆盖全网路由，应先以系统代理模式逐一验证连通性，避免引发公司安全设备告警。

---

## 五、系统代理（System Proxy）与 TUN 虚拟网卡的工程抉择

很多新手在打开 Clash Verge Rev 或 FlClash 后发现「Chrome 能打开 Google，但终端里的 `git clone`、`pip install`、`brew update` 或者 AI 编程工具依然超时」，根本原因在于混淆了 **系统代理** 与 **TUN 虚拟网卡** 的工作层级。

| 对比维度 | 系统代理（System Proxy） | TUN 虚拟网卡模式 |
|---|---|---|
| 工作网络层级 | 应用层（向操作系统注册 HTTP/SOCKS5 代理地址与端口） | 网络层 / 传输层（创建虚拟网卡并接管系统路由表默认流量） |
| 生效应用范围 | 仅对主动读取系统代理环境变量的浏览器与桌面软件生效 | 接管绝大多数系统进程、CLI 终端、容器、桌面 IDE、游戏及非代理感知软件 |
| 权限与系统依赖 | 普通用户权限即可开关，对系统网络栈侵入极低 | Windows 需管理员权限或安装服务模式；macOS 需授权网络扩展或 root 提权 |
| 对 DNS 配置敏感度 | 较低（域名通常直接通过 HTTP CONNECT / SOCKS5h 交由代理核心处理） | 极高（必须配合 `dns-hijack`、Fake-IP 或加密 DoH，否则极易出现 DNS 泄露或全网断连） |
| 常见冲突对象 | 浏览器代理扩展（如 SwitchyOmega）、其他软件残留的系统代理设置 | 企业 SSL VPN、零信任客户端（Tailscale/WireGuard/ZeroTier）、部分杀毒软件防火墙 |
| 耗电与性能开销 | 极低，适合普通网页浏览与办公电脑长期开启 | 略高于系统代理，但在现代桌面与路由器上开销可控 |
| 推荐日常策略 | 仅用浏览器办公、频繁切换企业 VPN 的用户优先常驻 | 开发者、AI 编程工具、需要全局按规则分流或联机加速的用户优先启用 |

### 5.1 两种模式的实战互补建议

1. **普通办公与轻度用户**：日常仅开启系统代理配合规则模式（Rule）即可，遇到个别终端命令需要走代理时，临时在终端注入环境变量 `export https_proxy=http://127.0.0.1:7897 http_proxy=http://127.0.0.1:7897 all_proxy=socks5://127.0.0.1:7897`，既省心又彻底避免与公司内网 VPN 抢路由表。需要注意，某些命令行工具（如老版本 `git`、`curl` 或 Python 包管理器）对大写的 `HTTPS_PROXY` 与小写的 `https_proxy` 读取偏好不同，必要时可同时声明大小写并设置 `NO_PROXY=localhost,127.0.0.1,10.0.0.0/8,192.168.0.0/16` 以免影响本地开发服务调试。
2. **重度开发与多工具协同用户**：安装客户端服务模式后启用 TUN（`stack: mixed` + `strict-route: true`），同时将公司 VPN 网段、内网域名、局域网网段写入 `fake-ip-filter` 与 `DIRECT` 规则顶部。特别要注意的是，如果工作电脑安装了 Docker Desktop、WSL2 或虚拟机，开启 `strict-route: true` 后需测试容器拉取镜像与宿主机互访是否顺畅；如遇到特定虚拟网卡路由冲突，可在路由排除列表（`route-exclude-address`）中精准豁免容器内网子网，完整步骤见 [TUN 模式故障排查手册](/help/tun-mode-issues/)。
3. **家庭多设备与电视/主机用户**：不要在每台电视、机顶盒或游戏机上折腾系统代理，直接利用支持 Mihomo 的软路由部署 [OpenClash](/clients/openclash/) 或 [Nikki](/clients/nikki/) 实现局域网透明分流。透明网关部署完毕后，局域网内的 Apple TV、PlayStation、Nintendo Switch 与访客手机无需安装任何代理客户端即可自动按规则分流，同时还能借助路由器的精细访问控制，把不需要代理的智能家居摄像头与 NAS 存储排除在代理链路之外，具体架构对比可查看 [多设备家庭场景指南](/scenes/multi-device-family/)。

---

## 六、控制面可观测性：用连接日志与外部面板精准排错

大多数新手把 Clash 客户端当成「只有开关和选节点两个按钮的黑盒」，一旦某个网页打不开或者某款 App 莫名其妙消耗了大量流量，只能靠重启电脑或盲目切节点碰运气。实际上，Mihomo 内核暴露了一套高度透明的实时可观测接口（External Controller RESTful API 与 WebSocket 流），无论是在 Clash Verge Rev / FlClash 内置的连接页面，还是在本地打开的第三方 Web 控制面板（如 Metacubexd、Yacd-Meta）中，你都可以像网络工程师一样实时透视每一条数据流。

### 6.1 读懂 Connections 连接审计面板的六个关键字段

打开客户端的「连接（Connections）」标签页，在搜索框里输入正在排查的域名或进程名，重点核对以下六列信息，30 秒内就能区分问题到底出在规则、DNS、节点还是本机应用：

1. **Host（目标主机或 IP**）：如果这里显示的是清晰域名（如 `api.openai.com`），说明应用走了系统代理或 `sniffer` 嗅探成功还原了域名；如果满屏都是纯数字公网 IP 却看不到域名，说明该程序在 TUN 模式下绕过了内核 DNS 或加密 SNI 未能被嗅探，此时域名分流规则将全部失效，只能落入 IP 规则或 `MATCH` 兜底，必须立即检查 `sniffer` 与 `dns-hijack` 配置。
2. **Rule（命中规则**）：清晰显示这条连接究竟命中了配置文件中的哪一条规则（例如 `RuleSet(openai)`、`GeoIP(CN)` 或 `Match`）。如果你发现访问微信视频号或百度网盘居然命中了 `Match` 并走上了境外节点，就立刻抓到了「流量偷跑元凶」，只需将对应域名或进程补进直连规则即可彻底止血。
3. **Chains（策略链**）：展示数据包实际经过的策略组跳转路径与最终出站节点（例如 `香港 IEPL 01 [x1] ← ⚡ 自动择优 ← 🚀 日常代理`）。如果目标业务要求必须走新加坡或美国落地，但 `Chains` 显示最终落到了香港节点，立刻就能定位到是 AI 策略组未正确指向目标地区，而不是「机场节点坏了」。
4. **Network & Type（协议类型与入站来源**）：显示该连接是 `TCP` 还是 `UDP`，以及从 `HTTP`、`SOCKS5` 还是 `TUN` 入站。如果看到某条连接从 `HTTP` 入站而你的系统代理是关着的，说明某个浏览器扩展或软件自身写死了旧代理端口。
5. **Upload / Download（实时上下行字节数**）：排查套餐流量异常暴涨时，按下载量倒序排列当前和已关闭的连接记录，几秒钟就能揪出后台偷偷经代理下载系统更新、云盘同步或 P2P 资源的进程。
6. **Process（来源进程名**）：在桌面端开启 `find-process-mode: strict` 后，面板会直接标出是哪个可执行文件发起了请求（如 `curl.exe`、`Cursor`、`WeChat`）。当你只想让某个特定国内客户端强行直连而不受域名变化影响时，使用精确进程名规则往往一劳永逸。

### 6.2 控制面接口的安全加固守则

虽然 `external-controller` 极大方便了连接审计与实时切换节点，但错误配置同样会打开严重的安全缺口：

- **强制绑定本机回环**：桌面电脑始终设置 `external-controller: 127.0.0.1:9097`，绝不要随意写成 `0.0.0.0:9097`。若写成 `0.0.0.0` 且未开启防火墙隔离，局域网内任何设备都可能读取你的实时浏览域名记录，甚至通过 API 接口下发恶意配置。
- **始终设置高强度 `secret`**：即使只监听本机或路由器内网管理段，也应配置随机长度不少于 16 位的 `secret` 鉴权密钥，防止浏览恶意网页时遭遇本地回环跨站请求攻击（CSRF / DNS Rebinding）静默修改你的代理模式或配置路径。
- **排错完毕及时恢复日志级别**：`log-level: debug` 会以极高频率将所有请求与解析细节写入磁盘，长期开启既拖慢低配路由器 I/O 性能，又可能在本地留下大量隐私历史记录；排错完成后应立即调回 `warning` 或 `error`。

---

## 七、多终端协同与长期稳态运维清单

把第一台电脑配通只是起点，真正决定未来一整年用得省心与否的，是一套可复用、抗变化、防泄露的长期运维习惯。无论你是个人同时维护笔记本、手机和平板，还是家庭多成员共享软路由网关，都建议参照下面四条工程实践落地：

1. **订阅凭据与个人规则解耦管理**：千万不要直接把自己的规则修改直接写死在机场自动拉取的 YAML 正文里，因为只要订阅一刷新，你手工辛辛苦苦调好的 AI 策略组和内网白名单就会瞬间被清空。正确架构是把机场订阅仅当作「节点供应源」，用客户端内置的 Merge 覆写或 JavaScript 扩展脚本动态注入你的 `dns`、`tun`、内网直连规则与 AI 策略组（完整现成脚本见 [订阅导入与覆写实战教程](/clash/subscription-guide/) 和 [规则配置详解](/clash/routing-rules/)）。这样哪怕以后更换机场或增补备用订阅，所有个人习惯也能零成本无缝迁移。
2. **建立双通道灾备，拒绝单点依赖**：任何网络服务商都可能遭遇上游光缆割接、入口域名维护、节点波动甚至极端跑路风险（风险识别要点见 [机场跑路预警与风险科普](/risks/exit-scam-warning/)）。对于依赖外网开展跨境办公、代码开发或高频 AI 协作的用户，最稳健的低成本做法是「一份主力月付或年付套餐 + 一份不限时一次性流量包作为冷备」（例如结合本站唯一主推品牌 [光速云](/brands/guangsuyun/) 的一次性总流量档位，或在 [备用机场推荐清单](/recommend/backup/) 中横向比选），并在 Mihomo 中通过 `fallback` 策略组实现主节点故障时的自动无缝接管。
3. **升级客户端与切换内核前的备份规范**：像 [Clash Party](/clients/clash-party/)（原 Mihomo Party）或 [FlClash](/clients/flclash/) 这样迭代活跃的开源项目，在大版本升级时偶尔会调整配置目录结构或内核参数默认值。执行大版本更新前，先导出本地覆写脚本、个人规则与配置文件快照，并确认官网 Release Notes 中没有破坏性变更提示，再进行覆盖安装。
4. **季度安全体检与订阅轮换**：每隔三到六个月做一次 5 分钟例行体检：核对各终端客户端与 Mihomo 核心是否落后过多版本、检查机场后台消费记录是否存在非本人时段的异常流量陡增（如有立即重置订阅链接）、清理已经停用或归档的旧客户端（如停更的原版 Clash 或已归档的 NekoBox for Android），确保整套网络工具链始终运行在受上游维护的干净版本上。

---

## 八、Clash 生态兼容机场怎么选：34 家全库数据的核心洞察

买完机场才发现「官方只给下载自家专属 App，不给 Clash 订阅链接」，是 Clash 用户最痛的沉没成本。根据本站对全库 34 家机场品牌资料与客户端兼容矩阵的逐项审计，市场上的服务商在 Clash 兼容性上呈现出明显的四层分化：

<DataVisualCharts mode="compatibility" :limit="20" />

1. **资料明确支持 Clash / Mihomo 第三方订阅**：例如本站唯一主推品牌 [光速云](/brands/guangsuyun/)（资料记载同时提供自研客户端与 Clash、Shadowrocket 等第三方订阅，采用 VLESS 协议与 IEPL/IPLC 专线架构，覆盖月付 ¥25 起、轻量年付 ¥99/年以及致敬斯诺克 147 永久一次性 247GB 档位）与 [小明 Cloud](/brands/xiaoming-cloud/)（资料列明支持 Clash 与 Shadowrocket 第三方订阅）。这类品牌对标准 Clash 用户迁移成本最低。
2. **部分套餐受限或存在口径前提**：例如 [快狸](/brands/kuaili/) 资料记载 Clash 与 Shadowrocket 仅限一次性订阅，常规月付以自研端为主；[SOGO云](/brands/sogoyun/) 资料虽提及多系统与主流软路由，但正文同时注明不提供订阅，存在必须购前向客服二次确认的口径差异；[暮光加速](/brands/twilight/)、[Roxi](/brands/roxi/) 与 [可信云](/brands/kexinyun/) 也需针对目标套餐单独核对订阅下发权限。
3. **封闭专属客户端为主，不适合纯 Clash 工作流**：包括 [飞猫云](/brands/flycat/)、[隐形人](/brands/invisible/)、[无忧链接](/brands/worryfree/)、[Firefly](/brands/firefly/)、[灵猫网络](/brands/civetnet/)、[闪跃](/brands/flashleap/) 与 [全球云](/brands/globalcloud/) 共 7 家品牌，在归档资料中均以专属客户端登录为主或明确不提供订阅链接。如果你执意使用 Clash Verge Rev、Stash 或 OpenClash 管理自定义规则，应直接避开此类封闭体系，不要轻信「全平台可用」的模糊话术。
4. **待核实第三方订阅名单的广谱品牌**：其余 20 家品牌（如 [微风网络](/brands/breezenet/)、[星岛梦](/brands/xingdaomeng/)、[极连云](/brands/jilianyun/)、[速界](/brands/speedworld/)、[一翻云](/brands/yifanyun/) 等）虽多有提及第三方订阅或现代协议（VLESS、Trojan、Hysteria 2），但原清单未逐一列出兼容客户端白名单，购前应先试最小周期或直接向工单核实是否原生下发 Mihomo YAML。

> 想逐一查看全部 34 家机场的完整 Clash/Mihomo 兼容审计矩阵、购前五步核验话术，以及如何用 `proxy-providers` 组建「主机场 + 不限时备用机场」双活防断网架构，请直接前往 L2 专题 [兼容 Clash 订阅的机场品牌汇总与协议核查矩阵](/clash/compatible-airports/)。

---

## 九、Clash 梯子全局选型决策树

面对几十款客户端、两大现代内核、不同代理模式与 34 家服务商，你可以严格按下面五步决策树快速锁定适合自己环境的完整技术组合，无需盲目试错：

```text
[起点] 你是否需要自定义分流规则、终端/IDE 接管、多机场灾备或软路由全屋覆盖？
 ├── 否（只想装一个软件登录即用，不折腾规则）
 │    └── 可优先对比提供自研专属端的品牌（见 /recommend/beginner/）
 │        注意：若未来仍希望保留迁移至 Clash 的自由，优先选「自研端 + Clash 订阅」双轨品牌（如光速云）。
 │
 └── 是（进入 Clash / Mihomo 工程体系）
      │
      ├── [第一步：确定操作系统与官方客户端]
      │    ├── Windows / macOS / Linux 桌面主力 ──▶ Clash Verge Rev（首选）或 FlClash / Clash Party
      │    ├── Android 手机 / 平板 ────────────────▶ FlClash 或 Clash Meta for Android（CMFA）
      │    ├── iOS / iPadOS ───────────────────────▶ 偏好原生 Clash YAML 选 Stash / Clash Mi；需通用兜底选 Shadowrocket
      │    └── OpenWrt 软路由 ─────────────────────▶ 通用固件选 OpenClash；OpenWrt ≥ 24.10 + firewall4 考察 Nikki
      │
      ├── [第二步：核对机场下发的订阅格式与协议]
      │    ├── 原生提供 Clash / Mihomo YAML（含 VLESS/Trojan/SS/Hysteria 2）──▶ 直接导入客户端，严禁经第三方转换
      │    ├── 仅提供 V2Ray Base64 节点列表 ──▶ 方案 A：用 Mihomo proxy-providers 本地拉取并套用本地规则模板
      │    │                                   方案 B：用本机 Docker 自建 Subconverter / Sub-Store（见 /clash/subconverter-safety/）
      │    └── 明确不提供第三方订阅链接 ──────▶ 放弃接入 Clash，更换为明确支持 Clash 订阅的机场（见 /clash/compatible-airports/）
      │
      ├── [第三步：选择流量接管模式]
      │    ├── 仅浏览器访问海外网站 + 需频繁连公司内网 VPN ──▶ 系统代理（System Proxy）+ Rule 模式
      │    └── 开发者终端 / AI IDE / 容器 / 游戏 / 全应用接管 ──▶ TUN 模式（stack: mixed）+ Fake-IP + 内网白名单
      │
      └── [第四步：搭建业务风控隔离与防断网策略]
           ├── 日常浏览 / 检索 ────────▶ 香港/新加坡/日本 url-test（interval: 300, tolerance: 50）
           ├── ChatGPT / Claude / 网银 ▶ 独立 select 手动锁定低风控节点（禁用 load-balance）
           └── 关键工作零断网要求 ─────▶ 主机场月/年付 + 不限时备用套餐绑定 fallback 故障转移组
```

如果你还想根据预算、设备数量或系统环境交互式筛选，也可以直接搭配站内小工具 [客户端选型器](/tools/client-finder/) 与 [机场预算计算器](/tools/budget-calculator/) 使用。

---

## 十、高危踩坑红旗清单与排错速查

在汇总大量真实读者工单与社区高频故障后，我们将最容易导致资金损失、账号封禁、隐私泄露或长时间排查无果的八类红旗整理如下：

### 10.1 踩坑红旗清单（出现任意一条立即止损）

1. **红旗一：在搜索引擎点击「Clash 官方中文网」下载安装包**。Mihomo 与主流开源客户端均没有所谓中文商业官网，所有打着官方旗号、要求关注公众号回复关键词或提供高速下载器的页面都存在极高木马捆绑风险。正确做法是仅从官方 GitHub Releases 或正版应用商店获取并校验文件哈希。
2. **红旗二：把付费机场订阅链接粘贴进陌生公网免费订阅转换站**。订阅 URL 内的 `token` 具备完整访问权限。将链接交给公网转换站等同于把家门钥匙交给陌生人。一旦曾经使用过未知转换站，应立即在机场后台重置订阅令牌，详见 [订阅转换安全防护手册](/clash/subconverter-safety/)。
3. **红旗三：全局模式（Global）长期挂机刷国内视频或下载系统更新**。开启全局模式后，微信文件、网盘同步、国内高清视频与 macOS/Windows 系统补丁会全部绕道境外节点，不仅卡慢，还会在几小时内把整月套餐流量刷空，若叠加高倍率节点更是成倍损耗。
4. **红旗四：在 Chrome/Edge 中同时启用多个代理插件与 Clash 系统代理**。浏览器扩展（如 SwitchyOmega、独立代理扩展、游戏加速器）会强行覆盖浏览器的代理接管权，造成「Clash 面板测速全绿，但浏览器打不开任何外网」的经典假故障。排查方法详见 [系统代理冲突排查手册](/help/system-proxy-conflict/)。
5. **红旗五：设备系统时钟偏移超过 1 分钟却反复重装软件**。VLESS、Trojan、VMess 以及 TLS 证书校验对本地时间戳极度敏感，双系统切换（Windows 与 Linux 硬件时钟 UTC 差异）或老旧主板电池亏电都会导致全节点超时。排错永远先校对网络时间，详见 [节点超时诊断指南](/help/node-timeout/)。
6. **红旗六：开启 TUN 后忘记配置企业内网与国内支付白名单**。直接全量接管且未配置 `fake-ip-filter` 时，企业内网域名可能被解析为 `198.18.x.x`，导致 OA、内网 Git、远程桌面或网银控件失灵。
7. **红旗七：将高风控 AI 与金融域名放进 `load-balance` 或极短间隔的 `url-test`**。出口 IP 频繁横跳会迅速触发 OpenAI、Anthropic、PayPal 与流媒体反欺诈风控。
8. **红旗八：忽略订阅节点的流量倍率标识**。不少机场在同一份 Clash YAML 里混排了 `1x` 常规中转、`2x` 或 `3x` 专线节点甚至更高倍率的落地节点。若 `url-test` 把高倍率节点盲目纳入自动测速组，套餐流量会在不知不觉中快速见底。关于倍率计费逻辑可阅读 [流量倍率机制百科](/wiki/traffic-multiplier/)。

### 10.2 五类高频故障的 60 秒定位索引

| 故障表象 | 最可能的根因层 | 第一步自查动作 | 站内专项排错文档 |
|---|---|---|---|
| 导入订阅时提示 YAML 语法错误或未知代理类型 | 核心版本层 / 格式层 | 检查客户端是否运行新版 Mihomo 内核；检查 URL 返回的是不是 Base64 而非 YAML | [订阅导入失败排错](/help/subscription-failed/) · [格式错误指南](/help/client-format-error/) |
| 订阅导入成功，但全部节点测速超时（Timeout） | 时钟层 / 订阅过期 / 网络阻断 | 同步操作系统标准时间；检查套餐是否过期或流量耗尽；确认没有双代理冲突 | [节点超时诊断](/help/node-timeout/) |
| 节点测速有绿色延迟，但浏览器打不开网页 | 系统代理层 / 扩展冲突 | 关闭浏览器代理扩展；检查系统代理开关是否真正指向 `mixed-port`；查看连接日志是否命中规则 | [系统代理冲突排查](/help/system-proxy-conflict/) |
| 开启 TUN 后部分国内 App、语音或公司内网异常 | 路由层 / DNS 层 | 确认客户端以服务模式运行；把内网域名加入 `fake-ip-filter` 与 `DIRECT`；切换 TUN `stack` 测试 | [TUN 模式故障排查](/help/tun-mode-issues/) · [DNS 泄露与劫持](/help/dns-leak-hijack/) |
| 能连上外网，但晚高峰看视频卡顿或下载极慢 | 线路拥塞层 / 倍率与协议层 | 切换不同地区与协议节点（对比 VLESS 与 Hysteria 2）；排查本地宽带与单线程瓶颈 | [网速变慢排查手册](/help/slow-speed-diagnosis/) · [延迟抖动与丢包](/wiki/latency-jitter-loss/) |

---

## 十一、延伸学习与实战直达路径

按你当前所处的阶段，直接进入对应专题即可完成从零搭建到长期稳态运维的闭环：

1. **零基础首次上手**：立刻阅读 [Clash 订阅导入与配置新手完整教程](/clash/subscription-guide/)，按 Windows、macOS、Android、iOS 四大端完成安装、导入与覆写。
2. **理解底层与跨端选型**：阅读 [Clash 内核演进全史：Mihomo 与 sing-box 深度对比](/clash/mihomo-core/)，并按系统直达 [Windows](/clients/windows/)、[macOS](/clients/macos/)、[Android](/clients/android/)、[iOS](/clients/ios/)、[Linux](/clients/linux/) 或 [OpenWrt](/clients/openwrt/) 客户端索引页。
3. **打磨高阶分流规则**：阅读 [Clash 分流规则配置详解](/clash/routing-rules/)，复制生产级 MRS 规则集与 AI 专属策略组模板。
4. **挑选兼容机场与规避转换风险**：先核查 [兼容 Clash 订阅的机场品牌汇总](/clash/compatible-airports/)（含 [光速云深度评测](/brands/guangsuyun/) 与 34 家全库审计表），再配合 [订阅转换原理与私密链接安全手册](/clash/subconverter-safety/) 守住凭据安全底线。
5. **遇到异常快速自救**：进入 [代理排错向导工具](/tools/troubleshooter/) 或 [完整故障排查中心](/help/) 按症状定位。
