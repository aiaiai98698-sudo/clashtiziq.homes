---
title: "macOS 苹果电脑代理客户端推荐与 Apple Silicon 适配指南"
h1: "macOS 苹果电脑代理客户端推荐与 Apple Silicon 适配指南"
breadcrumbTitle: "macOS 客户端"
description: "macOS 平台收录 11 款已核验代理客户端（Clash Verge Rev、FlClash、Surge Mac、sing-box 等），详解 Apple Silicon 架构选型、Gatekeeper 安全校验、TUN 权限与 zsh/Docker 网络实战。"
category: "分平台客户端指南"
evidenceBadge: "收录 11 款 macOS 客户端"
sourceNote: "通用机场代理客户端知识库 V2.0 + macOS 工程运维实践"
schemaType: "CollectionPage"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "M1/M2/M3/M4 芯片的 Mac 应该下载哪个架构的代理客户端？"
    a: "搭载 Apple Silicon（M 系列芯片）的 Mac 务必选择明确标注 arm64、aarch64 或 Universal（通用二进制）的 .dmg 安装包，确保 Mihomo 或 sing-box 核心原生运行在 ARM64 指令集下；老款 Intel 芯片 Mac 则需对应选择 x64 或 x86_64 版本。"
  - q: "为什么从 GitHub 下载的开源 Mac 客户端打开时提示已损坏无法打开或无法验证开发者？"
    a: "这是 macOS Gatekeeper 对未经过 Apple 公证流程的开源第三方应用附加了 com.apple.quarantine 隔离标记。只要确认安装包来自官方 GitHub Releases 且核对了校验值，可在「系统设置 → 隐私与安全性」中点击仍要打开，或在确认安全前提下使用终端移除隔离属性，切勿关闭整个系统的 Gatekeeper 全局防护。"
  - q: "macOS 上开启 Clash Verge Rev 的 TUN 模式和普通系统代理有什么差异？"
    a: "普通系统代理通过 scutil 向当前 Wi-Fi 或有线网卡注入 HTTP/SOCKS 端口，只对 Safari、Chrome 等遵守系统代理的桌面软件生效；开启服务模式与 TUN 模式后，会在 macOS 创建 utun 虚拟网络接口，从而统一接管终端命令行、Homebrew、Git、Docker 以及不支持系统代理的本地开发工具。"
  - q: "Surge Mac 和 iOS 版 Surge 5 是同一个授权吗，应该去哪里下载？"
    a: "不是。根据 Surge 官方购买 FAQ，Surge Mac 并不在 Mac App Store 上架分发，而是通过开发者官网独立安装包发布；iOS 端与 macOS 端采用各自独立的授权与定价体系，购买 iOS 版本不会自动获得 Surge Mac 授权。"
  - q: "怎么让 macOS 的终端（zsh）、curl、Homebrew 和 Git 自动走本地代理？"
    a: "如果日常未开启全局 TUN 模式，最灵活的做法是在 ~/.zshrc 中编写两个轻量终端函数（如 proxy_on 与 proxy_off），按需一键导出与清空 http_proxy、https_proxy 与 all_proxy 环境变量，既能随时加速 brew 和 git 操作，又不会永久污染公司内网脚本。"
  - q: "为什么在 Mac 上开启代理后，Docker Desktop 拉取镜像依然很慢或超时？"
    a: "Docker Desktop for Mac 运行在一个独立的轻量级虚拟机内，Docker Daemon 默认不会自动读取终端环境变量，必须确认在 Docker Desktop 设置的 Resources → Proxies 中正确启用了代理（或配合开启 Clash Verge Rev 的 TUN 模式与局域网监听），同时避免端口冲突。"
  - q: "在 Mac 上使用 Xcode、Swift Package Manager 或 CocoaPods 时怎样避免被国内镜像或代理断流卡住？"
    a: "Swift Package Manager 与终端底层 git 请求高度依赖 HTTPS/SSH 传输。在执行 xcodebuild -resolvePackageDependencies 或 pod install 前，建议在终端显式挂载代理环境变量，或直接启用支持稳定规则分流的 TUN 模式，并确认 github.com 与 apple 开发域名走向低丢包节点。"
  - q: "Clash Mi 和 Karing 在 macOS 上都是同一个开发者出品，选哪一款更合适？"
    a: "两者虽然同出 KaringX 仓库体系，但属于完全不同的软件实体：Clash Mi 底层采用 Mihomo 核心，专注于纯正的 Clash YAML 配置生态；Karing 底层采用 sing-box 核心，擅长把 Clash 订阅、sing-box JSON 与多种路由规则合并管理。如果机场给标准 Clash 订阅且习惯 Mihomo，选 Clash Mi；需要跨生态聚合多订阅可选 Karing。"
  - q: "SFM（sing-box for macOS）和直接用 Homebrew 安装 sing-box 命令行核心有什么区别？"
    a: "SFM 是官方提供的 Apple 原生图形客户端，集成了系统扩展网络接口与菜单栏交互界面；命令行版 sing-box 则是后台守护引擎，需要自己维护 JSON 配置文件与 launchd 服务脚本。桌面日常用户和普通开发者优先使用 SFM 或集成好界面的 Clash Verge Rev / v2rayN。"
  - q: "苹果电脑安装代理客户端有哪些绝对要避开的安全陷阱？"
    a: "第一，不要从不明中文破解站下载所谓的付费软件免激活版（如篡改版 Surge Mac），这类打包极易注入恶意动态库与凭据窃取脚本；第二，不要在微信群或网盘下载未知个人构建的 ClashX 魔改包；第三，务必保持只有一款代理核心处于开启状态，防止 utun 接口抢占引发系统断网。"
relatedLinks:
  - label: "返回 28 款客户端全景知识库"
    href: "/clients/"
  - label: "Clash Verge Rev 官方档案"
    href: "/clients/clash-verge-rev/"
  - label: "Surge Mac 官方档案"
    href: "/clients/surge-mac/"
  - label: "SFM（sing-box for macOS）官方档案"
    href: "/clients/sing-box-macos/"
  - label: "兼容 Clash 订阅的机场品牌汇总"
    href: "/clash/compatible-airports/"
  - label: "iOS / iPadOS 客户端苹果生态指南"
    href: "/clients/ios/"
---

# macOS 苹果电脑代理客户端推荐与 Apple Silicon 适配指南

## 一、Answer-First 平台选型结论与 macOS 代理生态格局

**macOS** 是软件工程师、AI 应用开发者、设计师与跨生态科研人群最为集中的桌面平台，也是代理客户端演进分化最显著的系统。在老牌经典工具 ClashX 停止维护并归档之后，macOS 代理生态已经形成了「开源双栈并行 + 商业原生调试工具补充」的清晰版图。同时，由于 Apple 持续收紧系统安全基线（Gatekeeper 应用公证机制、System Extension / Network Extension 权限审批、Apple Silicon 统一指令集迁移），用户在 Mac 上部署代理工具时，绝大部分报错并不出在节点或机场本身，而是卡在 **芯片架构匹配、隔离属性放行、网络扩展授权与终端 Shell 代理作用域** 四个系统环节。

针对本站已核对建档的 **11 款 macOS 代理客户端**，建议直接按照工作流与订阅格式对号入座：

1. **开源 Clash / Mihomo 主力阵营**：[Clash Verge Rev](/clients/clash-verge-rev/) 是当前桌面综合能力最强的开源主力；追求 Flutter 轻量化与跨设备一致界面可选 [FlClash](/clients/flclash/) 或 [Clash Mi](/clients/clash-mi/)；偏爱多内核链式覆写与个性化管理可选 [Clash Nyanpasu](/clients/clash-nyanpasu/) 或 [Clash Party](/clients/clash-party/)（原 Mihomo Party）。
2. **开源多协议与 sing-box 阵营**：原生消费机场 Base64 节点列表与多核心切换，首选 [v2rayN](/clients/v2rayn/)（跨平台新版已完善支持 macOS）或 [Karing](/clients/karing/) 与 [Hiddify](/clients/hiddify/)；追求官方原生态 Apple 桌面集成的用户，可直接选用官方出品的 [SFM（sing-box for macOS）](/clients/sing-box-macos/)；习惯网页控制面板或兼顾网关实验的用户可考察 [v2rayA](/clients/v2raya/)。
3. **商业原生网络调试旗舰**：重度网络开发者、iOS/macOS 抓包分析与精细规则脚本作者，可评估官方独立分发的商业软件 [Surge Mac](/clients/surge-mac/)（注意其并非 Mac App Store 分发，且与 iOS 端授权互相独立）。

无论选择以上哪一款，首要前提依然是 **先确认手头的机场套餐支持第三方订阅导出**（例如本站主推且在台账中明确支持 Clash 与第三方客户端导入的 [光速云](/brands/guangsuyun/)），切勿在尚未确认订阅开放政策前就购买封闭专属端套餐，导致 Mac 端无法接入开源规则生态。

---

## 二、macOS 平台已收录 11 款代理客户端全量明细表

下表严格核对自本站 [客户端知识库](/clients/)，完整覆盖 macOS 平台已收录的全部 **11 款** 客户端，明确标注底层引擎、支持订阅格式、授权分发方式与官方真实入口：

| 客户端名称（站内档案） | 底层内核 / 引擎 | 原生支持订阅格式 | 核心研究方向与 Mac 适配特征 | 授权与分发渠道 | 官方核验入口 |
|---|---|---|---|---|---|
| [Clash Verge Rev](/clients/clash-verge-rev/) | Mihomo | Clash YAML / Mihomo | 开源主力，原生提供 Apple Silicon 与 Intel 双架构包、Service Mode 及 TUN 支持 | 开源免费（GitHub） | [GitHub 仓库](https://github.com/clash-verge-rev/clash-verge-rev) |
| [v2rayN](/clients/v2rayn/) | sing-box / Xray / V2Ray | sing-box JSON / 通用节点链接 / Base64 / 专属配置 | 多核心自由切换，macOS 新版支持系统代理、TUN 模式与多协议节点管理 | 开源免费（GitHub） | [GitHub 仓库](https://github.com/2dust/v2rayN) |
| [FlClash](/clients/flclash/) | 基于 ClashMeta（详见发行说明） | Clash YAML / Mihomo | 跨桌面与移动统一界面；原仓库已跳转至 `concord-net/FlClash`，注意核对迁移后发行签名 | 开源免费（GitHub） | [GitHub 仓库](https://github.com/concord-net/FlClash) |
| [Clash Nyanpasu](/clients/clash-nyanpasu/) | 多内核架构（详见发行说明） | Clash YAML / Mihomo | 注重桌面配置管理增强与多内核切换，各平台资产按官方发行页核对 | 开源免费（GitHub） | [GitHub 仓库](https://github.com/LibNyanpasu/clash-nyanpasu) |
| [Hiddify / Hiddify App](/clients/hiddify/) | sing-box / Xray | sing-box JSON | 五大平台统一操作逻辑，适合多协议一键导入与轻量自动分流 | 开源免费（GitHub） | [GitHub 仓库](https://github.com/hiddify/hiddify-app) |
| [Karing](/clients/karing/) | sing-box | Clash YAML / Mihomo / sing-box JSON | 以 sing-box 内核兼容 Clash 规则语法并支持多订阅聚合，免转换直接运行 | 开源免费（GitHub） | [GitHub 仓库](https://github.com/KaringX/karing) |
| [Clash Mi](/clients/clash-mi/) | Mihomo | Clash YAML / Mihomo | 同作者团队另一款纯 Mihomo 路线五平台软件，与 Karing 独立演进 | 开源免费（GitHub） | [GitHub 仓库](https://github.com/KaringX/clashmi) |
| [Clash Party（原 Mihomo Party）](/clients/clash-party/) | Mihomo 系（详见发行说明） | Clash YAML / Mihomo | 原 Mihomo Party 更名而来，强调开箱即用覆写与流畅交互，迁移前备份配置 | 开源免费（GitHub） | [GitHub 仓库](https://github.com/mihomo-party-org/clash-party) |
| [Surge Mac](/clients/surge-mac/) | Surge | 通用节点链接 / Base64 / 专属配置 | macOS 原生调试与高性能规则网关，官方购买 FAQ 明确非 Mac App Store 分发 | 官网独立授权付费 | [官方发布说明](https://nssurge.com/support/mac/release-notes/) |
| [SFM（sing-box for macOS）](/clients/sing-box-macos/) | sing-box | sing-box JSON | 官方出品 Apple 原生图形客户端，支持系统网络扩展接管与原生 JSON 配置 | 开源免费（官网/仓库） | [官方 Apple 文档](https://sing-box.sagernet.org/clients/apple/) |
| [v2rayA](/clients/v2raya/) | Xray / V2Ray | 通用节点链接 / Base64 / 专属配置 | 浏览器 Web 控制台模式，适合配合后台服务运行与多端管理 | 开源免费（GitHub） | [GitHub 仓库](https://github.com/v2rayA/v2rayA) |

---

## 三、macOS 11 款客户端深度选型对照与适用人群拆解

在 MacBook 上挑选代理软件，除了看订阅格式是否匹配，还需结合内存续航、Swift/Native 原生集成度以及调试需求做出权衡：

| 用户场景与技术要求 | 推荐首选 | 备选方案 | 选型依据与关键避坑边界 |
|---|---|---|---|
| **日常办公 + 稳定 Clash YAML 分流** | [Clash Verge Rev](/clients/clash-verge-rev/) | [Clash Party](/clients/clash-party/)、[FlClash](/clients/flclash/) | Clash Verge Rev 对 Apple Silicon 优化扎实，菜单栏托盘占用极低，Merge 与 JS 覆写功能完备；FlClash 适合在 Mac 与安卓手机保持统一界面体验的用户 |
| **Apple 原生极简体验 + sing-box 配置** | [SFM（sing-box for macOS）](/clients/sing-box-macos/) | [Karing](/clients/karing/) | SFM 直接对接 macOS Network Extension 与原生态菜单栏界面；若需要同时兼容机场 Clash YAML 与 sing-box JSON 且跨苹果全家桶使用，Karing 更省心 |
| **多协议混用 + Base64 节点管理** | [v2rayN](/clients/v2rayn/) | [Hiddify](/clients/hiddify/) | 当机场只提供 VLESS/Trojan 单节点链接或 Base64 列表时，macOS 新版 v2rayN 可免转换原生导入，并允许随时在 Xray 与 sing-box 核心间切换 |
| **网络抓包调试、HTTPS 解密与高级模块** | [Surge Mac](/clients/surge-mac/) | [Clash Verge Rev](/clients/clash-verge-rev/) | Surge Mac 提供专业级 HTTP/HTTPS 请求检查、重写脚本与网关托管（Ponte/DHCP）能力，但属于官网独立付费授权，且不与 iOS 版 Surge 5 共用许可 |
| **区分同源项目与更名历史** | [Clash Mi](/clients/clash-mi/) | [Clash Nyanpasu](/clients/clash-nyanpasu/) | 注意 Clash Mi（Mihomo 核心）与 Karing（sing-box 核心）是两款不同软件；Clash Party 由 Mihomo Party 更名而来，老用户升级前务必导出配置备份 |
| **无桌面依赖与家庭 Mac mini 服务器** | [v2rayA](/clients/v2raya/) | [SFM](/clients/sing-box-macos/) | 将闲置 Mac mini 作为内网代理网关时，v2rayA 可提供远程浏览器控制面板，无需每次通过 VNC 登录图形桌面操作 |

---

## 四、Apple Silicon 架构适配与 Gatekeeper 安全合规处理

### 4.1 `arm64`（M 系列）与 `x86_64`（Intel）芯片准确选型

自 M1 至 M4 系列芯片普及以来，macOS 已全面进入 ARM64 时代。尽管 Rosetta 2 能够转译运行旧款 Intel x86_64 软件，但对于需要高并发加解密和持续转发网络数据包的代理内核而言，运行在 Rosetta 2 下的 CPU 唤醒次数和电量消耗会显著高于原生二进制。

在 macOS 终端执行以下命令即可一秒确认当前硬件架构与系统版本：

```bash
# 查看硬件架构（Apple Silicon 输出 arm64，Intel Mac 输出 x86_64）
uname -m

# 查看 macOS 完整系统版本与构建号
sw_vers
```

- 当终端输出 `arm64` 时：在 GitHub Releases 中选择文件名包含 `aarch64`、`arm64` 或 `universal` 的 `.dmg` 安装包（例如 `Clash.Verge_x.x.x_aarch64.dmg`）。安装完成后，可以在「活动监视器」的「种类」列确认主程序及后台 `mihomo` / `sing-box` 进程均显示为 **Apple** 而非 **Intel**。
- 当终端输出 `x86_64` 时：务必选择明确标注 `x64`、`x86_64` 或 `amd64` 的安装包，不可安装纯 `arm64` 包。

### 4.2 正确处理 macOS Gatekeeper 隔离与开发者验证弹窗

许多用户在从 GitHub 官方仓库下载开源免费的 `.dmg` 拖入「应用程序」文件夹后，首次双击会遇到系统弹窗：提示 **无法打开应用，因为 Apple 无法检查其是否包含恶意软件**，或者提示 **应用已损坏，应该移到废纸篓**。

这并不是软件真被病毒感染，而是因为开源社区开发者通常没有额外购买商业 Apple Developer ID 每年续费并做公证签名，浏览器在写入文件时自动附加了 `com.apple.quarantine` 扩展隔离属性。

请严格遵守 **先验哈希，再针对单个应用放行，绝不全局关闭系统安全防护** 的安全处置流程：

```bash
# 第一步：对下载的 dmg 文件计算 SHA-256 哈希，并与官方 Release 页面公布的校验值逐字比对
shasum -a 256 ~/Downloads/Clash.Verge_*.dmg

# 第二步：确认安装包来源与哈希完全一致并拖入 /Applications 后，仅清除该应用自身的隔离标记
xattr -dr com.apple.quarantine "/Applications/Clash Verge.app"
```

需要特别警惕两类错误示范：第一，**绝对不要执行** `sudo spctl --master-disable` **全局关闭 Gatekeeper**，这会让所有来历不明的软件获得免检通道，大幅降低整机安全性；第二，如果你从非官方网盘、破解论坛下载到了所谓「Surge Mac 破解版」「免登录版」并触发系统报毒或损坏提示，**必须立刻删除文件**，任何闭源商业软件的篡改包都存在极高的钥匙串密码窃取与流量劫持风险。

### 4.3 老旧客户端彻底卸载、配置备份与系统残留清理

很多用户从早年停更的 ClashX 迁移到 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/) 或 [Clash Party](/clients/clash-party/) 时，只是把新软件拖进应用程序文件夹就开始运行，结果后台仍残留着旧版伴生服务或老规则目录，引发端口占用与 DNS 劫持冲突。在切换主力客户端前，建议按规范完成三步清理与备份：

1. **完整退出并移除旧伴生后台服务**：在旧版客户端偏好设置中先取消「开机自启」与「系统代理」，如果曾经安装过特权辅助工具（Helper Tool）或系统服务模式，先在旧软件界面内执行卸载服务；随后完全退出应用再将其移入废纸篓。
2. **排查残余代理状态与配置目录**：在 macOS 上，代理软件的订阅缓存、个人覆写脚本和日志文件通常存放在用户资源库 `~/Library/Application Support/` 对应应用子目录下。在升级 Clash Party（原 Mihomo Party）或重装 Clash Verge Rev 前，建议先把里面的自定义覆写脚本与规则集单独复制到本地备份文件夹，切忌盲目把旧客户端整个原始数据目录直接覆盖到另一款不同软件的目录中。
3. **验证旧进程与端口彻底释放**：清理完成后，使用终端 `ps aux | grep -E "clash|mihomo|sing-box"` 确认没有孤立的后台核心进程仍在悄悄运行，再启动新客户端导入订阅。

---

## 五、macOS 核心权限与接管机制：System Proxy、Network Extension 与 TUN

### 5.1 两种系统代理机制在 macOS 上的工作边界

在 macOS 上点击开启客户端代理时，背后对应的系统网络行为完全不同：

1. **macOS 系统代理**（System Proxy）：客户端通过系统工具向当前活跃的网络接口（如 `Wi-Fi` 或 `USB 10/100/1000 LAN`）写入本地 HTTP、HTTPS 与 SOCKS5 代理端口。你可以在终端运行 `scutil --proxy` 实时查看系统当前注入的端口状态。这种方式无需额外驱动与特权弹窗，对 Safari、Chrome、Mail 等原生 App 立即生效，但对绝大多数终端 CLI 工具（curl、git、brew）、部分 Electron 开发工具和虚拟机流量完全无效。
2. **TUN 虚拟网卡与 Network Extension 网络扩展**：在系统内核层创建 `utun` 虚拟网卡并接管路由表（或通过 Apple 官方 `NEPacketTunnelProvider` 网络扩展接口）。开启后，macOS 上的所有 TCP 与 UDP 流量（包括命令行、Docker、Xcode 包拉取、游戏与桌面应用）都会统一进入代理内核，再由 Mihomo 或 sing-box 根据规则判断走直连 `DIRECT` 还是转发到代理节点。

### 5.2 Clash Verge Rev 与 SFM 的权限授权细节

- **Clash Verge Rev 开启 TUN 模式**：在「设置 → 系统设置」中先安装并激活 **服务模式**（Service Mode），授权输入当前 Mac 管理员密码后，后台会注册受控的 `launchd` 系统守护服务，此后打开 TUN 模式开关即可无缝创建 `utun` 接口，无需每次重启软件都重复输入密码。开启 TUN 后建议同时核对「系统设置 → 网络 → DNS」是否残留了手动写死的公共 DNS，防止与客户端内置 `fake-ip` 或加密 DNS 模块冲突。
- **SFM 与 Surge Mac 的网络扩展授权**（sing-box for macOS）：采用 Apple 原生网络扩展体系的应用，首次开启接管时会由系统弹出「xxx 想要添加 VPN 配置」以及「系统扩展已被阻止」提示，需前往「系统设置 → 隐私与安全性 → 安全性」允许对应扩展加载，并在「系统设置 → VPN」中查看虚拟隧道开关状态。注意在多开客户端测试时，务必先断开另一款软件的 VPN/TUN 隧道，确保任何时刻只有一个网络扩展接管系统路由。

### 5.3 强制结束导致 Wi-Fi 断网的快速修复命令

如果代理软件在开启系统代理状态下意外崩溃，或者你直接 `kill -9` 强杀了进程，macOS 网络设置中的 `HTTP / HTTPS / SOCKS` 代理开关可能来不及清除，导致所有网页打不开。除了进入「系统设置 → 网络 → Wi-Fi → 详细信息 → 代理」逐一关闭三个开关外，还可以直接在终端使用 `networksetup` 一键清理（以常见 `Wi-Fi` 接口为例）：

```bash
# 快速清空 macOS Wi-Fi 接口残留的系统代理配置
networksetup -setwebproxystate "Wi-Fi" off
networksetup -setsecurewebproxystate "Wi-Fi" off
networksetup -setsocksfirewallproxystate "Wi-Fi" off

# 检查是否已全部清理干净
scutil --proxy
```

### 5.4 Surge Mac 与开源 Clash / sing-box 客户端的定位与迁移评估

在 macOS 平台上，不少老用户会纠结是否值得花费数十美元购买商业软件 [Surge Mac](/clients/surge-mac/)，还是直接使用开源免费的 [Clash Verge Rev](/clients/clash-verge-rev/) 或 [SFM（sing-box for macOS）](/clients/sing-box-macos/)。从技术资料与工程实战角度看，两者的边界非常清晰：

1. **分发通道与授权隔离边界**：Surge 官方购买 FAQ 明确说明 Surge Mac **并非通过 Mac App Store 分发**，而是从开发者官网获取独立安装包；同时 macOS 授权与 iOS 端的 Surge 5 授权相互独立，购买 iOS 版并不附带 Mac 端使用资格。相比之下，Clash Verge Rev、FlClash、v2rayN、Karing 与 SFM 均采用开源免费模式，在多台自有 Mac 与跨平台设备上没有任何设备激活数或升级订阅费用负担。
2. **日常翻墙分流 vs 专业抓包与网关能力**：如果你需要的是稳定的机场节点导入、规则自动分流、AI 策略组固定出口与命令行 TUN 接管，开源的 Clash Verge Rev（Mihomo 内核）和 Karing / SFM（sing-box 内核）在协议覆盖度（包括 VLESS REALITY、Hysteria 2 等现代协议）和更新速度上完全胜任，且不需要额外维护昂贵的商业许可证。Surge Mac 的真正不可替代性体现在 HTTP/HTTPS 深度抓包分析、重写脚本调试、模块（sgmodule）生态以及作为家庭 Mac mini 无头主网关（结合 Ponte 异地组网与 DHCP 接管）的高级网络开发场景。
3. **跨客户端迁移注意事项**：若计划从旧版 ClashX 或商业客户端迁移到 Clash Verge Rev / Clash Party，切忌直接把整份旧 YAML 配置强行覆盖新客户端，建议直接导入机场原生最新 Clash 订阅地址，再将原有的自定义直连域名与策略组规则抽离成独立 Merge 或 JS 覆写脚本，避免陈旧内核字段导致启动失败。

### 5.5 macOS 专用全局 Merge 覆写参考（保护局域网投屏与 Apple 生态）

开启 Clash Verge Rev 的 TUN 与 Fake-IP 模式后，如果不额外排除本地 mDNS 与 Apple 推送域名，偶尔会影响隔空投送（AirDrop）、接力（Handoff）或局域网 Time Machine 备份。推荐在订阅扩展的 Merge 配置中补充以下直连与豁免片段：

```yaml
# macOS 专属 Merge 片段：确保局域网发现与 Apple 推送通道直连不受 Fake-IP 干扰
prepend-rules:
  - DOMAIN-SUFFIX,local,DIRECT
  - IP-CIDR,192.168.0.0/16,DIRECT,no-resolve
  - IP-CIDR,10.0.0.0/8,DIRECT,no-resolve
  - IP-CIDR,172.16.0.0/12,DIRECT,no-resolve

dns:
  fake-ip-filter:
    - "*.local"
    - "localhost.ptlogin2.qq.com"
    - "time.apple.com"
    - "*.push.apple.com"
```

通过将 `time.apple.com` 与推送域名放进 `fake-ip-filter`，既能保证 iMessage、FaceTime 与系统时间校准始终使用真实 IP 响应，又不会影响主规则对海外生产力服务的代理分流。

---

## 六、Mac 开发者终端与工程生态实战：`~/.zshrc`、Homebrew、Docker 与 Xcode

对于使用 MacBook 进行开发的工程师而言，很多时候并不希望整机长期开启 TUN（以免影响企业内网 VPN、局域网投屏或 iOS 真机调试），而是希望在需要时让命令行、Homebrew、Git 与容器精准走代理。下面给出经过工程验证的无侵入配置方案。

### 6.1 在 `~/.zshrc` 中封装按需启停的终端代理函数

切勿在 `~/.zshrc` 顶层直接写死永久 `export http_proxy=...`，否则当你的客户端关闭或切换端口时，终端里所有 `curl`、本地测试服务请求甚至本地开发服务器都会报错挂死。最优雅的做法是把按需切换函数写入 `~/.zshrc`（端口请根据自己实际使用的客户端调整，例如 Clash Verge Rev 默认常见为 `7897` 或 `7890`，v2rayN 默认常为 `10808` 或 `10809`）：

```bash
# 将以下函数追加到 ~/.zshrc 末尾
proxy_on() {
  local port="${1:-7897}"
  export http_proxy="http://127.0.0.1:${port}"
  export https_proxy="http://127.0.0.1:${port}"
  export all_proxy="socks5://127.0.0.1:${port}"
  export HTTP_PROXY="$http_proxy"
  export HTTPS_PROXY="$https_proxy"
  export ALL_PROXY="$all_proxy"
  # 关键保护：确保本机回环与内网段绝对不经过代理，防止本地微服务与公司内网失联
  export no_proxy="localhost,127.0.0.1,::1,10.0.0.0/8,172.16.0.0/12,192.168.0.0/16,.local"
  export NO_PROXY="$no_proxy"
  echo "终端代理已启用 -> 127.0.0.1:${port}"
}

proxy_off() {
  unset http_proxy https_proxy all_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY no_proxy NO_PROXY
  echo "终端代理已关闭"
}
```

保存后执行 `source ~/.zshrc`。日常需要加速拉取 GitHub 或海外资源时输入 `proxy_on`（或者指定端口 `proxy_on 7890`），用完输入 `proxy_off` 即可干干净净恢复直连。

### 6.2 Homebrew、Git 与开发工具链的精细配合

1. **Homebrew 包管理器**（`brew install` / `brew update`）：Homebrew 底层通过 `curl` 与 `git` 拉取 Formulae 和二进制 Bottle。启用 `proxy_on` 后直接执行 `brew update` 即可无缝加速；若平时开启了规则模式下的 TUN，则连 `proxy_on` 都不必敲，注意将常见国内源码加速域名保留在直连或按需关闭避免重复绕路。
2. **Git 协议区分**（HTTPS 与 SSH）：在终端执行 `proxy_on` 会加速 `git clone https://...`，但 **不会加速** `git@github.com:...` 这种 SSH 协议。如果企业内网限制 SSH 22 端口或直连较慢，可配置 `~/.ssh/config` 让 GitHub 走 SSH over HTTPS 443 端口并挂接本地 SOCKS5 代理：
   ```text
   Host github.com
     Hostname ssh.github.com
     Port 443
     User git
     ProxyCommand nc -X 5 -x 127.0.0.1:7897 %h %p
   ```
3. **Xcode 与 Swift Package Manager**（SPM）：在构建大型 iOS/macOS 工程拉取 GitHub Swift 依赖时，GUI 界面的 Xcode 并不总是稳定继承终端环境变量。工程实践中最稳妥的办法是在构建前先运行 `xcodebuild -resolvePackageDependencies` 配合终端 `proxy_on`，或者临时开启客户端 **TUN 模式** 并在规则中将 `github.com`、`objects.githubusercontent.com`、`developer.apple.com` 置入可靠节点，即可避免 Xcode 长期卡在 `Fetching packages` 进度条。

### 6.3 Docker Desktop for Mac 与 OrbStack 镜像拉取代理

很多 Mac 开发者疑惑「终端已经 `proxy_on` 了，为什么执行 `docker pull` 依然超时？」这是因为在 macOS 上运行的 Docker 引擎驻留在独立的 Linux 虚拟机中，CLI 客户端只是给 Daemon 发指令，真正发起出站下载请求的是虚拟机内的 `dockerd`。

安全且稳妥的打通方式有两种：
- **方式一**（推荐）：在客户端开启 TUN 模式，并在规则模式中把 Docker Registry 相关域名归入海外代理策略组。在 [Clash Verge Rev](/clients/clash-verge-rev/) 开启 Service Mode 与 TUN 后，OrbStack 或 Docker Desktop（使用主机网络栈桥接时）的出站镜像拉取流量通常可直接由系统级虚拟网卡捕获并按规则分流。
- **方式二**：在 Docker Desktop / OrbStack 网络设置中显式填写代理。打开 Docker Desktop 的 `Settings → Resources → Proxies`，开启 Manual proxy configuration，在 HTTP/HTTPS Proxy 中填入 `http://host.docker.internal:7897`（注意端口与客户端一致，同时需在代理客户端打开「允许局域网连接 / Allow LAN」，让来自虚拟机网桥的请求能接入本地端口），并将 `localhost,127.0.0.1,.local` 加入 Bypass 列表。完成后点击 `Apply & restart` 重启引擎生效。**注意：若启用了 Allow LAN 局域网连接，务必确认 Mac 系统防火墙处于开启状态或未处在不可信公共 Wi-Fi 下**，以免同网段陌生设备蹭用你的本地代理端口。

### 6.4 Python、Node.js、Rust Cargo 与桌面 AI 客户端代理配合

除了基础 Shell、Homebrew 与 Docker 外，Mac 工程师在日常使用语言包管理器与桌面 AI 工具时，还需注意四项高频细节：

1. **Python `uv`、`pip` 与虚拟环境**：在使用 `uv` 或 `pip` 从 PyPI 官方源拉取含原生扩展的包或从 GitHub 安装源码包时，启用终端 `proxy_on` 即可顺利接管；若日常使用国内合规 PyPI 镜像，切记不要在全局永久导出代理变量，否则反而会使国内镜像回源变慢。
2. **Node.js `npm`、`pnpm` 与 Electron 应用启动参数**：Node.js 原生生态对 `HTTPS_PROXY` 支持成熟，但在使用某些基于 Electron 的桌面开发工具或本地调试 Chromium 时，若未开启系统级 TUN，部分应用可能忽略环境代理。此时既可在终端配合 `--proxy-server="http://127.0.0.1:7897"` 显式拉起，也可直接切换至 Clash Verge Rev 的 TUN 模式一劳永逸接管。
3. **Rust `cargo` 与 Go `go get` 模块拉取**：`cargo` 底层依赖 libcurl / git 拉取 crates.io 索引与依赖仓库，`go` 则在拉取未命中 `GOPROXY` 的私有或海外仓库时使用 `HTTPS_PROXY`。两者均完美兼容上文 `~/.zshrc` 中的 `proxy_on` 辅助函数；当使用国内 `GOPROXY` 或 crates 镜像时，同样建议保持关闭或依靠 Clash 规则模式中的直连规则分流。
4. **本地大模型推理服务防绕路**（`Ollama` / `LM Studio`）：许多 Apple Silicon Mac 用户利用统一内存优势在本地跑 Ollama（默认监听 `127.0.0.1:11434`）。确保 `no_proxy` 包含 `localhost,127.0.0.1,::1` 是防止本地 Python 脚本调用本地模型时错把请求丢给代理端口触发 `502 Bad Gateway` 的关键。

---

## 七、macOS 生态深度调优：iCloud 私有中继、Apple 服务分流与续航管理

除了终端开发环境外，macOS 的原生系统服务也经常与代理软件的规则和 DNS 产生微妙交互，做好以下三项调优能大幅提升长期稳定性：

1. **停用或避让 iCloud 私有中继**（iCloud Private Relay）：如果订阅了 iCloud+ 并开启了「私有中继」，Safari 的流量会尝试经过 Apple 双跳加密中继，与本地 Clash / sing-box 的规则分流和 DNS 拦截直接冲突，轻则导致规则模式分流失效、国内网站变慢，重则导致 Safari 无法打开网页。使用第三方代理客户端时，建议在「系统设置 → Apple 账户 → iCloud → 专用代理」中关闭该功能，由本地规则统一托管。
2. **Apple 国区服务与系统更新直连优化**：确保配置规则库中将 `apple.com`、`icloud.com`、`mzstatic.com`、`swscan.apple.com` 等国内 CDN 节点丰富的域名维持合理分流策略——例如国内区 App Store 下载、macOS 系统安装包更新与 iCloud 同步如果误走境外机场节点，不仅速度慢，还会白白耗尽几十 GB 的套餐月流量。
3. **Apple Silicon 睡眠唤醒与 `utun` 路由排错指令**：当 MacBook 合盖休眠数小时再打开时，部分长连接和本地 DNS 缓存可能陈旧失效。遇到异常断流时，不要盲目重启电脑，打开终端运行以下三条诊断命令即可在十秒内定位是路由表冲突、DNS 异常还是端口被占用：

```bash
# 1. 检查当前系统活跃 utun 虚拟接口与 IP 分配
ifconfig | grep -A 3 "utun"

# 2. 检查当前 macOS 实际生效的 DNS 解析器列表
scutil --dns | head -n 40

# 3. 排查本地代理端口（如 7897 / 7890 / 10808）具体被哪个进程占用
lsof -nP -iTCP:7897 -sTCP:LISTEN
```

### 7.2 多网卡服务顺序、企业 VPN 共存与路由表查验

在日常移动办公中，MacBook Pro 常常同时连接公司 Wi-Fi、外接显示器网口（USB LAN）以及公司内部 VPN（如 WireGuard、OpenVPN 或 Cisco 客户端）。一旦物理网卡与多个 `utun` 虚拟接口的路由优先级发生冲突，就会出现「公司内网打不开，外网也跟着掉线」的窘境。工程上可以通过以下三步稳妥化解：

1. **调整系统网络服务优先级**：打开「系统设置 → 网络」，点击右下角操作菜单中的「设定服务顺序」，把主力有线网卡或主要 Wi-Fi 拖动到最高优先级，避免插着手机 USB 热点或闲置虚拟网卡时系统默认出口飘忽不定。
2. **公司 VPN 与代理客户端分时或分流隔离**：大多数企业 VPN 会注入高优先级默认路由或专用 DNS 服务器。如果你只需要访问公司内网，最省心的做法是暂时关闭代理软件的 TUN 模式，改为仅使用「系统代理 + 规则模式」并将公司内网域名全部放入 `DIRECT` 直连列表和 `fake-ip-filter` 中；反之如果必须同时在线，应核对两端虚拟网卡分配的子网段是否重叠。
3. **利用终端路由表与抓包验证真实出口**：怀疑某条流量到底走了物理网卡直连还是代理隧道时，可以直接打印 macOS IPv4 路由表和解析结果进行事实验证：

```bash
# 查看当前 macOS 默认路由与 utun 接口优先级
netstat -rn -f inet | head -n 25

# 测试特定域名在系统解析下返回的 IP（检查是否命中 198.18.0.0/16 Fake-IP 网段）
dscacheutil -q host -a name example.com
```

如果发现公司内网域名在终端解析出 `198.18.x.x` 段地址，说明它错误地进入了 Clash 的 Fake-IP 池且未命中直连白名单，只需把该企业域名通配符加入 `dns.fake-ip-filter` 并重载配置即可立刻恢复正常解析。

### 7.3 Apple Silicon Mac 首装验收与日常维护五步清单

为了避免在日常办公或紧急会议前突然遇到网络异常，新装或升级完 macOS 客户端后建议按以下五步完成验收：

1. **核验原生 ARM64 进程状态**：打开「活动监视器」，搜索主程序与底层核心（如 `mihomo` 或 `sing-box`），确认「种类」均显示为 Apple（M 系列芯片）而非 Intel 转译，避免不必要的高耗电与发热。
2. **确认单一网络扩展与单核心运行**：打开「系统设置 → VPN」以及菜单栏右上角状态栏，核对同一时刻只有一款代理工具处于连接状态，避免双核心抢占 `7890`/`7897`/`10808` 端口或重复创建 `utun` 网卡。
3. **验证规则模式分流与终端函数**：将代理模式保持在规则模式（Rule），用 Safari 打开国内网站与海外技术站点验证分流是否准确；同时在终端测试 `proxy_on` 与 `proxy_off` 是否能干净切入与退出代理环境变量，确认本地 `Ollama` 或开发端口命中 `no_proxy` 直连豁免。
4. **校准订阅更新周期与私密链接保护**：将机场订阅自动更新间隔设为 12 至 24 小时一次，切忌频繁手动刷新或将订阅 URL 贴入不明公网在线转换网页；若遇到格式不匹配，参考 [订阅转换安全手册](/clash/subconverter-safety/) 选择原生多格式客户端（如 [Karing](/clients/karing/) 或 [v2rayN](/clients/v2rayn/)）或本地容器处理。
5. **留存系统代理快速复位意识**：遇到软件异常闪退导致网页全部失联时，优先通过终端执行 `networksetup` 清空残留的 Wi-Fi 代理开关或重开一次客户端再正常退出，无需盲目重启电脑或重置整个网络配置文件。

---

## 八、macOS 多客户端共存与疑难排错速查清单

当 Mac 上出现网页加载转圈、iCloud 同步卡顿或企业 VPN 无法连接时，请按从底层到应用层的顺序逐一排查：

| 异常现象 | 最常见底层根因 | 可执行定位与修复动作 |
|---|---|---|
| 开启代理后所有节点显示超时 | 系统时间偏差、TLS 握手阻断或旧版客户端不支持 VLESS/Hysteria 2 | 打开「系统设置 → 通用 → 日期与时间」开启自动设置；确认已迁移至 Mihomo 或 sing-box 核心最新版；对照 [节点全超时排错指南](/help/node-timeout/) |
| 微信、钉钉或企业内网网站打不开或变慢 | 错把代理模式选成了「全局（Global）」，或分流规则库丢失 | 将顶部模式切回「规则（Rule）」；更新远程规则集；检查企业内网域名是否已加入直连规则或 `fake-ip-filter` |
| 开启 TUN 后部分局域网打印机、NAS 或 AirDrop 异常 | TUN 接管了多播或私有网段流量，或 Fake-IP 缓存与本地 mDNS 冲突 | 检查配置文件中 `skip-proxy` 或 `tun.route-exclude-address` 是否已豁免 `192.168.0.0/16`、`10.0.0.0/8` 与 `224.0.0.0/4`，参考 [DNS 泄漏与劫持排错](/help/dns-leak-hijack/) |
| 退出客户端后 Safari 和系统完全上不了网 | 非正常退出导致系统代理开关残留为开启状态 | 执行前文 `networksetup` 三条关闭命令或重新打开客户端再正常关闭「系统代理」开关 |
| 安装多个同类客户端后突然频繁断流 | 两个核心同时抢占同一本地端口（如 7890）或同时挂载了两个 `utun` 接口 | 检查菜单栏右上角状态栏图标，彻底退出多余的代理软件与第三方 VPN；参考 [系统代理冲突排查](/help/system-proxy-conflict/) |
