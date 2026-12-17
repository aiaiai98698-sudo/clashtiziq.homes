---
title: "Windows 电脑代理客户端推荐与 Clash Verge Rev / v2rayN 配置指南"
h1: "Windows 电脑代理客户端推荐与 Clash Verge Rev / v2rayN 配置指南"
breadcrumbTitle: "Windows 客户端"
description: "Windows 平台收录 10 款已核验代理客户端（Clash Verge Rev、v2rayN、FlClash 等），详解 x64/ARM64 选型、Service Mode 与 Wintun TUN 接管、UWP 回环解除及 PowerShell/Git/WSL2 代理实战。"
category: "分平台客户端指南"
evidenceBadge: "收录 10 款 Windows 客户端"
sourceNote: "通用机场代理客户端知识库 V2.0 + 桌面运维实战"
schemaType: "CollectionPage"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "Windows 平台新手应该先装哪一款代理客户端？"
    a: "如果机场提供标准 Clash YAML 订阅，优先考察开源活跃且基于 Mihomo 内核的 Clash Verge Rev 或 FlClash；如果机场主要提供 Base64 通用节点链接或 sing-box 配置，则优先考虑原生多核心的 v2rayN 或 Karing。购买前应先核对机场是否支持第三方订阅，避免选错生态。"
  - q: "Windows 11 笔记本怎么判断该下载 x64 还是 ARM64 安装包？"
    a: "主流 Intel Core、AMD Ryzen 台式机与笔记本全部属于 x64（amd64）架构；搭载高通 Snapdragon X Plus/X Elite 的 Copilot+ PC 才属于 ARM64 架构。可在 PowerShell 运行 $env:PROCESSOR_ARCHITECTURE 查看，返回 AMD64 选 x64 包，返回 ARM64 优先选用原生 ARM64 安装包以避免转译损耗。"
  - q: "Clash Verge Rev 的系统代理（System Proxy）和 Service Mode 服务模式加 TUN 有什么区别？"
    a: "系统代理只在 Windows 注册表写入本地 HTTP/SOCKS 端口，浏览器与遵循系统设置的桌面软件可走代理，但终端命令行、Git、部分开发工具及游戏客户端常常直接绕过；开启 Service Mode 服务模式并启用 TUN 虚拟网卡后，内核会通过 Wintun 驱动在网络层接管全部流量并按规则分流，实现全局终端无感代理。"
  - q: "开启 Windows 代理后浏览器能正常访问，为什么 PowerShell、cmd 或 Git 仍然连不上外网？"
    a: "Windows 命令行工具默认不读取 WinINET 系统代理开关。临时解决可以在当前 PowerShell 窗口注入 HTTP_PROXY 与 HTTPS_PROXY 环境变量，或者为 Git 单独设置代理端口；一劳永逸的做法是在 Clash Verge Rev 中安装 Service Mode 并开启 TUN 模式，从底层接管命令行流量。"
  - q: "为什么开启系统代理后，微软商店、Copilot、Edge 扩展或部分 UWP 应用仍然无法联网？"
    a: "Windows 操作系统出于安全隔离机制，默认禁止 UWP（通用 Windows 平台）应用直接访问本地回环地址 127.0.0.1（即代理软件监听的本地端口）。必须在客户端工具栏中执行 UWP 应用联网限制解除勾选对应应用，或直接启用 TUN 虚拟网卡模式绕过回环限制。"
  - q: "WSL2（Windows Subsystem for Linux）内部如何复用宿主机的 Windows 代理？"
    a: "在 Windows 11 22H2 及以上版本中，最推荐的做法是在用户目录 .wslconfig 中开启 networkingMode=mirrored 镜像网络模式，同时配合客户端 TUN 模式或 autoProxy=true 自动同步宿主机代理；传统 NAT 模式则需要手动获取宿主机虚拟网卡网关 IP，并在客户端允许局域网连接且放行防火墙入站。"
  - q: "为了防止代理核心被 Windows Defender 误删，直接把整个软件目录或 C 盘加入杀毒排除项安全吗？"
    a: "不安全。扩大目录级排除会为恶意木马留下免检逃逸通道。正确的安全做法是先确保软件严格从 GitHub 官方 Releases 下载并核验 SHA-256 签名，若确实遇到核心二进制被误报拦截，仅对特定已核验的内核可执行文件做单文件恢复与白名单复核，绝不直接关闭实时防护或放开系统大目录。"
  - q: "v2rayN 在 Windows 上同时支持 Xray 和 sing-box 核心，日常应该选哪一个？"
    a: "如果主要导入常见 VLESS、VMess、Trojan 节点且习惯传统路由规则语法，使用 Xray 核心非常稳定；如果订阅包含 Hysteria 2、需要统一规则集分流、或者打算启用 TUN 全局接管能力，在 v2rayN 中将对应协议的默认核心切换为 sing-box 通常兼容性更全面。"
  - q: "下载 Windows 代理客户端时有哪些绝对不能触碰的安全红线？"
    a: "务必通过官方 GitHub Releases 或官方项目分发页面获取安装包，核对仓库归属名称与文件哈希值，绝对拒绝搜索引擎竞价广告位的所谓中文官网、第三方网盘搬运包与高速下载器。也不要使用已经归档停更的原版 Clash for Windows。"
  - q: "同一台 Windows 电脑可以同时安装多款代理客户端吗？"
    a: "可以同时安装用于对比测试，但任何时刻只能运行其中一款核心。同时启动两款代理软件、或一边开着公司 VPN 一边开启代理 TUN 模式，极易引发 7890/10808 端口抢占、Wintun 路由表冲突以及 DNS 解析死循环。"
relatedLinks:
  - label: "返回 28 款客户端全景知识库"
    href: "/clients/"
  - label: "Clash Verge Rev 官方档案"
    href: "/clients/clash-verge-rev/"
  - label: "v2rayN 官方档案"
    href: "/clients/v2rayn/"
  - label: "兼容 Clash 订阅的机场品牌汇总"
    href: "/clash/compatible-airports/"
  - label: "TUN 模式与 DNS 原理百科"
    href: "/wiki/tun-and-dns/"
  - label: "系统代理冲突与 TUN 故障排查"
    href: "/help/tun-mode-issues/"
---

# Windows 电脑代理客户端推荐与 Clash Verge Rev / v2rayN 配置指南

## 一、Answer-First 平台选型结论与桌面生态全景

在六大操作系统中，**Windows** 拥有最成熟的代理客户端生态，也是开发者、跨境办公人群与游戏娱乐用户遭遇网络环境差异最复杂的主战场。与移动端单靠系统 VPN 接口接管全部流量不同，Windows 客户端必须同时应对三套并行的网络通道：**WinINET 系统代理**、**Wintun 虚拟网卡**（TUN 模式）以及 **本地终端/WSL2/UWP 应用隔离边界**。理解这三套机制，比盲目更换节点更能解决「浏览器能开网页、终端却死活连不上」「微软商店断网」或「系统重启后代理失效」等高频痛点。

针对本站已核对建档的 **10 款 Windows 代理客户端**，可以按三条清晰的技术路线快速完成选型决策：

1. **Clash / Mihomo 规则生态主力**（优先推荐给开放 Clash 订阅的机场用户）：以 [Clash Verge Rev](/clients/clash-verge-rev/) 为桌面主力首选，搭配活跃维护的 [FlClash](/clients/flclash/)、[Clash Nyanpasu](/clients/clash-nyanpasu/)、[Clash Party](/clients/clash-party/)（原 Mihomo Party）以及全平台统一的 [Clash Mi](/clients/clash-mi/)。这类软件原生读取 Clash YAML 配置，全面支持 VLESS、Trojan、Shadowsocks 与 Hysteria 2 协议。
2. **多核心与通用节点生态主力**（适合 Base64、sing-box 或多格式订阅用户）：首选老牌全能客户端 [v2rayN](/clients/v2rayn/)（支持 sing-box、Xray、V2Ray 三核心调度），其次是注重多协议融合的 [Karing](/clients/karing/)（同时兼容 Clash YAML 与 sing-box JSON）和 [Hiddify](/clients/hiddify/)。
3. **官方原教旨或无头网关路线**（适合极客与高级运维）：包括面向官方配置标准的 [sing-box for Desktop](/clients/sing-box-desktop/)（SFW）以及采用浏览器 WebUI 控制台的 [v2rayA](/clients/v2raya/)。

无论选择哪一款客户端，采购前置条件保持不变：**先确认你所选的机场**（如本站主推且明确支持第三方订阅的 [光速云](/brands/guangsuyun/)）**是否开放标准订阅链接**，再核对安装包是否来自官方 GitHub 仓库或项目官网。

---

## 二、Windows 平台已收录 10 款代理客户端全量明细表

下表严格核对自本站 [客户端知识库](/clients/)，完整收录 Windows 平台 **10 款** 客户端的底层引擎、订阅格式支持、研究焦点、授权属性与官方直达入口，不掺杂任何第三方搬运镜像：

| 客户端名称（站内档案） | 底层内核 / 引擎 | 原生支持订阅格式 | 核心研究方向与生态特点 | 授权属性 | 官方核验入口 |
|---|---|---|---|---|---|
| [Clash Verge Rev](/clients/clash-verge-rev/) | Mihomo | Clash YAML / Mihomo | 桌面主力图形端，原生集成 Service Mode 服务模式、Wintun、Merge 与 JS 覆写 | 开源免费 | [GitHub 仓库](https://github.com/clash-verge-rev/clash-verge-rev) |
| [v2rayN](/clients/v2rayn/) | sing-box / Xray / V2Ray | sing-box JSON / 通用节点链接 / Base64 / 专属配置 | 多核心自由切换、节点批量测速、路由规则编辑与真连接测试 | 开源免费 | [GitHub 仓库](https://github.com/2dust/v2rayN) |
| [FlClash](/clients/flclash/) | 基于 ClashMeta（详见发行说明） | Clash YAML / Mihomo | Flutter 跨平台统一交互界面；原仓库已跳转至 `concord-net/FlClash`，下载须核对新仓签名 | 开源免费 | [GitHub 仓库](https://github.com/concord-net/FlClash) |
| [Clash Nyanpasu](/clients/clash-nyanpasu/) | 多内核架构（详见发行说明） | Clash YAML / Mihomo | 侧重桌面配置管理链、可视化内核切换与历史配置迁移 | 开源免费 | [GitHub 仓库](https://github.com/LibNyanpasu/clash-nyanpasu) |
| [Hiddify / Hiddify App](/clients/hiddify/) | sing-box / Xray | sing-box JSON | 覆盖桌面与移动五大平台，主打一键导入多协议配置与内置极简自动分流 | 开源免费 | [GitHub 仓库](https://github.com/hiddify/hiddify-app) |
| [Karing](/clients/karing/) | sing-box | Clash YAML / Mihomo / sing-box JSON | 基于 sing-box 核心同时解析 Clash 规则与多订阅合并，适合免转换跨生态用户 | 开源免费 | [GitHub 仓库](https://github.com/KaringX/karing) |
| [Clash Mi](/clients/clash-mi/) | Mihomo | Clash YAML / Mihomo | 同作者团队出品的纯 Mihomo 路线五平台客户端，注意不要与 sing-box 系的 Karing 混同 | 开源免费 | [GitHub 仓库](https://github.com/KaringX/clashmi) |
| [Clash Party（原 Mihomo Party）](/clients/clash-party/) | Mihomo 系（详见发行说明） | Clash YAML / Mihomo | 已正式更名为 Clash Party，以开箱即用的覆写配置与简洁界面见长，迁移前注意备份 | 开源免费 | [GitHub 仓库](https://github.com/mihomo-party-org/clash-party) |
| [v2rayA](/clients/v2raya/) | Xray / V2Ray | 通用节点链接 / Base64 / 专属配置 | 基于本地 WebUI 控制的跨平台服务，兼顾 Windows 桌面与局域网透明网关需求 | 开源免费 | [GitHub 仓库](https://github.com/v2rayA/v2rayA) |
| [sing-box for Desktop（SFW）](/clients/sing-box-desktop/) | sing-box | sing-box JSON | 官方图形前端入口，严格遵循原生 JSON 配置规范，与命令行核心程序各自独立分发 | 开源免费 | [官方客户端页](https://sing-box.sagernet.org/clients/) |

---

## 三、Windows 10 款客户端横向选型决策矩阵

很多新手面对 10 款开源客户端容易产生选择困难。其实把「订阅格式」「内存占用」「本地扩展能力」与「仓库变更历史」四个维度拉通对比后，每一款软件的边界非常清晰：

| 对比维度与适用画像 | 推荐首选 | 备选方案 | 关键工程差异与历史变更提醒 |
|---|---|---|---|
| **标准 Clash YAML 日常主力** | [Clash Verge Rev](/clients/clash-verge-rev/) | [Clash Party](/clients/clash-party/)、[Clash Nyanpasu](/clients/clash-nyanpasu/) | Clash Verge Rev 的 Tauri 架构内存占用显著低于传统 Electron 应用，Service Mode 成熟；Clash Party 原名 Mihomo Party，参考旧教程时留意项目更名与配置目录迁移 |
| **多端界面高度一致与轻量化** | [FlClash](/clients/flclash/) | [Clash Mi](/clients/clash-mi/) | FlClash 基于 Flutter 构建，Windows 与 Android 操作逻辑几乎完全一致；注意原仓库 `chen08209/FlClash` 已跳转至 `concord-net/FlClash`，下载前核对迁移后签名 |
| **Base64 / 单节点 / 多核心混用** | [v2rayN](/clients/v2rayn/) | [Karing](/clients/karing/) | v2rayN 是 Windows 唯一同时无缝调度 sing-box、Xray 与 V2Ray 三大核心的图形软件，非常适合机场只下发节点链接或自建多协议节点的场景 |
| **同时有 Clash 与 sing-box 订阅免转换** | [Karing](/clients/karing/) | [Hiddify](/clients/hiddify/) | Karing 用 sing-box 内核直接解析 Clash 规则与多订阅聚合；注意同团队的 Clash Mi 采用 Mihomo 内核，两款软件定位不同 |
| **老旧配置与高自由度调试** | [Clash Nyanpasu](/clients/clash-nyanpasu/) | [v2rayA](/clients/v2raya/) | Clash Nyanpasu 提供配置链增强与多内核对比测试；v2rayA 则提供浏览器 Web 管理界面，适合挂在公司测试机或小型内网主机长期后台运行 |
| **严格跟随官方规范的纯 JSON 环境** | [sing-box for Desktop](/clients/sing-box-desktop/) | [Hiddify](/clients/hiddify/) | SFW 与命令行版 `sing-box` 属不同交付形态，前者偏重图形管理，后者适合脚本与系统服务编排 |

---

## 四、Windows 架构选型：`x64` vs `ARM64` 与安装包版本辨析

在 GitHub Releases 页面下载安装包时，面对五花八门的文件后缀（如 `x64-setup.exe`、`arm64-setup.exe`、`SelfContained`、`With-Core`），新手极易下错包导致无法安装或运行时依赖缺失。

### 4.1 处理器架构与操作系统基线判断

打开 Windows 终端（PowerShell），执行下面一行命令确认本机 CPU 架构与操作系统版本：

```powershell
# 查看当前 Windows 处理器架构与系统版本号
$env:PROCESSOR_ARCHITECTURE
[System.Environment]::OSVersion.Version
```

- **返回 AMD64**（绝大多数台式机与 Intel/AMD 笔记本）：选择带有 `x64` 或 `amd64` 字样的安装包。切勿误选 `x86`（32 位老旧架构，许多现代内核已不再提供）或 `arm64`。
- **返回 ARM64**（高通 Snapdragon X 系列 Windows on ARM 设备）：务必优先下载官方提供的 `arm64` 原生编译版本。虽然 Windows 11 具备 x64 模拟转译层，但代理核心与 Wintun 驱动直接处理高频网络包和加解密运算，若虚拟网卡驱动架构不匹配，极易在开启 TUN 模式时直接蓝屏或驱动加载失败。
- **操作系统版本要求**：现代桌面端（如 Clash Verge Rev 基于 Tauri + WebView2，v2rayN 新版基于 .NET 8）建议运行在 **Windows 10**（2004 及以上）或 **Windows 11**，并确保系统自带的 **Microsoft Edge WebView2 Runtime** 处于正常可用状态，避免打开客户端主窗口出现纯白屏。

### 4.2 安装版（Setup / Installer）与便携版（Portable）选型对比

| 安装形态 | 典型文件命名特征 | 核心优势 | 适用人群与注意事项 |
|---|---|---|---|
| **标准安装版**（Setup） | `*_x64-setup.exe` / `.msi` | 自动注册桌面快捷方式、开机自启项与 URI Scheme（支持浏览器点击「一键导入 Clash」拉起软件） | 适合主力日常电脑；推荐将程序安装到默认纯英文路径，避免权限或路径编码异常 |
| **绿色便携版**（Portable） | `*.zip` / `v2rayN-windows-64-SelfContained.zip` | 解压即用、全部配置文件留在程序同级目录、方便整体打包备份或放进加密移动硬盘 | 若使用 `v2rayN` 不带 `SelfContained` 的精简包，必须确保系统已提前安装对应版本的 `.NET Desktop Runtime` |
| **带核心包 vs 纯前端包** | `With-Core` / `Full` vs 纯净包 | 带核心包开箱即用，无需另行下载 `mihomo.exe`、`xray.exe` 或 `sing-box.exe` | 首次在无外网环境下部署的新电脑，必须下载带完整内核（`SelfContained` / `With-Core`）的发行压缩包 |

---

## 五、主力双雄实战：Clash Verge Rev 与 v2rayN 深度配置指南

### 5.1 Clash Verge Rev 标准部署与 Service Mode + Wintun 实战

[Clash Verge Rev](/clients/clash-verge-rev/) 是目前 Windows 平台综合体验最均衡的 Mihomo 图形客户端。首次从官方 Releases 安装并启动后，建议严格按以下五步完成生产级初始化：

1. **核验 Mihomo 内核版本**：进入左侧「设置 → Clash 内核」，确认当前处于 `Mihomo`（而非旧版核心）且版本保持在近期稳定发行版。如果机场使用了 VLESS REALITY、Hysteria 2 或前瞻测试协议，可直接在界面内检查更新内核版本。
2. **导入兼容订阅并校准更新周期**：在左侧「订阅」页粘贴机场提供的 Clash YAML 订阅 URL（例如支持第三方订阅的 [光速云](/brands/guangsuyun/) 订阅链接），点击导入后右键该配置进入「设置」，将自动更新间隔调整为 **720 分钟**（12 小时）或 **1440 分钟**（24 小时），防止频繁拉取触发订阅接口风控。
3. **验证规则模式与代理选点**：切换至「代理」标签页，确认顶部运行模式处于 **规则模式**（Rule），在主力策略组中选择低延迟节点或 `自动选择` 组。高风控业务（ChatGPT、Claude、PayPal、海外网银）建议在专用固定策略组中手动锁定单一稳定地区节点。
4. **安装服务模式**（Service Mode，开启 TUN 的前置必选）：在没有管理员服务授权的情况下，普通用户权限进程无法向 Windows 网络栈注入 Wintun 虚拟网卡。请打开「设置 → 系统设置 → 服务模式」，点击侧边管理图标安装并启动 `Clash Verge Service`。安装成功后状态指示灯将变为已连接（绿色）。
5. **按需开启 TUN 模式与严控 DNS 堆栈**：安装完服务模式后，打开「设置 → TUN 模式」开关。注意两个关键配置：堆栈（Stack）在 Windows 10/11 环境下首选 `gVisor` 或 `Mixed`（系统兼容稳态好，占用较低）；同时务必开启 `严格路由`（Strict Route）与 `DNS 劫持`（DNS Hijack），确保所有直连与代理域名的解析请求统一由 Mihomo DNS 模块按规则分发，彻底堵住本地运营商 DNS 污染或泄漏通道。更多机制拆解可参见 [TUN 模式与 DNS 原理百科](/wiki/tun-and-dns/)。

### 5.2 Clash Verge Rev 全局覆写实战：Merge 与 JavaScript 脚本保护内网与 AI

很多机场下发的默认订阅配置文件里，往往只包含基础直连规则，既没有公司内网直连例外，也没有针对 AI 服务固定出口。直接修改订阅源文件会在下次自动更新时被覆盖；正确的工程做法是在 Clash Verge Rev 的「订阅」页面中右键全局扩展配置（或绑定到指定订阅的 Merge / Script 覆写）。

下面是一段简洁实用的 **全局扩展脚本**（JavaScript Script），每次机场更新订阅后会自动在规则最顶部注入企业内网直连与加密 DNS 白名单：

```javascript
// Clash Verge Rev 全局扩展脚本示例：保护公司内网域名直连并避免 AI 走负载均衡
function main(config, profileName) {
  const prependRules = [
    // 1. 优先保证公司内网、本地开发域名与常见内网网段绝对直连
    "DOMAIN-SUFFIX,corp.example.internal,DIRECT",
    "IP-CIDR,10.0.0.0/8,DIRECT,no-resolve",
    "IP-CIDR,172.16.0.0/12,DIRECT,no-resolve",
    "IP-CIDR,192.168.0.0/16,DIRECT,no-resolve"
  ];

  config.rules = [...prependRules, ...(config.rules || [])];

  // 2. 若开启了 fake-ip DNS，补充内网与常用连接检测域名豁免
  if (config.dns && config.dns["enhanced-mode"] === "fake-ip") {
    const extraFilter = ["*.corp.example.internal", "msftconnecttest.com", "msftncsi.com"];
    config.dns["fake-ip-filter"] = Array.from(
      new Set([...(config.dns["fake-ip-filter"] || []), ...extraFilter])
    );
  }
  return config;
}
```

注意在注入 `msftconnecttest.com` 等微软网络连通性探测域名进入 `fake-ip-filter` 后，Windows 右下角任务栏的 Wi-Fi 或有线网卡图标就不会莫名出现「无 Internet 访问」的黄色小地球假警报。

### 5.3 v2rayN 多核心调度与通用订阅配置实战

当你的机场仅发放 V2Ray Base64 节点列表、单条 `vless://` 或 `hy2://` 链接或 sing-box JSON 配置时，[v2rayN](/clients/v2rayn/) 是 Windows 上最可靠的免转换方案。配置要点如下：

1. **正确下载完整发行包**：在 `2dust/v2rayN` Releases 中，Windows 新手优先下载文件名包含 `v2rayN-windows-64-SelfContained.zip`（或者带 `-With-Core` 的完整发行版），解压到非系统受保护目录，如 `D:\Apps\v2rayN\`。避免把程序直接丢在桌面或中文名称多级目录中运行。
2. **添加订阅分组与拉取更新**：点击顶部「订阅分组 → 订阅分组设置 → 添加」，填入备注与订阅 URL，保存后点击「订阅分组 → 更新全部订阅（不通过代理 / 通过代理）」。
3. **理解真连接延迟测试**：选中全部节点按 `Ctrl+R` 测试「真连接延迟（Real Ping）」。与传统 ICMP Ping 不同，真连接测试会真实建立一次代理握手并访问目标测试 URL，过滤掉假在线或高丢包节点；如果真连接全超时，请优先检查系统时间误差、本地杀毒拦截或核心版本是否过旧。
4. **多核心切换与路由模式选择**：在 v2rayN 底部状态栏可以查看本地监听端口（默认通常为 HTTP `10809` 与 SOCKS `10808`，新版支持混合端口与可自定义端口）以及系统代理模式（清除系统代理 / 自动配置系统代理 / 保持系统代理不变）。在「设置 → Core 类型设置」中，可以根据节点协议灵活指定默认核心：VLESS/VMess 传统场景可用 `Xray`，包含 Hysteria 2 或打算启用 v2rayN 内置 TUN 模式时，建议将核心切为 `sing-box`。
5. **自定义路由规则集**：v2rayN 支持选择内置路由方案（如「绕过大陆 / Bypass Mainland」）或导入规则集。若同时搭配公司内网，务必把内网网段与域名置于 `direct` 规则最高优先级，防止开发请求误进代理。

### 5.4 FlClash、Clash Party 与 Clash Nyanpasu 的差异化定位与迁移注意

除了桌面双雄 Clash Verge Rev 与 v2rayN 外，Windows 平台还有几款基于 Mihomo 或多核心架构的活跃衍生软件值得不同偏好的用户了解：

- **FlClash 的多端统一体验**：采用 Flutter 框架构建，最大优势在于 Windows 电脑版与 Android 手机端拥有几乎一致的视觉逻辑和配置备份结构。由于原开发者仓库 `chen08209/FlClash` 访问时已跳转至 `concord-net/FlClash`，下载 Windows 安装包前务必确认处于迁移后的官方发布页并核对发行签名，不要沿用旧博客流传的第三方网盘安装包。
- **Clash Party 的更名与升级备份**：原名为 Mihomo Party 的桌面客户端已正式更名为 [Clash Party](/clients/clash-party/)，官方仓库迁移维护在 `mihomo-party-org/clash-party`。如果你正在参考早期的教程配置覆写脚本或快捷面板，注意对照新版本的设置路径，并在大版本跨名称升级前手动导出整个本地订阅目录和覆写文件备份。
- **Clash Nyanpasu 的配置链增强**：对于习惯同时对比多套核心二进制（例如对比不同小版本 Mihomo 对特定传输参数的表现）或依赖可视化配置链的进阶用户，[Clash Nyanpasu](/clients/clash-nyanpasu/) 提供了较细粒度的核心资产管理界面，安装时应按官方发行说明选择对应版本的内核资产。

---

## 六、Windows 高级网络排障：UWP 回环、终端代理与 WSL2 镜像网络

Windows 代理配置真正拉开普通用户和高级工程师差距的，在于如何优雅地打通 UWP 应用、命令行终端与 WSL2 Linux 子系统。

### 6.1 解除 UWP 应用本地回环限制（Loopback Exemption）

在「仅开启系统代理、未开启 TUN 模式」的工作状态下，Microsoft Store、Xbox、Outlook 新版、Edge 部分后台组件以及商店版 AI 客户端都属于 **UWP / AppContainer 沙盒进程**。Windows 出于网络隔离安全设计，默认禁止这类容器进程向 `127.0.0.1` 发起回环连接，结果就是浏览器上网飞快，商店应用却提示「无网络连接」。

有两种规范解决路径：
- **图形化工具一键解除**：Clash Verge Rev（「设置 → 系统设置 → UWP 工具」）与 v2rayN（「设置 → UWP 回环解除」）均自带回环豁免管理器。打开后勾选需要联网的商店应用（切忌全选不相关系统组件），点击「Save Changes」即可立即生效。
- **使用系统管理员 PowerShell 精确授权**：若需脚本化部署，可直接调用系统内置 `CheckNetIsolation.exe`：

```powershell
# 查看当前已获得本地回环豁免权的应用 SID 列表
CheckNetIsolation LoopbackExempt -s

# 示例：仅针对特定微软商店应用（需替换为实际包家族名称 PFN）放行回环
CheckNetIsolation LoopbackExempt -a -n="Microsoft.WindowsStore_8wekyb3d8bbwe"
```

当然，如果你已经安装了 Service Mode 并开启 **TUN 模式**，由于流量在进入虚拟网卡后才被统一路由，UWP 应用无需走 `127.0.0.1` 回环端口，自然也就不会触发这一拦截。

### 6.2 PowerShell、Git 与包管理器的代理配置方法

在关闭 TUN、仅运行系统代理的场景下，开发终端工具默认不会主动读取 Windows 系统代理。不要去搜索引擎胡乱复制过时的全局环境变量，推荐以下精准可控的方式：

1. **在当前 PowerShell 会话临时挂载代理**（假设客户端混合端口为 `7890`，如用 v2rayN 请替换为实际端口）：

```powershell
# 仅在当前终端窗口生效，关闭窗口自动失效，不影响系统其他进程
$env:HTTP_PROXY="http://127.0.0.1:7890"
$env:HTTPS_PROXY="http://127.0.0.1:7890"
$env:ALL_PROXY="socks5://127.0.0.1:7890"

# 验证当前终端出口状态（可替换为标准检测接口）
curl.exe -I https://www.google.com
```

2. **为 Git 单独配置持久或按域名生效的代理**：很多国内代码仓库（如 Gitee 或公司内网 GitLab）不需要走代理，只针对 GitHub 配置代理最为稳妥：

```powershell
# 仅对 github.com 域名启用 Git HTTPS 代理（推荐，不影响公司内网仓库）
git config --global http.https://github.com.proxy http://127.0.0.1:7890

# 若需撤销该设置
git config --global --unset http.https://github.com.proxy
```

3. **npm / pnpm / pip 等开发包管理器**：优先使用国内合规镜像源加速基础公共包；仅当拉取特定境外开源依赖时临时传入 `--proxy` 参数，避免日常大体积依赖消耗昂贵的机场流量。

### 6.3 WSL2 现代网络适配：`mirrored` 镜像模式与传统 NAT 模式对比

在早期 Windows 10/11 上折腾 WSL2 代理是一件非常痛苦的事：每次重启电脑，WSL2 分配到的宿主机虚拟网桥 IP 都会变动，还要在 Windows 防火墙手动开端口并开启客户端「允许局域网连接（Allow LAN）」。

在当前 **Windows 11 22H2 及以上版本**，微软官方已经推出了 **镜像网络模式**（`networkingMode=mirrored`），彻底重塑了 WSL2 代理体验。只需在 Windows 用户主目录创建或编辑 `.wslconfig` 文件（路径为 `%UserProfile%\.wslconfig`）：

```ini
[wsl2]
# 开启镜像网络模式：WSL2 与 Windows 宿主机共享同一套网络接口与 127.0.0.1 回环地址
networkingMode=mirrored
# 开启 DNS 隧道与防火墙穿透（Windows 11 新版支持）
dnsTunneling=true
autoProxy=true
firewall=true
```

修改保存后，在 PowerShell 执行 `wsl --shutdown` 并重新打开 Ubuntu/Debian 终端即可生效：
- 开启 `mirrored` 与 `autoProxy=true` 后，当 Windows 宿主机开启系统代理时，WSL2 会自动同步生成代理环境变量；而在 WSL2 内部手动连接 `127.0.0.1:7890` 也能直接打通宿主机上的代理客户端，再也不必获取动态网关 IP，也不再需要向局域网开放代理端口。
- 如果工作环境受限于老旧 Windows 10 无法启用镜像网络，则需采用传统的 NAT 适配脚本：在客户端打开「允许局域网连接（Allow LAN）」，在 Windows Defender 防火墙入站规则中仅针对 WSL 虚拟交换机子网放行本地代理端口，并在 WSL2 `~/.bashrc` 中通过 `ip route show | grep -i default | awk '{ print $3}'` 动态提取宿主机 IP 写入 `HTTP_PROXY`。

### 6.4 Windows 开发工具链与 AI IDE 独立代理调优

在日常使用 VS Code、Cursor、JetBrains 系列 IDE 或 Python、Node.js 等开发栈时，即便未开启全局 TUN，也可以精准控制哪些工具走本地代理，哪些保持国内镜像直连：

1. **VS Code 与 Cursor 代理设置**：新版编辑器通常默认继承系统代理，但在某些公司受限网络下会出现 AI 对话或扩展商店拉取失败。打开编辑器设置（`settings.json`），将 `http.proxy` 设为 `http://127.0.0.1:7890`（与当前客户端混合端口一致），并将 `http.proxySupport` 设为 `override` 或 `on`；若扩展商店本身已可直连，则建议结合 Clash 规则模式并配合 TUN，保持 `proxySupport` 为默认 `on` 即可。
2. **Python `pip` 与 `uv` / `conda` 包管理**：国内安装大型 Python 科学计算包（如 PyTorch）如果直接走机场代理会瞬间消耗大量流量，正确策略是常规依赖配置国内镜像源直连，仅在从 GitHub 或 Hugging Face 拉取特定源码与模型权重时，在当前 PowerShell 窗口临时注入 `$env:HTTPS_PROXY` 或使用 `pip --proxy http://127.0.0.1:7890 install`。
3. **Node.js 与前端包管理器**：当命令行执行 `npm` 或 `pnpm` 遇到 TLS 证书链校验失败时，首先排查是否因为错误开启了带中间人解密的抓包软件；常规代理客户端（Clash Verge Rev / v2rayN）仅做四层/应用层转发，不替换上游 HTTPS 证书，正常挂载 `HTTP_PROXY` 即可顺利通过校验。
4. **本地 AI 模型服务防环路**（`NO_PROXY` 白名单）：如果你在 Windows 本机运行了 Ollama、LM Studio 或本地后端 API（监听 `127.0.0.1:11434` 等端口），务必在 PowerShell 或开发环境中同步设置 `$env:NO_PROXY="localhost,127.0.0.1,::1"`，防止本地调试客户端错把请求绕道发送给代理端口造成连接拒绝。

---

## 七、Windows Defender 安全边界、自启与唤醒断连治理

### 7.1 如何理性看待杀毒软件报毒与排除项风险

由于部分代理软件内核采用 Go 语言编译并使用 UPX 压缩或包含网络驱动（Wintun），Windows Defender 或第三方安全软件偶尔会弹出「潜在不受欢迎应用（PUA）」或启发式误报。部分不负责任的网络教程会直接教用户「关闭 Windows Defender 实时保护」或「把整个 C 盘、下载目录添加到白名单排除项」——**这是一种极度危险的错误操作**。

一旦把整个 `Downloads` 文件夹或用户根目录设为杀毒软件豁免区，任何从网页误下载的恶意木马、勒索软件或浏览器扩展劫持脚本在落地后都能直接绕过防御查杀。正确的安全处置规范应当遵循三条红线：
1. **源头验真先于排除**：在下载任何代理客户端压缩包后，第一步不是关杀软，而是核对 GitHub Release 页面公布的 `SHA256` 校验码。可通过 PowerShell 内置命令核对：
   ```powershell
   Get-FileHash -Path .\Clash.Verge_x64-setup.exe -Algorithm SHA256
   ```
2. **仅对核验后的独立应用子目录做最小化豁免**：如果确认为官方原版核心（如 `mihomo.exe` 或 `xray.exe`）被启发式误报拦截，只将专用程序安装子目录（例如 `C:\Program Files\Clash Verge\`，该目录本身需要管理员权限才能写入）设为例外，**绝对不要豁免浏览器下载目录、桌面或整个磁盘分区**。
3. **警惕真正被篡改的山寨客户端**：如果你是从搜索引擎广告下载的安装包触发了 Defender 警报，这极大概率 **不是误报而是真木马**，请立即彻底删除并全盘查杀，切勿添加排除项。

### 7.2 解决开机自启失效与笔记本休眠唤醒后断网

Windows 桌面环境还常见两类生命周期故障：一是「明明勾选了开机自启却每次重启都不运行」，二是「笔记本合盖休眠再唤醒后所有网页全断连」。针对这两类问题，工程上的排查逻辑如下：

1. **开机自启与 UAC 权限冲突**：若客户端安装时开启了「以管理员身份运行」属性，Windows 任务栏普通用户级注册表自启项（`Run` 键）会被系统安全策略静默拦截。正确做法是 **不要勾选兼容属性中的管理员身份运行选项**，而是通过安装 **Service Mode 服务模式** 让后台系统服务承担高权限网络栈操作，前端 GUI 保持普通用户权限即可顺利开机自启。
2. **休眠唤醒后的 Wintun 与 DNS 缓存复位**：笔记本从睡眠恢复时，Wi-Fi 网卡重新获取 DHCP 租约但客户端旧的 UDP/TCP 长连接池及操作系统 DNS 缓存尚未刷新。如果唤醒后出现短暂断网或 `Fake-IP` 映射失步，可在客户端点击「重载配置」，或在命令行刷新系统 DNS 缓存并核查端口监听状态：

```powershell
# 刷新 Windows 本地 DNS 解析缓存
ipconfig /flushdns

# 检查代理核心端口（如 7890 / 10808）是否处于 LISTENING 监听状态
netstat -ano | findstr "7890"
```

### 7.3 解决浏览器扩展、游戏加速器与系统代理冲突

很多用户反馈「关掉代理客户端后电脑彻底断网，浏览器提示无法连接到代理服务器」或「开着代理打游戏延迟暴涨甚至掉线」。常见根因集中在三点：

1. **非正常退出导致 Windows 注册表代理键未清理**：如果代理软件崩溃或被强制结束进程，`HKCU\Software\Microsoft\Windows\CurrentVersion\Internet Settings` 中的 `ProxyEnable` 仍停留在 `1`，导致系统断网。只需重新打开客户端再正常关闭系统代理开关，或在 Windows「设置 → 网络和 Internet → 代理 → 手动设置代理」中关闭开关即可恢复。
2. **浏览器代理插件抢占控制权**：Chrome 或 Edge 中如果同时启用了 SwitchyOmega、ZeroOmega 或某些广告拦截扩展的代理接管功能，它们会覆盖或忽略 Windows 系统代理状态。日常由 Clash Verge Rev 执行统一规则分流时，应把浏览器扩展切换为「系统代理」模式或直接停用。
3. **双代理或游戏加速器冲突**：同时开启企业 VPN（如 Cisco AnyConnect、Pulse Secure）、网游加速器与代理软件 TUN 模式时，多个虚拟网卡会互相抢占默认网关路由和 DNS，导致连接全丢包。办公连接内网 VPN 时，建议先暂时关闭代理 TUN 模式，或者通过 Clash `rules` 与 `fake-ip-filter` 将企业内网域名及网段全部设为 `DIRECT` 直连并关闭系统代理。详细冲突排错可对照 [系统代理冲突排查手册](/help/system-proxy-conflict/) 与 [TUN 模式故障指南](/help/tun-mode-issues/)。

### 7.4 Windows 局域网共享代理（Allow LAN）与防火墙精细控制

当你家中拥有 PlayStation、Nintendo Switch、Apple TV 或另一台手机需要临时借用 Windows 台式机的代理节点连接外网，又尚未部署 OpenWrt 软路由时，可以在 [Clash Verge Rev](/clients/clash-verge-rev/) 或 [v2rayN](/clients/v2rayn/) 中临时打开「允许局域网连接（Allow LAN）」，让同局域网设备将 HTTP/SOCKS 代理指向这台 Windows 电脑的局域网 IP（例如 `192.168.1.50:7890`）。

但开启局域网共享必须遵守两项 Windows 防火墙安全原则，切忌直接关闭整个 Windows Defender 防火墙：
1. **仅在专用网络配置文件放行端口**：在 Windows「设置 → 网络和 Internet → 属性」中把家庭 Wi-Fi 或有线网设置为「专用网络（Private）」，公司或咖啡厅等不可信网络保持为「公用网络（Public）」。接着通过管理员 PowerShell 添加一条仅针对专用网络生效的入站规则：
   ```powershell
   New-NetFirewallRule -DisplayName "Proxy_LAN_Share_7890" -Direction Inbound -Protocol TCP -LocalPort 7890 -Action Allow -Profile Private
   ```
2. **携带笔记本外出时及时关闭 Allow LAN**：只要离开可信家庭内网，务必立即关闭客户端的「允许局域网连接」开关，将监听地址收口回 `127.0.0.1`，彻底杜绝公共无线网络中同一子网的其他主机扫描并盗用你的机场流量配额。

---

## 八、Windows 客户端五分钟首连验收清单

在完成软件安装、机场订阅导入与系统或 TUN 配置后，建议按下面五步顺序逐项验收，确保整套代理环境既能稳定访问海外生产力服务，又不会误伤国内日常软件与流量配额：

1. **检查内核与版本一致性**：打开客户端核心信息页面，确认当前并非已经归档停更的原版内核，而是处于活跃维护阶段的 Mihomo、sing-box 或 Xray，且已开启合理的订阅自动更新周期（推荐 12 至 24 小时一次）。
2. **验证国内外分流准确性**：保持客户端运行在规则模式（Rule），在浏览器或终端分别检查国内常用门户与海外目标站点。确认国内访问保持本地宽带直连延迟且客户端日志显示 `DIRECT`，海外生产力站点则准确命中预期地区的代理策略组。
3. **验证客户端日志与 DNS 防泄露**：打开客户端实时「连接 / 日志」面板，访问海外 AI 工具或流媒体站点，确认域名请求没有提前在本地发生错误解析，且高风控平台（如 ChatGPT 与 Claude）固定走向单一稳定出口节点，没有陷入负载均衡高频跳变。
4. **验证终端与 UWP 工具连通性**：根据个人使用习惯，检查 PowerShell、Git、WSL2 镜像网络或微软商店应用能否按预期连网；若仅开系统代理且终端无响应，按需配置局部环境变量或切换至服务模式加 TUN。
5. **留存离线应急配置与重置入口**：将工作正常的个人覆写脚本导出备份，并牢记机场官网用户中心的订阅重置入口；切忌把任何携带明文鉴权 token 的订阅链接发到公开网盘、论坛截图或不明公网在线转换站点。更多系统故障定位请参考 [故障排查中心](/help/)。
