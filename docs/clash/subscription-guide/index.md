---
title: "Clash 订阅导入与配置新手完整教程（2026 实用版）"
h1: "Clash 订阅导入与配置新手完整教程（2026 实用版）"
breadcrumbTitle: "Clash 订阅导入与配置教程"
description: "手把手演示如何识别与保护机场订阅 URL，在 Windows/macOS Clash Verge Rev、Android FlClash、iOS Shadowrocket 与 Stash、OpenWrt OpenClash 中完成导入、设置自动更新周期、切换 Rule/Global/Direct 模式并验收 System Proxy 与 TUN 连通性。"
category: "Clash 技术专题"
evidenceBadge: "跨平台实操指南"
sourceNote: "客户端知识库 V2.0 + 协议技术文档 + 多端配置工程实务"
schemaType: "TechArticle"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "导入 Clash 订阅后，为什么建议每 12 到 24 小时自动更新一次，而不是每 5 分钟更新？"
    a: "机场节点 IP 与端口变动通常以天或周为单位，将自动更新间隔设为 720 到 1440 分钟（12 到 24 小时），既能及时同步运维调整后的新节点，又不会因高频轮询触发机场订阅接口的 WAF 风控限流或 HTTP 429 封禁。"
  - q: "为什么把订阅链接复制进 Clash Verge Rev 后提示解析失败或节点数为 0？"
    a: "常见原因有四类：一是在未代理环境下请求被阻断的订阅域名；二是复制链接时末尾夹带了中文提示语、空格或换行符；三是机场返回的是 Base64 节点串而非 Clash YAML，需要确认订阅参数中的 flag=clash 或客户端适配；四是本地运行着已归档的原版 Clash 核心，无法识别 VLESS 或 Hysteria 2 字段。"
  - q: "日常上网应该使用 Rule（规则模式）、Global（全局模式）还是 Direct（直连模式）？"
    a: "绝大多数日常办公与浏览场景应当长期锁定在 Rule 规则模式。规则模式会让国内网站、网银、微信、支付宝和局域网直连本地宽带，仅代理海外域名；Global 仅用于几秒钟的排错隔离，长期开启会拖慢国内服务并消耗套餐流量；Direct 则相当于暂停代理转发。"
  - q: "开启 Clash Verge Rev 的系统代理（System Proxy）后，为什么终端 curl 或部分桌面软件仍然连不上？"
    a: "系统代理仅在操作系统层面设置 HTTP 与 SOCKS5 代理变量，依赖软件主动读取。浏览器通常遵循系统代理，但命令行终端、Git、Docker、部分游戏启动器和 Windows UWP 应用往往忽略该设置，需要开启 TUN 虚拟网卡模式或在终端单独配置代理环境变量。"
  - q: "Android 手机端使用 FlClash 或 Clash Meta for Android 时，为什么息屏十几分钟后就断网？"
    a: "国产定制 Android 系统（如 MIUI/HyperOS、ColorOS、OriginOS）默认的省电策略会在后台限制网络或回收 VPN 服务进程。需要在系统设置中将客户端电池策略设为无限制、允许后台高耗电并在多任务界面锁定卡片，同时合理配置分应用代理白名单。"
  - q: "iOS 端的 Shadowrocket 和 Stash 都能用 Clash 订阅链接吗？"
    a: "Stash 原生面向 Clash YAML 生态设计，可直接下载解析 Clash 配置文件、策略组与覆写规则；Shadowrocket 主要面向通用节点订阅与自有规则格式，虽然部分版本也能读取特定 YAML 结构，但若机场同时提供通用节点订阅与 Clash 订阅，建议在 Stash 导入 Clash 配置、在 Shadowrocket 导入通用订阅或由机场页面一键匹配。"
  - q: "OpenWrt 路由器里的 OpenClash 导入订阅后显示内核运行中，但局域网设备打不开网页怎么办？"
    a: "路由器透明代理涉及防火墙规则与 DNS 接管，常见卡点包括路由器系统时间未通过 NTP 同步、未选择支持新协议的 Meta（Mihomo）内核、dnsmasq 上游端口与 OpenClash 监听冲突，或设备缓存了旧的本地 DNS 记录。应先查看 OpenClash 运行日志定位拦截阶段。"
  - q: "怎么安全地把 Clash 订阅链接从手机发到电脑，避免账号流量被别人盗刷？"
    a: "订阅链接中的 token 等价于你的明文账户密码。切勿使用来路不明的公网在线短链或第三方公网订阅转换网站中转链接，也不要发到公共群聊。应使用端到端加密备忘录、局域网安全传输或本地终端直接发送，并定期在机场面板重置订阅密钥。"
  - q: "导入订阅后显示的剩余流量和到期时间是从哪里来的？"
    a: "正规机场的订阅接口在返回 YAML 文本的同时，会在 HTTP 响应头中附带 Subscription-Userinfo 字段，记录 upload、download、total 与 expire 时间戳。支持该规范的客户端（如 Clash Verge Rev、FlClash、Stash、Shadowrocket）会自动解析并在订阅卡片上可视化展示。"
relatedLinks:
  - label: "返回 Clash 梯子完全指南"
    href: "/clash/"
  - label: "Clash 内核演进：Mihomo 与 sing-box"
    href: "/clash/mihomo-core/"
  - label: "Clash 分流规则与 AI 策略组配置"
    href: "/clash/routing-rules/"
  - label: "兼容 Clash 订阅的机场品牌汇总"
    href: "/clash/compatible-airports/"
  - label: "订阅转换与私密链接安全边界"
    href: "/clash/subconverter-safety/"
  - label: "订阅导入失败排错手册"
    href: "/help/subscription-failed/"
  - label: "TUN 模式与 DNS 原理百科"
    href: "/wiki/tun-and-dns/"
---

# Clash 订阅导入与配置新手完整教程（2026 实用版）

## 一、核心概念先行：订阅 URL 到底包含什么，导入前必须对齐的三件事

对于初次接触代理客户端的用户而言，最常见的困惑并不是“按钮在哪里”，而是“为什么我把链接粘贴进去却报错”以及“为什么电脑端能用、终端命令却依然超时”。在正式打开软件点击导入之前，先把 **订阅链接的解剖结构** 与 **配置生效的三大前提** 梳理清楚，后续在 Windows、macOS、Android、iOS 乃至 OpenWrt 路由器上的每一步操作都会变得高度确定。

### 1.1 一条标准 Clash 订阅 URL 的解剖结构

机场面板里提供给你的“一键复制 Clash 订阅链接”，本质上是一个返回纯文本 YAML 配置文件的 HTTPS 接口地址。一条典型的订阅 URL 通常由四个部分构成：

```text
https://sub.example-airport.com/api/v1/client/subscribe?token=9f3a8c21d4e7b60512a4c8e9&flag=clash
└──────────┬──────────────────┘ └──────────┬──────────┘ └──────────────┬───────────────┘ └────┬────┘
     1. 订阅拉取域名               2. 接口路径              3. 个人鉴权令牌 (Token)       4. 格式标识
```

1. **订阅拉取域名**：负责响应客户端的配置请求。出于可用性考虑，主流机场往往会准备主站域名与若干专用的订阅分发域名；如果当前本地网络阻断了主站域名，不挂代理直接拉取就会出现超时或连接重置。
2. **接口路径与格式标识**：部分机场面板通过查询参数区分客户端格式，例如 `?flag=clash`、`?target=clash` 或 `?types=all`；另一些机场面板则不依赖查询参数，而是通过客户端发出的 HTTP 请求头 `User-Agent`（例如 `clash-verge/v2.0`、`mihomo/1.18`、`FlClash`、`Stash`）来自动判断应该下发 Clash YAML、Base64 节点列表还是 sing-box JSON。
3. **个人鉴权令牌**（Token）：链接中最核心的秘密凭据。任何拿到这条完整 URL 的人或服务器，都能直接拉取你的全部节点参数并消耗你的账户流量。因此，订阅 URL 绝对不能发到公开群组、不能在未打码的截图中完整露出，也不要随意贴进陌生的公网“免费在线订阅转换”网站——更完整的威胁模型与本机安全转换方法可查阅 [订阅转换原理与私密链接安全手册](/clash/subconverter-safety/)。
4. **HTTP 响应头 `Subscription-Userinfo`**：当客户端成功请求上述 URL 后，机场后端除了在响应体中返回 YAML 配置外，还会在 HTTP Header 中附带一条元数据：

```http
HTTP/1.1 200 OK
Content-Type: text/yaml; charset=utf-8
Subscription-Userinfo: upload=1073741824; download=21474836480; total=214748364800; expire=1798761600
Profile-Update-Interval: 24
```

现代客户端正是通过解析 `Subscription-Userinfo` 中的字节数和 Unix 时间戳，在订阅卡片上直接算出“已用 21 GB / 总量 200 GB”以及“套餐到期日期”；`Profile-Update-Interval` 则用于向客户端建议默认的自动更新小时数。

### 1.2 导入之前必须先对齐的三项底层条件

| 核对维度 | 合格标准 | 不符合时的典型故障现象 |
|---|---|---|
| 客户端与内核版本 | 桌面与路由端采用基于 Mihomo（原 Clash Meta）内核的现代客户端；已归档的原版 Clash 必须淘汰 | 导入包含 VLESS、REALITY、Hysteria 2 或 AnyTLS 节点的订阅时直接报错或节点列表为空 |
| 机场订阅开放策略 | 明确核对所购机场及具体套餐是否下发第三方 Clash/Mihomo 订阅，而非仅限自研专属客户端 | 在用户中心只能下载专属客户端安装包，根本找不到标准 Clash 订阅 URL |
| 本机系统时间与旧代理清理 | 系统时钟误差控制在 60 秒以内，且系统环境变量与旧版代理软件未残留失效端口 | 所有节点延迟显示正常或全部超时，日志高频出现 TLS 握手失败或证书验证错误 |

如果你尚未确认自己选购的服务是否开放标准 Clash 订阅，可以先对照 [兼容 Clash 订阅的机场品牌汇总](/clash/compatible-airports/) 进行核对。在站内收录的 34 家品牌中，主推品牌 [光速云](/brands/guangsuyun/) 明确同时提供自研客户端与 Clash、Shadowrocket 等第三方客户端订阅，而部分主打纯专属端的品牌则不开放通用订阅接口。

---

## 二、订阅链接格式辨析与下载安全红线

很多新手在导入环节“明明复制了链接却提示格式错误”，根本原因在于混淆了不同代理生态下发的订阅内容格式。下面这张对照表可以帮助你在 10 秒内识别自己手里拿到的是哪种配置，以及该交给哪款客户端处理。

### 2.1 四类常见订阅返回值与客户端匹配矩阵

| 订阅内容特征 | 格式归属 | 直接兼容的典型客户端 | 导入到错误客户端时的报错特征 |
|---|---|---|---|
| 明文以 `port:`、`mixed-port:`、`proxies:`、`proxy-groups:`、`rules:` 开头的缩进文本 | Clash YAML / Mihomo 配置 | [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)、[Clash Nyanpasu](/clients/clash-nyanpasu/)、[Clash Party](/clients/clash-party/)、[Clash Mi](/clients/clash-mi/)、[Clash Meta for Android](/clients/clash-meta-for-android/)、[Stash](/clients/stash/)、[OpenClash](/clients/openclash/)、[Nikki](/clients/nikki/) | 若导入只支持原生 JSON 的早期工具会报 JSON 解析异常 |
| 一长串无空格的字母数字字符串，Base64 解码后是按行排列的 `vless://`、`trojan://`、`ss://`、`hysteria2://` | 通用节点 URI / Base64 订阅 | [v2rayN](/clients/v2rayn/)、[v2rayNG](/clients/v2rayng/)、[Shadowrocket](/clients/shadowrocket/)、[Hiddify](/clients/hiddify/)、[Karing](/clients/karing/) | 直接当作 Clash YAML 导入会提示 `yaml: unmarshal errors: cannot unmarshal !!str into map` |
| 花括号 `{` 开头，包含 `inbounds`、`outbounds`、`route`、`dns` 等 JSON 对象字段 | sing-box JSON 配置 | [SFA](/clients/sing-box-android/)、[SFI](/clients/sing-box-ios/)、[SFM](/clients/sing-box-macos/)、[Karing](/clients/karing/)、[HomeProxy](/clients/homeproxy/) | 导入 Clash 系客户端会报配置文件缺少 `proxies` 或 `proxy-providers` 字段 |
| JSON 数组形式的 Shadowsocks 节点集合（SIP008 标准） | SIP008 订阅 | 部分通用客户端与支持插件的桌面端 | 无法包含 Clash 策略组与复杂域名规则集 |

### 2.2 核对官方下载入口，避开仿冒“中文官网”陷阱

原版 Clash 相关仓库在 2023 年底归档后，中文搜索引擎结果中充斥着大量以“Clash 官网”“Clash for Windows 中文版”命名的第三方引流站点。这些站点分发的老旧安装包不仅无法解析现代协议，部分甚至被植入了剪贴板劫持木马或信息窃取程序。

请务必仅从各项目经过核验的官方发布页或正版应用商店获取安装包：

| 适用平台 | 推荐客户端 | 官方唯一核验入口（来自站内客户端库） | 安装前核验重点 |
|---|---|---|---|
| Windows / macOS / Linux | [Clash Verge Rev](/clients/clash-verge-rev/) | [GitHub 官方仓库](https://github.com/clash-verge-rev/clash-verge-rev) | 核对 Release 页面发布者为 `clash-verge-rev`，Windows 优先选带 `setup.exe` 的安装版，macOS 区分 Apple Silicon (`aarch64`) 与 Intel (`x64`) |
| Windows / Android / macOS / Linux | [FlClash](/clients/flclash/) | [GitHub 官方仓库](https://github.com/concord-net/FlClash) | 原仓库 `chen08209/FlClash` 已跳转迁移至 `concord-net/FlClash`，切勿从陌生网盘下载旧版或魔改包 |
| Android | [Clash Meta for Android](/clients/clash-meta-for-android/) | [GitHub 官方仓库](https://github.com/MetaCubeX/ClashMetaForAndroid) | 核对官方应用包名为 `com.github.metacubex.clash.meta`，切勿与早已停更的旧版 Clash for Android 混同 |
| iOS / iPadOS | [Shadowrocket](/clients/shadowrocket/) | [App Store 产品页](https://apps.apple.com/us/app/shadowrocket/id932747118) | 核对 App ID 为 `id932747118` 与开发者名称，警惕低价山寨同名应用 |
| iOS / iPadOS | [Stash](/clients/stash/) | [App Store 产品页](https://apps.apple.com/us/app/stash-rule-based-proxy/id1596063349) | 核对 App ID 为 `id1596063349`，确认为正版付费规则代理工具 |
| OpenWrt 路由器 | [OpenClash](/clients/openclash/) | [GitHub 官方仓库](https://github.com/vernesong/OpenClash) | 根据路由器 CPU 架构（如 `aarch64_cortex-a53`、`x86_64`）与防火墙版本安装 `luci-app-openclash` 及对应依赖 |

> [!WARNING]
> **高风险提醒**：如果你在旧博客中看到推荐 Android 端安装 [NekoBox for Android](/clients/nekobox-android/)，请注意该原项目仓库已于 2026-11-21 归档停止维护，且过往资料明确记录其同名 Google Play 商店版本曾被第三方控制。Android 新用户请直接选用仍在活跃维护的 [FlClash](/clients/flclash/) 或 [Clash Meta for Android](/clients/clash-meta-for-android/)。

---

## 三、Windows 与 macOS 实战：Clash Verge Rev 从安装到首连

[Clash Verge Rev](/clients/clash-verge-rev/) 是目前 Windows、macOS 与 Linux 桌面平台最主流的开源 Mihomo 图形客户端。它内置了系统代理管理、TUN 服务模式安装向导、订阅定时更新、以及面向进阶用户的 Merge 与 JavaScript 全局覆写功能。

### 3.1 第一步：安装与系统安全拦截放行

1. **Windows 10 / Windows 11**：从官方 Release 下载对应架构的安装包（绝大多数现代笔记本与台式机选择 `x64-setup.exe`，高通骁龙笔记本选择 `arm64-setup.exe`）。安装过程中若遇到 Windows SmartScreen 蓝色提示，点击“更多信息 → 仍要运行”（前提是你已核对发布源为官方 GitHub 仓库）。建议不要安装在需要特殊权限的受保护系统子目录中，或者在安装时选择面向当前用户。
2. **macOS**（Apple Silicon M1/M2/M3/M4 与 Intel）：在 Mac 桌面点击左上角苹果图标“关于本机”，确认芯片类型。Apple Silicon 芯片下载 `aarch64.dmg`，Intel 芯片下载 `x64.dmg`。将图标拖入 Applications 文件夹后，首次打开若提示“无法验证开发者”，前往“系统设置 → 隐私与安全性”，在底部点击“仍要打开”并输入开机密码即可放行。

### 3.2 第二步：核对内置 Mihomo 内核版本

打开 Clash Verge Rev 后，先不要急着导入订阅，点击左侧栏的 **设置**，向下滚动找到 **Clash 内核**（Clash Core）选项：

1. 确认当前选中的是 **Mihomo**（或标注为 Mihomo Alpha / Release 的现代内核），而不是陈旧内核。
2. 若版本明显偏旧，可点击旁边的检查更新或齿轮图标拉取随软件适配的最新版 Mihomo 二进制文件。只有运行现代 Mihomo 内核，后续导入的 VLESS、REALITY、Hysteria 2 甚至部分专线试点的 AnyTLS 节点才能被完整识别。

### 3.3 第三步：导入机场订阅并设置合理的自动更新间隔

1. 登录你的机场用户中心，找到“一键导入 Clash”或“复制 Clash 订阅链接”。注意不要直接点击网页上可能失效的 `clash://` 唤醒按钮后再也不检查，最稳妥的方法是 **复制纯文本 HTTPS 订阅链接**。
2. 切回 Clash Verge Rev，点击左侧 **订阅**（Profiles） 页面。
3. 在顶部的输入框中粘贴刚才复制的订阅 URL，点击右侧 **导入**（Import） 按钮。
4. 若接口请求成功，下方会出现一张新的订阅卡片，显示订阅名称、总流量、已用流量、到期时间以及更新时间戳。**务必用鼠标左键点击选中这张订阅卡片**，让其边框高亮激活，否则软件运行的仍是默认的空白配置文件。
5. 点击该订阅卡片右上角的菜单（或右键选择 **编辑信息**），设置 **更新间隔**（Update Interval）：
   - **推荐值**：`720` 分钟（12 小时）或 `1440` 分钟（24 小时）。
   - **避坑提醒**：千万不要把自动更新间隔改成 `1` 分钟或 `5` 分钟。每次订阅拉取都会向机场服务器发起一次完整配置生成与鉴权查询，超高频轮询不仅毫无必要，还会直接触发机场防刷机制导致你的 IP 或订阅 Token 被临时封禁（HTTP 429）。

### 3.4 第四步：选择节点、理解测速与启动代理开关

1. 点击左侧 **代理**（Proxies） 页面，确认页面最上方模式切换栏处于 **规则**（Rule） 状态。
2. 在机场下发的策略组中（通常名为 `节点选择`、`PROXY` 或 `🚀 手动切换`），如果机场预设了 `自动选择`（`url-test` 类型），它会定期对组内节点发起轻量延迟探测并选中低延迟节点；你也可以展开组别，手动点击一个香港、新加坡或日本节点。
3. 点击分组右侧的闪电或信号图标即可触发一次连通性测速。这里需要注意一个核心原理：测速显示的 `120 ms` 之类数字是 **HTTP/HTTPS URL-Test 首包往返延迟**，它能证明当前节点握手是通的，但并不代表晚高峰下载视频不卡顿；实际吞吐能力仍取决于跨境链路质量与本地带宽。
4. 点击左侧 **设置**（Settings），打开 **系统代理**（System Proxy） 开关。此时 Windows 任务栏右下角或 macOS 顶部菜单栏的 Clash Verge Rev 图标会变成激活状态。
5. 如果你是开发者，需要让终端（PowerShell、macOS Terminal、iTerm2）、`git clone`、`npm`、`pip`、Docker 或未遵循系统代理的桌面游戏全部自动走分流，则需要进一步开启 **TUN 模式**（虚拟网卡模式）：在设置页面先点击 **服务模式**（Service Mode） 旁边的安装盾牌图标授予系统服务权限，随后再打开 **TUN 模式** 开关。关于系统代理与 TUN 的底层差异及取舍，我们在本文第八节给出完整验证方案。

> [!TIP]
> **给桌面端多软件用户的补充说明**：除了 [Clash Verge Rev](/clients/clash-verge-rev/)，Windows、macOS 与 Linux 用户也可以考察同样基于 Mihomo 生态的 [FlClash](/clients/flclash/)（界面更接近 Material 风格且与 Android 端保持一致）、[Clash Nyanpasu](/clients/clash-nyanpasu/)（强化了配置链管理）以及由原 Mihomo Party 更名而来的 [Clash Party](/clients/clash-party/)。只要认准官方 GitHub 仓库下载，它们的订阅 URL 导入逻辑与 YAML 配置文件几乎完全相通。

---

## 四、Android 端实战：FlClash 与 Clash Meta for Android 配置流程

在 Android 生态中，原版 Clash for Android 已经停止维护。2026 年推荐的两款主力 Clash 系客户端分别是跨平台界面统一的 [FlClash](/clients/flclash/) 与经典的开源规则隧道客户端 [Clash Meta for Android](/clients/clash-meta-for-android/)（简称 CMFA）。以下以 FlClash 为主线演示完整上线步骤，并补充 CMFA 的对应关键设置。

### 4.1 FlClash 端从安装到联网的六步实操

1. **校验发布源并安装 APK**：前往 [FlClash GitHub 官方仓库](https://github.com/concord-net/FlClash) 的 Releases 页面。普通现代手机下载 `arm64-v8a` 架构的 APK（极少数老旧 32 位手机才用 `armeabi-v7a`，避免盲下体积庞大的通用包）。若不确定原仓库地址是否变化，请记住历史仓库 `chen08209/FlClash` 已跳转至 `concord-net/FlClash`，以当前官方组织仓库及安装包签名一致为准。
2. **导入订阅配置**：打开 FlClash，进入底部或侧边的 **配置**（Profiles） 选项卡，点击右下角 `+` 号。你有两种导入方式：
   - **URL 导入**：选择“通过 URL 导入”，粘贴机场复制的 Clash 订阅链接，填写名称并将自动更新间隔设为 12 或 24 小时。
   - **二维码扫描**：直接在电脑浏览器打开机场面板的订阅二维码，用 FlClash 扫码导入，省去在手机和电脑之间通过社交软件传链接的风险。
3. **激活配置与检查节点**：等待提示导入成功后，点击选中该配置文件，切换到 **代理**（Proxies） 界面，确认模式为 **规则**（Rule），在策略组中对常用节点做一次测速，确保至少有一批节点返回有效毫秒数而非 `Timeout`。
4. **授予 Android VPN 权限**：回到仪表盘主界面，点击右下角启动按钮。Android 系统会弹出“网络连接请求（VpnService）”，点击 **确定** 允许建立本地虚拟网卡隧道。请注意：Android 端并不存在像桌面端那样的全局“系统代理开关”，所有 Clash 客户端在手机上均通过系统内置的 `VpnService`（实质上就是移动端的 TUN 虚拟网卡机制）接管应用流量。
5. **配置分应用代理**（强烈推荐）：进入 FlClash 的 **访问控制**（Access Control） 或 **应用过滤** 设置，有两种常用策略：
   - **黑名单模式**（绕过特定国产应用）：勾选国内网银 App、12306、数字人民币、部分政务服务应用以及对低延迟本地路由有强需求的国内大型手游，使它们的流量完全不经过虚拟网卡，彻底杜绝风控弹窗或支付风控拦截。
   - **白名单模式**（仅代理指定应用）：如果你的手机上只安装了少量需要出海的软件（如浏览器、ChatGPT、Claude、Telegram、YouTube、X），直接开启白名单并仅勾选这些应用，最省电也最稳定。
6. **锁定后台防止系统杀进程**：这是 Android 新手踩坑率最高的一环。由于 `VpnService` 依赖客户端进程常驻内存，小米澎湃 OS（HyperOS）、OPPO ColorOS、vivo OriginOS 和荣耀 MagicOS 默认会在锁屏后冻结后台应用：
   - 长按桌面 FlClash 图标 → 应用信息 → **省电策略 / 耗电管理** → 设为 **无限制**（允许后台高耗电与自启动）。
   - 打开手机多任务切换视图，下滑或点击菜单 **锁定** FlClash 卡片，避免误点“一键清理内存”时把隧道断开。

### 4.2 Clash Meta for Android（CMFA）要点对照

如果你习惯使用轻量原生的 [Clash Meta for Android](/clients/clash-meta-for-android/)，导入路径为：**配置 → 右上角 + → 从 URL 导入**。输入名称与订阅链接，建议将“自动更新（分钟）”设为 `1440`，点击右上角保存图标等待下载完成，再在配置列表点击勾选它，回到首页点击“已停止 · 点此启动”即可。在 CMFA 的 **设置 → 网络 → 访问控制模式** 中同样支持高度精细的黑白名单包名过滤，非常适合配合企业内网隔离或备用机常驻运行。

---

## 五、iOS 与 iPadOS 实战：Shadowrocket 与 Stash 订阅导入与差异

在苹果 iOS / iPadOS 生态中，受限于 App Store 中国大陆区政策与系统沙盒规则，代理工具无法在中国区商店直接搜索下载，且苹果对 Network Extension（网络扩展）进程施加了严格的 **约 50 MB 运行内存上限**。这两条系统铁律决定了 iOS 端的装机逻辑与桌面端截然不同。

### 5.1 准备环境：Apple ID 安全边界

下载正版 [Shadowrocket](/clients/shadowrocket/)（俗称小火箭）或 [Stash](/clients/stash/)，必须使用 **非中国大陆地区的 Apple ID**（如美区、港区或台区账号）在 App Store 登录下载。

> [!CAUTION]
> **切勿在手机“设置 → iCloud”中登录来路不明的第三方共享 Apple ID**！一旦在 iCloud 层面登录他人账号，对方不仅可能读取同步的相册和备忘录，甚至可以通过“查找我的 iPhone”远程锁定你的整台设备。正确做法是：**仅在 App Store 应用商店右上角头像内退出并登录外区账号下载软件**，下载完成后立即切回自己的常用账号。有条件的用户应自行注册外区 Apple ID 并使用礼品卡购买正版软件。

### 5.2 Stash：iOS 端原汁原味的 Clash YAML 客户端

如果你希望在 iPhone / iPad 上直接沿用和桌面端完全一致的 Clash YAML 配置体系、策略组结构与覆写逻辑，[Stash](/clients/stash/)（[App Store 产品页](https://apps.apple.com/us/app/stash-rule-based-proxy/id1596063349)）是最对口的选择之一（此外跨五平台的 [Clash Mi](/clients/clash-mi/) 以及已更新支持 Mihomo 兼容的 [Potatso](/clients/potatso/) 也可作为备选参考）。

Stash 的标准导入与配置步骤如下：

1. **导入 Clash 配置文件**：复制机场提供的 Clash 订阅链接后，打开 Stash，在首页点击当前配置文件栏，选择 **下载配置**（Download Profile） 或通过链接导入，粘贴 URL 并保存。
2. **开启核心运行参数**：
   - 将出站模式保持在 **规则**（Rule）。
   - 如需定期更新节点，在配置详情中启用自动更新并设为每日或手动触发。
   - 建议开启 **按需连接**（Connect On Demand） 或设置 Wi-Fi / 蜂窝切换规则，确保断网重连后 VPN 隧道自动恢复。
3. **规避 iOS 50 MB 内存爆仓红线**：由于 iOS 系统会强制杀掉内存占用过高的 Network Extension 进程，请绝对不要在 Stash 中一次性订阅十几万行的明文大规则集或全量未筛选规则列表；保持机场下发的精简规则或使用高效规则集，遇到频繁自动断连时优先检查是否附加了过大的广告拦截覆写列表。

### 5.3 Shadowrocket（小火箭）：通用节点订阅与规则分流实操

[Shadowrocket](/clients/shadowrocket/)（[App Store 产品页](https://apps.apple.com/us/app/shadowrocket/id932747118)）是 iOS 端普及率最高的轻量规则代理客户端。需要注意的是：Shadowrocket 本身不是严格意义上的 Clash YAML 内核软件，它更擅长直接消费机场的通用订阅（Base64 节点列表）以及专属 `.conf` 规则模块；不过在多数机场面板中，你可以直接点击“一键导入 Shadowrocket”，或者复制通用订阅地址手动添加。

Shadowrocket 的标准配置步骤：

1. **手动添加订阅**：打开 Shadowrocket，点击首页右上角的 `+` 号 → **类型**（Type） 选择 **Subscribe** → 在 **URL** 栏粘贴机场提供的订阅链接，在 **备注**（Remark） 填入机场名称 → 点击右上角 **完成**。软件会自动拉取节点列表，并将总流量和到期时间显示在订阅分组标题下。
2. **设置全局路由模式**：回到首页，找到 **全局路由**（Global Routing） 一栏，从默认的“配置（Config）”或“代理（Proxy）”确认切换为 **配置**（Config）。请注意：在 Shadowrocket 里，“配置（Config）”才对应 Clash 里的“规则模式（Rule）”，而“代理（Proxy）”对应的是 **全局模式**（Global）！无数小火箭用户抱怨打开梯子后国内 App 变慢且流量飞快消耗，就是因为忘记把全局路由从“代理”切回“配置”。
3. **开启自动后台更新与测试延迟**：进入底部 **设置 → 订阅**，打开 **打开时更新** 与 **自动后台更新**，避免每次更换节点都要手动左滑更新。回到首页点击 **连通性测试**，即可查看各节点延迟并切换。

---

## 六、OpenWrt 路由器端实战：OpenClash 订阅导入与透明代理要点

将代理运行在 OpenWrt 软路由或高性能硬路由上，可以让家中的 Apple TV、PlayStation / Switch 游戏机、智能电视以及无需安装客户端的局域网设备直接享受分流保护。OpenWrt 生态中最经典的 Clash 客户端是 [OpenClash](/clients/openclash/)（[GitHub 官方仓库](https://github.com/vernesong/OpenClash)）；如果你使用的是 OpenWrt 24.10 及以上版本且基于 `firewall4` (`nftables`)，也可以对比考察更为轻量的原生 Mihomo 插件 [Nikki](/clients/nikki/)（[GitHub 官方仓库](https://github.com/nikkinikki-org/OpenWrt-nikki)）。

### 6.1 部署 OpenClash 前的三项硬件与固件前置核查

1. **CPU 架构与剩余空间**：OpenClash 加上 Mihomo 内核与 GeoIP / GeoSite 数据库，往往需要占用 30 MB 到 60 MB 以上的存储空间与至少 128 MB 到 256 MB 的可用内存。16 MB Flash 的老旧家用硬路由通常无法直接塞入完整环境，更推荐 x86_64 软路由或 ARM64 高配路由器（如 R4S / R5S / 红米 AX6000 等大内存机型）。
2. **防火墙与 `dnsmasq` 依赖**：OpenWrt 22.03 及以后版本默认从 `iptables` 转向 `nftables`（`firewall4`），安装 OpenClash 时必须确保底层固件包含了 `dnsmasq-full`、`curl`、`ca-bundle`、`ruby`、`ruby-yaml` 及相应的 `kmod-nft-tproxy` 或 `iptables` 兼容包，切勿在未核查依赖的情况下强行安装旧包。
3. **确认 NTP 系统时钟**：路由器往往没有主板纽扣电池，断电重启后时间可能重置到几年前。一旦路由器时钟与真实世界时间偏差较大，所有基于 TLS / REALITY 的现代代理协议以及 HTTPS 订阅拉取都会全部握手失败。务必在 **系统 → 系统 → 时间同步** 中确认 NTP 已成功校准。

### 6.2 OpenClash 订阅导入与透明代理关键配置

1. **切换 Meta（Mihomo）内核**：进入 OpenWrt LuCI 管理后台 → **服务 → OpenClash → 全局设置 → 版本更新**。点击检查并下载安装 **Clash Meta（Mihomo）内核**。如果当前路由器尚未联网翻墙，在直连环境下可通过 GitHub 镜像加速选项或手动上传与路由器 CPU 架构匹配的 Mihomo 二进制文件到 `/etc/openclash/core/clash_meta`。
2. **添加订阅链接**：进入 **OpenClash → 配置订阅 → 添加**：
   - **配置文件名**：填写可读英文或拼音标识（如 `airport_main`）。
   - **订阅地址**：粘贴机场提供的 Clash YAML 订阅 URL。
   - **在线订阅转换**：如果机场本身提供的就是标准 Clash / Mihomo 订阅，**保持关闭**（不要勾选）；只有在拿到纯 Base64 节点串且无法自建转换时才按需评估，切忌随意填入未知的公网转换后端地址。
   - **自动更新**：开启定时更新，推荐设置为 **每周一到两次或每天凌晨低峰期**（如每天 04:00） 自动同步一次。
3. **核心运行模式选择**：回到 **运行状态 / 插件设置 → 模式设置**：
   - 推荐优先使用 **Fake-IP（增强）模式**：DNS 解析延迟最低、对本地域名污染防御最好，且能与 `sniffer` 配合精确识别流量目标。
   - 仅当局域网中存在对 `198.18.0.0/16` 假 IP 段极度敏感的特殊物联网设备、NAS 端口回流或部分企业 VPN 客户端时，才考虑切换为 **Redir-Host（兼容）模式**。
4. **国内直连与内存优化**：在 **DNS 设置** 与 **规则设置** 中启用 **绕过中国大陆 IP**（使用 `GEOIP,CN` 绕过），并开启 **Geodata 省内存模式**（对应内核 `geodata-loader: memconservative`），防止路由器内存随在线时间推移发生 OOM（内存溢出）重启。
5. **保存配置并应用**：返回 **运行状态** 页面点击 **启动 OpenClash**，观察顶部绿色状态栏确认“运行中”以及内核版本显示为 Meta/Mihomo，最后点击 **打开控制面板**（Yacd 或 MetaCubeXD） 确认节点列表和测速结果正常。

---

## 七、Rule、Global 与 Direct 三大出站模式工程对比与切换准则

几乎每一款 Clash 客户端在最显眼的位置都放置了 **规则**（Rule）、**全局**（Global）与 **直连**（Direct）三个切换标签。表面上它们只是三个按钮，底层却代表了 Mihomo 内核完全不同的路由决策路径：

| 对比维度 | 规则模式（Rule） | 全局模式（Global） | 直连模式（Direct） |
|---|---|---|---|
| 内核执行逻辑 | 遍历 `rules:` 规则表，从上往下匹配域名、IP、进程与规则集，决定走哪个策略组或 `DIRECT` | 跳过用户自定义的大部分分流规则，直接将所有流量交由内置的 `GLOBAL` 策略组处理 | 跳过代理节点转发，所有请求均视为 `DIRECT` 由本地网络直接发出（仅保留入站接收与基础 DNS 记录） |
| 国内网站与银行访问 | 命中 `GEOSITE,cn` 与 `GEOIP,CN` 后走直连，速度最快且保留国内真实 IP，不触发风控 | 若 `GLOBAL` 选中的是境外节点，所有淘宝、微信、支付宝、网银与国内视频全部绕道境外再回国，极慢且易被异地风控拦截 | 全走本地宽带直连 |
| 机场套餐流量消耗 | 极省流量，仅海外流量计费 | 国内高清视频、系统更新、网盘同步全部走境外节点，套餐流量可能数小时耗尽 | 不消耗任何机场流量 |
| 日常推荐度 | **长期唯一主力推荐** | 仅用于排错隔离（如测试某个冷门国外网站打不开究竟是规则漏配还是节点问题） | 临时暂停代理但希望保留客户端监听观察连接日志时使用 |

### 7.1 为什么切到 Global 模式前要先看一眼 `GLOBAL` 策略组选了谁？

这是一个极其隐蔽但常见的认知盲区：在 Mihomo 内核的规范中，切换到 **全局**（Global） 模式并不等于“自动选中一个能用的代理节点”，而是把全部流量转发给那个系统保留的 `GLOBAL` 分组。如果该分组默认停留在 `DIRECT` 上，你在全局模式下反而什么海外网站都打不开；如果它默认停留在 `REJECT` 上，整台机器会直接断网！因此，每当你出于排错目的临时切到 `Global` 时，第一动作必须是在代理列表里展开 `GLOBAL` 分组，确认你手动选定了某一个延迟正常的海外节点，测试完毕后立刻切回 `Rule`。

### 7.2 为什么绝不能在日常使用中长期挂着 Global 模式？

除了上面提到的绕路降速与白白浪费机场月度流量之外，长期开 `Global` 还会破坏国内生态服务的正常运行：许多国内音乐、视频与直播平台检测到你的出口 IP 位于香港、日本或美国时，会直接弹出“因版权限制，您所在的地区无法观看”提示；而国内银行、社保、税务及部分企业办公系统一旦检测到登录 IP 短时间内在国内宽带与海外机房之间跳变，会直接触发账号保护锁定或强制人脸验证。

---

## 八、System Proxy 与 TUN 模式对比及四步连通性验收实操

配置好订阅、打开了规则模式，为什么有时候“浏览器能上 Google，终端里的 `git` 或 `curl` 却报 `Connection timed out`”？这涉及桌面客户端接管流量的两种核心机制：**系统代理**（System Proxy） 与 **TUN 虚拟网卡模式**（TUN Mode）。

### 8.1 System Proxy 与 TUN 模式工程机制对比

| 比较维度 | 系统代理（System Proxy） | TUN 虚拟网卡模式（TUN Mode） |
|---|---|---|
| 工作网络层级 | 应用层（L7），客户端在本地监听 `127.0.0.1:7897`（混合 HTTP/SOCKS5 端口），并向操作系统写入代理地址 | 网络层与传输层（L3/L4），通过 Wintun / utun / tun0 驱动创建虚拟网卡并接管系统默认路由表 |
| 流量覆盖范围 | 仅覆盖主动读取系统代理设置的软件（Chrome、Edge、Firefox、部分桌面客户端） | **全机全协议覆盖**：包括终端 CLI、Git、Python/Node 包管理器、WSL2、游戏客户端、UDP 流量及部分无视系统设置的进程 |
| 系统权限要求 | 无需管理员或 root 权限，普通用户即可秒开秒关 | 需要管理员 / 服务模式权限（Windows 安装 Service，macOS 授权 Helper，Linux 赋权 `CAP_NET_ADMIN`） |
| 对 DNS 的依赖程度 | 浏览器通常把域名直接通过 HTTP `CONNECT` 或 SOCKS5 发给 Clash 远程解析，对本地 DNS 依赖较低 | 所有应用先在本地查询 DNS 再发起 IP 连接，必须配合健全的 `fake-ip` 或 `redir-host` DNS 配置才能防泄露、保精度，详见 [TUN 与 DNS 原理](/wiki/tun-and-dns/) |
| 资源占用与排查难度 | 极轻，与其它软件冲突概率低 | 占用略高；若同时开启企业级 SSL VPN（如 Cisco AnyConnect、GlobalProtect）或部分加速器，容易发生路由表冲突 |

**选型口诀**：只用浏览器查资料、看视频、使用网页版 AI，长期开 **系统代理** 就够了，最省心、零权限弹窗；如果你是程序员、跨境电商卖家，经常在终端跑脚本、用 Cursor/Claude Code CLI 工具、或者需要代理客户端程序与联机游戏，那么安装服务模式并启用 **TUN 模式** 才是彻底解决方案。

### 8.2 新手首连“四步验收法”（附实操验证命令）

配置完成后，不要只看客户端里显示了“已连接”就结束，请按以下四步在 1 分钟内完成硬核验收：

#### 第一步：验证本地代理端口或虚拟网卡是否真正在工作

在 Windows PowerShell 或 macOS / Linux 终端中，先测试通过本地混合端口（假设 Clash Verge Rev 默认混合端口为 `7897`，请以你客户端设置页实际显示的端口号为准）请求 Google 连通性探测接口：

```bash
# 验证系统代理端口（假设混合端口为 7897）
curl -I -x http://127.0.0.1:7897 https://www.google.com/generate_204
```

如果返回 `HTTP/1.1 204 No Content`（或 `HTTP/2 204`），说明本地代理监听与境外节点握手完全打通。接着，若你开启了 **TUN 模式**，去掉 `-x` 参数再执行一次裸连接测试：

```bash
# 仅在开启 TUN 模式后测试（不带 -x 代理参数）
curl -I https://www.google.com/generate_204
```

如果不带 `-x` 同样毫秒级返回 `204`，证明你的虚拟网卡已经成功接管了终端流量。

#### 第二步：验证国内外分流是否精准生效（防偷跑流量）

分流最怕“海外没出去”或者“国内也跟着出去了”。在开启 `Rule` 模式的前提下，分别向国内外 IP 查询接口发起请求（开启 TUN 时直接运行，仅开系统代理时可根据软件是否遵循环境判断或配合 `-x`）：

```bash
# 1. 测试国内代表性域名（预期返回你本地宽带的真实国内 IP 与运营商）
curl -s https://myip.ipip.net

# 2. 测试海外代表性接口（预期返回当前所选代理节点的境外 IP 与国家地区）
curl -s https://ipinfo.io/json
```

只有当第一个命令返回你所在城市的电信/联通/移动宽带 IP，第二个命令返回新加坡、日本、香港或美国的节点 IP 时，才证明你的国内外分流处于健康状态。

#### 第三步：验证 DNS 防泄露与 Fake-IP 响应特征

在 TUN + Fake-IP 模式下，使用 `nslookup` 或 `dig` 解析一个需要代理的海外域名，观察返回的 IP 地址段：

```bash
nslookup chatgpt.com
```

如果返回结果落在 `198.18.0.x`（或者你在配置文件里设定的 `fake-ip-range` 网段内），这并非故障，而是 Mihomo 的 **Fake-IP 机制正常工作** 的标志——内核在本地毫秒级返回一个虚拟内网占位 IP，把真实域名解析直接延迟到境外节点去完成，从而彻底消除本地 DNS 污染与泄露。关于 DNS 泄露与劫持的深层排查方法，可阅读 [DNS 泄露与劫持排查指南](/help/dns-leak-hijack/)。

#### 第四步：验证业务可用性与视频/AI 实际加载

最后用浏览器打开目标服务：访问 YouTube 播放 4K 视频并右键打开“详细统计信息（Stats for nerds）”，确认 `Connection Speed` 能稳定跑到数万 Kbps 且 `Dropped Frames` 接近于 0；如需使用 ChatGPT、Claude 或 Gemini，建议先查阅 [Clash 分流规则与 AI 策略组配置](/clash/routing-rules/)，避免因为默认节点刚好落在受限地区或频繁自动切换 IP 而触发风控。

---

## 九、常见导入与首连失败排错矩阵

当你按照上述步骤操作却依然卡在某个环节时，对照下表中的报错现象与根因定位，往往可以在两分钟内精准修复，无需盲目重装系统或反复退换机场套餐。

| 故障阶段 | 典型界面提示或日志关键词 | 根本原因排查 | 标准化解决动作 |
|---|---|---|---|
| 导入订阅阶段 | `Network Error` / `Connection reset by peer` / `dial tcp: i/o timeout` | 机场主订阅域名已被本地网络阻断，或本地尚未连通代理无法直连该接口 | 向机场工单或备用发布页获取备用免墙订阅域名；若电脑上已有其他可用线路，可先开启系统代理再拉取新订阅，或用手机流量拉取后再导入 |
| 导入订阅阶段 | `HTTP 403 Forbidden` / `HTTP 429 Too Many Requests` | 订阅 URL 内的 Token 已被重置失效、套餐已到期，或自动更新频率过高触发机场 WAF 限流 | 登录机场面板确认套餐余额与有效期，重新复制最新订阅 URL；将自动更新间隔调整为 12–24 小时 |
| 导入订阅阶段 | `yaml: unmarshal errors: cannot unmarshal !!str` / `invalid config` | 拿到的不是 Clash YAML，而是 Base64 节点串；或粘贴 URL 时末尾带上了中文说明、空格、换行符 | 清理 URL 首尾空格与非英文字符；在 URL 末尾核对或补充 `?flag=clash` 参数（视机场后端协议而定）；不要直接使用公网未知在线转换站点 |
| 解析启动阶段 | `unsupported proxy type: vless` / `unknown field: reality-opts` / `hysteria2` 报错 | 客户端底层正在运行早已停止更新的原版 Clash 核心，无法理解现代协议字段 | 彻底卸载原版 Clash for Windows 或 ClashX，更换为本文推荐的 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/) 或更新内置的 Mihomo 内核 |
| 节点测速阶段 | 全部节点同时显示 `Timeout` 或 `TLS handshake timeout` | 本机系统时间误差过大；机场节点全局维护；或浏览器/终端残留了旧软件设置的失效代理端口 | 开启操作系统“自动设置时间”同步 NTP；检查环境变量 `env \| grep -i proxy` 是否残留无效端口；排查本地防火墙与杀毒软件拦截 |
| 已连接但无网 | 测速正常有延迟，但网页全部打不开或国内网也瘫痪 | 开启了 TUN 模式但系统服务未装好；旧代理软件（如早期加速器、老版 v2rayN）系统代理设置相互打架；或 DNS 劫持 | 优先排查 [系统代理冲突手册](/help/system-proxy-conflict/) 与 [TUN 模式异常排查](/help/tun-mode-issues/)，确保同一时间只运行一款代理客户端 |

如果排查完上述表格仍未定位到问题，还可以结合我们的 [订阅导入失败排错手册](/help/subscription-failed/) 与 [节点全部超时排查指南](/help/node-timeout/) 逐项采集日志，在向机场技术支持提交工单时附上脱敏后的客户端版本、内核名称和错误日志截图，能极大缩短定位时间。
