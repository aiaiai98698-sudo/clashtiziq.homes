---
title: "Clash TUN 虚拟网卡模式与 Fake-IP DNS 原理解析：系统代理差异、防污染与生产级 YAML"
h1: "Clash TUN 虚拟网卡模式与 Fake-IP DNS 原理解析：系统代理差异、防污染与生产级 YAML"
breadcrumbTitle: "Clash TUN 模式与 Fake-IP DNS 原理"
description: "深入浅出拆解 L4/L7 系统代理（System Proxy）与 L3 网络层 TUN 虚拟网卡抓包接管的底层架构差异，完整走查 Fake-IP（198.18.0.0/16）与 Redir-Host 两种 DNS 解析生命周期，说明如何防止 DNS 泄露与国内 CDN 绕路误判，提供可直接复制的 Mihomo dns + tun + fake-ip-filter 生产级 YAML 配置。"
category: "网络技术百科"
evidenceBadge: "本地接管与 DNS 核心词条 · 含完整 Mihomo 配置"
sourceNote: "clients.json (28 款) + Mihomo/sing-box TUN 与 DNS 规范"
schemaType: "TechArticle"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "打开系统代理（System Proxy）和打开 TUN 虚拟网卡模式到底有什么本质区别？"
    a: "系统代理工作在应用层与套接字层（L4/L7），它只是向操作系统写入一个 127.0.0.1:7897 的 HTTP/SOCKS5 代理地址，完全依赖软件自身是否自觉读取这个设置。像浏览器会主动遵循它，但终端命令行（git、curl、docker）、游戏客户端、UWP 应用以及部分桌面程序会直接无视系统代理直连网卡；而 TUN 模式是在网络层（L3）虚拟出一块真实网卡并改写系统路由表，把所有进程的 IP、TCP、UDP 与 ICMP 数据包全部强制截获送入 Clash 内核处理。"
  - q: "什么是 Fake-IP（198.18.0.0/16），为什么开启它之后网页打开好像快了一截？"
    a: "Fake-IP 是 RFC 2544 保留用于网络基准测试的私有保留 IP 段（198.18.0.0/16）。在 Fake-IP 模式下，当浏览器请求解析 google.com 时，Mihomo 不需要傻等远端 DNS 服务器跨海把真实 IP 查回来，而是在 1 毫秒内直接编造一个如 198.18.0.52 的假 IP 返回给浏览器并记在本地内存映射表里；浏览器立刻把数据包发往这个假 IP，Mihomo 从内核里抓包后反查出原始域名，直接把域名交给海外代理节点去做远端解析和建连，省掉了本地等待海外 DNS 的往返延迟，同时彻底避免本地 DNS 污染。"
  - q: "既然 Fake-IP 这么快，为什么它常常与公司内网 VPN、局域网设备或微信/游戏冲突？"
    a: "因为 Fake-IP 会对几乎所有经过的域名返回 198.18.x.y 假地址。如果某款联机游戏需要把解析到的真实服务器 IP 放进 P2P/STUN 协议包里交换、或者公司内网 VPN 依赖客户端真实解析出 10.x.x.x 内网地址建立直连隧道、或者某些软件把 198.18.x.y 缓存在系统 DNS 缓存里——当你关掉 Clash 后，这些软件继续往无效的 198.18.x.y 发包就会彻底断网。因此必须通过 fake-ip-filter 把局域网、NTP、STUN、游戏和企业内网域名排除在 Fake-IP 之外。"
  - q: "Fake-IP 模式和 Redir-Host 模式应该怎么选，它们在分流和防 DNS 泄露上有什么差异？"
    a: "Fake-IP 响应极快、天然在客户端侧只依赖域名匹配且能把海外域名彻底留到境外落地端解析，是最适合现代 Mihomo 与 TUN 的默认首选方案；Redir-Host 模式则会先等待真实 DNS 解析结果拿到真实海外 IP 后再按域名或 GEOIP 规则分流，适合非常介意假 IP 缓存残留或需要兼容某些严格验证真实 IP 的专业网络工具。但要注意 Redir-Host 如果配置不当导致本地 DNS 把海外域名发给国内 DNS 解析，极易发生 DNS 污染或泄露。"
  - q: "开启 TUN 模式后出现微信发不出图片、国内淘宝或 B 站访问变慢甚至走代理绕圈是怎么回事？"
    a: "最常见的原因是国内 CDN 误路由或国内 DNS 配置不当。如果 dns 配置里把国内知名域名交给了海外 DoH 解析，海外 DNS 可能会返回位于美国或新加坡的境外 CDN 节点 IP，随后 GEOIP,CN 规则匹配失败，导致连淘宝图片都要绕一圈香港节点再回国。解决方案是在 nameserver-policy 里强制让 geosite:cn 走国内干净的 DNS（如阿里或腾讯 DoH），确保拿到离你最近的本地电信、联通或移动 CDN IP。"
  - q: "Windows 和 macOS 开启 TUN 模式为什么总是提示需要管理员权限或安装服务模式？"
    a: "因为创建 L3 虚拟网络接口（Windows 的 Wintun 驱动、macOS 的 utun 设备）以及修改操作系统内核主路由表属于特权级内核网络操作，普通桌面用户权限被操作系统安全机制严格禁止。在 Clash Verge Rev、FlClash 或 Clash Party 中安装一次后台服务模式后，日常无需再以管理员身份弹窗启动图形界面即可稳定开关 TUN。"
  - q: "TUN 模式下的 stack（协议栈）选项有 system、gvisor 和 mixed 三种，日常该选哪一个？"
    a: "在现代 Mihomo 内核里，官方推荐优先使用 mixed 混合栈：TCP 走高性能的 system 系统内核栈以降低 CPU 占用和提升大流量吞吐，UDP 走兼容性极强的 gVisor 用户态栈以规避某些系统内核 UDP 转发兼容缺陷。如果个别老旧系统环境下 mixed 出现异常断流，再对照切换为纯 system 或纯 gvisor 测试。"
  - q: "怎么检查自己当前的 TUN 与 DNS 配置到底有没有发生 DNS 泄露？"
    a: "配置好规则与 TUN 后，可以访问第三方公开检测页（如 dnsleaktest.com 的 Extended Test 或 browserleaks.com/dns），观察页面列出的最终向根域发起解析的 DNS 出口归属地。在健康的规则分流下，海外网站域名应当全部显示由代理落地所在地区（例如香港、新加坡或美国节点出口）或海外公共加密 DNS 解析，而绝不能在测试海外敏感域名时暴露你本地中国联通、电信或移动省网的明文 DNS 服务器 IP。"
  - q: "我在客户端开了 TUN 模式，那还需要把系统代理也同时开着吗？"
    a: "通常不需要同时开启，开启 TUN 模式后建议关闭系统代理。因为在 Windows 或 macOS 上如果同时开启系统代理和 TUN，浏览器流量会先被送入本地 HTTP 端口、然后再通过路由层或环回检查，不仅多走一层不必要的用户态端口转发，还可能在退出软件或与浏览器扩展冲突时引发端口死循环。仅在少数特定应用顽固绑定了独立系统代理逻辑时才考虑单独调试。"
relatedLinks:
  - label: "返回网络技术百科中心"
    href: "/wiki/"
  - label: "Clash 规则分流与 GEOIP 逻辑"
    href: "/clash/routing-rules/"
  - label: "Clash 内核演进与 Mihomo 全史"
    href: "/clash/mihomo-core/"
  - label: "TUN 模式失效与企业内网排错"
    href: "/help/tun-mode-issues/"
  - label: "DNS 泄露与劫持排查指南"
    href: "/help/dns-leak-hijack/"
  - label: "系统代理冲突排查手册"
    href: "/help/system-proxy-conflict/"
  - label: "Clash Verge Rev 客户端档案"
    href: "/clients/clash-verge-rev/"
  - label: "IEPL 与 IPLC 国际专线区别"
    href: "/wiki/iepl-vs-iplc/"
---

# Clash TUN 虚拟网卡模式与 Fake-IP DNS 原理解析：系统代理差异、防污染与生产级 YAML

## 一、Answer-First 核心结论：为什么系统代理管不住终端，而 TUN + Fake-IP 是终极解？

刚接触 Clash 类客户端的用户，几乎都遭遇过同一个令人抓狂的怪事：明明桌面右下角写着已开启代理，Chrome 浏览器打开 Google、YouTube 飞快，可一旦打开命令行终端执行 `git clone`、`pip install`、`docker pull`，或者打开 VS Code 里的 AI 编程助手、PC 端游戏启动器，流量却像是撞上了一堵看不见的墙——依然直接从本地宽带直连出去，卡在超时报错里纹丝不动。

出现这种割裂现象的根源，不在于机场节点坏了，而在于你只开启了 系统代理（System Proxy），而没有启用工作在操作系统网络层的 **TUN 虚拟网卡模式**；同时，在移动终端与全局接管环境下，搭配 **Fake-IP DNS** 机制才能彻底堵死国内运营商 DNS 污染与跨国 CDN 误路由两大顽疾。概括起来，本词条有四项核心工程结论：

1. **L4/L7 系统代理是礼貌通知，L3 TUN 虚拟网卡是强制接管**：系统代理仅仅是在操作系统设置里挂出一个 `127.0.0.1:7897` 的 HTTP 或 SOCKS5 监听端口，应用软件自觉读取才生效，命令行工具、底层系统服务、UWP 应用与绝大多数游戏原生无视它；**TUN 模式**则向系统内核注册一块三层虚拟网卡并改写全局路由表，在 IP 数据包离开物理网卡前的最后一道关口统一截获全部进程流量，实现无死角全盘规则分流。
2. **Fake-IP（`198.18.0.0/16`）消除了跨海 DNS 等待与本地污染**：在传统 `Redir-Host` 模式下，客户端拿到域名后先查真实 IP 再匹配规则，容易因本地延迟或 DNS 缓存污染翻车；而 `Fake-IP` 模式会在 `1` 毫秒内直接给应用返回一个保留段假 IP（`198.18.x.y`），等应用把实际 TCP 或 UDP 报文发进 TUN 网卡时，Mihomo 再凭内存映射表反查出原始域名并直接交由海外节点去远端解析，兼顾了极速首包打开与彻底防 DNS 泄露。
3. **DNS 泄露与国内 CDN 绕路是配置失误的孪生兄弟**：想让国内淘宝、B 站直连拿本地最快的城域 CDN，同时让海外域名绝对不经过国内明文 DNS 防止泄露与污染，必须在 Mihomo 的 `dns` 配置块中严格划分 引导 DNS（`default-nameserver`）、代理域名解析器（`proxy-server-nameserver`）与 分流策略 DNS（`nameserver-policy`）三道边界。
4. **`fake-ip-filter` 与 `route-exclude-address` 是保障微信、游戏、企业内网不炸的护栏**：如果不把局域网网段（`192.168.0.0/16`、`10.0.0.0/8`）、企业 VPN（如 Tailscale `100.64.0.0/10`）、NTP 对时与游戏 STUN 域名排除在外，TUN 与 Fake-IP 就会引发关掉代理后断网、公司内网打不开或 P2P 语音失败等经典冲突。

下面这张系统内部流向拓扑图展示了应用层流量、本地 DNS 引擎、TUN 虚拟网卡与系统物理网卡之间的数据交接关系。

<DataVisualCharts mode="topology" />

---

## 二、L4/L7 系统代理 vs L3 TUN 虚拟网卡：抓包机制与权限边界全拆解

要明白为什么桌面软件必须用两个不同的开关来管理流量接管，需要回到计算机网络的 OSI 分层模型中去看清数据包的流动轨迹。

### 2.1 系统代理：应用层的君子协定

当你在 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/) 或 [v2rayN](/clients/v2rayn/) 上勾选系统代理时，软件在背后做的事情其实极其简单：它只是在本地回环接口开了一个监听端口（如 `127.0.0.1:7897`），然后调用操作系统的配置 API（Windows 修改注册表 `Internet Settings` / WinINet，macOS 调用 `networksetup` 设置 Wi-Fi 与以太网的 HTTP 与 SOCKS 代理字段）。

这套机制最大的短板在于**它没有任何强制力**：
- **现代浏览器，如 Chrome、Edge、Safari 与 Firefox**：遵循操作系统代理规范，会乖乖把请求打包成 `CONNECT` 或 SOCKS5 报文主动送到 `127.0.0.1:7897`。
- **终端与开发工具，如 Git、Curl、Docker、Node、Python 与 Go**：绝大多数只读取当前 Shell 进程里的 `HTTP_PROXY` / `HTTPS_PROXY` 环境变量，根本不看操作系统的图形化代理设置；Docker Desktop 守护进程或 WSL2 虚拟机更因为网络命名空间隔离而经常直连物理出口。
- **游戏、语音与传统桌面客户端**：几乎全部使用操作系统底层 `Socket` 接口直接向目标 IP 发起 TCP 或 UDP 通信，完全绕过 HTTP 与 SOCKS 系统代理；UWP 应用在 Windows 上甚至被沙盒默认禁止访问 `127.0.0.1` 回环地址，导致商店应用在只开系统代理时直接无法联网。

### 2.2 TUN 虚拟网卡模式：网络层的全进程截获引擎

为了终结「一半软件能通、一半软件直连超时」的窘境，**TUN 模式**直接把战场下沉到了操作系统内核的三层（Network Layer）网络协议栈。

```text
[普通应用 / 浏览器 / Git / 终端 / 游戏 / 系统后台进程]
                         │
            (统统无需配置代理, 照常调用 Socket 发包)
                         │
                         ▼
       [操作系统内核路由表 (Routing Table)]
       (TUN 模式接管 0.0.0.0/1 与 128.0.0.0/1 默认路由)
                         │
          ┌──────────────┴──────────────┐
          ▼                             ▼
[命中 route-exclude-address]    [其余所有流量强行导入]
(局域网 / 内网VPN直接跳过)     [L3 TUN 虚拟网卡 (wintun / utun)]
                                        │
                                        ▼
                            [Mihomo 协议栈解析 (mixed/system/gvisor)]
                            (提取目标IP / SNI域名 / 反查 Fake-IP 表)
                                        │
                          ┌─────────────┴─────────────┐
                          ▼                           ▼
                 [匹配 DIRECT 直连规则]        [匹配 PROXY 代理规则]
                 通过物理网卡直接出站          封装为 VLESS/SS/Trojan 发往节点
```

拆解 TUN 接管工程里的四个核心技术细节：
1. **为什么接管路由表用 `0.0.0.0/1` 和 `128.0.0.0/1`，而不是直接覆盖 `0.0.0.0/0`**？
   在 IPv4 最长前缀匹配原则里，掩码长度 `/1` 比默认网关的 `/0` 更精确。Mihomo 创建 TUN 网卡后添加这两条合起来正好覆盖全网的半区路由，无需粗暴删掉你原本路由器下发的默认网关——一旦你关闭 TUN，这两条临时路由自动撤销，原本的局域网默认网关瞬间毫发无损地恢复。
2. **协议栈选择：`system`、`gvisor` 与 `mixed` 的核心差异**
   TUN 网卡捕获的是裸 IP 数据包，而代理协议需要转发的是 TCP 连接或 UDP 数据报。代理内核必须用一套网络协议栈把抓到的 IP 包重组还原成流：
   - **`system` 原生内核栈**：复用操作系统的原生内核协议栈处理连接，吞吐极限极高、CPU 占用低，但在部分平台容易与第三方杀毒防火墙软件产生驱动级冲突。
   - **`gvisor` 用户态协议栈**：Google 用 Go 语言在用户态实现的完整网络协议栈，沙盒隔离性强、兼容几乎所有疑难系统环境，代价是在千兆跑满时内存与 CPU 开销略高于原生内核栈。
   - **`mixed` 混合栈**：这是生产环境的默认首选。它结合两者之长，让 TCP 连接走高速高效的 `system` 栈，让 UDP 报文走兼容性极佳的 `gvisor` 栈，是目前 Mihomo 生态（包括 [Clash Verge Rev](/clients/clash-verge-rev/)、[Clash Mi](/clients/clash-mi/)、[Nikki](/clients/nikki/) 等）最均衡的配置。
3. **死循环防呆机制**：`auto-detect-interface: true`
   既然 TUN 接管了全机流量，那 Clash 内核自己向境外机场服务器发出去的加密代理数据包，如果不做特殊标记，岂不是又被内核路由表送回 TUN 网卡里自己套自己无限死循环？开启 `auto-detect-interface: true`（在桌面端配合服务模式或策略标记）会让内核自动探测当前真实连外网的物理网卡，如以太网或 Wi-Fi，强制把代理出站流量绑定到真实物理出口发走，彻底避免回环死锁。
4. **跨操作系统底层驱动实现与权限前提**
   因为创建虚拟网卡并改写全局路由表需要最高系统权限，各大平台采用了截然不同的驱动机制：
   - **Windows 平台**：主要调用 WireGuard 团队开源的高性能用户态驱动 `wintun.dll`，必须配合 Windows Service 后台服务模式或管理员权限才可挂载设备；
   - **macOS 平台**：通过内核原生 `utun` 接口创建点对点虚拟设备，通常由客户端安装的提权辅助工具托管，因此首次开启 TUN 会弹窗输入开机密码；
   - **Linux 与 OpenWrt 平台**：利用内核 `/dev/net/tun` 配合策略路由或 `nftables` TPROXY 透明代理完成旁路由与主路由全网接管（如 [OpenClash](/clients/openclash/)、[Nikki](/clients/nikki/)、[PassWall2](/clients/passwall2/)）；
   - **Android 与 iOS 移动端**：由于手机系统没有传统桌面 HTTP 系统代理，包括 [FlClash](/clients/flclash/)、[v2rayNG](/clients/v2rayng/)、[SFA](/clients/sing-box-android/)、[Shadowrocket](/clients/shadowrocket/)、[Stash](/clients/stash/) 与 [SFI](/clients/sing-box-ios/) 在内的全部移动客户端，本质上都是通过系统的 `VpnService` 或 `NEPacketTunnelProvider` 接口运行在 TUN 虚拟网卡模式之下。

---

## 三、Fake-IP（`198.18.0.0/16`）vs Redir-Host：两种 DNS 解析生命周期深度对照

既然 TUN 虚拟网卡截获的只是包含**源 IP 和目标 IP**的三层数据包，那 Clash 赖以生存的 `DOMAIN-SUFFIX,google.com` 等基于**域名**的分流规则又是怎么生效的呢？答案完全取决于本地接管模块选择的 DNS 映射策略：**Redir-Host** 还是 **Fake-IP**。

### 3.1 `Redir-Host` 模式工作流：先拿真实 IP，再做规则判断

在早期传统的 `Redir-Host` 模式下，每一次访问网页必须走完以下冗长步序：
1. 应用请求查询 `www.youtube.com` 的 IP；
2. Mihomo 劫持本地 53 端口（或 TUN DNS 监听端口）收到请求，**必须停下来向上游 DNS 服务器发起真实查询**，如果本地查不到或走远程加密 DNS，就要等待几十到上百毫秒的跨海往返；
3. 拿到真实 IP（比如 `142.250.x.y`）后返还给应用，并在内存里记录该 IP 对应 `www.youtube.com`；
4. 应用拿到真实 IP 后发出 SYN 包进入 TUN，Mihomo 凭记录或 TLS ClientHello 中的 SNI 取出域名匹配规则；若没有域名记录且非 TLS 流量，则退化为只能靠 `GEOIP` 匹配。

`Redir-Host` 的优势是应用手里拿到的永远是货真价实的公网 IP，绝不产生假 IP 缓存残留；缺点则是**首包建立延迟受上游 DNS 解析速度拖累**，且如果多条域名恰好共享同一个 CDN IP（如 Cloudflare 大量站点共享 IP），只凭 IP 反查域名容易引发上下文串台，同时国内和海外 DNS 策略稍有配置疏漏就可能发生 DNS 泄露或污染。

### 3.2 `Fake-IP` 模式工作流：`198.18.0.0/16` 毫秒级虚拟映射与远端解析

为了把 DNS 延迟压低到物理极限并彻底根治海外域名在本地被查出污染 IP 的顽疾，Clash 生态引入了 **Fake-IP** 机制（在 IETF RFC 2544 标准中，专门预留给网络基准测试、在真实公网路由表中永远不会出现的私有地址段 **`198.18.0.0/16`**，共提供 65,534 个可用地址）：

1. **零等待瞬间响应**：当任何程序查询 `www.youtube.com` 时，Mihomo 查到该域名不在 `fake-ip-filter` 跳过列表里，**根本不向上游发任何 DNS 请求**，直接在 `<1ms` 内从 `198.18.0.0/16` 地址池里顺序分配一个空闲地址（例如 `198.18.0.42`）写入内存双向 LRU 映射表，立刻返回给应用程序。
2. **极速入栈与反查还原**：应用程序在毫无察觉中瞬间拿到了一个看似合法的 IPv4 地址，毫不犹豫地往 `198.18.0.42:443` 发出连接数据包。数据包落入 TUN 虚拟网卡，Mihomo 看到目标地址属于 `198.18.0.0/16`，立即从内存表里 `O(1)` 反查还原出原始域名 `www.youtube.com`。
3. **域名直投远端节点解析**：匹配规则命中海外代理组后，Mihomo **直接将原始域名 `www.youtube.com`（而不是那串假 IP）封装进 VLESS、Trojan 或 Shadowsocks 请求头**发往香港或新加坡的境外落地服务器，最终由境外服务器在当地就近解析出距离落地机最近的 YouTube CDN 真实 IP 并完成连接。

### 3.3 `Fake-IP` vs `Redir-Host` 核心工程参数对比表

| 工程对比维度 | Fake-IP 模式（`198.18.0.0/16`） | Redir-Host 模式 |
|---|---|---|
| **应用获取 DNS 响应耗时** | **`< 1ms`**，本地内存直接分配 | 几十至数百毫秒，受上游 DoH/DoT 响应拖累 |
| **海外域名防 DNS 污染能力** | **极强**，海外域名根本不在本地发起真实解析 | 依赖上游加密 DNS 与合理的分流策略配置 |
| **境外 CDN 调度精准度** | **最优**，由境外落地节点在当地解析出最佳 CDN | 若本地误用国内或跨区 DNS，容易给海外网站分配劣质远距离 CDN |
| **规则匹配准确度** | 100% 精准保留原始请求域名，不依赖 SNI 嗅探 | 非 TLS 明文流量或无 SNI 流量只能退化依赖 IP/GEOIP 匹配 |
| **对 P2P、游戏与内网的兼容性** | 需配合完整的 **`fake-ip-filter`**，否则易报错 | **极佳**，返回真实 IP，各类特殊协议兼容性最高 |
| **关闭软件后的缓存残留风险** | 若软件崩溃且未清系统缓存，浏览器可能缓存假 IP 几分钟 | **无残留假 IP 风险** |

### 3.4 域名嗅探（Sniffer）与 Fake-IP 的协同工作机制

在实际使用里，有一类特殊应用根本不走系统 DNS 查询，而是**自己提前在代码里硬编码了海外服务器 IP**，或者使用内置的私有 DoH 直接拿到了真实 IP 然后直接发往 TUN 网卡。由于这种请求在入栈前完全没经过 Mihomo 的 DNS 模块，没有触发 Fake-IP 分配，如果不加处理，到了 Mihomo 规则引擎面前就只剩下一个冰冷的 IP 地址，导致所有 `DOMAIN-SUFFIX` 域名规则全部失效！

此时，`sniffer`（协议嗅探器） 承担了最后一道智能补救职责：
- 当 TUN 收到一个没有域名映射记录的裸 IP TCP 443 连接或 UDP 443 QUIC 连接时，Mihomo 会先暂存首包，瞬间提取出明文 TLS `ClientHello` 扩展里的 SNI 域名（或 HTTP 明文请求里的 `Host` 头），从而重新把「只带 IP 的流量」恢复成「带真实域名的请求」，让 `DOMAIN-SUFFIX` 与 `GEOSITE` 规则继续精确命中。
- 需要避开的例外是类似米家智能家居控制（`Mijia Cloud`）或苹果推送通道（`+.push.apple.com`）等自定义私有 TLS 通信：对它们强制篡改目标地址会导致设备校验异常掉线，因此在下面的生产配置里特意将它们放入 `sniffer.skip-domain` 白名单。

---

## 四、防止 DNS 泄露与国内 CDN 绕路误判的三重隔离原则

哪怕你已经打开了 TUN 和 Fake-IP，如果 `dns:` 配置块里胡乱堆砌海外 DNS 或没有做好分流，照样会出现两个极端糟糕的副作用：
- 副作用 A（国内 CDN 绕路，淘宝、B 站与爱奇艺变卡）：当处于 `Fake-IP` 过滤列表中的国内域名、或者运行在 `Redir-Host` 与 `GEOIP` 判定前的域名，被送到了 `8.8.8.8` 或 `1.1.1.1` 这类海外 DNS 解析时，海外服务器拿到的并不是你家所在的电信或移动出口 IP，于是它给你返回了一个位于美国西海岸或新加坡的海外淘宝或国内站点边缘 IP。随后规则匹配 `GEOIP,CN` 失败，原本该直连飞快的国内请求被生生塞进了跨国代理隧道绕了一大圈。
- 副作用 B（DNS 泄露，国内 ISP 依然看见你在查敏感域名）：在代理客户端中如果把普通国内明文 `223.5.5.5` 填进了海外默认解析队列，或者浏览器自己强行开启了基于本地直连网络的私有 DoH 而没有交给 TUN 接管，访问海外站点前就会在本地网络里发出明文或直连 DNS 查询，造成典型的 DNS 泄露（DNS Leak）。

彻底解决这两个问题的标准工程方案是建立 **四级隔离 DNS 架构**：
1. 引导解析器（`default-nameserver`）：必须是纯 IP 地址（绝不能写域名），专门用来在开机第一秒先解析后面加密 DoH/DoT 服务器的域名（如解析 `dns.alidns.com` 本身），通常填写纯净国内公共 IP `223.5.5.5` 与 `119.29.29.29`。
2. 机场节点域名专用解析器（`proxy-server-nameserver`）：专门负责解析订阅配置文件里那些机场中转入口域名（`server: cn-sz-relay.example.com`）。这一项必须指向国内快速干净的 DoH（如阿里或腾讯），确保机场入口域名解析出正确的国内机房 IP，绝不能拿海外 DNS 去解析国内中转域名造成鸡生蛋死锁。
3. 策略定向分流（`nameserver-policy`）：利用精确域名集 `geosite:cn` 与 `geosite:private`，把所有明确的国内域名和局域网域名提前切流给国内加密 DoH 解析，把其余所有未知与海外域名留给全局 `nameserver`（或直接由 Fake-IP 接管送往代理落地端处理）。
4. **防泄露兜底与 IPv6 双栈收口**：在需要真实解析海外域名时（如配置了 `fallback` 或开启部分 `Redir-Host` 过滤名单），务必设置 `respect-rules: true` 确保海外 DoH（`https://dns.google/dns-query`、`https://cloudflare-dns.com/dns-query`）本身通过代理出口发出；同时在没有完整端到端 IPv6 代理支持的家宽或校园网环境中，应当重点防范 **IPv6 双栈侧信道泄露**。

### 4.1 为什么双栈环境下关闭无效 IPv6 解析能同时消除泄露与卡顿？

目前中国内地绝大多数三大运营商家庭宽带与手机 5G 网络已经默认下发公网 IPv6 地址，而多数消费级机场的中转入口或境外落地节点依然主要承载 IPv4。如果你的桌面客户端开启了 TUN 却放任系统同时查询与转发不完整的 IPv6 流量：
- 第一种危险是 **AAAA 记录直连泄露**：部分终端向本地运营商分配的 IPv6 DNS 服务器直接查询了海外域名的 AAAA 记录，跳过了 IPv4 TUN 的 `dns-hijack`；
- 第二种常见困扰是 **IPv6 握手假死卡顿**：浏览器按照 Happy Eyeballs 优先尝试连接海外 IPv6 地址，却因为代理节点并不通 IPv6 而白白卡在 `300ms–2000ms` 超时等待后才回退到 IPv4。因此在确定机场和本地端并未全链路打通原生 IPv6 代理前，在 `dns` 块显式设置 `ipv6: false` 往往既更安全又提速明显（详见 [DNS 泄露排查手册](/help/dns-leak-hijack/)）。

---

## 五、可直接复制的生产级 Mihomo `dns` + `tun` + `fake-ip-filter` YAML

下面这份配置骨架遵循新版 Mihomo（Clash Meta） 官方最新规范（剔除了老旧已废弃参数），可直接贴入 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)、[Clash Mi](/clients/clash-mi/)、[Clash Party](/clients/clash-party/) 或 [Nikki](/clients/nikki/) / [OpenClash](/clients/openclash/) 的全局覆写脚本（Overwrite）或合并模板中使用。

```yaml
# =====================================================================
# Mihomo (Clash Meta) 生产级 TUN + Fake-IP + 防泄露/防绕路 DNS 完整配置
# 适用客户端：Clash Verge Rev / FlClash / Clash Mi / Clash Party / Nikki / OpenClash
# =====================================================================

# 开启域名嗅探：对未经过本地 DNS 直接发 IP 的流量（如部分硬编码 IP 应用）嗅探 TLS SNI 与 HTTP Host
sniffer:
  enable: true
  parse-pure-ip: true                 # 对纯 IP 连接也尝试提取 SNI 交给域名规则分流
  sniff:
    HTTP:
      ports: [80, 8080-8880]
      override-destination: true
    TLS:
      ports: [443, 8443]
    QUIC:
      ports: [443, 8443]
  skip-domain:
    - "Mijia Cloud"                   # 跳过米家智能家居等私有 TLS 通信，防止设备离线
    - "+.push.apple.com"

tun:
  enable: true
  stack: mixed                        # 推荐 mixed：TCP 走 system 高性能内核栈，UDP 走 gvisor 高兼容栈
  dns-hijack:
    - "any:53"                        # 强制劫持局域网或本机发往任意 53 端口的 UDP/TCP DNS 请求
    - "tcp://any:53"
  auto-route: true                    # 自动接管 0.0.0.0/1 与 128.0.0.0/1 路由
  auto-detect-interface: true         # 自动绑定当前物理出口网卡，彻底防止回环死循环
  strict-route: true                  # 严格路由：封堵未经过代理体系的冗余侧通道泄露（如与企业VPN冲突可先改 false 排查）
  mtu: 1400                           # 兼顾 PPPoE(1492) 与 IEPL 二层封装头的安全 MTU，防止大包分片卡死
  # 排除内网与常见组网网段，保护公司 VPN、局域网 NAS 与 Tailscale/ZeroTier 正常直连
  route-exclude-address:
    - 10.0.0.0/8
    - 172.16.0.0/12
    - 192.168.0.0/16
    - 100.64.0.0/10                   # CGNAT 及 Tailscale 内网组网常用段
    - fc00::/7

dns:
  enable: true
  listen: 0.0.0.0:1053
  ipv6: false                         # 若本地未完整部署纯正 IPv6 代理链路，关闭可减少大量无效等待与 AAAA 泄露
  enhanced-mode: fake-ip
  fake-ip-range: 198.18.0.1/16
  respect-rules: true                 # 关键防泄露：上游 DNS 查询本身也严格遵循下方 rules 走直连或代理

  # 1. 引导解析器（仅填纯 IP，用于解析 DoH 域名本身）
  default-nameserver:
    - 223.5.5.5
    - 119.29.29.29

  # 2. 机场节点服务器域名专用解析（始终走国内高速解析，防止中转节点域死锁）
  proxy-server-nameserver:
    - https://dns.alidns.com/dns-query
    - https://doh.pub/dns-query

  # 3. 核心默认解析器（当 respect-rules: true 时，未匹配直连的海外加密 DoH 会通过代理出站解析，消除泄露）
  nameserver:
    - https://dns.google/dns-query
    - https://cloudflare-dns.com/dns-query

  # 4. 策略定向分流：把明确的国内域名与私有域名留在国内 DoH，拿到最优本地三网 CDN IP
  nameserver-policy:
    "geosite:cn,private":
      - https://dns.alidns.com/dns-query
      - https://doh.pub/dns-query

  # 5. Fake-IP 白名单豁免列表（核心避坑区：这些域名必须返回真实 IP，绝不能给 198.18.x.y）
  fake-ip-filter:
    - "*.lan"
    - "*.localdomain"
    - "*.example"
    - "*.invalid"
    - "*.localhost"
    - "*.test"
    - "*.local"
    - "*.home.arpa"
    - "time.*.com"
    - "time.*.gov"
    - "time.*.edu.cn"
    - "time.*.apple.com"
    - "time-ios.apple.com"
    - "time1.*.com"
    - "ntp.*.com"
    - "*.ntp.org.cn"
    - "+.pool.ntp.org"
    - "stun.*.*"
    - "stun.*.*.*"
    - "+.stun.playstation.net"
    - "+.srv.nintendo.net"
    - "xbox.*.*.microsoft.com"
    - "*.*.xboxlive.com"
    - "lens.l.google.com"
    - "+.msftconnecttest.com"          # Windows 联网状态小地球检测，避免错判无网络
    - "+.msftncsi.com"
    - "connectivitycheck.gstatic.com"
    - "mesu.apple.com"
    - "swscan.apple.com"
    - "+.qq.com"                      # 腾讯/微信支付、登录及局域网辅助域名，避免偶尔假 IP 兼容问题
    - "+.tencent.com"
    - "+.weixin.qq.com"
    - "localhost.ptlogin2.qq.com"
    - "localhost.sec.qq.com"
    - "+.corp"                        # 若有公司特定内网后缀（如 *.internal / *.company.com），请补充在此
    - "geosite:cn"                    # 所有明确国内网站均返回真实国内 CDN IP 并直连，彻底防退出软件后的缓存残留
```

### 5.1 sing-box 与 Clash 在 TUN 与 Fake-IP 生态上的核心差异

对照站内 28 款客户端档案（见 `data/clients.json`），当前支持现代化 TUN 与 Fake-IP 的软件主要分为 **Mihomo** 生态与 **sing-box** 生态两大技术路线：
- **sing-box 体系**，包括 [Karing](/clients/karing/)、[Hiddify](/clients/hiddify/)、[SFA](/clients/sing-box-android/)、[SFI](/clients/sing-box-ios/)、[SFM](/clients/sing-box-macos/)、[sing-box for Desktop](/clients/sing-box-desktop/) 与 [HomeProxy](/clients/homeproxy/)：同样支持 `mixed` 协议栈、`198.18.0.0/15` 虚拟段以及 `route_exclude_address`，但它将嗅探与 DNS 路由拆分为独立精细的 `route.rules` 动作（例如 `action: sniff` 与 `action: hijack-dns`），不再依赖隐式的全局开关。同时 sing-box 原生提供了对全平台统一的底层内存控制，极低内存占用的特性让它在嵌入式路由器与移动端表现尤为突出。
- **Mihomo 体系**，包括 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)、[Clash Mi](/clients/clash-mi/)、[Clash Party](/clients/clash-party/)、[OpenClash](/clients/openclash/) 与 [Nikki](/clients/nikki/)：最大优势在于与国内海量的机场 Clash YAML 订阅生态无缝对接，消费者只需准备几十行全局覆写脚本即可在不破坏机场节点列表的前提下接管 TUN、DNS 与 Fake-IP 白名单，维护和排查门槛对普通用户更为友好。

### 5.2 企业办公内网、Docker 与 WSL2 开发环境的无痛共存指南

很多程序员与远程办公用户在刚打开 TUN 模式时，往往会瞬间遇到公司内网系统失灵、本地 Docker 容器无法访问宿主机代理、或者 WSL2 子系统里命令行彻底断网的尴尬状况。把以下三项工程边界配置到位，就能实现开发工具与办公内网的和平共存：
1. **Docker 容器与 WSL2 网络互通策略**：在 Windows 11 环境下运行 WSL2 时，WSL2 默认通过 Hyper-V 虚拟交换机与宿主机通信（通常分配在 `172.16.0.0/12` 网段）。确保该私有网段列在 `tun.route-exclude-address` 中，可以避免宿主机到 WSL2 的本地回包被误抓进 TUN 隧道；如果需要让 WSL2 内部直接无感享受 TUN 代理，建议开启 WSL2 新版的 `networkingMode=mirrored`（镜像网络模式）并关闭 WSL 自身重复代理环境变量，从而让宿主机 Wintun 虚拟网卡统一接管全部子系统流量。
2. **企业级零信任 VPN 或 SSL VPN 共存边界**：许多大厂办公电脑装有 Cisco AnyConnect、WireGuard、Tailscale 或自研零信任安全网关。一旦两款软件都在抢夺系统的 `0.0.0.0/1` 全局路由和 DNS 服务端口，轻则内网域名解析失败，重则触发企业客户端风控报警自动踢下线。稳妥的做法是把公司全部内网网段（包括办公子网及 Tailscale 的 `100.64.0.0/10`）提前写入 `route-exclude-address`，并把公司内部私有域名后缀（如 `+.corp`、`+.internal`）写入 `fake-ip-filter` 与 `DIRECT` 直连规则首行；如果企业网关本身强制禁止任何第三方虚拟网卡并存，则在办公时段暂时关闭 TUN，仅在浏览器使用精细规则代理即可。
3. **局域网设备访问与无线投屏保护**：家庭网络中的 NAS 存储、局域网打印机、Apple AirPlay 以及 Chromecast 投屏依赖 mDNS（`.local` 域名）与局域网广播通信。通过保留 `fake-ip-filter` 中的 `*.local`、`*.lan` 及局域网私有 IP 排除段，就能保证开着 TUN 看海外流媒体的同时，手机依然可以毫秒级把画面投屏到客厅电视上，局域网 Samba 共享传输也保持满速千兆直连不绕道。

---

## 六、常见 TUN 与 DNS 冲突排错六步清单

即便部署了标准 YAML 模板，在复杂的 Windows 与 macOS 企业办公、Docker 开发或双网卡环境下，依然可能撞上以下六类高频故障。遇到异常时请对照表象直接定位（完整实操 SOP 可配合 [TUN 模式失效排查](/help/tun-mode-issues/) 与 [系统代理冲突指南](/help/system-proxy-conflict/) 使用）：

1. **故障一：开了 TUN 之后，Windows 任务栏网络图标变成小地球，部分软件拒不联网**
   - **根因**：Windows 依赖访问 `www.msftconnecttest.com` 的连接探针判断系统是否有外网。如果该域名返回了 `198.18.x.y` 或者在 `strict-route` 下探针被延迟拦截，系统就会误报无网络（Office 365、Microsoft Store 等会直接拒绝发送请求）。
   - **解决**：确保上述 `fake-ip-filter` 中保留了 `+.msftconnecttest.com` 与 `+.msftncsi.com`，并在分流规则中对其放行直连。
2. **故障二：开启 TUN 后，公司 Cisco AnyConnect、WireGuard 或 Tailscale 内网完全失联，或者 Docker 与 WSL2 无法联网**
   - **根因**：TUN 接管了全局默认路由且开启了 `strict-route: true`，把发往企业虚拟网段（如 `10.x.x.x` 或 `100.64.x.x`）或 WSL2 虚拟交换机子网的数据包强行抓进了 Clash，或者企业 VPN 客户端检测到全局路由被第三方抢占后主动自我断开。
   - **解决**：将公司内网网段、WSL2 虚拟子网（`172.16.0.0/12`）明确加入 `tun.route-exclude-address`，同时把公司内部域名写入 `fake-ip-filter` 与 `DIRECT` 规则首行；如果存在强排他性企业 SSL VPN，建议工作期间暂时关闭 TUN 模式，仅对浏览器保留系统代理并配置 SwitchyOmega 精细分流。
3. **故障三：退出 Clash 客户端后，电脑彻底打不开任何网页，但微信能收发文字**
   - **根因**：经典 **Fake-IP 缓存残留**。浏览器或操作系统把刚才访问网站拿到的 `198.18.0.x` 缓存在本地 DNS Cache 里了，软件退出、TUN 网卡销毁后，浏览器依然往不存在的 `198.18.0.x` 发包（而微信刚好走了直连 IP 池所以看起来还能收文字）。
   - **解决**：不要强行在任务管理器杀掉 Clash 进程，应通过正常退出按钮让程序清理路由；遇到残留后，Windows 运行 `ipconfig /flushdns`，macOS 运行 `sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder` 刷新系统 DNS 缓存即可秒恢复。另外，如上文模板所示把 `geosite:cn` 加入 `fake-ip-filter`，能从根源上保证国内常用网站永不进入 Fake-IP 缓存。
4. **故障四：开启 TUN 后所有网站延迟正常，但图片或大型 HTTPS 表单总是传到一半卡死**
   - **根因**：典型 MTU 过大引发的隧道分片丢弃（常见于家庭 PPPoE 拨号宽带叠加 IEPL 二层隧道）。默认 `tun.mtu: 9000` 在本地环回虽然漂亮，穿过窄边界时容易遇上路径 MTU 黑洞。
   - **解决**：将 `tun.mtu` 显式向下收敛至 `1400`（或 `1280` 极端兼容测试），通常立竿见影恢复。
5. **故障五：Chrome 或 Edge 地址栏直连某个被污染网站，结果依旧在加载国内运营商拦截页**
   - **根因**：现代浏览器（Chrome / Edge / Firefox）默认悄悄开启了「使用安全 DNS（内置浏览器级 DoH）」！这会导致浏览器绕过操作系统 DNS 和 TUN `53` 端口劫持，甚至在本地直连状态下拿到了被干扰或错误分流的 IP。
   - **解决**：进入浏览器「设置 → 隐私与安全 → 安全 → 使用安全 DNS」，将其**关闭**，让全部 DNS 查询统一交回给 Mihomo TUN 引擎处理。
6. **故障六：不确定自己设备该用哪个软件开 TUN**
   - **选型建议**：Windows、macOS 与 Linux 桌面端优先使用自带一键服务模式安装的 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/) 或 [Clash Party](/clients/clash-party/)，以及基于 `sing-box` 同样内置强大 TUN 引擎的 [Karing](/clients/karing/)、[Hiddify](/clients/hiddify/)；OpenWrt 路由器透明网关则推荐现代化的 [Nikki](/clients/nikki/)、[OpenClash](/clients/openclash/)（切换 Mihomo 内核）或 [HomeProxy](/clients/homeproxy/)，实现全家设备零配置自动享受无污染规则分流。

### 6.1 TUN 与 Fake-IP 上线后的三分钟工程验收清单

把配置保存并开启 TUN 开关后，建议花三分钟依次完成以下三项真机验收，彻底确认接管、分流与防泄露全部达标：
1. **终端命令行连通性测试**：打开系统终端执行一条访问 GitHub 或海外接口的命令，例如测试能否秒级返回响应头，如果不再报错连接超时且日志面板显示该终端请求走代理出站，说明 L3 虚拟网卡已经成功接管命令行流量。
2. **国内热门站点与局域网设备验证**：分别打开淘宝、B 站视频和家里局域网 NAS 或路由器后台地址 `192.168.1.1`，在客户端连接日志里核对国内站点是否精准命中 `DIRECT` 直连、局域网管理页是否打开流畅且延迟在 `1ms` 级别，确认没有发生国内 CDN 绕路或内网失联。
3. **跨平台 DNS 泄露与正常退出复原演练**：用浏览器访问第三方公开 DNS 泄露检测页，确认海外解析出口归属地没有出现本地宽带运营商明文 DNS；随后点击客户端托盘图标执行正常退出操作，确认退出后无需手动敲刷新命令即可流畅打开国内网页，这证明你的 `fake-ip-filter` 白名单配置已经真正达到了长期生产可用标准。
