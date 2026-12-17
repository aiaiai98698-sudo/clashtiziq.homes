---
title: "Android 安卓手机代理客户端大全与分应用代理教程"
h1: "Android 安卓手机代理客户端大全与分应用代理教程"
breadcrumbTitle: "Android 客户端"
description: "Android 平台已核对收录 8 款代理客户端：FlClash、v2rayNG、Clash Meta for Android、NekoBox、SFA、Hiddify、Karing 与 Clash Mi。深度解析 arm64-v8a 校验、分应用绕行、HyperOS/ColorOS/OriginOS 后台保活与私人 DNS 冲突排障。"
category: "分平台客户端指南"
evidenceBadge: "收录 8 款 Android 客户端"
sourceNote: "通用机场代理客户端知识库 V2.0 + 34 家机场兼容台账"
schemaType: "CollectionPage"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "2026 年 Android 安卓手机新手应该首选哪款代理客户端？"
    a: "若你购买的机场提供标准 Clash YAML 或 Mihomo 订阅，优先考察开源活跃且界面现代的 FlClash、Clash Meta for Android（CMFA）或 Clash Mi；若机场提供通用节点链接或 Base64 订阅，优先选择基于 Xray 与 v2fly 核心的 v2rayNG；若追求 sing-box 原生性能或同时导入多份不同格式订阅，可优先考察 Karing、Hiddify 或官方 SFA（sing-box for Android）。"
  - q: "为什么下载安卓 APK 时必须核对 arm64-v8a 架构与包名，而不建议随便装搜索引擎搜到的包？"
    a: "现代中高端安卓手机几乎全部采用 64 位 ARMv8 处理器，安装 arm64-v8a 专属 APK 体积更小、本地库执行效率更高且避免冗余兼容层；部分老旧入门机或安卓模拟器则需核对 armeabi-v7a 或 x86_64。更重要的是，Google Play 与第三方下载站长期存在仿冒同名应用或篡改安装包风险，务必核对官方 GitHub Releases 发布页与真实包名。"
  - q: "NekoBox for Android 现在还能作为新设备的首选客户端吗？"
    a: "不宜再把原 NekoBox for Android 作为新设备首选。根据本站知识库核验记录，原仓库 MatsuriDayo/NekoBoxForAndroid 已于 2026-11-21 归档，且历史资料明确警示其同名 Google Play 版本存在被第三方控制的严重风险。存量老用户建议平滑迁移至 FlClash、v2rayNG、Clash Meta for Android、Karing 或官方 SFA。"
  - q: "Clash Meta for Android（CMFA）与早期教程里的 Clash for Android 是同一款软件吗？"
    a: "不能仅凭名称相近视为同一个发行包。原版 Clash for Android 早已停止维护且不支持 VLESS、Hysteria 2 等现代协议；Clash Meta for Android（简称 CMFA）是由 MetaCubeX 团队维护的独立继任项目，官方包名为 com.github.metacubex.clash.meta，两者在仓库来源、包签名与协议能力上均须严格区分。"
  - q: "安卓手机开启代理后，微信、支付宝和手机银行变慢或弹窗风控怎么办？"
    a: "应当结合规则分流与分应用代理（Per-App Proxy）双重隔离。即便在规则模式下，部分国内金融应用仍可能因代理虚拟网卡改变网络出口特征、触发风控或受本地 DNS 映射干扰。在客户端的分应用设置中将微信、支付宝、云闪付、各大银行、12306 及本地政务软件设为绕行（不走代理），即可让其直连运营商网络。"
  - q: "为什么小米 HyperOS、OPPO ColorOS 或 vivo OriginOS 锁屏十分钟代理就自动断开？"
    a: "国产定制安卓系统为延长续航会主动冻结后台进程、回收未加白名单的 VpnService 服务或启用睡眠断网策略。彻底解决断流需要同时完成四项系统级放行：关闭电池优化并设为无限制、开启自启动与关联启动、在最近任务界面下划或点击加锁锁定客户端卡片、开启常驻通知与系统后台运行权限。"
  - q: "安卓系统的私人 DNS（Private DNS / DoT）开启后为什么会导致国内网页或外网同时异常？"
    a: "Android 9 及以上系统的私人 DNS 会在系统底层强制通过 853 端口发起 DoT 加密查询，而代理客户端的 VpnService 虚拟网卡通常需要劫持 53 端口 DNS 请求以执行国内外域名分流或 Fake-IP 映射。当私人 DNS 固定指向外部 DoT 服务器时，两者会互相抢占解析路径，导致解析延迟飙升或域名无法命中分流规则，建议设为关闭或自动。"
  - q: "FlClash 的旧仓库地址 chen08209/FlClash 和现在的 concord-net/FlClash 有什么区别？"
    a: "本站核验记录显示，访问原仓库 chen08209/FlClash 时已自动跳转至 concord-net/FlClash。这是项目仓库所有权与组织路径的迁移，但切勿因为旧仓库存在跳转就轻信第三方镜像站提供的同名 APK；下载与更新时一律以跳转后的官方 Releases 页面、签名指纹及发布日志为准。"
  - q: "安卓手机开代理后，打开手机 Wi-Fi 热点能让电脑或电视直接翻墙吗？"
    a: "在未获取 Root 权限的标准安卓系统上，系统热点默认走原生转发链路，不会自动经过普通应用的 VpnService 虚拟网卡，因此连上热点的设备默认仍是直连网络。若需共享代理，必须在客户端中开启允许局域网连接（Allow LAN），再让连接的电脑或电视在 Wi-Fi 设置里手动填入手机局域网 IP 与客户端 HTTP 代理端口。"
  - q: "安装完安卓客户端后，还需要单独购买机场服务吗？所有机场都能通用吗？"
    a: "客户端只是本地网络规则与隧道管理工具，本身不含任何海外节点与流量，因此仍需自备合法节点或订阅服务。同时请注意，并非所有机场都开放第三方客户端导入：部分机场仅提供自研专属安卓客户端而不提供 Clash 或节点订阅链接，购前务必核对机场的订阅兼容条款。"
relatedLinks:
  - label: "返回 28 款客户端全景知识库"
    href: "/clients/"
  - label: "Clash 订阅导入新手完整教程"
    href: "/clash/subscription-guide/"
  - label: "兼容 Clash 订阅的机场汇总"
    href: "/clash/compatible-airports/"
  - label: "TUN 模式与 DNS 原理百科"
    href: "/wiki/tun-and-dns/"
  - label: "DNS 泄露与劫持排错指南"
    href: "/help/dns-leak-hijack/"
  - label: "光速云多端配置教程"
    href: "/brands/guangsuyun/tutorial/"
---

# Android 安卓手机代理客户端大全与分应用代理教程

## 一、Answer-First 平台选型结论

在移动端网络生态中，Android 是自由度最高、开源生态最活跃、同时也是碎片化与系统后台限制最复杂的平台。本站已为 **Android** 平台核对并建档 **8 款** 主流与历史参考代理客户端：FlClash、v2rayNG、Clash Meta for Android（CMFA）、NekoBox for Android（已归档提示）、SFA（sing-box for Android）、Hiddify、Karing 与 Clash Mi。

如果你希望在两分钟内做出零失误选型，可以直接遵循以下三条技术决策原则：

1. **按机场订阅格式选内核**：如果你的机场提供标准 Clash YAML 或 Mihomo 订阅（例如在 [光速云](/brands/guangsuyun/) 等支持第三方订阅的服务中），优先选择 [FlClash](/clients/flclash/)、[Clash Meta for Android](/clients/clash-meta-for-android/) 或 [Clash Mi](/clients/clash-mi/)；如果机场主要提供通用节点链接（URI）或 Base64 订阅，优先选择稳定轻量的 [v2rayNG](/clients/v2rayng/)；如果机场下发 `sing-box JSON` 或你需要在一款应用内混用 Clash 与 sing-box 多份订阅，优先选择 [Karing](/clients/karing/)、[Hiddify](/clients/hiddify/) 或官方 [SFA](/clients/sing-box-android/)。
2. **明确排除已归档与高风险来源**：[NekoBox for Android](/clients/nekobox-android/) 原开源仓库已于 **2026-11-21 归档**，且历史资料明确警示其同名 Google Play 版本存在被第三方控制的风险，不再作为新机首选。所有安卓端 APK 务必从官方 GitHub Releases 或官网文档直达下载，切勿通过国内搜索引擎广告位或第三方软件园获取所谓「中文破解高速版」。
3. **软件部署后必做三项系统级调优**：安卓端「连上却断流」「国内银行风控」「网页打开转圈」的根源，90% 不在机场节点，而在 **分应用代理**（Per-App Proxy） 未隔离金融/高频国产应用、**国产定制 ROM 杀后台**（小米 HyperOS、OPPO ColorOS、vivo OriginOS）以及 **Android 私人 DNS**（DoT）冲突。

> [!IMPORTANT]
> 购买机场套餐前请先确认第三方兼容边界：根据本站对 34 家机场资料的核验台账，部分品牌（例如 [光速云](/brands/guangsuyun/)、[小明 Cloud](/brands/xiaoming-cloud/)）明确支持导出 Clash 或节点订阅导入第三方安卓客户端；但也有部分品牌（例如 [隐形人](/brands/invisible/)、[灵猫网络](/brands/civetnet/)、[闪跃](/brands/flashleap/)、[全球云](/brands/globalcloud/)、[飞猫云](/clients/) 等）主推自研专属 App 登录且不提供标准订阅。购前可先阅读 [兼容 Clash 订阅机场汇总](/clash/compatible-airports/)，避免买完订阅却无法导入开源客户端。

---

## 二、Android 平台 8 款已收录客户端全景对比表

下表严格对应本站 `data/clients.json` 核验档案，所有底层核心、支持订阅格式、覆盖平台与官方仓库入口均已逐项核对。其中多款跨平台客户端同时覆盖桌面端与 iOS，便于你在手机与电脑之间维持统一的使用习惯。

| 客户端名称 | 站内档案 | 覆盖平台范围 | 底层核心 | 支持订阅格式 | 关键状态与核验备注 | 官方项目入口 |
|---|---|---|---|---|---|---|
| FlClash | [FlClash 档案](/clients/flclash/) | Windows、macOS、Android、Linux | 基于 ClashMeta（详见发行说明） | Clash YAML / Mihomo | 原仓库 `chen08209/FlClash` 访问跳转至新组织仓库 | [GitHub 官方仓库](https://github.com/concord-net/FlClash) |
| v2rayNG | [v2rayNG 档案](/clients/v2rayng/) | Android | Xray / V2Ray | 通用节点链接 / Base64 / 专属配置 | 支持 VLESS、Trojan、Shadowsocks、Hysteria 2，注意区别于桌面 `v2rayN` | [GitHub 官方仓库](https://github.com/2dust/v2rayNG) |
| Clash Meta for Android（CMFA） | [CMFA 档案](/clients/clash-meta-for-android/) | Android | Clash Meta | Clash YAML / Mihomo | 官方包名 `com.github.metacubex.clash.meta`，勿与已停更旧 Clash for Android 混同 | [GitHub 官方仓库](https://github.com/MetaCubeX/ClashMetaForAndroid) |
| NekoBox for Android | [NekoBox 档案](/clients/nekobox-android/) | Android | 详见官方发行说明 | sing-box JSON | 原仓库已于 2026-11-21 归档，警示同名 Google Play 版本被第三方控制 | [GitHub 历史仓库](https://github.com/MatsuriDayo/NekoBoxForAndroid) |
| SFA（sing-box for Android） | [SFA 档案](/clients/sing-box-android/) | Android | sing-box | sing-box JSON | 官方图形客户端，支持 VLESS、Trojan、Shadowsocks、Hysteria 2，配置遵循原生文档 | [sing-box 官方目录](https://sing-box.sagernet.org/clients/) |
| Hiddify（Hiddify App） | [Hiddify 档案](/clients/hiddify/) | Windows、macOS、Android、iOS/iPadOS、Linux | sing-box / Xray | sing-box JSON | 五大平台统一界面，多协议配置导入简洁，具体协议以发行版为准 | [GitHub 官方仓库](https://github.com/hiddify/hiddify-app) |
| Karing | [Karing 档案](/clients/karing/) | Windows、macOS、Android、iOS/iPadOS、Linux | sing-box | Clash YAML / Mihomo / sing-box JSON | 支持多订阅合并与 Clash/sing-box 双生态路由规则 | [GitHub 官方仓库](https://github.com/KaringX/karing) |
| Clash Mi | [Clash Mi 档案](/clients/clash-mi/) | Windows、macOS、Android、iOS/iPadOS、Linux | Mihomo | Clash YAML / Mihomo | 与 Karing 同源开发者体系但属独立软件实体，主打跨平台 Mihomo YAML | [GitHub 官方仓库](https://github.com/KaringX/clashmi) |

---

## 三、八款 Android 客户端深度评测与适用人群拆解

不同客户端虽然在底层都通过 Android 系统的 `VpnService` 接口建立本地虚拟网卡，但在界面交互、规则覆写能力、多订阅合并以及内存占用上存在显著差异。

### 3.1 FlClash：跨端统一 UI 的 Mihomo 新锐主力

[FlClash](/clients/flclash/) 是一款采用 Flutter 框架构建的跨平台图形客户端，覆盖 Windows、macOS、Android 与 Linux 四大系统，在安卓手机上呈现出极高的视觉一致性与流畅度。它基于 ClashMeta 架构演化而来，原生适配机场下发的标准 Clash YAML 与 Mihomo 订阅，无需手动做格式转换。

- **核心优势**：大卡片式策略组切换、清晰的节点实时测速视图、内建快捷分应用代理开关，并且对于同时使用 Windows 或 macOS 版 FlClash 的用户而言，学习成本几乎为零。
- **使用注意点**：早期中文博客教程中常把仓库写为 `chen08209/FlClash`，目前该地址已跳转至 `https://github.com/concord-net/FlClash` 。无论从旧书签还是新地址升级，都应在下载后核对安装包签名一致性；覆盖安装时若提示签名冲突，请先导出备份本地配置再卸载重装。

### 3.2 Clash Meta for Android（CMFA）：老牌纯粹的 Android 规则隧道

[Clash Meta for Android](/clients/clash-meta-for-android/)（社区习惯简称 CMFA）是 MetaCubeX 团队针对 Android 原生设计的规则代理隧道应用，官方包名明确为 `com.github.metacubex.clash.meta` 。相比早年已经停更的旧版 Clash for Android，CMFA 引入了完整的 Clash Meta / Mihomo 内核特性，能够稳定解析现代机场普遍启用的 VLESS、Hysteria 2 与增强型 DNS 规则。

- **核心优势**：内存占用相对轻量，原生 Android Material 控件响应迅速，支持为不同机场订阅配置独立自动更新间隔，并允许在图形界面直接微调覆写（Override）参数、配置访问控制白名单与黑名单。
- **避坑提醒**：很多陈旧帖子仍引导用户安装旧版 Clash for Android，后者不仅缺少现代协议支持，更存在未修复的兼容隐患。安装前务必在系统应用信息中核对包名是否为 `com.github.metacubex.clash.meta` 。

### 3.3 v2rayNG：Xray / v2fly 生态的轻量常青树

[v2rayNG](/clients/v2rayng/) 由著名开源维护者 `2dust` 维护，与桌面端的 [v2rayN](/clients/v2rayn/) 同属 Xray 与 V2Ray（v2fly）技术体系，但专精于 Android 平台，切勿将两者的安装包或配置文件格式混为一谈。它主要面向通用节点链接（例如 `vless://`、`trojan://`、`ss://`、`hysteria2://`）、Base64 订阅列表以及自定义 JSON 配置。

- **核心优势**：极低待机耗电、支持二维码扫描即连、支持批量延迟测试与真连接测速（TCPing / Real Delay），在低配置备用安卓机上尤为稳定；对于同时拥有自建单节点与机场 Base64 订阅的用户极为友好。
- **配置边界**：由于不直接消费 Clash YAML 策略组语法，v2rayNG 的国内直连与广告屏蔽分流依赖本地 `geosite` 与 `geoip` 路由规则集。新安装后建议在设置中开启「绕过局域网及中国大陆地址」或更新内置路由资产，切勿在未配置分流规则的情况下直接全局代理。

### 3.4 Karing 与 Clash Mi：同门双星的差异化分工

不少读者容易把 [Karing](/clients/karing/) 与 [Clash Mi](/clients/clash-mi/) 混淆，其实根据核验记录，它们虽然出自同一技术作者组织（`KaringX`），却是两款定位完全不同的独立软件实体：

- **Karing**：底层采用 **sing-box** 内核，同时覆盖 Windows、macOS、Android、iOS/iPadOS 与 Linux 五大系统。它的核心强项在于**多订阅联合管理与跨格式路由兼容**——既支持原生 `sing-box JSON`，也内置了对 Clash YAML 规则的解析兼容层。如果你同时订阅了两家不同格式的机场，或者想在五台设备上用一套逻辑管理分流，Karing 是极佳的中枢工具。不过要注意，支持 Clash 规则不代表能百分百执行复杂第三方 Mihomo JS 覆写脚本，涉及高级配置字段仍需单独核对。
- **Clash Mi**：底层直接采用 **Mihomo** 内核，同样横跨五大平台，专注于原汁原味的 Clash YAML / Mihomo 配置与覆写体验。如果你明确只消费 Mihomo 订阅且希望界面极简无多余杂项，选 Clash Mi 比选 Karing 更纯粹。

### 3.5 Hiddify 与 SFA（sing-box for Android）：原生 sing-box 路线

- **Hiddify**（Hiddify App）：[Hiddify](/clients/hiddify/) 是覆盖五大操作系统的开源跨平台客户端，集成了 sing-box 与 Xray 双核心能力，主打面向普通用户的「一键导入与自动选优」体验，支持 VLESS、Trojan、Shadowsocks 与 Hysteria 2。需要注意的是，客户端内置的自动测速选优依赖当下探测样本与目标地址，并不保证长期速率最优，高风控 AI 或银行访问仍建议固定手动选择出口节点。
- **SFA**（sing-box for Android）：[SFA](/clients/sing-box-android/) 是 sing-box 官方团队直接发布的 Android 图形客户端（与 iOS 端 SFI、macOS 端 SFM 构成官方 Apple/Android 矩阵）。它忠实遵循原生 `sing-box JSON` 结构化规范，性能开销与协议同步速度处于第一梯队，但对零基础新手而言门槛偏高——它不会像 Clash 客户端那样帮你自动把普通节点 URI 拼装成完整策略组，更适合消费机场原生提供的 sing-box 订阅或自行维护 JSON 配置文件的进阶玩家。

### 3.6 NekoBox for Android：已归档项目的迁移红线

[NekoBox for Android](/clients/nekobox-android/) 曾因兼容众多小众协议和 sing-box 内核而广受安卓玩家喜爱。但根据本站 2026-12-09 最新核验记录：

1. 其原开源主仓库 `MatsuriDayo/NekoBoxForAndroid` 已于 **2026-11-21 正式归档**（Archived），不再接收官方安全补丁与上游协议升级。
2. 历史公开警示明确记录了其**同名 Google Play 商店应用已被第三方控制**的严重安全事件。如果在 Play 商店直接搜索「NekoBox」下载安装，极可能落入非原作者控制的克隆或投毒版本。
3. 建议仍在使用旧版 NekoBox 的安卓用户，尽快备份导出订阅链接与节点配置，依据自身订阅格式迁移至 **FlClash**、**Clash Meta for Android**、**v2rayNG**、**Karing** 或官方 **SFA**。

---

## 四、APK 下载防假冒与 arm64-v8a 架构核验实战

安卓端安装代理客户端最大的安全风险来自「仿冒分发渠道」和「错选 CPU 指令集架构」。由于代理软件运行时拥有接管设备全部应用网络流量的能力，一旦装入被二次打包的木马 APK，所有明文请求元数据和本地订阅凭证都将处于危险之中。

### 4.1 四个常见 APK 架构后缀怎么选

打开 GitHub Releases 页面的 `Assets` 列表时，同一版本往往会列出四五个 `.apk` 文件，请按以下对照表精确选取：

| APK 文件名后缀特征 | 对应 CPU 架构与设备类型 | 体积与性能特征 | 适用建议 |
|---|---|---|---|
| `arm64-v8a.apk` | 现代 64 位 ARM 处理器（近七年绝大多数国产与海外安卓手机、平板） | 安装包精简，原生 64 位指令集性能最佳、发热最低 | **95% 以上主流手机的首选** |
| `armeabi-v7a.apk` | 早期 32 位 ARM 处理器或部分老旧低端智能电视盒子 | 仅包含 32 位本地库，在现代新机上性能受限且部分新系统已逐步放弃 32 位支持 | 仅限老旧 32 位设备或提示 `INSTALL_FAILED_NO_MATCHING_ABIS` 时选用 |
| `x86_64.apk` / `x86.apk` | PC 安卓模拟器、ChromeOS 或 x86 架构安卓平板/工控机 | 专为 Intel/AMD 指令集编译 | 绝不能装在 ARM 手机上，仅用于电脑端模拟器或 x86 安卓设备 |
| `universal.apk` 或无架构后缀 | 通用全架构打包（内含多种 ABI 的 `.so` 动态库） | 体积通常是单架构版的 2 倍到 3 倍，但兼容性最省心 | 不确定手机架构或帮长辈远程安装时可选用 |

### 4.2 用 ADB 或终端命令快速核验设备架构与 APK 完整性

如果手边有电脑或已安装本地 Termux 终端，可以在安装前后用极简命令核实手机支持的指令集和 APK 哈希值，确保文件在下载过程中未被劫持篡改：

```bash
# 1. 通过 ADB 查询安卓手机真实的 CPU ABI 支持列表（首位即最优架构）
adb shell getprop ro.product.cpu.abilist
# 典型现代手机输出示例：arm64-v8a,armeabi-v7a,armeabi

# 2. 在本地核对下载的 APK 文件 SHA-256 校验值，并与 GitHub Release 页面公布的哈希比对
shasum -a 256 FlClash-android-arm64-v8a.apk

# 3. 安装后核验已装应用的包名与签名证书摘要（以 CMFA 为例）
adb shell pm path com.github.metacubex.clash.meta
```

如果官方仓库同时在 GitHub Releases 与 Google Play 分发（例如 v2rayNG 或部分开源软件），在 Play 商店安装前务必核对开发者署名链接是否与 GitHub README 所列一致；对于 README 明确声明未上架 Google Play 或已遭遇抢注的项目（如 NekoBox），绝对禁止在 Play 商店盲目搜索安装。

---

## 五、Android 分应用代理（Per-App Proxy）工程实战

安卓平台相比 iOS 最大的工程优势之一，就是 `VpnService` 原生支持按应用包名（UID）做内核级流量拦截控制——即**分应用代理**（Per-App Proxy / 访问控制）。很多用户在手机上把客户端设为「规则模式（Rule）」后仍觉得微信发图片慢、手机银行弹窗报错或支付宝跳转卡顿，正是因为仅靠域名/IP 规则还不够，部分 App 内部使用了自研私有长连接协议、HTTPDNS 直连 IP 或设备环境风控探针。

### 5.1 白名单模式（Bypass / 绕行）vs 黑名单模式（Proxy / 仅代理）

几乎所有主流安卓代理客户端（FlClash、CMFA、v2rayNG、Karing、SFA）都在设置中提供两种分应用工作模式，切勿把方向选反：

| 分应用模式名称 | 工作机制（以 VpnService 维度定义） | 适用场景 | 潜在副作用与注意事项 |
|---|---|---|---|
| 白名单绕行模式（常见称：绕行模式 / Disallowed / Bypass） | 默认**所有应用都进入代理核心**按规则分流；仅列表中勾选的 App 完全绕过 `VpnService`，直连手机物理网卡 | **最推荐绝大多数日常用户使用**，新安装的海外 App 与系统浏览器都能自动生效 | 若忘记把高敏金融 App 或网盘加入绕行名单，它们仍会经过虚拟网卡（哪怕最终走 Direct） |
| 黑名单代理模式（常见称：仅代理模式 / Allowed / Proxy） | 默认**所有应用都完全直连**物理网卡；只有列表里勾选的 App 才会进入代理核心 | 极简极客用户、省电需求极强或仅让 Chrome / Telegram / ChatGPT 走代理的场景 | 每装一个新海外应用都得手动进列表勾选一次；且漏掉系统的底层下载管理或 WebView 可能影响登录认证 |

### 5.2 推荐加入「绕行（不走代理）」清单的五大类国产应用

在推荐的「绕行模式（Bypass）」下，把以下五类应用直接移出代理虚拟网卡，既能彻底消除风控报错，又能让本地速率跑满物理宽带且明显降低客户端电量消耗：

1. **即时通讯与协同办公**：微信、企业微信、QQ、钉钉、飞书（国内版）。注意：微信内部有时需要打开境外小程序或公众号外部链接，如果你高频在微信内访问外网页面，可保留微信走规则模式；若仅追求收发消息秒传不掉线且内网办公稳定，将其加入绕行最省心。
2. **金融支付与政务服务**：支付宝、云闪付、工商/建设/招商等所有手机银行、证券交易 App、个人所得税、交管 12123、国家政务服务平台、医保电子凭证。这类应用对出口 IP 一致性与底层 VPN 标记极其敏感，绕行是最稳妥方案。
3. **国内高频音视频与网盘下载**：抖音、快手、B 站（哔哩哔哩）、爱奇艺、腾讯视频、网易云音乐、QQ 音乐、百度网盘、阿里云盘、夸克网盘。大流量并发视频和 BT/CDN 传输经过用户态虚拟网卡会导致额外 CPU 拷贝发热，直接绕行可大幅降低手机发烫与掉电。
4. **本地生活与出行打车**：高德地图、百度地图、美团、饿了么、滴滴出行、铁路 12306、携程。打车与外卖需要实时读取基站与本地精准定位 IP，走代理可能导致定位飘移或城市切换异常。
5. **系统底层推送与厂商同步服务**：部分国产 ROM 的云服务备份、系统更新服务（System Update）、应用商店。避免手机系统大版本升级包走代理核心浪费计算资源。

### 5.3 各主流客户端设置分应用代理的路径对照

- **FlClash**：打开底部或侧边栏「设置」→「VPN 设置 / 应用访问控制」→ 开启「访问控制」→ 模式切换为「白名单（仅排除勾选应用）」→ 在右上角菜单中勾选「显示系统应用」（如需排障特定系统组件），逐一勾选上述国产应用保存即可。
- **Clash Meta for Android**（CMFA）：进入「设置」→「网络」→「访问控制模式」→ 选择「仅允许已选择的应用绕过（Whitelist/Bypass）」→ 点击「访问控制应用列表」勾选绕行软件。
- **v2rayNG**：点击左上角菜单 →「设置」→ 勾选「分应用代理」→ 开启「绕行模式（Bypass mode）」→ 在应用列表中勾选微信、支付宝、银行及国内音视频软件（修改后需断开重连生效）。
- **Karing / Clash Mi / SFA**：均在「设置 → TUN / VPN → 分应用代理（Per-App Proxy）」中提供「排除（Exclude / Bypass）」与「包含（Include）」切换开关，修改后同样需要重启 VPN 开关使新路由规则重新挂载到 `VpnService`。

---

## 六、国产定制 ROM 后台保活全攻略（HyperOS / ColorOS / OriginOS / HarmonyOS）

在海外原生 Pixel（AOSP）手机上，只要开启 Android 的「始终开启 VPN」几乎就不会断连；但在国内用户保有量最高的小米、OPPO/一加、vivo/iQOO 与华为/荣耀手机上，激进的内存回收与「睡眠省电调度」经常导致手机息屏 10 到 20 分钟后代理进程被强行冻结或直接杀死，表现为你刚解锁屏幕时微信转圈、Telegram 一直显示「连接中」。

请按自己手机的系统分支，一次性完成下方对应设置：

### 6.1 小米 / 红米（HyperOS 澎湃 OS 与 MIUI）

1. **省电策略**：长按客户端图标 →「应用信息」→「省电策略」→ 选择 **无限制**（绝对不要保留「智能限制」或「后台限制」）。
2. **自启动权限**：在同一个「应用信息」页面 → 开启 **自启动**（新版 HyperOS 路径在「权限管理 → 后台自启动」）。
3. **关闭睡眠断网**：系统「设置」→「省电与电池」→ 右上角设置图标 → 检查并关闭「锁屏后清理内存」与「睡眠模式（夜间自动断网）」选项。
4. **最近任务加锁**：打开客户端并启动代理后，手势上划进入多任务卡片界面 → 长按代理客户端卡片 → 点击 **小锁图标** 进行内存锁定。
5. **常驻通知防回收**：在客户端设置里开启「显示网速/状态栏常驻通知」，并在系统通知管理中允许该应用发送常驻服务通知。

### 6.2 OPPO / 一加 / 真我（ColorOS）

1. **耗电异常优化与后台运行**：系统「设置」→「应用」→「应用管理」→ 找到代理客户端 →「耗电管理」→ 打开 **允许完全后台行为**（高版本称为「允许后台高耗电 / 不限制后台用电」），并开启 **允许自启动** 与 **允许关联启动**。
2. **电池睡眠优化**：系统「设置」→「电池」→「更多电池设置」→ 关闭「睡眠待机优化」（该功能会在夜间彻底切断后台长连接心跳包）。
3. **多任务卡片锁定**：切出最近任务列表 → 点击客户端卡片右上角三点菜单 → 选择 **锁定**。

### 6.3 vivo / iQOO（OriginOS）

1. **后台高耗电放行**：系统「设置」→「电池」→「后台耗电管理」→ 找到对应客户端 → 切换为 **允许后台高耗电**。
2. **自启动与关联启动**：打开手机自带「i 管家」→「应用管理」→「权限管理」→「自启动」→ 开启客户端开关；若使用桌面小组件或快捷开关，同时允许关联启动。
3. **任务栏下划加锁**：在多任务界面向下滑动客户端卡片（或点击右上角菜单），确认出现**锁头标识**。注意部分 OriginOS 版本会在后台内存极度紧张时忽略加锁限制，若使用 `sing-box` 或 `Mihomo` 大体积规则集，精简无用规则降低常驻内存是最有效的防杀手段。

### 6.4 华为 / 荣耀（HarmonyOS / MagicOS）

1. **应用启动管理改为手动**：系统「设置」→「应用和服务」→「应用启动管理」→ 找到代理客户端 → 关闭「自动管理」，在弹出的手动管理窗口中把 **允许自启动**、**允许关联启动**、**允许后台活动** 三个开关全部打开。
2. **忽略电池优化**：系统「设置」→「电池」→「更多电池设置」→ 开启 **休眠时始终保持网络连接**；同时在「应用 → 权限/特殊访问权限 → 电池优化」里将客户端设为 **不允许**（即不优化）。
3. **系统安全校验提醒**：部分华为/荣耀机型安装 GitHub 开源 APK 时会弹出高风险拦截提醒，若确认安装包来自前文核验表中的官方 GitHub Releases 且 SHA-256 校验一致，可在纯净模式提示中核实证书信息后按系统正常授权流程放行；对任何来历不明的网盘或微信群安装包则一律拒绝放行。

---

## 七、Android 私人 DNS（Private DNS / DoT）冲突机理与排障

从 Android 9（Pie）开始，系统内置了「私人 DNS（Private DNS）」功能，允许用户填写类似 `dns.google`、`one.one.one.one` 或 `dns.alidns.com` 的 DNS-over-TLS（DoT，基于 TCP 853 端口）服务器。然而，**私人 DNS 是导致安卓代理用户**「代理已连接却完全打不开任何网页」或「国内网站极其缓慢」的头号隐形杀手。

### 7.1 为什么私人 DNS 会和代理客户端打架

1. **解析层级越权**：正常情况下，代理客户端（如 FlClash、CMFA、v2rayNG、Karing）通过 `VpnService` 虚拟网卡拦截设备发往 `UDP/53` 的标准 DNS 查询，并在核心内部依据域名执行国内外分流（国内域名走国内 DNS，海外域名走节点或加密上游，或返回 Fake-IP）。
2. **853 端口逃逸与死锁**：当你开启 Android 系统的「私人 DNS（指定主机名）」后，系统网络栈会绕开标准的 53 端口明文查询，直接尝试向 `853` 端口发起 DoT 加密连接。结果只有两种坏情况：
   - 如果客户端把 `dns.google:853` 当作海外流量送进节点，但你在代理开启前还未拿到节点 IP 的解析结果，就会陷入「必须先连上 DoT 才能解析机场域名，但必须先解析机场域名才能连上代理」的死锁；
   - 即使勉强连通，由于所有 DNS 查询都被系统直接加密送往同一个外部 DoT 服务器，客户端根本无法在本地读取国内域名的真实就近 CDN IP，也不能正常触发 `Fake-IP` 映射机制，最终表现为国内视频缓冲极慢、海外规则无法按域名命中，或者开启 VPN 后系统状态栏直接弹出「此网络无法访问互联网」叹号。

### 7.2 正确处置与替代方案

- **日常使用最稳妥做法**：进入手机「设置」→「网络和互联网 / 连接与共享」→「私人 DNS」→ 将其设置为 **关闭**（部分高版本原生系统若在直连 Wi-Fi 时希望防运营商劫持，可设为「自动」，但只要发现代理客户端开启后网页转圈，第一步就改为「关闭」）。
- **如何在不启用系统私人 DNS 的前提下加密防劫持**：将加密 DNS 能力完全交给代理客户端核心内部接管即可。Mihomo（FlClash / CMFA / Clash Mi）与 sing-box（Karing / SFA / Hiddify）均原生支持在配置内直接填写国内 DoH（例如阿里或腾讯 DoH）作为 `direct` 直连域名解析上游，海外域名则走加密 `DoH/DoQ` 或交由远程节点解析。更深入的 DNS 泄密检验方法可参考 [DNS 泄露与劫持排错指南](/help/dns-leak-hijack/) 与 [TUN 模式与 DNS 原理百科](/wiki/tun-and-dns/)。

---

## 八、VpnService 进阶机制：始终开启 VPN、Wi-Fi 热点共享与常见报错排查

### 8.1 「始终开启 VPN」与「阻断无 VPN 连接」的适用边界

在 Android 系统设置 → VPN 列表中，点击已安装代理客户端右侧的齿轮图标，你会看到两个系统级开关：

- **始终开启 VPN**（Always-on VPN）：当系统重启或应用被异常清理后，系统会自动拉起该客户端并维持隧道状态。对于工作机或隐私合规要求较高的场景很有帮助，但前提是客户端已经稳定配置好机场订阅且完成了上一节的电池白名单设置；如果机场订阅已过期却开着始终开启 VPN，手机开机后就会持续报错。
- **阻断无 VPN 连接**（Block connections without VPN / Kill Switch）：开启后，只要代理客户端未处于运行状态，系统会强制阻断所有普通应用的互联网连接（常用于防止断线瞬间的 IP 暴露）。**普通日常用户务必慎用此开关**：一旦你需要临时关闭代理排查国内银行 App、连接机场登机认证 Wi-Fi（Captive Portal 校园网/酒店认证网页）或更新失效的机场订阅 URL，开启了阻断开关会导致全机彻底断网，必须先回系统设置里关掉它才能恢复网络。

### 8.2 未 Root 手机如何把代理分享给同一 Wi-Fi 下的电脑或电视

因为 Android 沙盒限制，普通非 Root 手机开启热点时，连接热点的设备流量直接由内核路由到移动基站网卡，不会穿过代理软件的 `VpnService`。若想临时让同一局域网下的电脑、Switch 游戏机或智能电视借用手机代理，请按以下三步操作：

1. 在手机客户端设置中开启 **允许局域网连接**（Allow LAN），记下手机当前连入同一路由器 Wi-Fi 后获得的局域网内网 IP（例如 `192.168.1.105`）以及客户端的混合/HTTP 监听端口（例如 `7890`、`7897` 或 `10809`）。
2. 确保手机和接收设备（例如笔记本电脑或 Apple TV）处于同一个 Wi-Fi 子网，且路由器未开启「AP 隔离（客户端隔离）」。
3. 在电脑或电视的当前 Wi-Fi 高级设置中，把 HTTP 代理改为 **手动**，主机名填入手机局域网 IP（如 `192.168.1.105`），端口填入客户端监听端口（如 `7890`）。使用完毕后切记在电脑/电视端把代理改回「无」，否则手机离开后设备会断网。

### 8.3 高频故障十秒定位排查表

| 异常现象描述 | 首要排查方向 | 对应解决动作 |
|---|---|---|
| 点击连接瞬间弹出「创建 VPN 失败」或无任何反应 | 是否同时开启了另一款 VPN、广告拦截工具（如 AdGuard VPN 模式）或公司 MDM VPN | Android 同一时间仅允许一个应用持有 `VpnService` 权限，彻底关闭冲突应用后重试 |
| 显示已连接且延迟测速正常，但所有网页打不开 | 系统私人 DNS（DoT）冲突、设备系统时间误差超过 90 秒、或配置 DNS 上游超时 | 关闭系统私人 DNS；开启手机网络自动校时；排查 [节点超时排错指南](/help/node-timeout/) |
| 订阅更新报错 `403` / `Timeout` / 格式不支持 | 代理已开启状态下嵌套拉取被屏蔽域名、或把 Base64 订阅误导入 Clash 客户端 | 检查订阅格式与客户端内核匹配度；参阅 [订阅更新失败排错](/help/subscription-failed/) |
| 手机锁屏 15 分钟后代理自动断开 | 国产 ROM 电池策略限制、未锁定多任务卡片或开启了夜间睡眠断网 | 逐项落实本文第六节对应 HyperOS / ColorOS / OriginOS / HarmonyOS 保活步骤 |
| 国内网页和短视频也飞速消耗机场套餐流量 | 模式误设为全局（Global）或误把国内应用全部直连规则删除 | 立刻切换回「规则模式（Rule）」，并按第五节配置分应用代理绕行清单 |

---

## 九、跨设备联动与下一步阅读建议

Android 客户端选型完成后，建议结合你手头的订阅服务类型与多设备场景继续推进配置：

- 如果你刚拿到机场订阅链接还不熟悉规则分流和覆写语法，可前往 [Clash 订阅导入新手完整教程](/clash/subscription-guide/) 与 [Clash 分流规则配置详解](/clash/routing-rules/)。
- 如果你想同时在电脑和手机间统一客户端界面，可以在 [Windows 客户端指南](/clients/windows/)、[macOS 客户端指南](/clients/macos/) 与 [Linux 客户端指南](/clients/linux/) 中挑选 FlClash、Karing 或 Clash Mi 等全平台同步方案。
- 如果家中还有无法安装代理软件的智能电视或游戏主机，则可搭配 [OpenWrt 软路由插件指南](/clients/openwrt/) 或 [多设备家庭共享方案](/scenes/multi-device-family/) 实现全屋终端无感联网。
