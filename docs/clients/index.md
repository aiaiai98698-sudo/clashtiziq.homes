---
title: "2026–2027 机场代理客户端大全（28 款）：六大平台选型指南"
h1: "代理客户端全景知识库（28 款）：六大操作系统官方入口与选型指南"
breadcrumbTitle: "客户端大全"
description: "完整收录 Windows、macOS、Android、iOS/iPadOS、Linux 与 OpenWrt 六大平台 28 款代理客户端档案，核对官方开源仓库与商店入口、Mihomo/sing-box/Xray 内核差异、订阅格式兼容、机场适配现状与防假冒安全红线。"
category: "客户端知识库"
evidenceBadge: "28 款官方入口核对"
sourceNote: "通用机场代理客户端大全知识库 V2.0 + 34 家机场兼容台账"
schemaType: "CollectionPage"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "2026 年购买机场订阅后，新手最稳妥的跨平台客户端组合是什么？"
    a: "如果机场提供标准 Clash YAML 订阅，桌面端（Windows、macOS、Linux）优先考察开源活跃的 Clash Verge Rev 或 FlClash，Android 端优先考察 FlClash 或 Clash Meta for Android，iOS 与 iPadOS 端可选择原生兼容 Clash 规则语法的 Stash 或通用性极强的 Shadowrocket，OpenWrt 软路由则优先评估 OpenClash 或 Nikki。若机场主打通用节点链接或 sing-box 配置，则可在桌面端考察 v2rayN、Karing 或 Hiddify，在 Android 端搭配 v2rayNG。"
  - q: "代理客户端和机场订阅服务之间到底是什么关系，买完付费客户端就能直接上网吗？"
    a: "客户端只是本地网络规则与连接管理工具，本身不包含任何海外代理节点或带宽资源；机场才是提供服务器线路、跨境转发与流量套餐的网络服务商。无论是开源免费的 Clash Verge Rev，还是在非国区 App Store 付费买断的 Shadowrocket、Stash、Quantumult X、Surge 5，安装后都必须导入合法获取的兼容订阅链接或节点配置，且软件买断费用与机场套餐费用完全独立。"
  - q: "为什么原版 Clash 和 Clash for Windows 不建议继续使用？"
    a: "原版 Clash 内核及相关历史图形客户端已停止官方维护，既无法解析现代机场广泛部署的 VLESS、Hysteria 2 等新型传输协议，也无法获得上游安全漏洞修补。继续在搜索引擎里寻找所谓中文官网版还极易下载到捆绑劫持程序的二次打包假冒软件，应全面迁移至基于 Mihomo（原 Clash Meta）或 sing-box 核心的开源继任客户端。"
  - q: "Mihomo、sing-box 与 Xray 三大开源核心该如何区分与选择？"
    a: "Mihomo 是原 Clash Meta 延续而来的规则代理核心，天然契合 Clash YAML 订阅与丰富的策略组生态，适合绝大多数提供 Clash 订阅的机场用户；sing-box 是面向全平台的现代通用代理平台，采用结构化 JSON 配置，协议覆盖广且内存控制优秀，适合多协议统一与原生 Apple/OpenWrt 生态；Xray 则是 V2Ray 生态的主力继任内核，常见于 v2rayN、v2rayNG、v2rayA 与 PassWall2，适合通用节点链接与精细化路由管理。"
  - q: "为什么本站收录的 28 款客户端全部只链接到 GitHub 官方仓库、开发者官网或 App Store，不提供网盘高速下载？"
    a: "网络代理客户端在运行时往往需要接管系统代理或虚拟网卡权限，几乎可以接触设备全部出站连接元数据。第三方网盘镜像、论坛搬运包与搜索引擎竞价广告位的所谓高速下载器无法保证文件未被篡改，一旦被植入恶意规则或证书劫持模块，将直接危及账号密码与隐私安全。直接从官方发布页获取并核对仓库归属与校验值，是不可妥协的安全底线。"
  - q: "系统代理、TUN 虚拟网卡和路由器透明代理三种接管方式有什么区别？"
    a: "系统代理仅在操作系统注册本地 HTTP 或 SOCKS 端口，只对遵守系统代理设置的浏览器和部分桌面应用生效，命令行终端与部分游戏往往绕行；TUN 虚拟网卡在网络层创建虚拟接口，能够接管本机几乎全部 TCP 与 UDP 流量并按规则分流，但需要管理员权限或系统网络扩展授权；路由器透明代理则在家庭网关侧统一转发局域网流量，让电视、游戏机与未装软件的终端直接无感分流，但对路由器内存、CPU 与防火墙配置要求最高。"
  - q: "所有机场套餐都能导入到 Clash Verge Rev 或 Shadowrocket 等第三方客户端吗？"
    a: "不能一概而论。根据本站对 34 家机场资料的兼容台账核查，仅部分品牌（如光速云、小明 Cloud）在资料中明确列出 Clash 或 Shadowrocket 等第三方订阅支持；另有品牌（如隐形人、灵猫网络、闪跃、全球云、飞猫云、无忧链接、Firefly 等）以自研专属客户端登录为主或明确不提供订阅链接，还有品牌仅限特定套餐档位开放订阅。选购前务必先核实目标套餐是否下发第三方标准订阅。"
  - q: "NekoBox for Android、FlClash 和 Mihomo Party 在维护与仓库名称上有哪些必须核实的变化？"
    a: "三款软件均有重要状态变动：NekoBox for Android 原项目仓库已于 2026-11-21 归档，且历史资料明确警示其同名 Google Play 应用存在被第三方控制的风险，不宜再作为新建首选；FlClash 原仓库 chen08209/FlClash 访问时已跳转至 concord-net/FlClash，下载时须核对迁移后的官方发布页；原 Mihomo Party 项目已更名为 Clash Party，官方仓库位于 mihomo-party-org/clash-party，升级迁移前应先备份本地配置。"
  - q: "桌面端已经装了客户端，什么情况下还值得折腾 OpenWrt 软路由透明代理？"
    a: "如果你只有一两台电脑和手机，在各终端分别安装开源客户端是最省心且排错成本最低的方案。只有当家庭或工作室存在 Apple TV、PlayStation、Xbox、Nintendo Switch 等不便单独装客户端的终端，或需要多台设备长期保持统一分流策略且具备合格内存与闪存硬件的 OpenWrt/ImmortalWrt 网关时，部署 OpenClash、Nikki、PassWall2 或 HomeProxy 才具备显著收益。"
  - q: "把机场提供的 Base64 或 V2Ray 订阅扔到网上免费的在线订阅转换网站转成 Clash YAML 安全吗？"
    a: "存在明确的凭据泄露风险。机场订阅链接本质上相当于访问全部节点的身份密钥，提交给来路不明的公网在线订阅转换站点后，运营方可以直接明文记录你的订阅地址并窃取套餐流量。最安全的做法是优先直接使用机场官方下发的原生 Clash YAML 订阅，或改用原生支持多格式的客户端；如确需转换，应仅在本地自建转换服务完成。"
relatedLinks:
  - label: "按平台交互查询客户端兼容性"
    href: "/tools/client-finder/"
  - label: "Clash 梯子与 Mihomo 核心全解"
    href: "/clash/"
  - label: "Clash 内核演进：Mihomo 与 sing-box 差异"
    href: "/clash/mihomo-core/"
  - label: "兼容 Clash 订阅的机场汇总"
    href: "/clash/compatible-airports/"
  - label: "订阅导入与更新失败排查"
    href: "/help/subscription-failed/"
  - label: "光速云多端配置实战教程"
    href: "/brands/guangsuyun/tutorial/"
---

# 代理客户端全景知识库（28 款）：六大操作系统官方入口与选型指南

## 一、Answer-First 客户端选型核心结论与软件服务解耦原则

在部署跨境网络加速环境时，绝大多数新手遇到的报错、断连、流量偷跑与安全隐患，根源都不是网速慢，而是把**代理客户端软件**与**机场订阅服务**混为一谈，或者在现代协议环境下继续套用已经停止维护的旧客户端。在正式挑选软件之前，必须先建立一条不可动摇的基础认知：**客户端是运行在本地设备上的开源或商业网络管理工具，机场是提供跨境入口、中转线路与海外落地节点的网络服务商，二者完全解耦**。

这意味着两件极其现实的事情。第一，任何正规代理客户端在刚安装完毕时都是空壳，不会附送可用节点，即使在非国区 App Store 花费美元买断了 Shadowrocket、Stash、Quantumult X 或 Surge 5，仍然需要另行准备合法兼容的机场订阅或自建服务端配置。第二，同一份机场订阅在不同客户端上的稳定性、分流准确度、内存占用与协议兼容度存在显著差异；尤其在现代机场大规模采用 VLESS、Trojan、Shadowsocks 与 Hysteria 2 等协议之后，客户端底层核心是否保持活跃迭代，直接决定了订阅能否顺利导入与长期稳定运行。

本站系统核对并建档了覆盖 Windows、macOS、Android、iOS/iPadOS、Linux 与 OpenWrt 六大操作系统的 **28 款代理客户端**。每一条档案均追溯至官方 GitHub 开源仓库、开发者官方网站或 Apple App Store 正规产品页，明确区分内核引擎、订阅格式、平台覆盖范围、授权模式以及仓库迁移或归档风险。如果你希望在两分钟内做出不踩坑的选型决策，可以直接对照下方的核心场景快速匹配表：

| 典型用户画像 | 优先考察客户端组合 | 核心与订阅对齐要点 | 关键避坑提醒 |
|---|---|---|---|
| 新手日常办公与多端同步 | 桌面选 [Clash Verge Rev](/clients/clash-verge-rev/) 或 [FlClash](/clients/flclash/)；安卓选 [FlClash](/clients/flclash/)；苹果选 [Shadowrocket](/clients/shadowrocket/) 或 [Stash](/clients/stash/) | 优先使用机场官方下发的 Clash YAML / Mihomo 订阅，全程保持规则模式 | 核实机场是否开放第三方订阅；拒绝第三方网盘搬运安装包 |
| 开发者、终端重度与 AI IDE 用户 | Windows/macOS/Linux 选 [Clash Verge Rev](/clients/clash-verge-rev/)（开 TUN）或 [v2rayN](/clients/v2rayn/)；macOS 进阶可选 [Surge Mac](/clients/surge-mac/) | 结合 TUN 虚拟网卡或 Shell 环境变量接管 CLI、Git、WSL2 与容器流量 | 排查本地系统代理与安全软件冲突，合理配置内网域名直连白名单 |
| 全跨平台统一体验与多协议用户 | [FlClash](/clients/flclash/)、[Karing](/clients/karing/)、[Hiddify](/clients/hiddify/)、[Clash Mi](/clients/clash-mi/) | 分别按 Mihomo 与 sing-box 两条技术栈核对订阅原生解析能力 | 切勿把 Karing 与 Clash Mi 混为同一内核，不同平台安装包架构须分别核对 |
| 苹果全家桶与规则脚本进阶用户 | iOS 选 [Stash](/clients/stash/)、[Quantumult X](/clients/quantumult-x/) 或 [Surge 5](/clients/surge-ios/)；macOS 选 [Surge Mac](/clients/surge-mac/) 或 [SFM](/clients/sing-box-macos/) | 留意 iOS 网络扩展严格内存限制，控制超长规则集与并发测速规模 | 仅用本人合法非国区账号从正规商店获取，注意 Surge Mac 非商店分发 |
| 家庭全屋分流、电视与主机玩家 | OpenWrt 选 [OpenClash](/clients/openclash/)、[Nikki](/clients/nikki/)、[PassWall2](/clients/passwall2/) 或 [HomeProxy](/clients/homeproxy/)；Linux 网关选 [v2rayA](/clients/v2raya/) | 先核对路由器内存、闪存、CPU 架构与 firewall4 固件基线再安装插件 | 切忌在极低内存硬路由上强行堆砌大型规则集，严防 DNS 转发死循环 |

---

## 二、六大操作系统平台快速入口与生态特征总览

代理客户端在不同操作系统上的运行机制截然不同。Windows 侧重系统服务提权、Wintun 驱动与 WSL2/UWP 回环兼容；macOS 侧重 Apple Silicon 原生架构、Gatekeeper 校验与网络扩展权限；Android 侧重 APK 架构选型、分应用代理与国产定制系统后台保活；iOS 与 iPadOS 侧重非国区商店合规获取与网络扩展内存上限；Linux 侧重无头主机 WebUI、systemd 守护进程与 nftables 透明路由；OpenWrt 则是一场围绕硬件资源、防火墙代际与 DNS 架构的系统工程。点击下方对应平台入口，即可进入逐项可执行的实战配置手册：

- **[Windows 客户端指南](/clients/windows/)（收录 10 款**）：覆盖 [Clash Verge Rev](/clients/clash-verge-rev/)、[v2rayN](/clients/v2rayn/)、[FlClash](/clients/flclash/)、[Clash Nyanpasu](/clients/clash-nyanpasu/)、[Hiddify](/clients/hiddify/)、[Karing](/clients/karing/)、[Clash Mi](/clients/clash-mi/)、[Clash Party](/clients/clash-party/)、[v2rayA](/clients/v2raya/)、[sing-box for Desktop](/clients/sing-box-desktop/)。深度解决 x64 与 ARM64 架构选型、Service Mode 服务模式、Wintun 驱动、Windows Defender 排除项、PowerShell/Git/WSL2 代理与 UWP 回环解除。
- **[macOS 客户端指南](/clients/macos/)（收录 11 款**）：覆盖 [Clash Verge Rev](/clients/clash-verge-rev/)、[v2rayN](/clients/v2rayn/)、[FlClash](/clients/flclash/)、[Clash Nyanpasu](/clients/clash-nyanpasu/)、[Hiddify](/clients/hiddify/)、[Karing](/clients/karing/)、[Clash Mi](/clients/clash-mi/)、[Clash Party](/clients/clash-party/)、[Surge Mac](/clients/surge-mac/)、[SFM](/clients/sing-box-macos/)、[v2rayA](/clients/v2raya/)。深度解决 Apple Silicon 原生适配、Gatekeeper 隔离属性、Network Extension 与 TUN 权限以及 `~/.zshrc` 终端代理函数配置。
- **[Android 客户端指南](/clients/android/)（收录 8 款**）：覆盖 [FlClash](/clients/flclash/)、[Hiddify](/clients/hiddify/)、[Karing](/clients/karing/)、[Clash Mi](/clients/clash-mi/)、[v2rayNG](/clients/v2rayng/)、[Clash Meta for Android](/clients/clash-meta-for-android/)、[NekoBox for Android](/clients/nekobox-android/)（含归档与迁移预警）、[SFA](/clients/sing-box-android/)。深度解决 APK ABI 架构区分、分应用代理白名单与黑名单策略、小米/OPPO/vivo/华为后台保活与系统私有 DNS 冲突。
- **[iOS / iPadOS 客户端指南](/clients/ios/)（收录 11 款**）：覆盖 [Shadowrocket](/clients/shadowrocket/)、[Stash](/clients/stash/)、[Quantumult X](/clients/quantumult-x/)、[Surge 5](/clients/surge-ios/)、[SFI](/clients/sing-box-ios/)、[Streisand](/clients/streisand/)、[Potatso](/clients/potatso/)、[OneClick](/clients/oneclick/)、[Hiddify](/clients/hiddify/)、[Karing](/clients/karing/)、[Clash Mi](/clients/clash-mi/)。深度解决非国区账号合规安全边界、网络扩展内存上限导致的断连优化与 Apple TV（tvOS 17+）部署路径。
- **[Linux 客户端指南](/clients/linux/)（收录 10 款**）：覆盖 [Clash Verge Rev](/clients/clash-verge-rev/)、[v2rayN](/clients/v2rayn/)、[FlClash](/clients/flclash/)、[Clash Nyanpasu](/clients/clash-nyanpasu/)、[Hiddify](/clients/hiddify/)、[Karing](/clients/karing/)、[Clash Mi](/clients/clash-mi/)、[Clash Party](/clients/clash-party/)、[v2rayA](/clients/v2raya/)、[sing-box for Desktop](/clients/sing-box-desktop/)。深度解决 AppImage/deb/rpm/AUR 多发行版安装、`v2rayA` 无头 WebUI、`sing-box` systemd 服务与 nftables 透明网关以及 Docker Daemon 镜像拉取代理。
- **[OpenWrt 路由器指南](/clients/openwrt/)（收录 4 款**）：覆盖 [OpenClash](/clients/openclash/)、[PassWall2](/clients/passwall2/)、[Nikki](/clients/nikki/)、[HomeProxy](/clients/homeproxy/)。深度解决路由器 RAM/Flash/CPU 算力评估、nftables 与 iptables 防火墙代际差异、Fake-IP/Redir-Host 防 DNS 死循环、旁路由拓扑配置与 IPv6 泄漏治理。

---

## 三、交互式平台筛选与客户端匹配工具

如果你已经明确自己的设备操作系统与机场提供的订阅类型，可以直接使用下方交互筛选工具，按平台快速过滤已核对建档的客户端清单，并直达对应独立软件档案页：

<DecisionToolsSuite single-tool="client" />

---

## 四、全库 28 款代理客户端完整档案总索引表

下表汇总了本站已核对建档的全部 **28 款代理客户端**。表内所有项目名称、覆盖操作系统、底层核心、订阅格式、研究重点与官方入口均严格对应知识库原始核验台账。针对 Apple 生态应用，特别区分了开源免费项目、App Store 付费软件、应用内购买授权与开发者官网独立分发模式，实际最新版本号与商店实时标价请一律以点击后的官方发布页为准：

| 客户端名称 | 覆盖操作系统 | 底层核心 / 引擎 | 支持订阅格式 | 核心研究方向与状态要点 | 授权 / 分发模式 | 官方项目或商店 |
|---|---|---|---|---|---|---|
| [Clash Verge Rev](/clients/clash-verge-rev/) | Windows / macOS / Linux | Mihomo | Clash YAML / Mihomo | 桌面图形端，支持规则分流、系统代理与 TUN 服务模式 | 开源免费（以官方仓库许可为准） | [GitHub 仓库](https://github.com/clash-verge-rev/clash-verge-rev) |
| [v2rayN](/clients/v2rayn/) | Windows / macOS / Linux | sing-box / Xray / V2Ray | sing-box JSON / 通用节点链接 / Base64 / 专属配置 | 多核心切换、节点管理与精细路由配置 | 开源免费（以官方仓库许可为准） | [GitHub 仓库](https://github.com/2dust/v2rayN) |
| [FlClash](/clients/flclash/) | Windows / macOS / Android / Linux | 基于 ClashMeta（详见发行说明） | Clash YAML / Mihomo | 跨平台规则管理，原仓库 chen08209/FlClash 跳转至 concord-net/FlClash | 开源免费（以官方仓库许可为准） | [GitHub 仓库](https://github.com/concord-net/FlClash) |
| [Clash Nyanpasu](/clients/clash-nyanpasu/) | Windows / macOS / Linux | 多内核（详见官方发行说明） | Clash YAML / Mihomo | 桌面配置增强、多内核切换与历史配置迁移 | 开源免费（以官方仓库许可为准） | [GitHub 仓库](https://github.com/LibNyanpasu/clash-nyanpasu) |
| [Hiddify / Hiddify App](/clients/hiddify/) | Windows / macOS / Android / iOS/iPadOS / Linux | sing-box / Xray | sing-box JSON | 五大平台多协议及配置导入，具体功能按平台发行版核对 | 开源免费（以官方仓库许可为准） | [GitHub 仓库](https://github.com/hiddify/hiddify-app) |
| [Karing](/clients/karing/) | Windows / macOS / Android / iOS/iPadOS / Linux | sing-box | Clash YAML / Mihomo / sing-box JSON | 多订阅管理、支持 Clash 与 sing-box 路由规则 | 开源免费（以官方仓库许可为准） | [GitHub 仓库](https://github.com/KaringX/karing) |
| [Clash Mi](/clients/clash-mi/) | Windows / macOS / Android / iOS/iPadOS / Linux | Mihomo | Clash YAML / Mihomo | 跨五大平台 Mihomo 与 YAML 配置管理（独立于 Karing） | 开源免费（以官方仓库许可为准） | [GitHub 仓库](https://github.com/KaringX/clashmi) |
| [Mihomo Party / Clash Party](/clients/clash-party/) | Windows / macOS / Linux | 详见官方发行说明 | Clash YAML / Mihomo | 原名 Mihomo Party 已更名 Clash Party，支持覆写与迁移 | 开源免费（以官方仓库许可为准） | [GitHub 仓库](https://github.com/mihomo-party-org/clash-party) |
| [v2rayNG](/clients/v2rayng/) | Android | Xray / V2Ray | 通用节点链接 / Base64 / 专属配置 | Android 节点管理，支持 Xray 与 v2fly 核心（区别于桌面 v2rayN） | 开源免费（以官方仓库许可为准） | [GitHub 仓库](https://github.com/2dust/v2rayNG) |
| [Clash Meta for Android / CMFA](/clients/clash-meta-for-android/) | Android | Clash Meta | Clash YAML / Mihomo | Android 规则隧道应用，包名 `com.github.metacubex.clash.meta` | 开源免费（以官方仓库许可为准） | [GitHub 仓库](https://github.com/MetaCubeX/ClashMetaForAndroid) |
| [NekoBox for Android](/clients/nekobox-android/) | Android | 详见官方发行说明 | sing-box JSON | 原仓库于 2026-11-21 归档，警示同名 Google Play 版本被第三方控制 | 历史归档开源项目（不作首选） | [GitHub 仓库](https://github.com/MatsuriDayo/NekoBoxForAndroid) |
| [SFA / sing-box for Android](/clients/sing-box-android/) | Android | sing-box | sing-box JSON | 官方图形客户端与原生 JSON 配置，按官方文档核对能力 | 开源免费（以官方仓库许可为准） | [官方客户端目录](https://sing-box.sagernet.org/clients/) |
| [Shadowrocket / 小火箭](/clients/shadowrocket/) | iOS / iPadOS | 详见官方发行说明 | 通用节点链接 / Base64 / 专属配置 | Apple 设备高频规则代理工具，软件本身不附送机场节点 | App Store 付费软件（以商店实价为准） | [App Store 页面](https://apps.apple.com/us/app/shadowrocket/id932747118) |
| [Stash](/clients/stash/) | iOS / iPadOS | 详见官方发行说明 | Clash YAML / Mihomo | 深度契合 Clash 风格规则、策略组与覆写，Apple TV 等以商店为准 | App Store 付费软件（以商店实价为准） | [App Store 页面](https://apps.apple.com/us/app/stash-rule-based-proxy/id1596063349) |
| [Quantumult X / 圈X](/clients/quantumult-x/) | iOS / iPadOS | Quantumult | 通用节点链接 / Base64 / 专属配置 | 面向进阶用户的高级规则、请求重写、脚本与 DNS 管理 | App Store 付费软件（以商店实价为准） | [App Store 页面](https://apps.apple.com/us/app/quantumult-x/id1443988620) |
| [Surge 5 / Surge iOS](/clients/surge-ios/) | iOS / iPadOS | Surge | 通用节点链接 / Base64 / 专属配置 | 移动端网络调试、规则分流与抓包，与 Mac 授权分别核对 | App Store 含应用内购买授权 | [App Store 页面](https://apps.apple.com/us/app/surge-5/id1442620678) |
| [SFI / sing-box（SFI）](/clients/sing-box-ios/) | iOS / iPadOS | sing-box | sing-box JSON | 官方 Apple 体系（SFI/SFM/SFT），商店分发状态须从官方文档复核 | 开源免费（按官方文档核对入口） | [Apple 官方文档](https://sing-box.sagernet.org/clients/apple/) |
| [Streisand](/clients/streisand/) | iOS / iPadOS | 详见官方发行说明 | 通用节点链接 / Base64 / 专属配置 | 支持多协议节点导入，VLESS/VMess/Trojan/Hysteria 需按版本核对 | App Store 分发（以商店说明为准） | [App Store 页面](https://apps.apple.com/us/app/streisand/id6450534064) |
| [Potatso](/clients/potatso/) | iOS / iPadOS | Mihomo | Clash YAML / Mihomo / 通用节点链接 / Base64 / 专属配置 | 商店说明已提及兼容 Mihomo，列出月订阅、年订阅或一次性购买 | App Store 分发（含订阅或买断项） | [App Store 页面](https://apps.apple.com/us/app/potatso/id1239860606) |
| [OneClick](/clients/oneclick/) | iOS / iPadOS | 详见官方发行说明 | 通用节点链接 / Base64 / 专属配置 | 轻量协议客户端，须按产品 ID `id1545555197` 辨别开发者身份 | App Store 分发（以商店说明为准） | [App Store 页面](https://apps.apple.com/us/app/oneclick-safe-easy-fast/id1545555197) |
| [Surge Mac](/clients/surge-mac/) | macOS | Surge | 通用节点链接 / Base64 / 专属配置 | 桌面专业网络调试与增强网关，官网明确非 Mac App Store 分发 | 官网独立分发与付费授权 | [Surge 官网发布页](https://nssurge.com/support/mac/release-notes/) |
| [SFM / sing-box for macOS](/clients/sing-box-macos/) | macOS | sing-box | sing-box JSON | Apple 原生配置与独立安装包，注意区分图形端与命令行核心 | 开源免费（以官方仓库许可为准） | [Apple 官方文档](https://sing-box.sagernet.org/clients/apple/) |
| [v2rayA](/clients/v2raya/) | Windows / macOS / Linux | Xray / V2Ray | 通用节点链接 / Base64 / 专属配置 | 主打无头 Linux 主机与网关的浏览器 Web 管理及透明代理 | 开源免费（以官方仓库许可为准） | [GitHub 仓库](https://github.com/v2rayA/v2rayA) |
| [sing-box for Desktop / SFW / SFL](/clients/sing-box-desktop/) | Windows / Linux | sing-box | sing-box JSON | 官方桌面图形客户端，需与命令行二进制核心区分安装方式 | 开源免费（以官方仓库许可为准） | [官方客户端目录](https://sing-box.sagernet.org/clients/) |
| [OpenClash](/clients/openclash/) | OpenWrt | Mihomo | Clash YAML / Mihomo | OpenWrt 生态最广的 Clash 规则代理插件，须核对依赖与硬件资源 | 开源免费（以官方仓库许可为准） | [GitHub 仓库](https://github.com/vernesong/OpenClash) |
| [PassWall2 / luci-app-passwall2](/clients/passwall2/) | OpenWrt | sing-box / Xray | sing-box JSON / 通用节点链接 / Base64 / 专属配置 | OpenWrt LuCI 多核心应用，支持访问控制，注意区别于旧 PassWall | 开源免费（以官方仓库许可为准） | [GitHub 仓库](https://github.com/Openwrt-Passwall/openwrt-passwall2) |
| [Nikki / luci-app-nikki](/clients/nikki/) | OpenWrt | Mihomo | Clash YAML / Mihomo | 现代 Mihomo 透明代理，README 要求 OpenWrt 不低于 24.10、内核不低于 5.13 及 firewall4 | 开源免费（以官方仓库许可为准） | [GitHub 仓库](https://github.com/nikkinikki-org/OpenWrt-nikki) |
| [HomeProxy](/clients/homeproxy/) | OpenWrt | sing-box | sing-box JSON | 定位 ImmortalWrt 且明确 ARM64/AMD64，不能描述为适配全部 OpenWrt | 开源免费（以官方仓库许可为准） | [GitHub 仓库](https://github.com/immortalwrt/homeproxy) |

---

## 五、四大底层代理核心生态深度对照：Mihomo、sing-box、Xray 与苹果专属引擎

很多人在挑客户端时只看界面美观程度，结果换了一家机场或者升级到新协议后频频出现「订阅解析失败」「节点全部超时」「找不到协议字段」等故障。真正决定客户端能连什么协议、怎么分流、消耗多少内存的，不是外层的图形按钮，而是内部运行的**代理核心引擎（Proxy Core**）。理解全库 28 款软件背后的四大技术路线，就能彻底摆脱盲目试错。

### 5.1 Mihomo（原 Clash Meta）核心生态

Mihomo 是原版 Clash 归档之后社区最具统治力的继任内核，也是目前中文机场生态支持度最完整的标准体系。桌面端的 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)、[Clash Mi](/clients/clash-mi/)、移动端 [Clash Meta for Android](/clients/clash-meta-for-android/) 以及软路由端的 [OpenClash](/clients/openclash/) 与 [Nikki](/clients/nikki/) 均围绕这一生态构建（[Clash Nyanpasu](/clients/clash-nyanpasu/) 与 [Clash Party](/clients/clash-party/) 也深度面向 Clash YAML 配置体系）。

Mihomo 的核心优势体现在三个维度：第一，完整继承并扩展了 Clash YAML 配置格式，支持 `select` 手动选点、`url-test` 自动测速择优、`fallback` 故障转移与 `load-balance` 负载均衡等策略组，能够非常直观地把 AI 办公（ChatGPT、Claude、Gemini）、流媒体解锁与日常浏览拆分为独立出口策略；第二，原生支持现代主流协议栈（VLESS、Trojan、Shadowsocks、Hysteria 2 等）以及二进制 MRS 高效规则集，大幅缩减了传统文本规则加载时的内存占用与启动耗时；第三，内置完善的 Fake-IP 与 Redir-Host 双模式加密 DNS 引擎，配合覆写脚本（Script / Merge Override），可以在不手动改动机场原始订阅的前提下持久化保留自己的个性化分流与内网直连规则。关于内核演进与规则语法细节，可进一步参阅 [Clash 内核演进解析](/clash/mihomo-core/) 与 [Clash 分流规则详解](/clash/routing-rules/)。

### 5.2 sing-box 现代跨平台核心生态

sing-box 是从底层重新设计的通用代理平台，采用高度严谨的结构化 JSON 配置文件（`sing-box JSON`），强调高性能、低内存开销与跨操作系统原生集成。在本站 28 款档案中，围绕 sing-box 构建的软件数量增长最快，既包括官方出品的 [SFA（Android）](/clients/sing-box-android/)、[SFI（iOS）](/clients/sing-box-ios/)、[SFM（macOS）](/clients/sing-box-macos/) 与 [sing-box for Desktop（Windows/Linux）](/clients/sing-box-desktop/)，也包括大量优秀第三方客户端，如跨五大平台的 [Karing](/clients/karing/) 与 [Hiddify](/clients/hiddify/)、桌面多核心工具 [v2rayN](/clients/v2rayn/)，以及路由插件 [PassWall2](/clients/passwall2/) 与 [HomeProxy](/clients/homeproxy/)。

选择 sing-box 生态时需要特别注意两个工程现实。其一，sing-box 的配置模式更偏向工程化与显式声明，其 JSON Schema 随大版本演进较快，历史旧教程里的 JSON 字段在新版本核心上可能被弃用或报错，因此导入远程配置前必须核对机场下发的 sing-box 订阅是否与本地核心版本匹配。其二，部分第三方客户端（例如 Karing）同时提供了对 Clash YAML 规则的兼容转换能力，但这并不等同于「所有 Clash 特性在 sing-box 里都能原样生效」，涉及复杂覆写脚本或专属 Mihomo 扩展字段时，仍需分别核实实际解析行为。

### 5.3 Xray 与 V2Ray 核心生态

Xray 是源自 V2Ray（v2fly）体系并持续拓展新传输层的成熟核心，最典型的代表客户端包括桌面端的 [v2rayN](/clients/v2rayn/)、Android 端的 [v2rayNG](/clients/v2rayng/)、面向无头主机与透明代理的 Web 工具 [v2rayA](/clients/v2raya/)，以及 OpenWrt 端的 [PassWall2](/clients/passwall2/)（支持在 Xray 与 sing-box 之间切换）。此外，[Hiddify](/clients/hiddify/) 也兼具 Xray 与 sing-box 能力。

Xray 生态的最大特点是**对通用节点链接（URI）与 Base64 订阅列表极度友好**。当用户手里既有机场的 Base64 订阅，又有少量自建 VLESS 或 Trojan 单节点，或者需要对某条链路做细粒度的传输参数调试时，v2rayN 与 v2rayNG 的上手门槛极低，单节点复制粘贴或扫码即可测试连通性。但它的短板在于缺少 Clash YAML 那种「机场一键下发完整分流策略组与测速切换逻辑」的标准化体验，需要用户自行维护路由规则集（geosite / geoip）并理解不同核心之间的协议参数边界——例如同一条节点在 v2rayN 里从 Xray 切换到 sing-box 核心后，若传输或 TLS 参数映射存在差异，就可能出现一端可连而另一端超时的情况。

### 5.4 Apple 专属商业引擎生态

在 iOS、iPadOS 与 macOS 生态中，受限于系统沙盒、Network Extension 内存红线与 Apple 商店审核体系，诞生了一批独立研发底层引擎的高完成度商业软件，包括 [Shadowrocket](/clients/shadowrocket/)、[Stash](/clients/stash/)、[Quantumult X](/clients/quantumult-x/)、[Surge 5](/clients/surge-ios/) 与 [Surge Mac](/clients/surge-mac/)，以及面向轻量与特定兼容需求的 [Streisand](/clients/streisand/)、[Potatso](/clients/potatso/) 与 [OneClick](/clients/oneclick/)。

这些软件的核心价值在于对 Apple 系统底层网络栈的精细压榨：例如极低的后台待机电量消耗、对 iOS 严格内存上限的针对性内存回收、流畅的 Wi-Fi 与蜂窝切换防断流机制，以及 Quantumult X 和 Surge 独有的 HTTP/HTTPS 请求抓包、本地重写、模块脚本与网关调试能力。其中 Stash 专门瞄准 Clash 用户迁移痛点，原生高度契合 Clash YAML 配置语法与覆写逻辑；而 Shadowrocket 则凭借极低的买断门槛与对 Base64 订阅、单节点二维码和常见协议的广泛兼容，成为 iOS 新手保有量最高的入门之选。

### 5.5 四大核心生态综合对比矩阵

| 对比维度 | Mihomo（Clash 生态） | sing-box 生态 | Xray / V2Ray 生态 | Apple 专属商业引擎 |
|---|---|---|---|---|
| 代表客户端 | Clash Verge Rev、FlClash、Clash Mi、CMFA、OpenClash、Nikki | SFA/SFI/SFM、Desktop、Karing、Hiddify、HomeProxy | v2rayN、v2rayNG、v2rayA、PassWall2 | Shadowrocket、Stash、Quantumult X、Surge 5 / Mac |
| 主流订阅格式 | Clash YAML / Mihomo | sing-box JSON（部分端兼容 Clash） | 通用节点链接 / Base64 / 专属配置 | 各软件专属配置、Base64 订阅或 Clash YAML（Stash/Potatso） |
| 规则与策略组体验 | 极强，机场开箱即得完整策略组与自动测速 | 强，依赖规范化的规则集与 JSON 配置 | 中等偏工程化，需自行维护路由分流规则 | 极强，且具备模块重写与网络调试能力 |
| 协议覆盖能力 | 覆盖 VLESS、Trojan、Shadowsocks、Hysteria 2 等 | 协议栈极新且覆盖面广，强调统一架构 | VLESS 与传输层能力成熟，部分新协议需搭配 sing-box | 按具体软件版本与商店更新节奏核对 |
| 典型学习曲线 | 新手友好，进阶覆写可控 | 中等，原生 JSON 调试需读官方文档 | 单节点上手快，多规则精细配置偏进阶 | Shadowrocket 极易上手；Quantumult X 与 Surge 偏极客 |

---

## 六、客户端流量接管机制全景：系统代理、TUN 虚拟网卡与路由器透明代理

选对客户端之后，第二道高频分水岭是**如何让设备上的软件真正把流量交给客户端处理**。很多用户抱怨「浏览器能打开 Google，但终端里的 Git 拉不动代码」「桌面 AI 客户端一直转圈」「游戏或微软商店打不开」，这并不是机场节点坏了，而是流量根本没有进入代理核心。代理客户端在操作系统中主要有三类流量接管机制，各自适用边界非常清晰：

### 6.1 系统代理（System Proxy）

系统代理的本质非常简单：客户端在本地回环地址（如 `127.0.0.1`）监听一个 HTTP/HTTPS 或 SOCKS5 混合端口（常见如 `7897`、`7890` 或 `10808`），然后调用操作系统 API，把这组地址与端口写入系统网络偏好设置。Chrome、Edge、Safari 等现代浏览器会主动读取系统代理配置，将网页请求发给本地客户端，客户端再根据域名规则决定直连还是转发给海外节点。

系统代理的优点是**轻量、不需要管理员权限、极少破坏局域网与内网连通性**，也不会修改操作系统的路由表。但它的硬伤同样明显：第一，大量命令行工具（PowerShell、Bash、Git、curl、pip、npm）、原生游戏、Docker 容器、WSL2 子系统以及部分跨平台桌面软件默认无视系统代理设置；第二，系统代理主要处理 TCP 应用层流量，对 UDP 流量接管有限；第三，如果客户端异常崩溃未清理系统设置，操作系统仍指向一个已经关闭的本地端口，就会导致「关掉软件后整个电脑断网」的假死现象。遇到此类异常时可参照 [系统代理冲突排查指南](/help/system-proxy-conflict/) 快速恢复。

### 6.2 TUN 虚拟网卡模式（Virtual Network Interface）

为了解决系统代理「管不住终端和不听话的软件」的痛点，现代桌面与移动端客户端普遍引入了 TUN 模式。在 Windows 上它通常依托 Wintun 驱动与后台服务模式（Service Mode）运行，在 macOS 与 iOS 上依托系统的 `utun` 或 Network Extension 机制运行，在 Android 上依托系统级 `VpnService` 接口运行，在 Linux 上依托内核 `/dev/net/tun` 虚拟设备运行。

开启 TUN 后，客户端会在操作系统网络栈的第三层（IP 层）创建一张虚拟网卡，并接管默认路由，把本机所有发往外部的 TCP 与 UDP 数据包统一拦截进代理核心，再经由内置 DNS 模块和规则引擎执行分流。正因如此，开启 TUN 后无论是命令行终端、AI 编程 IDE、Telegram 桌面端、语音通话还是绝大多数网络应用，都无需逐一手动配置代理端口。但 TUN 的代价是对权限和 DNS 配置极度敏感：一旦本地同时开启了企业 VPN、杀毒软件网络防火墙或另一款代理工具，极易出现路由表打架、内网域名解析失败或局域网设备失联。更多底层交互细节可阅读 [TUN 模式与 DNS 原理百科](/wiki/tun-and-dns/) 与 [TUN 模式异常排障](/help/tun-mode-issues/)。

### 6.3 路由器与网关透明代理（TProxy / Redirect）

在 Linux 网关或 OpenWrt 软路由上，代理核心不仅要处理本机流量，还要接管整个局域网内手机、电脑、电视、游戏机与智能家居的转发流量。此时最常见的底层机制是基于 Linux Netfilter（`nftables` 或历史 `iptables`）的 `Redirect` 与 `TProxy` 模式，或者结合路由侧 TUN 虚拟网卡。

相比 `Redirect` 仅擅长转发 TCP 流量，`TProxy` 能够在不修改原始数据包目标地址的前提下同时透明代理 TCP 与 UDP 流量，对在线游戏、QUIC/HTTP3 与 DNS 转发兼容性更好。但网关侧透明代理的复杂度远高于终端单机软件：只要防火墙规则顺序、路由标记（fwmark）、旁路由网关指向或 `dnsmasq` 上游 DNS 有一处形成回环，就会导致全屋断网。因此，在动手折腾透明网关前，务必先掌握 DNS 分流逻辑，并做好可一键回滚的路由器配置备份。

### 6.4 DNS 解析的隐形分水岭：Fake-IP 与 Redir-Host

无论采用 TUN 还是路由器透明代理，代理核心面临的第一个难题都是：**IP 层数据包里原本只有目标 IP 地址，没有域名，但分流规则绝大多数都是按域名编写的**。为了还原域名并杜绝本地运营商 DNS 污染，现代客户端演化出两大机制：

1. **Fake-IP（虚假 IP 映射**）：当应用发起域名查询时，代理核心立刻返回一个保留地址段（如 `198.18.0.0/16`）内的虚拟 IP，并在内存中记录「虚拟 IP 对应哪个真实域名」。应用随后的连接直接发往该虚拟 IP，被 TUN 或网关拦截后，核心瞬间查表还原域名并匹配规则，海外流量甚至可以直接把域名交给境外落地节点解析。它的优势是**首次建连极快、彻底根除本地 DNS 污染**；缺点是某些依赖真实 IP 校验的内网系统、网银插件、联机对战平台或 NTP 校时服务会因拿到保留段 IP 而报错，必须提前加入 `fake-ip-filter` 白名单。
2. **Redir-Host（真实 IP 嗅探映射**）：核心先通过加密上游 DNS（DoH / DoT / DoQ）解析出真实 IP 返回给应用，同时记录 IP 与域名的映射关系，或结合 TLS SNI / HTTP Host 嗅探识别目标域名。它的优势是所有应用拿到的都是真实公网或内网 IP，对特殊业务兼容性高；缺点是国内与海外 DNS 并发分流配置要求更严谨，一旦上游 DNS 选错或超时，网页打开会出现明显白屏等待。若怀疑存在解析泄露或劫持，可使用 [DNS 泄露与劫持排错指南](/help/dns-leak-hijack/) 逐步自检。

---

## 七、机场品牌与第三方客户端兼容实况：自研专属端与标准订阅边界核查

在挑选和购买客户端之前，有一个被大量教程忽略却极其致命的前置步骤：**先核对你准备购买或正在使用的机场，到底支不支持导出标准第三方订阅链接**。如果忽略这一步，很可能出现「刚在非国区 App Store 买完 Shadowrocket 或 Stash，或者刚买好软路由刷完 OpenWrt，登录机场后台却发现根本没有订阅链接，只能强行使用机场自研专属客户端」的尴尬局面。

根据本站 `compatibility.json` 对 **34 家机场品牌** 公开与收录资料的逐项核查台账，当前市场上的机场在客户端兼容策略上呈现出非常清晰的分层结构，不能凭经验想当然推断：

| 兼容分类维度 | 台账典型代表品牌 | 核查实况与使用限制说明 | 对应的客户端部署策略 |
|---|---|---|---|
| 资料明确支持第三方标准订阅 | [光速云](/brands/guangsuyun/)、[小明 Cloud](/brands/xiaoming-cloud/) | 光速云同时提供自研客户端并明确支持 Clash、Shadowrocket 等第三方订阅导入；小明 Cloud 资料明确列出 Clash 与 Shadowrocket 第三方订阅 | 可自由搭配 Clash Verge Rev、FlClash、Shadowrocket、Stash、v2rayN 或 OpenWrt 软路由；sing-box 端需按实际订阅格式核对转换 |
| 部分套餐或特定档位有条件支持 | [暮光加速](/brands/twilight/)、[快狸](/brands/kuaili/)、[Roxi](/brands/roxi/)、[SOGO云](/brands/sogoyun/)、[可信云](/brands/kexinyun/) | 例如快狸资料注明 Clash 与 Shadowrocket 仅限一次性订阅且当前无对应价格表；SOGO云正文注明自研客户端不提供订阅；暮光加速仅部分套餐支持 | 下单前务必逐字确认具体套餐档位条款，切勿按品牌首页泛泛宣传直接购买高价年付 |
| 以自研专属客户端为主、不提供订阅链接 | [隐形人](/brands/invisible/)、[灵猫网络](/brands/civetnet/)、[闪跃](/brands/flashleap/)、[全球云](/brands/globalcloud/)、[飞猫云](/brands/flycat/)、[无忧链接](/brands/worryfree/)、[Firefly](/brands/firefly/) | 原文或详细正文明确标注采用专属客户端登录、不提供通用订阅链接，或历史宣传与正文存在口径差异须谨慎核对 | 此类服务通常无法直接导入 Clash Verge Rev、Shadowrocket 或 OpenWrt 软路由，适合仅需在常见桌面与手机安装专属端登录的用户 |
| 第三方软件名单仍待核实 | [微风网络](/brands/breezenet/)、[大佬云](/brands/dalaoyun/)、[极连云](/brands/jilianyun/)、[速界](/brands/speedworld/)、[光年梯](/brands/guangnianti/)、[闪电鼠](/brands/shandianshu/)、[云界线](/brands/yunjiexian/) 等其余品牌 | 现有资料虽部分提及自研客户端、不限设备或第三方订阅，但未给出明确的兼容软件清单与协议列表 | 坚持先月付小额试错原则，购前向客服核实是否支持 Clash YAML / Mihomo 订阅及具体协议类型 |

从消费者权益与长期维护视角来看，**原生开放标准 Clash YAML 或 sing-box 订阅链接的机场具备更高的可控性与透明度**。因为你可以把订阅掌握在自己信任的开源客户端里，随时审阅分流规则、为 AI 服务和流媒体锁定固定低风控落地节点、配置主备机场故障转移策略组，也可以在 Linux 服务器或家庭软路由上无缝部署。如果你想直接查看目前已核实支持 Clash 生态的机场筛选思路与教程，可前往 [兼容 Clash 订阅机场汇总](/clash/compatible-airports/) 以及 [光速云多端配置实战教程](/brands/guangsuyun/tutorial/)。

---

## 八、28 款客户端安全核验、仓库迁移与历史归档预警清单

代理客户端行业变化极快，项目更名、组织迁移、原仓库归档乃至山寨应用抢注商店名称的情况屡见不鲜。很多过时的博客教程和视频依然挂着几年前的仓库地址或旧软件名，极易把用户引向失效链接甚至钓鱼木马。本站对全库 28 款软件逐一复核后，整理出以下 **必须牢记的七项安全与状态预警**：

1. **NekoBox for Android 原仓库归档与商店冒名风险**：根据核验台账，[NekoBox for Android](/clients/nekobox-android/) 原开源仓库 `MatsuriDayo/NekoBoxForAndroid` 已于 **2026-11-21 归档**，且历史资料明确记录了其同名 Google Play 版本被第三方控制的严重警告。因此绝对不要把原归档项目作为新设备首选，也切勿在 Google Play 直接搜名字盲目安装；存量老用户建议平滑迁移至开源活跃的 [FlClash](/clients/flclash/)、[v2rayNG](/clients/v2rayng/)、[Clash Meta for Android](/clients/clash-meta-for-android/) 或 [Karing](/clients/karing/)。
2. **FlClash 官方仓库迁移核验**：[FlClash](/clients/flclash/) 在早期教程中常被写作 `chen08209/FlClash`，本次核对访问该地址时已跳转至 `https://github.com/concord-net/FlClash` 。虽然 GitHub 存在重定向机制，但在升级或新装时仍应直接核对迁移后的官方发布页与安装包校验值，切勿轻信任何自称镜像站或中文加速站提供的同名安装包。
3. **Mihomo Party 更名为 Clash Party**：桌面客户端原名 Mihomo Party，经核验该项目已更名为 [Clash Party](/clients/clash-party/)，官方仓库地址为 `https://github.com/mihomo-party-org/clash-party` 。它并非停更项目，旧教程中的界面与配置路径在迁移升级前应先做好完整本地配置备份，避免覆写规则丢失。
4. **Clash Mi 与 Karing 是两款独立软件**：两者均由 `KaringX` 组织发布且均覆盖 Windows、macOS、Android、iOS/iPadOS 与 Linux 五大平台，但底层内核完全不同——[Clash Mi](/clients/clash-mi/) 采用 **Mihomo** 内核并专注 Clash YAML 配置，而 [Karing](/clients/karing/) 采用 **sing-box** 内核并同时兼容 Clash 与 sing-box 规则。切勿混用两者的配置排错方法。
5. **Surge Mac 不在 Mac App Store 分发**：很多刚入手 Mac 的用户习惯去 Mac App Store 搜索 Surge，结果搜不到或者遇到山寨工具。[Surge Mac](/clients/surge-mac/) 官方网站明确说明 Mac 版本采用官网独立分发与独立授权体系，与 [Surge 5（iOS）](/clients/surge-ios/) 并非同一商店通道，购买 iOS 版也不自动包含 Mac 授权，二者须分别核对官方条款。
6. **Apple 商店同名软件身份辨别与官方目录复核**：在非国区 App Store 搜索 [OneClick](/clients/oneclick/) 时会出现大量同名无关工具，必须严格核对产品 ID `id1545555197` 与开发者身份；获取 [SFI（sing-box for iOS）](/clients/sing-box-ios/) 与 [SFM（sing-box for macOS）](/clients/sing-box-macos/) 时，由于官方 Apple 文档确认 SFI/SFM/SFT 命名体系且 App Store 名称与分发状态可能调整，务必先从官方 Apple 客户端文档页核对最新正规入口，切勿仅凭模糊搜索结果安装陌生同名软件。
7. **防仿冒下载与安装包完整性校验习惯**：无论在 Windows、macOS 还是 Android 平台，任何在搜索引擎置顶广告位出现、号称「Clash 官方中文网」「小火箭免费安卓版」「高速下载器」的页面一律视为高危陷阱。下载 GitHub Releases 资产后，尤其是桌面端 `.exe`、`.dmg`、`.AppImage` 与安卓 `.apk`，务必确认 URL 域名确为 `github.com`，核对仓库组织名与历史发布记录，并在条件允许时比对官方提供的 SHA256 校验值；同时坚决不要向未经验证的公网订阅转换站提交私密机场订阅链接（详见 [订阅转换安全边界专题](/clash/subconverter-safety/)）。

---

## 九、跨平台多设备协同组合与长期维护最佳实践

把单个客户端装好只是第一步，真正决定未来一年是否「稳到几乎忘记它的存在」，在于你如何规划多设备协同与长期维护节奏。结合大量个人办公、开发者与家庭多设备实操经验，总结出四套可直接照搬的稳健架构原则：

### 9.1 统一配置语法优先于盲目追新

如果你的核心设备包含 Windows 台式机、MacBook 笔记本、Android 手机与 iPhone，尽量让所有终端落入**同一套订阅格式体系**。例如，选择原生提供 Clash YAML 订阅的机场时，桌面统一用 Clash Verge Rev 或 FlClash，安卓用 FlClash 或 CMFA，iPhone 用 Stash 或支持该订阅格式的 Shadowrocket；如果你偏爱 sing-box 生态，则统一围绕 Karing、Hiddify 或官方 SFA/SFI/SFM 构建。统一体系的最大好处是：每当需要新增一条公司内网直连规则、屏蔽某个流媒体域名或为 AI 工具单独指定地区出口时，只需维护一套规则逻辑，大幅降低跨设备排错心智负担。

### 9.2 主备双订阅与故障转移策略

单一机场无论线路多么昂贵，都无法在物理层面承诺全年百分之百零抖动——海底光缆检修、上游入口清洗或突发维护都可能带来短时波动。成熟的多端配置方案通常会在客户端里保留**主力月付/年付高速订阅**加上一份**低成本不限时备用订阅**，通过客户端的策略组或双配置文件快速切换。在支持 Mihomo 覆写的客户端中，甚至可以利用 `proxy-providers` 与 `fallback` 策略组，将主节点与备用节点编入同一故障转移队列，在主线路连续探测超时时自动无缝切往备用节点，同时避免对 ChatGPT、Claude、银行与流媒体账户使用 `load-balance` 负载均衡以免出口 IP 频繁跳变触发风控。

### 9.3 严守单机单核心原则与升级前备份习惯

在排查 [节点超时](/help/node-timeout/)、[客户端格式报错](/help/client-format-error/) 与 [网速变慢诊断](/help/slow-speed-diagnosis/) 时，超过一半的「玄学故障」来自同一台设备上同时开启了多款代理软件、浏览器代理插件（如 Proxy SwitchyOmega）或商业 VPN 客户端。它们会互相抢占系统代理设置、修改 DNS 监听地址或在虚拟网卡层面制造路由黑洞。日常务必保证**同一时刻只启用一款代理客户端**，卸载旧客户端前先关闭系统代理与 TUN 开关。此外，在更新客户端大版本或切换底层核心之前，养成手动导出配置文件、自定义覆写脚本与本地规则集的习惯，哪怕新版本出现兼容性回退，也能在三分钟内回滚到稳定工作状态。

### 9.4 分层排障路径：先定位层，再改配置

当某天突然打不开海外网站时，切忌立刻重装系统或盲目把模式切到「全局模式」长期裸奔。按照「订阅层 -> 核心与权限层 -> DNS 与路由层 -> 节点线路层」的四步法逐层排查效率最高：先确认机场订阅是否到期、流量是否用尽以及订阅能否正常拉取（参考 [订阅导入与更新失败排查](/help/subscription-failed/)）；再查看客户端日志是否提示协议不支持或端口被占用；接着检查本地时间是否准确、系统代理/TUN 状态与 DNS 解析是否被污染；最后才通过不同地区节点对照测速判断是否为单一出口拥堵。需要系统排查问题时，也可以随时借助本站的 [交互式故障诊断工具](/tools/troubleshooter/) 与 [网络测速诊断资源库](/resources/network-diagnostics/)。

---

## 十、现代传输协议与订阅格式在 28 款客户端上的适配逻辑

很多用户在升级机场套餐或更换节点线路时，经常会碰到一个令人困惑的现象：同一份机场账号，换到新客户端后原本秒开的节点全部显示超时，或者订阅导入界面直接抛出未知协议错误。这类问题几乎都源于**传输协议、底层核心与订阅格式三者之间的错位**。理解现代机场广泛采用的四大主流协议族以及三大订阅封装形态，能够让你在面对任何新客户端时迅速判断是否兼容。

### 10.1 四大主流传输协议与客户端核心对齐

当前主流商业机场与自建节点主要围绕以下四类协议构建，详细底层原理可以分别参阅本站技术百科：

1. **[VLESS 协议](/wiki/vless/)**：轻量、无冗余加密层且广泛搭配 TLS 或 REALITY 传输的现代协议，也是目前大量机场重点迁移的新主力协议。在 28 款客户端档案中，采用 Mihomo、sing-box 与 Xray 核心的软件（包括 Clash Verge Rev、v2rayN、v2rayNG、Hiddify、Karing、Clash Mi、SFA/SFI/SFM/Desktop、v2rayA、OpenClash、PassWall2、Nikki、HomeProxy 等）均在架构层面重点覆盖了 VLESS 族；而对于 Apple 商店中的闭源商业端（如 Shadowrocket、Stash、Quantumult X、Surge 5、Streisand），是否支持具体传输扩展参数仍需按商店当前版本的发行说明逐项核对。
2. **[Trojan 协议](/wiki/trojan/)**：依托标准 TLS 握手的成熟协议，在主流桌面、移动端与软路由客户端上拥有最广泛的历史兼容度。但需要注意客户端与服务端在证书校验、SNI 伪装字段以及多路复用参数上的一致性；一旦本地系统时间与标准时间偏差过大，TLS 握手会直接失败，造成所有 Trojan 与 VLESS 节点同时不可用。
3. **[Shadowsocks 协议](/wiki/shadowsocks/)**：轻量经典的加密代理协议，在中转专线机场（IEPL/IPLC 架构）中依然占据重要份额。需要警惕的是，现代加密算法（如 2022 系列新算法）在老旧停更客户端上无法解析，如果机场节点升级了加密套件，必须同步确保本地客户端的 Mihomo、sing-box 或 Xray 核心处于最新稳定状态。
4. **[Hysteria 2 协议](/wiki/hysteria2/)**：基于 QUIC 与 UDP 的高速拥塞控制协议，在跨运营商高丢包环境下具备明显抗抖动优势，但同时也对本地网络环境与客户端 UDP 接管能力提出更高要求。首先，传统仅支持 TCP 的系统代理或 `Redirect` 透明代理无法充分发挥 UDP 特性，必须配合支持 UDP 转发的 TUN 模式或 `TProxy` 透明网关；其次，部分校园网、公司内网或运营商 QoS 会对 UDP 流量限速甚至阻断，此时在客户端策略组里为 Hysteria 2 准备一条 TCP 协议备用节点（如 VLESS 或 Trojan）是极其必要的稳妥设计。

### 10.2 三大订阅封装形态的转换风险与原生优先原则

机场后台提供给用户的订阅地址，本质上只是不同客户端约定的「配置文件模板」。目前最常见的三类格式分别是：

- **Clash YAML / Mihomo 格式**：结构最完整，不仅包含所有节点的连接参数，还自带机场维护好的地区策略组、自动测速周期、故障转移队列、DNS 策略与分流规则集。凡是使用 Clash Verge Rev、FlClash、Clash Nyanpasu、Clash Party、Clash Mi、Clash Meta for Android、Stash、OpenClash、Nikki 的用户，都应当优先向机场后台直接复制原生 Clash 订阅，避免二次加工带来的字段损失。
- **sing-box JSON 格式**：面向 sing-box 核心生态（SFA、SFI、SFM、sing-box for Desktop、Hiddify、Karing、HomeProxy、PassWall2 及 v2rayN 的 sing-box 模式）的原生配置格式。由于 sing-box 的字段规范更新节奏紧凑，若机场未直接提供与当前核心版本匹配的 sing-box JSON 订阅，切忌盲目套用两年前的旧模板。
- **通用节点链接（URI）与 Base64 订阅列表**：仅包含纯节点连接信息（逐行编码的 `vless://`、`trojan://`、`ss://`、`hy2://` 等链接），不含复杂的策略组与分流规则，极适合导入 v2rayN、v2rayNG、v2rayA、Shadowrocket、Streisand 与 OneClick 等工具。导入之后，分流完全依赖客户端本地内置的规则集或路由配置。

很多新手遇到「机场只给了 Base64 链接，但自己想用 Clash Verge Rev」或者「机场只给了 Clash 链接，但自己想用 sing-box」时，第一反应是去搜索引擎找免费的公网在线订阅转换工具。必须再次强调：**把私密订阅链接粘贴给陌生第三方公网转换后端，等同于把自己的付费账号凭证拱手相让**。更安全的替代路径只有两条：第一，直接换用原生支持该订阅格式的客户端（例如拿到 Base64 链接就用 v2rayN/v2rayNG/Shadowrocket，拿到 Clash 链接就用 Clash Verge Rev/FlClash/Stash）；第二，如果确实因为多机场聚合或定制规则需要转换，务必在自己的本机或私有服务器上通过开源项目部署本地转换工具，确保订阅 URL 永不离开受控网络边界。

---

## 十一、四大典型高频使用场景的客户端精细化配置策略

同样的客户端与同样的机场，在不同业务场景下的配置重心完全不同。如果把面向普通网页浏览的默认配置直接拿去跑 AI 编程工具、4K 流媒体大屏或跨境电商运营，往往会出现账号风控、流量飞速耗尽或延迟剧烈波动。以下是四大典型场景的客户端实操配置框架：

### 11.1 AI 办公与开发者全栈环境（ChatGPT、Claude、Gemini、AI IDE）

在 [AI 办公场景](/scenes/ai-office/) 与 [ChatGPT/Claude/Gemini 专项访问](/scenes/chatgpt-claude-gemini/) 中，核心诉求并不是极限下载带宽，而是**出口 IP 的长期一致性、低风控纯净度以及命令行与桌面 IDE 的无死角接管**。

- **客户端选择**：Windows、macOS 与 Linux 开发机首选支持完善 TUN 模式的 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/) 或 [Surge Mac](/clients/surge-mac/)；需要灵活调试多核心单节点的开发者可选 [v2rayN](/clients/v2rayn/)。
- **策略组编排红线**：务必在规则模式中为 `OpenAI`、`Anthropic/Claude`、`Google Gemini`、`GitHub Copilot` 等规则组建立独立的 `select` 手动选点策略组，固定锁定到新加坡、日本或美国等合规且风控较低的节点。**绝对不要将 AI 账号规则指向自动测速组（`url-test`）或负载均衡组（`load-balance`**），防止短时间内出口 IP 频繁切换触发账号验证或封禁。
- **开发链路细节**：同时确保 Git、npm、pip、Homebrew、Docker 与 WSL2 的网络出口与客户端对齐，将公司内网域名、`localhost`、`127.0.0.1`、私有镜像仓库及内部 Git 服务器写入 `bypass` 与 `fake-ip-filter` 白名单，防止开启 TUN 后拉取内网代码或访问本地调试端口受阻。

### 11.2 4K 海外流媒体与家庭客厅大屏（Netflix、YouTube、Disney+、Apple TV）

在 [海外流媒体场景](/scenes/streaming/) 与 [多设备家庭共享场景](/scenes/multi-device-family/) 中，痛点集中在**大屏设备不方便装软件、跨区版权解锁稳定性以及防止国内高清视频偷跑套餐流量**。

- **终端与网关协同**：如果你有 Apple TV（tvOS 17 及以上系统），既可以直接在电视端按商店实时支持核对并安装原生支持 tvOS 的客户端，也可以在客厅部署一台硬件合格的 OpenWrt/ImmortalWrt 旁路由运行 [OpenClash](/clients/openclash/)、[Nikki](/clients/nikki/)、[PassWall2](/clients/passwall2/) 或 [HomeProxy](/clients/homeproxy/)，仅将电视与游戏机的网关和 DNS 指向旁路由，既不影响全屋宽带稳定性，又让电视免去手动开关烦恼。
- **防流量偷跑检查**：高清流媒体与系统更新单次即可消耗数十 GB 流量。必须确保规则模式始终开启，且国内主流视频网站、网盘、游戏下载平台与操作系统更新域名明确命中 `DIRECT` 直连规则；如果机场节点存在倍率差异（可参阅 [流量倍率计费科普](/wiki/traffic-multiplier/)），建议在客户端策略组里把大流量媒体规则专门指向低倍率且具备稳定解锁能力的落地节点。

### 11.3 跨境电商与精细化多环境隔离

面向 [TikTok 与跨境电商运营场景](/scenes/tiktok-ecommerce/) 时，客户端的角色不再是「一键加速」，而是精准的**出口路由隔离控制器**。普通机场共享节点的 IP 往往承载大量并发用户，不适合直接绑定高价值店铺或独立站运营环境。在此类业务中，建议将日常查阅资料的通用机场订阅与独立纯净线路（参阅 [原生 IP 与住宅 IP 百科](/wiki/native-ip/)）严格拆分：例如在桌面端利用规则或代理链（Relay / Dialer-Proxy）把普通浏览流量交给机场节点，而把特定跨境业务环境隔离在独立浏览器配置文件与固定专属出口上，避免因规则误匹配导致登录地异常漂移。

### 11.4 学生党与轻量化移动办公新手

对于预算敏感、仅需在笔记本和手机上稳定查阅学术文献、浏览海外资讯或使用基础 AI 工具的 [新手与学生用户](/scenes/beginner-student/)，客户端选型的第一原则是**零折腾成本与零隐性花销**。Windows、macOS 与 Android 平台全部具备极其优秀的开源免费客户端（Clash Verge Rev、FlClash、v2rayN、v2rayNG），完全不需要花钱购买任何第三方商业加速器或所谓代装服务；iOS 用户如果暂时不打算购入高价专业调试工具，也可以按自身订阅格式与商店实时情况，在开源客户端与门槛较低的买断工具之间理性取舍。

---

## 十二、客户端全生命周期运维：迁移、升级与彻底卸载清理标准清单

即便选对了软件，随着操作系统大版本迭代和代理核心不断演进，每隔半年到一年你大概率都会经历一次客户端升级、跨设备换机或者旧软件迁移。遵循下面这份标准操作清单，可以将升级和迁移翻车率降到最低：

1. **迁移与升级前的三件套备份**：在把旧软件（例如归档的 NekoBox for Android、早年的 Clash for Windows、更名前的 Mihomo Party 或旧版 OpenWrt 插件）迁移至现代客户端前，先完整导出三样资产：第一，核对并妥善保存机场原始订阅链接（确认后台能否重新生成或重置）；第二，备份你亲手编写的自定义分流规则、本地直连白名单、覆写脚本（Merge / Script）与 `fake-ip-filter` 列表；第三，记录当前正常可用的混合端口与各工具（如 Git、WSL2、Docker）已配置的代理端口号，避免换新客户端后因默认端口从 `7890` 变成 `7897` 导致终端全部报错。
2. **新旧客户端交替的干净切换顺序**：切勿在旧客户端仍在后台运行系统代理或 TUN 虚拟网卡的情况下直接安装并启动新客户端。正确顺序是：先在旧客户端中依次关闭「TUN 模式」-> 关闭「系统代理」-> 卸载旧服务模式（如 Windows Service Mode 或 macOS Helper）-> 完全退出并卸载旧软件 -> 核对系统网络设置中的代理开关已彻底恢复关闭 -> 最后再安装并启动新客户端。
3. **订阅自动更新与覆写保护策略**：将订阅自动更新周期设置为 12 小时或 24 小时即可，既能及时同步机场新增或更换的节点，又不会因过于频繁地拉取订阅触发机场防火墙限流。任何个性化分流调整都应当写在客户端的「全局扩展覆写」或「独立规则集」层，切勿直接修改机场下载到本地的原始 YAML 节点文件，否则下一次自动更新订阅时你的所有手动修改都会被瞬间覆盖清零。
4. **定期安全自检习惯**：每季度抽三分钟核对一次你所使用的客户端官方 GitHub 仓库或商店页面，确认项目仍在正常维护、未出现归档或仓库易主提示；如果本地开启了「允许局域网连接（Allow LAN）」，在连接咖啡厅、酒店或机场等公共 Wi-Fi 时务必及时关闭该开关或启用身份验证，防止同一局域网内的陌生设备扫描并蹭用你的本地代理端口与机场流量。

