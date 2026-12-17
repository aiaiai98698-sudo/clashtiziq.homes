---
title: "Clash TUN 模式无法联网或公司内网失效？权限与路由排错指南"
h1: "Clash TUN 模式无法联网或公司内网失效？权限与路由排错指南"
breadcrumbTitle: "Clash TUN 模式无法联网或公司内网失效"
description: "深度解析 Windows Service Mode 与 Wintun 驱动冲突、macOS utun 系统扩展与网络扩展授权、Linux CAP_NET_ADMIN 与 nftables 路由优先级、企业 VPN/Tailscale/WireGuard 共存所需的 route-exclude-address 配置，以及公司内网、微信和局域网打印机的 fake-ip-filter 放行模板。"
category: "故障排查手册"
evidenceBadge: "可复现排错 SOP"
sourceNote: "clients.json (28 款) + Mihomo/sing-box TUN 与路由实务"
schemaType: "TechArticle"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "为什么开启 Clash TUN 模式后，Windows 提示没有网络（小地球）或核心日志报 Access is denied？"
    a: "因为在三层网络层创建虚拟网卡和改写主路由表属于操作系统内核特权操作，普通用户权限默认被拒绝。在 Windows 上必须先在客户端设置里安装并启动后台服务模式（Service Mode），同时确保同目录下的 wintun.dll 驱动没有被安全软件隔离，否则 TUN 虚拟网卡无法完成初始化。"
  - q: "macOS 打开 TUN 模式时一直弹出系统权限提示，或者打开后依然走直连怎么修？"
    a: "macOS 创建 utun 虚拟网卡同样需要特权授权。如果是基于 Mihomo 内核的桌面客户端（如 Clash Verge Rev、Clash Party），需要授权安装后台 Helper 工具并输入开机密码；如果是使用 Apple Network Extension 框架的原生客户端（如 SFM 或 Surge Mac），则必须在系统设置的「隐私与安全性」及「VPN 与过滤器」中手动允许对应的网络扩展启用。"
  - q: "开了 TUN 模式之后，为什么公司的 OA、GitLab 内网和局域网打印机全部打不开了？"
    a: "主要有两个叠加原因：第一是 TUN 的默认接管路由把发往公司私有网段（如 10.0.0.0/8 或 172.16.0.0/12）的数据包强行拉进了代理隧道；第二是 Fake-IP 模式把企业内网私有域名或局域网 .local 打印机域名解析成了 198.18.x.y 假地址。必须在配置里同时完善 route-exclude-address 排除内网网段，并在 fake-ip-filter 中放行内网后缀。"
  - q: "公司 VPN（AnyConnect / FortiClient / OpenVPN）或 Tailscale 与 Clash TUN 能不能同时开？"
    a: "可以共存，但必须严格配置网段避让和路由优先级。最稳妥的工程方案是在 Mihomo 的 tun 配置块里通过 route-exclude-address 排除公司 VPN 分配的私网网段与 Tailscale 使用的 100.64.0.0/10 CGNAT 网段，并在 dns.nameserver-policy 中把公司内网域名的解析直接指向公司内网 DNS 或 Tailscale MagicDNS（100.100.100.100）。"
  - q: "Linux 桌面或服务器不想用 root 权限直接跑 Mihomo / sing-box，怎么安全赋予 TUN 权限？"
    a: "不要长期以 root 身份启动整个图形桌面客户端，正确做法是通过 Linux 内核能力机制精确授权：使用 sudo setcap cap_net_admin,cap_net_bind_service=+ep 指向核心二进制文件路径，即可让普通用户进程在不提权至完整 root 的前提下创建 tun 接口并写入策略路由。"
  - q: "为什么开启 TUN 模式并启用 Fake-IP 后，微信无法发送图片或局域网 NAS 投屏搜索不到？"
    a: "微信部分登录探针与文件传输组件以及局域网 mDNS 设备发现高度依赖真实局域网 IP 或特定域名响应。如果这些域名被 Fake-IP 映射成了 198.18.0.0/16 假地址，客户端通信校验就会失败。将 *.weixin.qq.com、dns.weixin.qq.com.cn、*.local 及常见 NTP/STUN 域名加入 fake-ip-filter 即可彻底解决。"
  - q: "Windows 下开了 Docker Desktop 或 WSL2 后，开启 TUN 模式导致容器或子系统断网怎么办？"
    a: "WSL2 与 Docker NAT 虚拟交换机通常使用 172.17.0.0/12 私有网段与宿主机通信。如果 Clash TUN 没有将该网段排除在全局路由接管之外，WSL2 到宿主机的流量会被劫持进代理环回。在 route-exclude-address 中明确排除宿主机与 Docker/WSL 占用的虚拟网段即可恢复互通。"
  - q: "TUN 模式里的 stack 协议栈选 system、gvisor 还是 mixed 更容易出故障？"
    a: "在现代 Mihomo 内核中，mixed 混合协议栈通常是兼顾性能与兼容性的默认优选：TCP 走系统内核栈以保障高速下载吞吐，UDP 走 gVisor 用户态栈以规避操作系统内核 UDP 转发兼容缺陷。但在某些高度精简或受限的 Windows 虚拟机、老旧 Linux 发行版上，如果出现 TUN 流量彻底不动，可对比切换为 gvisor 或 system 排查是否驱动栈不匹配。"
  - q: "关闭 TUN 模式后整个电脑依然彻底上不了网，但浏览器报域名无法解析是什么问题？"
    a: "绝大多数情况属于 Fake-IP 缓存残留与系统 DNS 未还原。在 TUN 运行期间，操作系统把海外甚至部分常用域名解析到的 198.18.x.y 缓存了下来；若软件非正常退出，系统继续向无效的假 IP 发包就会表现为全网失联。在 Windows 运行 ipconfig /flushdns，在 macOS 刷新 mDNSResponder 缓存并核对网卡 DNS 是否已还原为自动获取即可恢复。"
relatedLinks:
  - label: "返回故障排查中心"
    href: "/help/"
  - label: "Clash TUN 与 Fake-IP 原理解析"
    href: "/wiki/tun-and-dns/"
  - label: "DNS 泄露与劫持排查指南"
    href: "/help/dns-leak-hijack/"
  - label: "系统代理冲突修复指南"
    href: "/help/system-proxy-conflict/"
  - label: "Clash 规则分流与 GEOIP 逻辑"
    href: "/clash/routing-rules/"
  - label: "Clash Verge Rev 官方档案"
    href: "/clients/clash-verge-rev/"
  - label: "FlClash 官方档案"
    href: "/clients/flclash/"
  - label: "交互式故障自诊工具"
    href: "/tools/troubleshooter/"
---

# Clash TUN 模式无法联网或公司内网失效？权限与路由排错指南

## 一、Answer-First 快速结论与排错定位树

相比只在应用层挂一个监听地址的「系统代理（System Proxy）」，**TUN 虚拟网卡模式**工作在操作系统三层网络层（L3），能够接管终端命令行、Git、Docker、IDE 助手与桌面软件的全部出站流量。但能力越接近操作系统内核，遇到权限拦截、虚拟网卡驱动冲突以及多套路由表打架的概率也越高。

当你打开 TUN 开关后遇到所有网站瞬间断网（甚至系统提示无 Internet 连接）、公司内网 OA/GitLab/打印机全灭、或者一开公司 VPN 和 Tailscale 就失联时，请不要盲目删改节点列表，绝大多数故障都可以锁定在下面四根主线之一：

1. **权限与驱动初始化失败**（根本没挂上虚拟网卡）：Windows 未安装或未启动「服务模式（Service Mode）」导致 `Wintun` 无法初始化；macOS 未授权后台 Helper 或系统网络扩展（System Extension / Network Extension）；Linux 核心缺少 `CAP_NET_ADMIN` 权限。
2. **默认路由表冲突**（多 VPN 或虚拟交换机抢路由）：电脑上同时跑着企业 VPN（AnyConnect、FortiClient、OpenVPN）、WireGuard、Tailscale 或 WSL2 / Docker Desktop，两套 `0.0.0.0/1` 与 `128.0.0.0/1` 接管路由互相覆盖，数据包在虚拟网卡之间死循环或被黑洞丢弃。
3. **私网网段未排除**（`route-exclude-address` 缺失）：TUN 一把抓走了 `10.0.0.0/8`、`172.16.0.0/12`、`192.168.0.0/16` 或 Tailscale 的 `100.64.0.0/10` 流量，把原本发往公司内网网关和局域网打印机的报文错送到境外代理节点。
4. **Fake-IP 污染了内网与特殊业务域名**（`fake-ip-filter` 漏配）：内网私有域名（`*.corp`、`*.internal`、`.local`）、微信登录与发图探针以及系统联网检测域名拿到了 `198.18.0.0/16` 假地址，导致内网鉴权失败、微信转圈或 Windows 右下角显示「无网络小地球」。

---

## 二、TUN 模式为什么会断网或失效：核心数据包与路由全景

在传统系统代理模式下，浏览器把 HTTP 请求发给 `127.0.0.1:7897` 就完事了；而开启 TUN 模式后，操作系统物理网卡之外会多出一块名为 `Mihomo`、`Meta`、`sing-box` 或 `utunX` 的虚拟网络适配器，内核路由表也会被改写，形成如下流量路径：

```text
应用程序（浏览器 / Git / 微信 / 企业 OA / 内网打印机客户端）
  │
  ├── (A) 域名解析阶段：向本地拦截的 DNS（如 198.18.0.2:53 或 127.0.0.1:1053）发起查询
  │     ├── 若命中 fake-ip-filter 白名单 ──▶ 返回真实内网/公网 IP（如 10.20.30.40）
  │     └── 若未命中白名单（Fake-IP 模式）──▶ 返回 198.18.x.y 假地址并记入内存映射表
  │
  └── (B) 路由选路阶段：操作系统查询主路由表（Routing Table）
        ├── 若目标 IP 属于 route-exclude-address（如 10.0.0.0/8 或 100.64.0.0/10）
        │     └── 走物理网卡或公司 VPN / Tailscale 网卡直出（不进 Clash TUN）
        │
        └── 若目标 IP 匹配 TUN 接管路由（0.0.0.0/1 与 128.0.0.0/1）
              └── 数据包被送入 Wintun / utun 虚拟网卡 ──▶ Mihomo / sing-box 内核
                    ├── 内核按规则分流（DIRECT / PROXY / REJECT）
                    └── 致命隐患：如果出站直连没有绑定正确出口网卡（interface-name）或未跳过内部标记，
                        直连数据包可能再次落回 TUN 形成路由死循环（Routing Loop）！
```

看懂上面这张图，你就明白了所有 TUN 排错的核心逻辑：**一查虚拟网卡建起来没有、二查路由表排除内网网段、三查 DNS 放行内网域名**（即权限与驱动、路由与多 VPN 共存、`fake-ip-filter` 与内网 DNS 策略三大防线）。

同时必须注意一点常见误区：部分用户开启 TUN 之后，不仅没关掉原来的「系统代理（System Proxy）」，还在浏览器里开着 SwitchyOmega 指向 `7897` 端口。这会让浏览器连接先经过用户态端口转发，再经过一次或多次本地路由校验，一旦软件升级或端口变动就会平白增添断网变量。具体端口与扩展剥离步骤，可结合 [系统代理冲突修复指南](/help/system-proxy-conflict/) 协同处置。

---

## 三、Windows 排错：Service Mode 服务模式、Wintun 驱动与 Hyper-V 冲突

在 Windows 10 与 Windows 11 上，现代桌面客户端（如 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)、[Clash Party](/clients/clash-party/)、[v2rayN](/clients/v2rayn/)、[Hiddify](/clients/hiddify/)、[Karing](/clients/karing/)）的 TUN 功能普遍基于 WireGuard 官方生态开源的 **Wintun** 三层驱动实现。相比早年老掉牙的 `TAP-Windows` 模拟以太网驱动，Wintun 性能高得多、无二层广播风暴，但它对系统服务权限、驱动文件完整性以及网卡跃点数更为敏感。

### 3.1 检查 Service Mode 服务状态、重建残留服务与管理员权限

Windows 的用户账户控制（UAC）严格限制普通桌面进程直接挂载 Wintun 驱动或修改操作系统默认路由表。因此，主流客户端采取「低权限前端界面 + 高权限 Windows 系统服务（Service Mode）」分离架构。如果服务没跑起来、或者软件大版本升级后前端与旧版后台服务通信协议不匹配，开启 TUN 就会瞬间弹回关闭或提示无网络。

1. **客户端内标准重装服务动作**：打开 [Clash Verge Rev](/clients/clash-verge-rev/) 或 [Clash Party](/clients/clash-party/) 的设置页，定位「服务模式（Service Mode）」。若右侧显示未安装、异常或客户端刚刚跨版本更新过，依次执行「卸载服务 → 完全退出客户端 → 重新打开客户端 → 点击安装服务并允许 UAC 提权弹窗」。
2. **命令行核实服务进程与 Wintun 网卡状态**：在 PowerShell 中运行以下命令，确认后台服务真正处于 `Running` 状态且虚拟网卡已经拿到本地内网地址：

```powershell
# 1. 查询正在运行中的代理相关 Windows 服务
Get-Service | Where-Object { $_.Name -match "clash|verge|mihomo|sing|nyanpasu|flclash|karing" } |
  Format-Table Name, Status, StartType

# 2. 查看操作系统是否已经成功拉起 Wintun 虚拟网卡并分配 IP 与 DNS
ipconfig /all | findstr /I /C:"适配器" /C:"adapter" /C:"Mihomo" /C:"Clash" /C:"sing-box" /C:"Wintun" /C:"198.18"

# 3. 详细列出所有激活的虚拟与物理网络适配器状态（检查链接速率与状态是否 Up）
Get-NetAdapter | Format-Table Name, InterfaceDescription, Status, LinkSpeed
```

如果曾经手动删除过客户端文件夹却忘了卸载后台服务，残留的失效服务条目会卡死新装客户端的服务注册流程。此时可以在**以管理员身份运行的 CMD / PowerShell** 中通过 `sc.exe query` 查明残留服务精确名称，确认属于已废弃旧版软件后执行 `sc.exe delete <旧服务名>` 清理干净，再重新在客户端里安装服务模式。

### 3.2 `wintun.dll` 驱动冲突、残余适配器和安全软件拦截

如果开启 TUN 后 `ipconfig /all` 中根本看不到对应虚拟网卡，且客户端日志出现 `configure tun interface failed`、`Access is denied` 或 `Failed to create Wintun adapter`，请按以下三步排查底层驱动冲突：

1. **核查安全软件误删或拦截**：Windows Defender、火绒或第三方安全卫士有时会把客户端程序目录或用户数据目录下的 `mihomo.exe`、`clash-verge-service.exe` 或核心依赖库 `wintun.dll` 当成未知驱动操作拦截隔离。打开安全软件「保护历史记录 / 隔离区」查看是否有被拦截记录，恢复文件后将客户端主程序目录与配置数据目录同时加入排除白名单。
2. **清理老旧客户端或加速器残留的幽灵 Wintun 适配器**：电脑以前如果装过旧版 Clash for Windows、某些游戏加速器或其他 WireGuard 衍生工具，可能会在系统里遗留一个损坏或处于禁用状态的同名 `Wintun Userspace Tunnel` 适配器，导致新版内核尝试创建同名网卡时发生句柄冲突。
   - **修复方法**：右键「此电脑 → 管理 → 设备管理器 → 网络适配器」，在顶部菜单开启「查看 → 显示隐藏的设备」，找到带有灰色半透明图标或黄色感叹号的旧版 `Wintun` / `Clash` 虚拟网卡，右键「卸载设备」（切勿误删你的 Intel/Realtek 物理有线网卡或 Wi-Fi 无线网卡），然后重启客户端重试。
3. **Hyper-V、WSL2 与 Docker Desktop 虚拟交换机抢路由**：开启 Windows 子系统 WSL2 或 Docker Desktop 后，系统会自动生成 `vEthernet (WSL)` 与 `vEthernet (DockerNAT)` 虚拟交换机。某些情况下会出现两类尴尬症状：一是 WSL2 里的 Linux 子系统突然连不上外网也访问不了宿主机，二是宿主机流量错往虚拟交换机里钻。
   - 在 PowerShell 中执行以下诊断命令检查路由优先级与网卡跃点数（Metric 越小越优先）：

```powershell
# 查看当前 IPv4 路由表（重点关注 0.0.0.0/1、128.0.0.0/1 与 172.x 网段的网关和跃点数）
route print -4

# 查看所有网卡的 IPv4 接口跃点数与连接状态
Get-NetIPInterface -AddressFamily IPv4 | Sort-Object InterfaceMetric |
  Format-Table ifIndex, InterfaceAlias, InterfaceMetric, ConnectionState
```

**解决 WSL2 / Docker 共存的实用要点**：第一，务必在客户端 `route-exclude-address` 中排除 `172.16.0.0/12` 私有网段；第二，在客户端配置中确保 `tun.dns-hijack` 监听正常，并留意 Windows 11 较新版本 WSL2 提供的 `networkingMode=mirrored`（镜像网络模式）往往比传统 NAT 模式更容易与桌面 TUN 虚拟网卡和平共存。

### 3.3 解决 Windows 开启 TUN 后右下角显示「无网络小地球」

很多人开了 TUN 之后其实浏览器网页都能正常打开，但 Windows 任务栏右下角网络图标却变成了一个灰色的「小地球（无 Internet 访问）」。别以为这只是图标不好看——Microsoft Store、Outlook、Teams、OneDrive 与系统自带更新组件高度依赖 Windows 的 **NCSI**（网络连接状态指示器）判断，一旦系统以为处于离线状态，这些软件会直接拒绝发起联网请求！

**根因**：Windows 会定时访问 `www.msftconnecttest.com/connecttest.txt` 并解析 `dns.msftncsi.com` 来校验联网状态。当这些域名在 TUN 模式下被 `Fake-IP` 解析成了 `198.18.x.y`，或者系统探测包走代理链路超时被扭曲后，NCSI 状态机就会判定「无 Internet」。

**修复方法**：将微软 NCSI 探针域名加入下文第七节给出的 `fake-ip-filter` 放行列表中，并在规则集顶部确保 `msftconnecttest.com` 与 `msftncsi.com` 匹配 `DIRECT` 直连。保存重载配置后，Windows 会在下一次 NCSI 探测周期内自动把小地球恢复为正常的网络图标。

---

## 四、macOS 排错：`utun` 设备、Helper 工具与 Network Extension 授权

macOS 的内核自带 `utun`（User-space Tunnel）三层隧道机制，无需像 Windows 那样外挂第三方 `wintun.dll` 驱动，但苹果对「创建虚拟网络接口」「拦截全局 DNS」和「改写主路由表」施加了逐年收紧的沙盒与系统扩展权限管控。

### 4.1 区分两类 macOS 客户端权限模型

根据 `data/clients.json` 收录的 macOS 客户端档案，不同软件实现 TUN 接管的底层技术路径分为两大阵营，授权入口与排查逻辑截然不同：

| 客户端代表（站内档案） | 底层接管技术路径 | 授权入口与权限校验点 | 常见失效现象 |
|---|---|---|---|
| [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)、[Clash Party](/clients/clash-party/)、[Clash Mi](/clients/clash-mi/) | Mihomo 内核通过特权 `Helper` 守护进程或管理员授权创建 `utunX` 并操作路由表 | 首次开启 TUN 时在客户端内授权安装 `Helper` 服务并输入 Mac 登录密码 | 开关一点开立即自动弹回关闭；核心日志报错 `operation not permitted` |
| [SFM (sing-box for macOS)](/clients/sing-box-macos/)、[Surge Mac](/clients/surge-mac/)、[Karing](/clients/karing/) | 苹果官方 `Network Extension` / `System Extension` 框架与系统 VPN 描述文件 | 「系统设置 → 隐私与安全性」批准系统扩展 + 「系统设置 → 网络 / VPN」允许接管配置 | 开启开关毫无反应、始终直连，或系统弹出「系统扩展已被阻止」提醒 |

### 4.2 macOS 命令行精准排错：确认 `utun`、路由指向与 DNS 作用域

当你不确定 macOS 上的 TUN 到底有没有生效、或者为什么公司内网域名死活走错网卡时，请直接在终端运行以下四条黄金命令：

```bash
# 1. 查看当前 macOS 已拉起的 utun 接口（开启 TUN 后应新增一个带有 198.18.0.1 等隧道地址的 utunX）
ifconfig | grep -A 5 "utun"

# 2. 查看 IPv4 路由表前 30 行，确认是否出现指向 utunX 的 0/1 与 128.0/1 接管路由
netstat -rn -f inet | head -n 30

# 3. 终极实测命令：验证某个具体 IP（如公司内网服务器 10.20.30.40）在内核里到底走物理网卡 en0 还是 utun！
route -n get 10.20.30.40

# 4. 查看 macOS mDNSResponder 当前全部分辨器优先级与 scoped 域名匹配状态
scutil --dns | head -n 60
```

**判读技巧**：第三条 `route -n get <目标IP>` 极其好用！如果你输入公司内网服务器的真实 IP 后，返回结果里的 `interface:` 赫然写着 `utun4`（Clash 虚拟网卡）而不是物理网卡 `en0` 或公司 VPN 网卡，那就证明 `route-exclude-address` 没有生效或公司网段没有排除干净；如果第四条 `scutil --dns` 里发现 `resolver #1` 依然指向路由器分配的 IPv6 地址（如 `fe80::`），就说明出现了 IPv6 DNS 旁路抢答问题，需参考 [DNS 泄露与劫持排查指南](/help/dns-leak-hijack/) 统一接管或关闭多余 IPv6 DNS。

### 4.3 macOS 四大高频隐形坑点与修复方案

1. **系统扩展被阻止或权限列表里找不到开关**：在 macOS Sonoma / Sequoia 等较新版本上首次运行 [SFM](/clients/sing-box-macos/)、[Surge Mac](/clients/surge-mac/) 等采用 System Extension 的客户端时，如果之前点错或忽略了授权提示，后续开启 TUN 会完全失效。请打开「系统设置 → 隐私与安全性」，向下滚动至「安全性」区域点击「允许」授权开发者扩展；同时检查「系统设置 → 通用 → 登录项与扩展 → 网络扩展」，确认对应的客户端网络扩展处于开启状态。如果是 `Helper` 架构的 [Clash Verge Rev](/clients/clash-verge-rev/) 报权限错，可在设置中卸载一次服务模式或清理旧版残留 Helper（位于 `/Library/PrivilegedHelperTools/` 与 `/Library/LaunchDaemons/` 下对应旧项目 plist）后重新安装授权。
2. **多 `utun` 接口撞车与 iCloud 专用代理干扰**：macOS 自带服务、企业 VPN 甚至部分系统组件也会创建 `utun0`、`utun1` 等多个接口。打开「系统设置 → Apple ID → iCloud → 专用代理」，排错期间务必先关闭 iCloud 专用代理，避免苹果系统内置加密隧道与 Clash 的 `utun` 抢夺浏览器流量。
3. **笔记本插拔扩展坞切换网卡导致 `interface-name` 失效**：从 Wi-Fi（通常为 `en0`）插上有线 Type-C 扩展坞（可能变为 `en5` 或 `en7`）后，如果配置文件里写死了 `interface-name: en0`，客户端直连数据包依然试图往已经断开的 Wi-Fi 发送，立刻表现为全网断连。解决方法是在配置中移除写死的 `interface-name`，确保启用 `auto-detect-interface: true`，并在切换网卡后轻点开关刷新一次 TUN。
4. **macOS 系统设置「VPN 与过滤器」里残留多份同名描述文件**：早期测试过多个同源客户端（例如先试过早期版本又装了新版），可能在「系统设置 → VPN」里留下多个灰色配置。删除已弃用软件留下的多余 VPN 配置，只保留当前主力客户端的一条配置，避免 macOS 调度混淆。

---

## 五、Linux 排错：`CAP_NET_ADMIN` 权限、`nftables`、`NetworkManager` 与 `rp_filter`

在 Ubuntu、Debian、Fedora、Arch Linux 等桌面发行版或无头 Linux 服务器上运行 [Clash Verge Rev](/clients/clash-verge-rev/)、[Clash Nyanpasu](/clients/clash-nyanpasu/)、[sing-box for Desktop](/clients/sing-box-desktop/)、[v2rayA](/clients/v2raya/) 或独立核心时，TUN 失效的根因高度集中在 Linux 内核权限机制、网络管理器干扰、本地 DNS 桩抢占以及内核路由安全策略四处。

### 5.1 使用 `setcap` 精确授权 `CAP_NET_ADMIN`，拒绝用 root 跑图形软件

在 Linux 普通用户权限下直接打开 TUN，核心日志几乎必然打印 `configure tun interface failed: operation not permitted`。千万不要为了省事长期使用 `sudo` 启动整个 Electron 图形客户端（这会导致家目录配置文件属主变成 root 并触发桌面环境沙盒拒绝），正确做法是给核心二进制文件赋予最小必要内核能力：

```bash
# 1. 查找你当前实际使用的 Mihomo 或 sing-box 核心二进制文件路径
which mihomo sing-box 2>/dev/null
# 若使用桌面客户端内置核心，通常位于 /usr/bin/、/opt/ 或用户数据目录，可按需检索核实

# 2. 赋予创建虚拟网卡、修改路由表以及绑定 53 等低端口的精确能力
sudo setcap 'cap_net_admin,cap_net_bind_service=+ep' /path/to/mihomo

# 3. 验证能力标签是否成功写入
getcap /path/to/mihomo
```

**重要提醒**：只要你通过软件内嵌更新器升级了 Mihomo 或 sing-box 核心二进制文件，新文件会覆盖旧文件，原有的 `setcap` 扩展属性会被清零。遇到「昨天还好好的，今天点完内核更新 TUN 就打不开了」，重新跑一遍上面这行 `setcap` 即可秒愈。如果是通过 `systemd` 系统服务以后台守护进程运行（例如 `clash-verge-service` 或独立 `mihomo.service`），在 service 单元 `[Service]` 段配置 `AmbientCapabilities=CAP_NET_ADMIN CAP_NET_BIND_SERVICE` 更为一劳永逸。

### 5.2 排查 Linux 四大网络栈拦路虎

```bash
# 1. 检查 TUN 接口（如 Meta、tun0、sing-box）是否已创建且处于 UP 状态
ip link show && ip addr show | grep -A 3 -E "tun|utun|Meta|mihomo|sing"

# 2. 检查策略路由优先级与完整路由表
ip rule show
ip route show table all | head -n 45

# 3. 审计现代 Linux / OpenWrt firewall4 下 nftables 是否存在 DROP 规则拦截虚拟网卡转发
sudo nft list ruleset | grep -E "table |chain |hook |tproxy|redirect|drop|reject|Meta|mihomo|sing"
```

逐一对照以下四个高频 Linux 坑点修复：

1. **反向路径过滤严格模式（`rp_filter = 1`）静默丢包**：部分 Linux 发行版出于安全默认值设置了严格的内核反向路径验证 `net.ipv4.conf.all.rp_filter=1`。在使用非对称策略路由（`auto-route` + `fwmark`）的 TUN 模式下，内核检测到数据包入站接口与预期回包出口路由不一致，会直接把合法流量当成伪造源 IP 报文无声丢弃！
   - **检验与修复命令**：
```bash
# 查看当前 rp_filter（1=严格校验易导致 TUN 断网；2=宽松模式推荐；0=关闭）
sysctl net.ipv4.conf.all.rp_filter net.ipv4.conf.default.rp_filter

# 临时切换为宽松模式 2 立即验证是否恢复联网
sudo sysctl -w net.ipv4.conf.all.rp_filter=2
sudo sysctl -w net.ipv4.conf.default.rp_filter=2
```
2. **防火墙（`ufw` / `firewalld` / `nftables`）拦截 TUN 转发或入站包**：如果你在 Linux 上开启了 `ufw`（常见于 Ubuntu/Debian）或 `firewalld`（常见于 Fedora/RHEL），默认策略往往会阻断未显式放行的虚拟网卡接口流量，表现为「客户端能连外网延迟绿色，但整机和 Docker 容器在 TUN 下全部超时」。在 `ufw` 下可测试放行虚拟接口（假设虚拟接口名为 `Meta` 或 `tun0`）：`sudo ufw allow in on Meta && sudo ufw allow out on Meta`（`firewalld` 可将其加入 `trusted` 区域）。
3. **`NetworkManager` 抢管或反复重置 TUN 接口配置**：部分桌面发行版中，NetworkManager 一旦发现新出现一块虚拟网卡，就会尝试接管它甚至向其发起无果的 DHCP 请求，随后把 Mihomo 写入的静态 IP 和路由冲刷掉。可在 `/etc/NetworkManager/conf.d/99-unmanaged-tun.conf` 中声明让 NetworkManager 忽略代理虚拟网卡（例如匹配接口名 `Meta` 或 `utun*`）并重载 NetworkManager 服务。
4. **`systemd-resolved` 占用 `53` 端口导致 DNS 初始化崩溃**：Ubuntu 与 Fedora 默认由 `systemd-resolved` 绑定在 `127.0.0.53:53`。如果配置文件里强行写 `dns.listen: 0.0.0.0:53`，核心必然报 `bind: address already in use` 并退出。正确姿势是让内核 `dns.listen` 绑定在非特权高位端口（例如 `0.0.0.0:1053`），通过 TUN 块的 `dns-hijack: ["any:53", "tcp://any:53"]` 在网络层直接透明劫持 53 端口 DNS 查询包，双方互不冲突。

---

## 六、公司内网、企业 VPN、Tailscale 与 WireGuard 共存配置指南

对于远程办公人员、研发工程师与科研用户来说，最刚性的痛点莫过于：**不开 TUN，终端里的 `git`、`docker`、`pip` 连不上境外仓库；一开 TUN，公司内网 OA、内部 GitLab、测试环境，或者远程拨号用的企业 VPN（Cisco AnyConnect、GlobalProtect、FortiClient、OpenVPN）以及个人组网工具（Tailscale、WireGuard、ZeroTier）瞬间全部断联**。

要让「外网走代理、公司内网和组网通道丝滑直连并行」，关键在于彻底厘清多隧道并存时的**网段避让规则**（`route-exclude-address`）与**条件 DNS 指向**（`nameserver-policy`）。

### 6.1 常见企业 VPN 与组网工具共存边界对照表

不是所有 VPN 都能无条件和 Clash TUN 和平共处，先看清各自接管特点再配置避让方案：

| 并存软件类型 | 典型代表 | 常用私网网段与专用 DNS 特征 | 与 Clash TUN 共存策略与兼容边界 |
|---|---|---|---|
| **标准企业内网 VPN** | OpenVPN、WireGuard 企业客户端 | 下发 `10.0.0.0/8` 或 `172.16.0.0/12` 路由与公司内网 DNS（如 `10.x.0.5`） | **高度可共存**：在 Clash TUN 中排除企业分配的内网段，用 `nameserver-policy` 把公司内网域名指回公司 DNS，并设置 `strict-route: false` |
| **强策略商业安全 VPN** | Cisco AnyConnect、Palo Alto GlobalProtect、FortiClient | 视企业 IT 策略而定：分流模式（Split Tunnel）下只接管公司网段；全隧道模式（Full Tunnel）下会锁定本机路由表禁止第三方路由注入 | 若为分流模式，**先拨入企业 VPN 再开 Clash TUN** 并做好网段排除即可共存；若企业 IT 强制锁定全隧道并监控路由表篡改，请遵守企业安全合规要求，勿强行绕过 |
| **现代 P2P 虚拟组网** | Tailscale、ZeroTier | Tailscale 使用 CGNAT 网段 `100.64.0.0/10`、IPv6 `fd7a:115c:a1e0::/48` 及 MagicDNS `100.100.100.100`；ZeroTier 常分配自定义私有网段 | **高度可共存**：必须将 `100.64.0.0/10` 与 ZeroTier 网段加入 `route-exclude-address`；同时把 `*.ts.net` 域名放进 `fake-ip-filter` 并通过 `nameserver-policy` 指向 `100.100.100.100` |
| **虚拟容器与本地子系统** | Docker Desktop、WSL2、VMware/VirtualBox NAT | 常见 `172.17.0.0/12`、`192.168.x.0/24` 等虚拟网桥 | 必须加入 `route-exclude-address`，避免宿主机与虚拟机/容器内网互通数据包绕进代理 |

### 6.2 生产级多网段共存 YAML 模板（`route-exclude-address` + `nameserver-policy`）

以下给出以 **Mihomo 内核**（适用于 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)、[Clash Party](/clients/clash-party/)、[Clash Mi](/clients/clash-mi/)、[OpenClash](/clients/openclash/)、[Nikki](/clients/nikki/) 等）为标准的订阅覆写参考模板。实际使用时请把示例中的内网域名和内网 DNS 服务器地址替换为贵司真实参数：

```yaml
# Mihomo TUN 与企业 VPN / Tailscale / 局域网共存路由覆写示例
tun:
  enable: true
  stack: mixed                    # 推荐 mixed：TCP 走 system 栈保障吞吐，UDP 走 gvisor 栈保障兼容性
  auto-route: true                # 自动注入系统路由
  auto-detect-interface: true     # 自动识别物理出口网卡，切网不断连
  strict-route: false             # 与公司 VPN / Tailscale / WSL2 共存时建议设为 false，避免激进抢占全局路由
  dns-hijack:
    - "any:53"
    - "tcp://any:53"
  # 核心：以下网段绝不进入 Clash TUN 虚拟网卡，直接交还系统原路由表（物理局域网 / 公司 VPN / Tailscale）
  route-exclude-address:
    - "10.0.0.0/8"                # RFC 1918 A类私有网段（常见公司内网与 OpenVPN 网段）
    - "172.16.0.0/12"             # RFC 1918 B类私有网段（常见企业内网、Docker 与 WSL2 网段）
    - "192.168.0.0/16"            # RFC 1918 C类私有网段（家庭路由器、打印机与 NAS）
    - "100.64.0.0/10"             # Tailscale / 运营商 CGNAT 保留组网网段
    - "169.254.0.0/16"            # 链路本地自动配置地址
    - "fc00::/7"                  # IPv6 唯一本地地址（ULA，含 Tailscale IPv6 等）
    - "fe80::/10"                 # IPv6 链路本地地址

dns:
  enable: true
  enhanced-mode: fake-ip
  fake-ip-range: 198.18.0.1/16
  # 核心：针对特定内部域名后缀，绕开公共 DNS，直接交给企业内部 DNS 或 Tailscale MagicDNS 解析
  nameserver-policy:
    "*.corp.example.com": "10.10.0.5"          # 替换为公司真实内网域名与内网 DNS IP
    "*.oa.example.internal": "10.10.0.5"       # 替换为公司 OA/GitLab 真实内网域名
    "*.ts.net": "100.100.100.100"              # Tailscale MagicDNS 专用解析地址
    "geosite:cn,private":
      - "https://223.5.5.5/dns-query"
      - "https://120.53.53.53/dns-query"
```

> **进程级兜底与移动端排除技巧**：在 Linux 与 Android 平台上，如果遇到个别企业专属办公客户端（如必须全流量直连公司网关的专用拨号客户端）即便配了网段排除依然水土不服，Mihomo 的 `tun` 块还支持进程/包名级别的彻底旁路排除（如 Android 下的 `exclude-package`、Linux 下的 `exclude-uid` 或部分桌面端的进程直连规则 `PROCESS-NAME`），把企业 VPN 拨号程序自身直接放到代理接管范围之外，能进一步减少嵌套封包与死锁风险。

对于使用 **sing-box** 内核的客户端（如 [Karing](/clients/karing/)、[Hiddify](/clients/hiddify/)、[SFA](/clients/sing-box-android/)、[SFI](/clients/sing-box-ios/)、[SFM](/clients/sing-box-macos/)、[sing-box for Desktop](/clients/sing-box-desktop/)），其配置字段名称对应为 `inbounds` 里 `type: "tun"` 下的 `route_exclude_address` 数组与路由规则里的 `ip_is_private: true` 直连规则，实现思路与上述完全一致。

---

## 七、`fake-ip-filter` 生产级白名单：企业内网、微信与局域网打印机全放行

即使你在路由表里排除了 `192.168.0.0/16` 和 `10.0.0.0/8`，只要应用通过**域名**访问公司内网、NAS 共享文件夹、局域网无线打印机或微信传输服务，**DNS 这一关如果没放行，流量依然会死掉**。

原因很简单：当应用发起域名解析时，如果 Mihomo 没有把该域名列入 `fake-ip-filter`，它就会直接返回一个 `198.18.0.x` 假地址。于是你的浏览器或办公软件拿着 `198.18.0.x` 去发包——这个假地址根本不在 `route-exclude-address` 排除列表里，数据包被拉进 Clash TUN，再走海外节点或本地直连都找不到真正的内网服务器或打印机！

### 7.1 必须纳入 `fake-ip-filter` 的五大类关键域名

1. **企业内部域名与局域网后缀**：`*.lan`、`*.local`、`*.localhost`、`*.internal`、`*.corp`、`*.home.arpa` 以及贵司真实的内部域名（如 `*.oa.example.com`、`*.gitlab.internal`、`*.ts.net`）。
2. **局域网打印机与设备发现**（mDNS / Bonjour / AirPrint / DLNA）：苹果隔空投送、无线打印机、局域网投屏盒子和 NAS 几乎都使用 `.local` 后缀或局域网主机名，必须放行以免搜索不到设备或打印队列卡死。
3. **微信、QQ 与即时通讯特定探针域名**：微信 PC 端扫码登录跳转、语音通话 STUN/UDP 穿透以及部分发图接口在收到 `198.18.x.y` 时容易出现图片转圈或登录失败，需放行 `*.weixin.qq.com`、`dns.weixin.qq.com.cn`、`localhost.ptlogin2.qq.com` 等。
4. **Windows / Apple / Android 系统联网状态检测域名**（Captive Portal & NCSI）：防止任务栏出现假断网「无 Internet 小地球」、酒店/校园网 Wi-Fi 登录认证页面弹不出来、或手机误判 Wi-Fi 无网自动切回蜂窝流量。
5. **NTP 网络校时与 STUN 音视频打洞域名**：系统自动校时若拿到假 IP 或走代理绕行会产生时间漂移，进而引发 [所有节点 TLS 握手超时](/help/node-timeout/)；而游戏联机与视频会议的 STUN 打洞必须拿到真实公网地址。

### 7.2 可直接复用的 `fake-ip-filter` 生产级 YAML 片段

将以下过滤清单合并进你客户端的覆写（Overwrite）配置文件中的 `dns` 块下，**同时确保 `rules` 顶部有对应域名和私有 IP 的 `DIRECT` 规则**：

```yaml
dns:
  enable: true
  enhanced-mode: fake-ip
  fake-ip-range: 198.18.0.1/16
  fake-ip-filter:
    # 1. 局域网设备、无线打印机、NAS 与常见企业内网私有后缀
    - "*.lan"
    - "*.local"
    - "*.localdomain"
    - "*.example"
    - "*.invalid"
    - "*.localhost"
    - "*.test"
    - "*.internal"
    - "*.corp"
    - "*.intranet"
    - "*.home.arpa"
    - "*.ts.net"
    - "router.asus.com"
    - "miwifi.com"
    - "hiwifi.com"
    - "tplogin.cn"
    - "melogin.cn"
    - "+.lan"
    # 请在此追加贵司真实内网域名（例如 "+.company-oa.com"）

    # 2. 微信、QQ 登录与通讯关键探针域名
    - "localhost.ptlogin2.qq.com"
    - "localhost.sec.qq.com"
    - "localhost.work.weixin.qq.com"
    - "*.weixin.qq.com"
    - "dns.weixin.qq.com.cn"
    - "+.srv.nintendo.net"
    - "+.stun.playstation.net"
    - "xbox.*.microsoft.com"
    - "+.xboxlive.com"

    # 3. Windows NCSI 与 Apple / Google 系统联网状态探测域名（消除任务栏小地球）
    - "+.msftconnecttest.com"
    - "+.msftncsi.com"
    - "msftconnecttest.com"
    - "msftncsi.com"
    - "captive.apple.com"
    - "connectivitycheck.gstatic.com"
    - "detectportal.firefox.com"

    # 4. NTP 时间同步与 STUN 音视频/P2P 穿透域名
    - "time.*.com"
    - "time.*.gov"
    - "time.*.edu.cn"
    - "time.*.apple.com"
    - "time-ios.apple.com"
    - "time1.cloud.tencent.com"
    - "ntp.aliyun.com"
    - "ntp1.aliyun.com"
    - "stun.*.*"
    - "stun.*.*.*"
    - "+.stun.*.*"
    - "+.stun.*.*.*"
    - "+.stun.*.*.*.*"

    # 5. 常见国内网盘/音乐软件本地回环鉴权域名
    - "music.163.com"
    - "*.music.163.com"
    - "*.126.net"
    - "musicapi.taihe.com"
    - "music.taihe.com"
    - "songsearch.kugou.com"
    - "trackercdn.kugou.com"
    - "*.kuwo.cn"
    - "api-jooxtt.sanook.com"
    - "api.joox.com"
    - "joox.com"
    - "*.y.qq.com"
    - "*.music.tc.qq.com"
    - "aqqmusic.tc.qq.com"
    - "*.stream.qqmusic.qq.com"
    - "*.xiami.com"
    - "*.music.migu.cn"
    - "music.migu.cn"
    - "+.mcdn.bilivideo.cn"
```

---

## 八、退出 TUN 后全网失联急救与常见内核报错速查词典

有一类紧急情况值得单列一节处理：**平时一直开着 TUN 模式好好的，某天电脑死机强制重启或直接杀掉客户端进程后，即使不开代理，整个电脑也全部无法访问网页，连百度都提示 DNS 解析异常或连接超时**。

### 8.1 三步急救：清除 Fake-IP 缓存与残留路由

1. **刷新操作系统 DNS 缓存**（最核心，清掉残留的 `198.18.x.y` 假地址映射）：
   - **Windows PowerShell / CMD**：执行 `ipconfig /flushdns`
   - **macOS Terminal**：执行 `sudo dscacheutil -flushcache && sudo killall -HUP mDNSResponder`
   - **Linux**（`systemd-resolved`）：执行 `sudo resolvectl flush-caches`
2. **清理浏览器自带 DNS 内存缓存**：在 Chrome / Edge 地址栏打开 `chrome://net-internals/#dns`（Edge 为 `edge://net-internals/#dns`），点击 `Clear host cache` 按钮；随后切换至 `chrome://net-internals/#sockets` 点击 `Flush socket pools` 断开残留的死套接字连接。
3. **核实网卡 DNS 与系统默认路由已还原**：如果因为异常崩溃导致系统网卡 DNS 被死锁在 `127.0.0.1` 或 `198.18.0.2`，只需打开网卡属性把 DNS 改回「自动获取（DHCP）」，或重新正常启动一次客户端再点击托盘「退出」，客户端自带的清理例程通常会自动把路由和 DNS 还原干净。

### 8.2 TUN 模式高频核心报错速查表

| 内核日志报错关键词 | 所在平台 | 根因定位 | 精确处置动作 |
|---|---|---|---|
| `configure tun interface failed` / `Access is denied` | Windows | 未安装或未运行 Service Mode 服务模式，普通桌面权限无权创建 Wintun 网卡 | 在客户端设置中卸载并重装 Service Mode，确保以服务形式运行内核 |
| `Failed to load wintun.dll` / `The system cannot find the file specified` | Windows | `wintun.dll` 缺失或被 Windows Defender / 杀毒软件误隔离 | 检查安全软件隔离区并还原文件，把客户端目录加入信任排除列表 |
| `operation not permitted` / `create utun failed` | macOS / Linux | macOS 未授权 Helper 工具或 Network Extension；Linux 核心缺少 `CAP_NET_ADMIN` 权限 | macOS 重新授权 Helper 或到系统设置隐私与安全性批准扩展；Linux 对内核执行 `setcap` |
| `bind: address already in use`（`1053` 或 `53` 端口） | 全平台 | `systemd-resolved`、本地其他 DNS 工具或残余旧核心进程占用了监听端口 | Linux 改 `dns.listen` 为 `1053` 走 `dns-hijack`；用 `lsof`/`netstat` 清理旧进程 |
| `route conflict` / 退出软件后路由表中仍残存 `0.0.0.0/1` | 全平台 | 强杀进程或双 VPN 抢路由导致系统路由未及时撤销 | 重启客户端再规范退出，或重启物理网卡（关闭再重开 Wi-Fi）强制刷新接口路由 |
| 节点测速正常但开 TUN 后网页全部超时 | 全平台 | `auto-detect-interface` 识别出错、Linux `rp_filter=1` 丢包、或 `dns-hijack` 与系统 DNS 死循环 | 开启 `auto-detect-interface: true`；Linux 设 `rp_filter=2`；确认 `default-nameserver` 为纯 IP |

---

## 九、交互辅助诊断与 TUN 高可用维护清单

如果你已经核对了平台权限、路由表排除和 `fake-ip-filter` 过滤列表，但依然怀疑是 DNS 泄露或系统代理残留导致的连环故障，可以通过下方交互式故障自诊工具进一步锁定原因组合：

<DecisionToolsSuite single-tool="trouble" />

在日常长期开启 TUN 模式时，建议配合以下四条维护习惯确保内网与外网双通不掉线：
1. **TUN 模式与系统代理二选一**：开启 TUN 接管全盘流量后，建议关闭客户端的「系统代理（System Proxy）」开关，减少多层本地环回转发，避免与 [系统代理冲突修复](/help/system-proxy-conflict/) 中提及的浏览器扩展打架。
2. **退出或关机前规范关闭客户端**：让内核有序卸载虚拟网卡并撤销 `0.0.0.0/1` 接管路由；如遇强杀进程后短暂断网，第一时间按第八节步骤刷新系统与浏览器 DNS 缓存。
3. **定期对照 DNS 检测工具排查泄露**：每次大改 `dns` 与 `fake-ip-filter` 后，结合 [DNS 泄露与劫持排查指南](/help/dns-leak-hijack/) 与 [Clash TUN 与 Fake-IP 原理解析](/wiki/tun-and-dns/) 核实国内域名拿国内 CDN、海外域名不泄露本地运营商 DNS。
4. **核心升级后记得复查系统权限**：Windows 升级 [Clash Verge Rev](/clients/clash-verge-rev/) 等桌面端后，若 TUN 失效先重装一次 Service Mode；Linux 替换独立内核二进制后，重新运行一次 `setcap`。
