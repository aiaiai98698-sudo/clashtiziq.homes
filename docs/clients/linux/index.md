---
title: "Linux 桌面与网关代理客户端指南：Clash Verge Rev、v2rayA 与 sing-box"
h1: "Linux 桌面与网关代理客户端指南：Clash Verge Rev、v2rayA 与 sing-box"
breadcrumbTitle: "Linux 客户端"
description: "Linux 平台收录 10 款已核验代理客户端（Clash Verge Rev、v2rayA、sing-box、FlClash 等），详解 systemd 无头守护、v2rayA TProxy/Redirect、nftables 透明代理与 APT/Docker 代理配置。"
category: "分平台客户端指南"
evidenceBadge: "收录 10 款 Linux 客户端"
sourceNote: "通用机场代理客户端知识库 V2.0 + 34 家机场兼容台账"
schemaType: "CollectionPage"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "Ubuntu、Debian、Arch 等 Linux 桌面用户首选哪款代理客户端？"
    a: "如果机场提供标准 Clash YAML 或 Mihomo 订阅，优先选择打包完善且带系统服务模式（TUN）的 Clash Verge Rev、FlClash、Clash Nyanpasu 或 Clash Party（原 Mihomo Party）；如果习惯直接管理通用节点链接与 sing-box 配置，可选择 v2rayN（Linux 版）、Karing、Hiddify 或官方 sing-box for Desktop。"
  - q: "没有桌面环境的纯命令行 Linux 服务器（VPS 或本地工控机）用什么方案最合适？"
    a: "无头（Headless）服务器或家庭网关推荐两条路径：一是部署自带浏览器 WebUI 的 v2rayA，通过局域网访问或 SSH 隧道远程点选节点并一键接管透明代理；二是使用 systemd 托管纯命令行内核（如 mihomo 或 sing-box），配合只监听本机的外部面板与 nftables 规则运行。"
  - q: "在 Linux 上开启 Clash Verge Rev 的系统代理后，为什么终端里的 curl、git 和 apt 依然直连甚至超时？"
    a: "因为 Linux 桌面环境（GNOME / KDE）的图形系统代理设置并不会自动注入到交互式 Shell 进程或 root 权限的包管理器中。命令行工具需要读取 http_proxy、https_proxy 与 ALL_PROXY 环境变量，而 apt 与 dockerd 更是以独立系统服务或 root 身份运行，必须分别配置专属代理文件或改用 TUN 全局虚拟网卡接管。"
  - q: "v2rayA 中的 TProxy 模式和 Redirect 模式在 Linux 上有什么核心区别？"
    a: "Redirect 模式只擅长转发 TCP 流量，对 UDP 流量及现代 QUIC/HTTP3、在线游戏或 DNS 转发支持有限；TProxy 模式则能在不破坏原始数据包目标地址的前提下同时透明劫持 TCP 与 UDP 流量，是现代 Linux 内核与网关部署的首选，但对内核模块与路由表标记要求更严格。"
  - q: "为什么 Docker 拉取海外镜像时，明明终端已经 export 了 http_proxy 却依然超时？"
    a: "docker pull 命令只是通过本地 Socket 向后台运行的 dockerd 守护进程发指令，真正建立外部 TCP 连接下载镜像的是 systemd 托管的 dockerd 后台服务，它完全读不到当前用户终端里的环境变量。必须在 /etc/systemd/system/docker.service.d/ 目录下创建 http-proxy.conf 并重载 daemon 才能生效。"
  - q: "Ubuntu 系统开启透明代理或 sing-box TUN 后，为什么经常与 systemd-resolved 的 53 端口冲突？"
    a: "Ubuntu 及多数现代发行版默认由 systemd-resolved 监听本地 127.0.0.53:53 并接管 /etc/resolv.conf。若代理核心尝试直接绑定 0.0.0.0:53 或与系统的 DNS Stub 形成回环，就会导致端口占用报错或域名解析死锁。正确做法是让代理核心绑定非 53 高位端口由防火墙重定向，或按规范在 resolved.conf 中显式调整 DNSStubListener 与上游指向。"
  - q: "Clash Nyanpasu、Clash Party 和 Clash Verge Rev 之间怎么区分，老配置能直接通用吗？"
    a: "三者都是围绕 Clash YAML 与 Mihomo 生态构建的开源桌面端（其中 Clash Party 原名为 Mihomo Party，已完成项目更名）。它们的底层核心思路相通，但应用偏好设置、本地目录结构、合并规则与 JavaScript 覆写引擎细节各有差异，跨客户端迁移时不能直接复制整个数据目录，应导出纯订阅链接或标准化 YAML 配置再分别导入。"
  - q: "Linux 下的 AppImage、deb、rpm 和 AUR 安装包，哪种在开启 TUN 模式时最省心？"
    a: "原生的系统包格式（Ubuntu/Debian 的 .deb、Fedora/RHEL 的 .rpm 或 Arch AUR 编译包）通常能自动注册并安装用于提权的 systemd 服务单元，点击开关即可启用 TUN 模式；免安装单文件 AppImage 虽然便携，但往往缺少 FUSE 运行库或需要手动给内嵌核心二进制授予 CAP_NET_ADMIN 能力才能免密拉起虚拟网卡。"
  - q: "在 Linux 上配置无头 Web 管理端（如 v2rayA 或 Mihomo External Controller）有哪些安全红线？"
    a: "绝对不要在存在公网 IP 或面向不可信局域网的服务器上将 2017 端口（v2rayA）或 9090 端口（Clash API）直接裸露监听在 0.0.0.0 且不设强密码。正确姿势是让控制面仅绑定 127.0.0.1，再通过本地 SSH 端口转发（ssh -L）或 WireGuard/Tailscale 加密内网访问管理面板。"
  - q: "sing-box for Desktop（SFL）和命令行安装使用的 sing-box 内核是一个东西吗？"
    a: "不是同一个交付形态。sing-box for Desktop（官方目录称 SFW/SFL 等图形端）提供带托盘与配置界面的桌面图形应用；而命令行版 sing-box 是通过包管理器或 Releases 二进制发布的纯核心守护程序。两者虽共用 sing-box JSON 配置体系，但安装命令、systemd 服务名与权限配置方式不应混用。"
relatedLinks:
  - label: "返回 28 款客户端全景知识库"
    href: "/clients/"
  - label: "Clash 订阅导入新手完整教程"
    href: "/clash/subscription-guide/"
  - label: "Clash 内核演进与 Mihomo / sing-box 对比"
    href: "/clash/mihomo-core/"
  - label: "TUN 模式与 DNS 原理百科"
    href: "/wiki/tun-and-dns/"
  - label: "OpenWrt 软路由代理插件指南"
    href: "/clients/openwrt/"
  - label: "系统代理冲突排查指南"
    href: "/help/system-proxy-conflict/"
---

# Linux 桌面与网关代理客户端指南：Clash Verge Rev、v2rayA 与 sing-box

## 一、Answer-First 平台选型结论

在六大操作系统中，Linux 承载了最极端的两类代理需求：一类是运行 Ubuntu、Debian、Fedora 或 Arch Linux 的**程序员桌面工作站**，日常痛点是解决浏览器、终端命令行、Git、APT 包管理器与 Docker 守护进程的统一代理；另一类是没有图形界面的**无头服务器**（Headless Server）、树莓派与 x86 家庭透明网关，核心诉求是开机自启 `systemd` 守护、Web 远程管理与 `nftables` / `TProxy` 全网段透明分流。

本站已为 **Linux** 平台核对并建档 **10 款** 开源代理客户端，覆盖桌面图形化与服务端 Web/核心两大路线：

1. **桌面工作站**（提供 Clash YAML 订阅）：首选 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)、[Clash Nyanpasu](/clients/clash-nyanpasu/)、[Clash Party（原 Mihomo Party）](/clients/clash-party/) 或 [Clash Mi](/clients/clash-mi/)。它们提供开箱即用的托盘管理、系统代理一键切换、TUN 服务模式安装及 YAML 覆写能力。
2. **桌面工作站**（通用节点链接 / sing-box 生态）：首选多核心的 [v2rayN](/clients/v2rayn/)、全平台跨端统一规则的 [Karing](/clients/karing/)、简洁一键连接的 [Hiddify](/clients/hiddify/)，或官方出品的 [sing-box for Desktop](/clients/sing-box-desktop/)。
3. **无头服务器与旁路透明网关**：首选自带浏览器 WebUI 的 [v2rayA](/clients/v2raya/)，或者直接使用 `systemd` 托管原生 `mihomo` / `sing-box` 二进制核心搭配 `nftables` 规则实现零桌面依赖的透明网关。

> [!IMPORTANT]
> 购买机场套餐前同样须先核实订阅开放范围：本站 34 家机场台账显示，只有开放第三方标准订阅（Clash YAML、Base64 或 sing-box JSON）的机场（如 [光速云](/brands/guangsuyun/)、[小明 Cloud](/brands/xiaoming-cloud/) 等）才能顺畅部署到 Linux 桌面端、无头服务器或透明网关；仅提供 Windows/macOS 专属客户端而不下发标准订阅链接的品牌往往难以在纯 Linux 环境使用。购前可核查 [兼容 Clash 订阅机场汇总](/clash/compatible-airports/)。

---

## 二、Linux 平台 10 款已收录客户端全景对比表

以下清单严格核对自本站 `data/clients.json` 知识库，所有项目仓库、底层引擎、订阅格式与关键平台说明均已实查确认：

| 客户端名称 | 站内档案 | 覆盖平台范围 | 底层核心 | 支持订阅格式 | 核心定位与架构特点 | 官方项目入口 |
|---|---|---|---|---|---|---|
| Clash Verge Rev | [Clash Verge Rev 档案](/clients/clash-verge-rev/) | Windows、macOS、Linux | Mihomo | Clash YAML / Mihomo | 桌面主力图形端，Tauri 架构轻量省内存，支持系统代理与服务模式 TUN | [GitHub 官方仓库](https://github.com/clash-verge-rev/clash-verge-rev) |
| v2rayN | [v2rayN 档案](/clients/v2rayn/) | Windows、macOS、Linux | sing-box / Xray / V2Ray | sing-box JSON / 通用节点链接 / Base64 | 经典多核心桌面管理端，支持 Linux 跨平台运行，注意核对各核心参数差异 | [GitHub 官方仓库](https://github.com/2dust/v2rayN) |
| FlClash | [FlClash 档案](/clients/flclash/) | Windows、macOS、Android、Linux | 基于 ClashMeta（详见发行说明） | Clash YAML / Mihomo | Flutter 跨四端统一界面，原仓库 `chen08209/FlClash` 已跳转至 `concord-net/FlClash` | [GitHub 官方仓库](https://github.com/concord-net/FlClash) |
| Clash Nyanpasu | [Clash Nyanpasu 档案](/clients/clash-nyanpasu/) | Windows、macOS、Linux | 多内核（详见官方发行说明） | Clash YAML / Mihomo | 侧重桌面配置链增强、多内核切换管理与独立配置迁移能力 | [GitHub 官方仓库](https://github.com/LibNyanpasu/clash-nyanpasu) |
| Clash Party（原 Mihomo Party） | [Clash Party 档案](/clients/clash-party/) | Windows、macOS、Linux | 详见官方发行说明 | Clash YAML / Mihomo | 原名 Mihomo Party 已更名 Clash Party，支持强力覆写；Linux 包按发行版核对 | [GitHub 官方仓库](https://github.com/mihomo-party-org/clash-party) |
| Hiddify（Hiddify App） | [Hiddify 档案](/clients/hiddify/) | Windows、macOS、Android、iOS/iPadOS、Linux | sing-box / Xray | sing-box JSON | 跨五大平台开源客户端，界面极简，适合快速配置导入 | [GitHub 官方仓库](https://github.com/hiddify/hiddify-app) |
| Karing | [Karing 档案](/clients/karing/) | Windows、macOS、Android、iOS/iPadOS、Linux | sing-box | Clash YAML / Mihomo / sing-box JSON | 基于 sing-box 的多订阅中枢，同时兼容 Clash 与 sing-box 路由规则 | [GitHub 官方仓库](https://github.com/KaringX/karing) |
| Clash Mi | [Clash Mi 档案](/clients/clash-mi/) | Windows、macOS、Android、iOS/iPadOS、Linux | Mihomo | Clash YAML / Mihomo | 极简跨五平台 Mihomo 客户端，与 Karing 同作者系但属独立软件实体 | [GitHub 官方仓库](https://github.com/KaringX/clashmi) |
| v2rayA | [v2rayA 档案](/clients/v2raya/) | Linux、Windows、macOS（兼顾部分路由与网关） | Xray / V2Ray | 通用节点链接 / Base64 / 专属配置 | 主打无头主机与家庭网关的 WebUI 管理端，原生适配透明代理 | [GitHub 官方仓库](https://github.com/v2rayA/v2rayA) |
| sing-box for Desktop（SFL） | [sing-box Desktop 档案](/clients/sing-box-desktop/) | Windows、Linux | sing-box | sing-box JSON | 官方桌面图形端，须与命令行 `sing-box` 核心程序区分安装方式 | [sing-box 官方目录](https://sing-box.sagernet.org/clients/) |

### 2.1 十款 Linux 客户端深度选型与架构对比

Linux 用户往往同时在桌面工作站、远程开发机与边缘网关之间切换，仅靠一张清单难以看清每款软件的真实边界。按底层技术路线拆分，十款客户端可清晰归入三大阵营：

1. **Clash YAML / Mihomo 桌面图形阵营**（5 款）：
   - [Clash Verge Rev](/clients/clash-verge-rev/) 是目前 Linux 桌面端综合完成度最高的 Tauri 架构客户端，内存占用显著低于传统 Electron 应用，原生提供系统服务模式（Service Mode）来免密托管 TUN 虚拟网卡，并且支持全局 Merge 与 JavaScript 脚本覆写，最适合日常办公与编程主力桌面。
   - [Clash Nyanpasu](/clients/clash-nyanpasu/) 同样主打桌面配置增强，特色在于强调多内核切换调度、配置链式合并与迁移管理，适合习惯在不同版本核心间对比测试的高阶用户。
   - [Clash Party](/clients/clash-party/) 前身为社区熟知的 **Mihomo Party**，已完成正式项目更名；它的界面对覆写与内核参数暴露非常直观，升级或按旧版教程迁移时需注意做好本地配置备份，各 Linux 发行版安装包需按官方发布页核实。
   - [FlClash](/clients/flclash/)（注意原仓库 `chen08209/FlClash` 已跳转至 `concord-net/FlClash`）与 [Clash Mi](/clients/clash-mi/) 则代表了全平台界面统一路线：前者基于 Flutter 横跨 Windows、macOS、Android 与 Linux，后者由 Karing 团队独立维护并覆盖五大平台，均适合在手机与 Linux 笔记本之间保留完全一致的操作直觉。
2. **sing-box 与 Xray 多协议阵营**（4 款）：
   - [v2rayN](/clients/v2rayn/) 在新版跨平台重构后正式支持 Linux 桌面，保留了桌面端最强的单节点 URI 管理、订阅分组与 Xray/sing-box 多核心自由切换能力；注意同一节点从 Xray 切换到 sing-box 后若连接失败，应排查 TLS 指纹与传输参数映射差异。
   - [Karing](/clients/karing/)（基于 sing-box）和 [Hiddify](/clients/hiddify/)（集成 sing-box 与 Xray）共同覆盖五大操作系统：Karing 擅长把 Clash YAML 与 `sing-box JSON` 多订阅融于一体，Hiddify 则追求零学习门槛的一键连接。
   - [sing-box for Desktop](/clients/sing-box-desktop/) 是官方直出的图形端（目录标记为 SFL/SFW），严格执行原生 `sing-box JSON` 规范，与服务器通过包管理器安装的命令行 `sing-box` 二进制核心属于不同交付形态，不应混用安装命令。
3. **无头服务器与透明网关独占阵营**（1 款）：
   - [v2rayA](/clients/v2raya/) 是十款收录方案中唯一从第一天起就围绕「无桌面环境、浏览器 Web 遥控与 Linux 内核透明代理」设计的工具。无论设备是只插了网线的树莓派、PVE 虚拟机里的 Debian 容器宿主机，还是没有安装 X11/Wayland 桌面环境的开发机，都能通过一条服务命令直接跑起完整透明代理。

---

## 三、Linux 桌面端发行版打包形态与非 Root 提权（TUN）实战

与 Windows 只有 `.exe` 安装包不同，Linux 发行版百花齐放，从官方 GitHub Releases 下载客户端时常会遇到 `.deb`、`.rpm`、`AppImage`、`.tar.gz` 甚至 Arch AUR 多种形态，选错格式往往会导致托盘消失、无法开机自启或 TUN 开关灰色不可点。

### 3.1 四类常见 Linux 安装包选型对照

| 分发包类型 | 适用发行版 | 优缺点与图形权限表现 | 推荐指数 |
|---|---|---|---|
| `.deb` 安装包 | Ubuntu、Debian、Linux Mint、Pop!_OS | 由 `apt` 或 `dpkg` 原生接管依赖与菜单快捷方式，通常自带或易部署 TUN 系统服务脚本 | **Ubuntu / Debian 首选** |
| `.rpm` 安装包 | Fedora、RHEL、openSUSE、Rocky Linux | 与 `dnf` / `zypper` 契合度高，文件权限与桌面图标集成完善 | **Fedora 系首选** |
| Arch AUR（如 `-bin` 包） | Arch Linux、Manjaro、EndeavourOS | 社区维护 PKGBUILD，自带标准 `systemd` 服务文件与依赖补全（装前务必审阅 `PKGBUILD` 来源指向官方 Release） | **Arch 系首选** |
| `.AppImage` 单文件 | 全发行版通用便携运行 | 无需安装即可双击运行，但 Ubuntu 22.04/24.04 往往默认缺 `libfuse2` 无法启动，且沙盒内嵌二进制可能缺少系统级 TUN 权限 | 仅作临时便携备选 |

### 3.2 Wayland 桌面托盘消失与普通用户免密开启 TUN 的解法

1. **GNOME / Wayland 托盘图标不可见**：现代 Ubuntu（默认 GNOME + Wayland）原生砍掉了旧版系统托盘区，导致最小化客户端后找不到图标。只需安装官方认可的 `gnome-shell-extension-appindicator` 扩展并在系统扩展管理器中启用，即可正常显示 Clash Verge Rev、FlClash 或 v2rayN 的状态栏托盘菜单。若遇到部分基于 Electron/Tauri 的旧版客户端在 Wayland 下窗口黑屏或缩放模糊，可在启动命令附加环境变量参数或在桌面启动器中强制回退至 XWayland。
2. **普通用户无法拉起 TUN 虚拟网卡**：创建 `/dev/net/tun` 虚拟网卡并修改路由表在 Linux 上属于高特权网络操作，直接用普通用户权限启动桌面 GUI 必定提示权限不足。绝对不要图省事直接用 `sudo` 运行整个 Electron/Tauri 图形前端（存在桌面环境变量错乱与安全隐患），正确做法是采用客户端内置的 **Service Mode**（通过 systemd 注册一个独立小体积提权守护服务），或者使用 Linux Capabilities 机制精确地只为内核可执行文件授予网络管理权：

```bash
# 查看 Clash Verge Rev / Mihomo 内核或 sing-box 二进制当前具备的能力
getcap /usr/bin/mihomo

# 仅授予内核网络管理与绑定低位端口权限，而非使用 root 运行整个图形界面
sudo setcap 'cap_net_admin,cap_net_bind_service,cap_net_raw=+ep' /usr/bin/mihomo

# 确认当前 Linux 内核是否已加载 tun 模块与具备 /dev/net/tun 设备节点
ls -l /dev/net/tun
```

### 3.3 平铺窗口管理器（Hyprland / Sway / i3）与传统桌面的代理差异

在 Linux 极客群体中，大量开发者并不使用完整的 GNOME 或 KDE Plasma，而是采用 Sway、Hyprland、i3wm 或 AwesomeWM 等轻量级窗口管理器。这类环境有一个极易被忽视的系统级特性：**它们默认没有统一的图形化系统代理后台守护进程**（如 `gsettings` 或 KDE `kconfig`）。

因此，在窗口管理器上点击某款客户端的「开启系统代理」开关时，往往只会写入环境变量提示或者根本毫无效果，浏览器（Firefox / Chromium）也不会自动读取设置。此时你有两条最稳妥的解决路径：

1. **直接开启客户端的 TUN 虚拟网卡模式**：由内核三层网卡接管全部流量，彻底摆脱桌面环境差异与软件是否遵守环境变量的限制。
2. **使用启动脚本显式注入浏览器代理参数**：例如在 Chromium / Chrome / VS Code 的桌面快捷方式或 Wayland 启动命令中加入 `--proxy-server="http://127.0.0.1:7897"` 参数，或在 Firefox 网络设置中单独配置手动代理端口，实现不依赖桌面框架的精细化控制。

---

## 四、无头服务器（Headless Server）systemd 守护进程部署实务

在家庭 NAS、Ubuntu Server、树莓派或远程 Linux 开发机上，根本没有图形显示器。最稳定、资源占用最低的做法是用 `systemd` 把核心引擎（如 `mihomo` 或 `sing-box`）托管为系统级后台服务，确保机器断电重启后自动恢复网络分流。

### 4.1 最小特权原则下的 systemd 服务模板

不要把核心进程直接丢给完全无限制的 `root` 裸跑，更不要靠 `screen` 或 `tmux` 挂后台（进程崩溃不会自恢复）。建议创建一个无登录 Shell 的专用系统账号（或借助 `AmbientCapabilities` 最小授权），并配置如下标准化 Unit 文件（以 `/etc/systemd/system/mihomo.service` 为例）：

```ini
[Unit]
Description=Mihomo Proxy Core Daemon
Documentation=https://wiki.metacubex.one/
After=network-online.target nss-lookup.target
Wants=network-online.target

[Service]
Type=simple
User=mihomo
Group=mihomo
# 若开启 TUN 或 TProxy，仅赋予必要的网络能力集，拒绝无限制 root
CapabilityBoundingSet=CAP_NET_ADMIN CAP_NET_BIND_SERVICE CAP_NET_RAW
AmbientCapabilities=CAP_NET_ADMIN CAP_NET_BIND_SERVICE CAP_NET_RAW
NoNewPrivileges=true
LimitNOFILE=1048576
ExecStart=/usr/local/bin/mihomo -d /etc/mihomo
ExecReload=/bin/kill -HUP $MAINPID
Restart=on-failure
RestartSec=5s

[Install]
WantedBy=multi-user.target
```

配置完成后按顺序执行初始化与验证命令：

```bash
# 1. 创建专用非登录系统用户并赋予配置目录只读/运行时读写权
sudo useradd --system --no-create-home --shell /usr/sbin/nologin mihomo
sudo mkdir -p /etc/mihomo && sudo chown -R mihomo:mihomo /etc/mihomo

# 2. 重载 systemd、启用开机自启并启动服务
sudo systemctl daemon-reload
sudo systemctl enable --now mihomo

# 3. 检查运行状态与实时日志（排障核心入口）
sudo systemctl status mihomo
sudo journalctl -u mihomo -f --no-pager
```

### 4.2 安全访问无头服务器 Web 面板（禁止公网裸奔控制端口）

在无头设备上部署后，用户通常希望在另一台电脑的浏览器里切换节点、测速或查看连接日志。此时切忌在配置文件里写 `external-controller: 0.0.0.0:9090` 且不设强密钥——这会让任何能访问该网段或公网 IP 的人直接接管你的机场订阅甚至篡改分流规则。

最优雅的安全做法是：**服务端仅绑定本机回环地址 `127.0.0.1:9090` 并配置高强度 `secret`**，当你在本地电脑需要调节点时，通过一条加密 SSH 端口转发隧道映射到本地浏览器：

```bash
# 在本地电脑执行：将远程 Linux 的 127.0.0.1:9090 安全映射到本机 19090
ssh -N -L 19090:127.0.0.1:9090 user@your-linux-server-ip
```

随后直接在本地浏览器访问前端控制面板填入 `http://127.0.0.1:19090` 与鉴权密钥即可，关闭终端窗口即自动收回管理通道，暴露面为零。

### 4.3 无头服务器安全更新订阅的防翻车脚本逻辑

在纯命令行 Linux 服务器上运行 `mihomo` 或 `sing-box` 时，千万不要写一条简单的 `curl -o /etc/mihomo/config.yaml <订阅链接> && systemctl restart mihomo` 丢进 `crontab` 定时任务。一旦机场订阅服务器临时维护返回了 502 HTML 错误页面、或者订阅链接意外过期返回空白文本，这条粗暴命令会**直接把服务器上原本完好运行的配置文件覆盖毁掉**，导致主机彻底断网失联！

规范的无头自动化更新流程必须严格包含「下载到临时文件 → 核心语法预检 → 原子替换 → 平滑重载」四个保护步骤：

```bash
#!/usr/bin/env bash
set -euo pipefail

SUB_URL="你的标准订阅链接"
TMP_CFG="/tmp/mihomo-config-next.yaml"
LIVE_CFG="/etc/mihomo/config.yaml"

# 1. 下载到临时路径并校验非空，附带超时控制
curl -fsSL --max-time 20 -A "clash-verge/v2.0" "$SUB_URL" -o "$TMP_CFG"

# 2. 使用核心自带的测试模式严格校验配置文件语法与规则无报错
/usr/local/bin/mihomo -t -d /etc/mihomo -f "$TMP_CFG"

# 3. 校验通过后先保留一份旧配置备份，再执行原子替换并平滑重载
cp "$LIVE_CFG" "${LIVE_CFG}.bak" 2>/dev/null || true
install -m 640 -o mihomo -g mihomo "$TMP_CFG" "$LIVE_CFG"
systemctl reload mihomo
rm -f "$TMP_CFG"
```

此外，如果你不想手动编写定时更新脚本，更建议在主配置里直接利用 Mihomo 原生的 `proxy-providers` 与 `rule-providers` 机制：让静态的主配置框架（含端口、DNS、TUN 与安全策略组）永远锁死在本地硬盘，仅让核心自身定时拉取机场提供的节点提供者列表。这样即便节点拉取临时失败，本地主服务依然能够稳定启动并保留上一次的缓存文件，从架构层面根除配置被覆写损坏的风险。

### 4.4 内存与文件描述符限制的服务器级调优

在多用户共享的局域网网关或高并发容器构建机上运行 Linux 代理核心时，还需额外关注两处系统上限：

1. **最大打开文件数**（`LimitNOFILE`）：前文 `systemd` 模板中我们显式配置了 `LimitNOFILE=1048576`。当设备同时跑着大量 Docker 容器、IDE 远程开发或浏览器百个标签页并发连接时，系统默认的 `1024` 句柄限制会在高峰期瞬间耗尽，表现为日志刷屏 `too many open files` 且所有新网页打不开。
2. **UDP 接收缓冲区与内存控制**：如果主力协议是 [Hysteria 2](/wiki/hysteria2/) 这类基于 QUIC/UDP 的高速协议，建议在 `/etc/sysctl.d/99-proxy-gateway.conf` 中适当调高 `net.core.rmem_max=4194304` 与 `net.core.wmem_max=4194304`，可有效降低高带宽突发下载时的 UDP 丢包率。同时，对于 512MB 至 1GB 内存的小型树莓派或轻量云主机，切忌盲目塞入几十万行文本规则，应全面改用二进制 `.mrs` 或 `.srs` 规则集以压低常驻内存占用。

---

## 五、v2rayA WebUI 部署与 TProxy / Redirect 透明代理原理

对于不想手动编写复杂 YAML 或 JSON 文件、又希望在 Linux 桌面或局域网主机上通过可视化网页点选节点的玩家，[v2rayA](/clients/v2raya/) 是极高性价比的选择。它后台驱动 Xray 或 V2Ray 核心，前端默认在 `2017` 端口提供一个完整的响应式 Web 管理控制台。

### 5.1 TProxy 与 Redirect 模式的技术差异及选择标准

在 v2rayA 的「设置 → 透明代理/系统代理」中，透明代理（即不用在软件里填端口也能自动代理）主要提供两类底层实现：

1. **Redirect**（`iptables/nftables` REDIRECT 目标）：仅改写本地或转发过来的 TCP 连接目标端口至代理核心监听端口。优点是对老旧残缺内核兼容度高，几乎只要 Linux 内核能跑防火墙就能启用；**致命短板是无法直接透明代理原生 UDP 流量**，导致基于 UDP 的游戏联机、语音通话与 HTTP/3（QUIC）只能直连或丢包。
2. **TProxy**（Linux Netfilter Transparent Proxy）：内核级真透明代理机制，核心无需修改数据包原始源/目的 IP 头，配合策略路由标记（`fwmark`）即可在同一套链路上同时无损接管 **TCP 与 UDP** 全部流量。**现代 Linux 发行版**（Debian 11+/Ubuntu 20.04+/Arch）及网关部署一律优先选择 TProxy；仅当遇到极其古老的定制精简内核缺少 `xt_TPROXY` 或 `nft_tproxy` 模块时，才降级选用 Redirect。

### 5.2 v2rayA 运行时的三项关键避坑

- **端口 2017 安全边界**：首次访问 WebUI 会强制要求创建管理员用户名与密码。如果机器部署在公网 VPS 或多人共用校园/公司局域网内，务必在服务启动参数或系统防火墙（`ufw` / `firewalld` / `nftables`）中封锁外部对 `2017` 端口的直接访问，仅允许本机或可信内网 IP 段访问。
- **防污染 DNS 开关与 `systemd-resolved` 冲突**：Ubuntu 与 Arch 等发行版经常启用 `systemd-resolved` 占用 `53` 端口（表现为 `127.0.0.53:53`）。当开启 v2rayA 透明代理内置 DNS 分流时，如出现「启动报错 `bind: address already in use`」，说明 `53` 端口已被占用。此时可以通过配置 v2rayA 的透明代理 DNS 重定向功能（让核心监听高位端口如 `5353` 再由防火墙把 `UDP/53` 转发过去），或按规范修改 `/etc/systemd/resolved.conf` 关闭本地 Stub 监听后再重启 `systemd-resolved`。
- **透明代理作用域区分**：如果这台 Linux 主机只是你个人的电脑，选择「代理本机流量」即可；如果它同时作为局域网网关（插着双网卡或充当旁路由），才开启「共享给局域网其他设备」并配合上游/下级路由器设置网关与关闭冲突转发。

### 5.3 v2rayA 部署形态对比：系统原生安装 vs Docker 容器模式

在 Linux 服务器上安装 v2rayA 通常有两种方式，两者的防火墙操作权与排障难度差别极大：

1. **官方软件源或原生 `.deb` / `.rpm` / AUR 安装**（最推荐）：直接在宿主机运行 `systemd` 服务（`systemctl enable --now v2raya`），能够直接调用宿主机的 `iptables`、`nft` 与 `ip route` 命令管理内核透明代理规则，文件权限清晰且升级回滚方便。
2. **Docker 容器化部署边界**：很多 NAS 玩家习惯用 Docker 跑 v2rayA，但因为透明代理必须修改宿主机的内核网络栈并挂载虚拟网口，**普通桥接网络**（bridge）下的容器根本无法实现全机透明代理。如果确需通过 Docker 运行透明代理，必须同时赋予 `--network=host`（共享宿主机网络命名空间）、`--privileged`（或至少 `NET_ADMIN` / `NET_RAW` 能力）、挂载 `/lib/modules` 内核模块目录以及 `/etc/resolv.conf`；若宿主机开启了 AppArmor/SELinux，还可能阻断容器内 `nft` 规则写入。因此除非熟悉容器特权边界，否则纯网关/服务器优先直接在宿主机系统层安装原生包。

---

## 六、sing-box 原生 nftables 透明代理与防路由自环架构

随着现代 Linux 发行版（Debian 12+、Ubuntu 22.04/24.04、RHEL 9+、Arch）全面淘汰传统 `iptables` 并以 **`nftables`** 作为默认内核包过滤框架，[sing-box](/clients/sing-box-desktop/) 针对 Linux 5.13+ 内核提供了极高效率的原生集成方案。相比传统手工写几十行 `iptables` 脚本的脆弱方式，sing-box 在 Linux 上支持两种主流透明代理路线：

### 6.1 TUN + `auto_redirect` 模式 vs 纯 `tproxy` 入站模式

| 实现架构 | 工作原理 | 性能与延迟表现 | 部署复杂度与适用场景 |
|---|---|---|---|
| **TUN 入站 + `auto_redirect`**（sing-box 1.10+ 特性） | 在系统创建 `tun0` 接口，并由 sing-box 自动接管配置内核 `nftables` / 路由规则，跳过部分冗余用户态拷贝 | **极高**，且官方自动维护规则生命周期，停止服务即自动清理防火墙表 | **最推荐 Linux 网关与高阶桌面采用**，要求内核版本较高（建议 5.13+）且具备 `nft` 命令环境 |
| **传统 `tproxy` 入站 + 手动 `nftables`** | 用户自行编写 `/etc/nftables.conf` 把 LAN/本机流量打上标记（`meta mark`）重路由到 loopback 交由 `tproxy` 端口处理 | **极高**（零虚拟网卡封装开销，跑满千兆/2.5G 线速极稳） | 中高复杂度，适合希望完全自主掌控防火墙表结构的资深 Linux 运维人员 |

### 6.2 Linux 透明代理绝对不能踩的「流量死循环（Routing Loop）」陷阱

在 Linux 网关上自己折腾 `nftables` 或 `tproxy` 时，新手最容易犯的错误是：**代理核心自己发往境外机场节点的加密数据包，刚出主机又被同一条透明代理防火墙规则重新抓回了代理核心自己手里**，瞬间导致 CPU 飙升 100% 甚至全机断网。

工程上彻底杜绝路由自环必须采用以下三种隔离手段之一（任选其一且不可遗漏）：

1. **进程 GID / UID 或 `routing_mark`**（fwmark）打标放行：在 `sing-box` 或 `mihomo` 配置的 `route` / 全局字段中显式声明出站数据包打标标记（例如 `default_mark: 666` 或 `routing-mark: 666`），并在 `nftables` `prerouting` / `output` 钩子第一行直接放行带有该标记的数据包（`meta mark 666 return`），确保核心本身发出的出站加密流量永不二次入环。
2. **专用用户 UID 豁免**：配合第四节创建的独立 `mihomo` / `sing-box` 系统用户运行内核，在 `nftables` 的 `output` 链首部直接加入 `meta skuid sing-box return` 放行规则。
3. **保留内网与入口节点 IP 段直连豁免**：永远在透明代理拦截规则最顶端加入 RFC1918 私有网段（`10.0.0.0/8`、`172.16.0.0/12`、`192.168.0.0/16`）、组播地址（`224.0.0.0/4`）与本机回环（`127.0.0.0/8`）直连放行规则，防止 SSH 内网管理连接在开启透明代理瞬间断开失联。

### 6.3 `sing-box` 网关透明代理核心配置要点与内核参数准备

如果要把一台 Debian 12 / Ubuntu 24.04 主机配置成稳定接管局域网流量、且与 `nftables` 深度配合的 `sing-box` 透明网关，在启动服务前需先打通内核转发与避免本地 `systemd-resolved` 抢占 53 端口：

```bash
# 1. 开启 IPv4（及按需 IPv6）内核数据包转发，写入持久化配置文件
sudo tee /etc/sysctl.d/99-proxy-gateway.conf > /dev/null <<'EOF'
net.ipv4.ip_forward = 1
net.ipv4.conf.all.route_localnet = 1
EOF
sudo sysctl --system

# 2. 若需让代理核心直接监听 53 端口充当全网 DNS，应先释放 systemd-resolved 的 53 端口占用
sudo mkdir -p /etc/systemd/resolved.conf.d
sudo tee /etc/systemd/resolved.conf.d/no-stub.conf > /dev/null <<'EOF'
[Resolve]
DNS=223.5.5.5 119.29.29.29
DNSStubListener=no
EOF
sudo systemctl restart systemd-resolved
```

在 `sing-box` 的结构化 JSON 入站段中，启用 `auto_redirect` 配合 `default_mark` 与流量嗅探（`sniff`）的核心字段结构参考如下（具体字段版本要求请对照当前安装版本的官方 Schema 文档）：

```json
{
  "inbounds": [
    {
      "type": "tun",
      "tag": "tun-in",
      "address": ["172.19.0.1/30"],
      "auto_route": true,
      "auto_redirect": true,
      "strict_route": true,
      "stack": "system"
    }
  ],
  "route": {
    "default_mark": 666,
    "auto_detect_interface": true
  }
}
```

这套组合的工程优势在于：`auto_route` 与 `auto_redirect` 会在服务拉起时自动下发 `nftables` 路由重定向表，并在 `systemctl stop sing-box` 停止时干净地销毁规则，无需人工在 `/etc/nftables.conf` 里手动拼接繁琐的 `tproxy` 链条，极大地降低了运维误操作把系统锁死的概率。

---

## 七、Linux 终端、APT 包管理器与 Docker Daemon 代理配置全集

如果因为企业内网规范或安全隔离要求，你不方便开启全机 TUN 虚拟网卡，只想使用轻量的「本地监听端口模式」（假设客户端本地混合端口为 `127.0.0.1:7897`），就必须把不同层级的 Linux 组件配置清楚。以下四套配置在日常开发与服务器运维中使用频率最高。

### 7.1 交互式 Shell 环境变量（`curl`、`git`、`pip`、`npm`、`go`）

注意：Linux 下部分老旧工具只认全小写 `http_proxy`，部分程序则只认全大写 `HTTP_PROXY`，且 `no_proxy` 必须完整覆盖内网地址防止本地微服务互相调用走代理超时。建议在 `~/.bashrc` 或 `~/.zshrc` 中封装两个快捷别名按需开关（**不要盲目把代理死写进全局开机环境，否则本地开发联调极易踩坑**）：

```bash
# 写入 ~/.bashrc 或 ~/.zshrc，按需输入 proxy_on / proxy_off 随时启停
proxy_on() {
  export http_proxy="http://127.0.0.1:7897"
  export https_proxy="http://127.0.0.1:7897"
  export all_proxy="socks5h://127.0.0.1:7897"
  export HTTP_PROXY="$http_proxy"
  export HTTPS_PROXY="$https_proxy"
  export ALL_PROXY="$all_proxy"
  export no_proxy="localhost,127.0.0.1,::1,10.0.0.0/8,172.16.0.0/12,192.168.0.0/16,.local"
  export NO_PROXY="$no_proxy"
  echo "Terminal proxy enabled -> 127.0.0.1:7897"
}

proxy_off() {
  unset http_proxy https_proxy all_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY no_proxy NO_PROXY
  echo "Terminal proxy disabled"
}
```

> [!TIP]
> 注意两处细节：第一，使用 `socks5h://` 而不是 `socks5://` 可以强制由代理端远程解析域名，避免本地 DNS 污染；第二，当在普通用户终端执行 `sudo` 命令时，系统默认会出于安全清空你的用户环境变量，需要临时沿用代理时请执行 `sudo -E <命令>`。

### 7.2 APT / DNF 系统包管理器独立代理配置

在执行 `sudo apt update` 时，即使加了 `sudo -E`，新版 APT 出于沙盒化 `_apt` 用户隔离机制仍常忽略 Shell 环境变量。规范的做法是在 `/etc/apt/apt.conf.d/99proxy` 写入专属配置（使用国内镜像源时通常无需代理，仅拉取 GitHub/Docker/NodeSource 等海外官方软件源时按需开启）：

```text
Acquire::http::Proxy "http://127.0.0.1:7897/";
Acquire::https::Proxy "http://127.0.0.1:7897/";
```

如果系统使用的是 RHEL / Fedora 系 `dnf`，则直接在 `/etc/dnf/dnf.conf` 末尾追加一行 `proxy=http://127.0.0.1:7897` 即可（仅临时使用时也可通过 `dnf --setopt=proxy=http://127.0.0.1:7897 install ...` 单次生效）。

### 7.3 Docker Daemon（`docker pull` 拉取镜像）专用 systemd 代理

这是 Linux 开发者踩坑率最高的一环：**你在终端里设置了 `http_proxy`，运行 `docker pull` 依然卡死超时**。原因是客户端 CLI 只是发请求给本地 Unix Socket，真正出去拉取镜像的是由 `systemd` 托管的 `dockerd` 后台守护进程！

正确配置步骤如下：

```bash
# 1. 为 dockerd 创建 systemd override 配置目录
sudo mkdir -p /etc/systemd/system/docker.service.d

# 2. 写入守护进程环境变量（务必排除内网私有仓库与本地地址）
sudo tee /etc/systemd/system/docker.service.d/http-proxy.conf > /dev/null <<'EOF'
[Service]
Environment="HTTP_PROXY=http://127.0.0.1:7897"
Environment="HTTPS_PROXY=http://127.0.0.1:7897"
Environment="NO_PROXY=localhost,127.0.0.1,docker-registry.local,10.0.0.0/8,172.16.0.0/12,192.168.0.0/16"
EOF

# 3. 重载 systemd 配置并重启 docker 服务，随后验证环境变量已注入
sudo systemctl daemon-reload
sudo systemctl restart docker
sudo systemctl show --property=Environment docker
```

**边界提醒**：`docker.service.d/http-proxy.conf` **只管 `docker pull` 和 `docker login` 这类守护进程动作**，不会把代理传给运行中的容器内部业务；如果容器内部进程（例如容器里的 Python 爬虫或构建阶段 `docker build`）也需要访问外部网络，需要另行在客户端开启「允许局域网连接」并在容器内指向宿主机的 Docker 网桥网关 IP（如 `172.17.0.1:7897`），或者直接启用宿主机的 TUN 虚拟网卡模式由内核路由接管容器出网流量（若发现容器无法通过 TUN 出网，记得核查宿主机 `sysctl net.ipv4.ip_forward=1` 与防火墙 `FORWARD` 链策略）。

### 7.4 Git / SSH / 开发者工具与桌面系统代理残留清理

除了包管理器和容器之外，Linux 程序员日常还有三处极易踩坑的工具级代理：

1. **Git HTTPS 与 SSH 协议分开走**：`export https_proxy` 只管得了 `https://github.com/...` 这种 HTTPS 仓库克隆；如果你习惯使用 `git@github.com:...` 走 SSH 22 端口拉取代码，Shell 的 `http_proxy` 对 OpenSSH 完全无效。需要在 `~/.ssh/config` 中单独配置按主机名触发的 `ProxyCommand`（以常见的 `nc` / `socat` 走本地 SOCKS5 代理端口为例）：

```text
Host github.com
  Hostname ssh.github.com
  Port 443
  User git
  ProxyCommand nc -X 5 -x 127.0.0.1:7897 %h %p
```

2. **语言生态工具**（`npm` / `pip` / `cargo`）配置习惯：Python 的 `pip` 与 `uv` 遵循标准 `HTTPS_PROXY` 环境变量；Node.js 生态除了读环境变量外，还常被用户手动写入 `~/.npmrc`（`proxy=http://127.0.0.1:7897`）。一旦客户端关闭而忘记清理 `~/.npmrc`，就会导致以后装本地包持续报错，因此尽量优先用前文的 `proxy_on` / `proxy_off` 临时环境变量，少往静态配置文件里写死本地端口。
3. **GNOME 桌面异常退出后的系统代理残留修复**：如果图形客户端异常崩溃没有来得及还原系统代理，GNOME 桌面下的 Chrome 或系统设置会依然指向 `127.0.0.1:7897` 导致全系统浏览器假死断网。此时不必重启电脑，在终端一条命令即可立刻把 GNOME 代理模式恢复为直连（`none`）：

```bash
gsettings set org.gnome.system.proxy mode 'none'
```

---

## 八、Linux 平台排错自检清单与跨系统联动

如果配置完依然遇到疑难杂症，可按以下四条快速排障路径核验：

1. **检查服务端口监听与防火墙放行**：使用 `ss -tulpn | grep -E '7897|2017|53'` 确认核心进程究竟是监听在 `127.0.0.1` 还是 `0.0.0.0`；若搭建局域网网关，检查 `ufw`、`firewalld` 或 `nft list ruleset` 是否拦截了转发流量与本地服务端口。
2. **排查 DNS 泄露与 Stub 劫持**：执行 `resolvectl status` 与 `cat /etc/resolv.conf` 检查当前系统真实 DNS 解析出口，结合 [DNS 泄露与劫持排错指南](/help/dns-leak-hijack/) 确认海外域名没有从本地运营商 DNS 明文泄露。
3. **验证内核与 TUN 冲突**：查看 `ip route show` 与 `ip rule list` 确认是否存在公司 OpenConnect / WireGuard / Tailscale 与代理 TUN 网卡抢夺默认路由或 `fwmark` 标记冲突，具体排障方法参阅 [TUN 模式异常排错](/help/tun-mode-issues/)。
4. **延伸全端部署**：若你的环境里除了 Linux 服务器与工作站，还包含家用路由器需要全屋设备免配置接入，请接着阅读 [OpenWrt 软路由代理插件指南](/clients/openwrt/)；如需对比桌面 GUI 在 Windows 或 macOS 的差异，可查阅 [Windows 客户端指南](/clients/windows/) 与 [macOS 客户端指南](/clients/macos/)。

### 8.1 WireGuard / Tailscale 组网与 WSL2 子系统的共存边界

在很多研发团队和个人 Homelab 环境中，Linux 主机往往既运行着科学代理客户端（Clash Verge Rev / sing-box / v2rayA），又同时常驻着 **Tailscale** 或 **WireGuard** 内网穿透组网服务，两类虚拟网卡并存时极易产生隐蔽断流：

1. **避免路由表与 DNS 劫持打架**：Tailscale 默认也会在 Linux 创建 `tailscale0` 虚拟网卡并尝试接管 MagicDNS（`100.100.100.100`）。如果在代理核心开启 TUN 后发现 `100.64.0.0/10` 网段的内网主机全部无法访问，需要在代理配置的分流规则顶部显式把 `IP-CIDR,100.64.0.0/10,DIRECT,no-resolve` 与公司内网后缀加入直连白名单，同时在 `fake-ip-filter` 中跳过 `.ts.net` 及内部私有域名，防止内网域名被映射成假 IP 地址。
2. **Windows WSL2 内的 Linux 终端代理联动**：对于在 Windows 上使用 WSL2（Ubuntu）的开发者，如果宿主机客户端仅开启了系统代理而未启用 TUN 或允许局域网连接，WSL2 内部默认无法通过 `127.0.0.1` 连上宿主机的代理端口。最快解决方案是在 Windows 侧使用 Clash Verge Rev 开启 TUN 服务模式（或在新版 WSL2 `.wslconfig` 中开启 `networkingMode=mirrored` 镜像网络模式），即可让 WSL2 内的 Linux 工具无缝复用宿主机本地回环端口与隧道网络。
