---
title: "DNS 泄露与劫持排查指南：ISP 污染、浏览器 DoH 冲突、IPv6 旁路与 Mihomo 防泄露 YAML"
h1: "DNS 泄露与劫持排查指南：ISP 污染、浏览器 DoH 冲突、IPv6 旁路与 Mihomo 防泄露 YAML"
breadcrumbTitle: "DNS 泄露与劫持排查指南"
description: "彻底排查代理环境下的 DNS 泄露、运营商明文污染与国内 CDN 绕路：涵盖浏览器安全 DNS（chrome://settings/security）绕过 Fake-IP、IPv4 单栈隧道下的 IPv6 DNS 旁路泄露、Fake-IP（198.18.0.0/16）与 Redir-Host 泄露面对比，以及开箱即用的 Mihomo dns 完整 YAML 与 nslookup/dig/浏览器三端验证 SOP。"
category: "故障排查手册"
evidenceBadge: "SOP 03 · DNS 防污染与防泄露实务"
sourceNote: "clients.json (28 款) + Mihomo DNS 工程规范"
schemaType: "TechArticle"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "什么是 DNS 泄露（DNS Leak），为什么节点已经连上却还是被识别为国内或暴露访问域名？"
    a: "DNS 泄露是指尽管你的网页数据流量最终走了海外代理隧道，但在此之前用于把域名翻译成 IP 地址的 DNS 查询请求，却意外通过本地物理网卡直接发给了国内宽带运营商或未被代理接管的解析器。这不仅会直接暴露你试图访问的海外域名轨迹，还极易拿到被污染的假 IP 或错误地区 CDN，导致部分网站打不开或 AI 服务风控异常。"
  - q: "为什么关闭了代理没问题，开了代理后在 Chrome 打开某些被污染网站反而报错或打不开？"
    a: "最常见的原因是 Chrome 或 Edge 浏览器默认开启了内置的「使用安全 DNS（DoH）」。开启该选项后，浏览器会绕开 Clash 的本地 53 端口劫持与 Fake-IP 映射，直接自建 HTTPS 隧道去请求外部 DNS，一旦该 DoH 被干扰或未能正确走代理规则，就会拿到无效或受污染的 IP。"
  - q: "已经开启了 TUN 模式和 Fake-IP，为什么去 DNS 泄露测试网站依然能看到本地电信或联通的 IPv6 地址？"
    a: "这是典型的 IPv6 DNS 旁路泄露。绝大多数机场和本地配置只接管了 IPv4 隧道，但家用光猫和路由器默认向电脑下发了本地运营商的 IPv6 DNS 服务器（fe80:: 或 240e:/2408: 段）。操作系统优先向 IPv6 DNS 发起 AAAA 记录查询时，如果 Clash 未启用 IPv6 接管或未拦截 IPv6 53 端口，查询请求就会绕过 IPv4 TUN 直接漏出。"
  - q: "Fake-IP（198.18.0.0/16）和 Redir-Host 两种模式，哪一种更不容易发生 DNS 泄露？"
    a: "Fake-IP 天生防泄露能力更强。在 Fake-IP 模式下，任何未命中的海外域名根本不会在本地真实向外界发起 DNS 查询，而是由 Mihomo 直接秒回一个 198.18.x.y 假 IP，再把原始域名封进代理隧道交由海外落地节点去远端解析。而 Redir-Host 必须先在本地真实查出公网 IP，如果 nameserver 与 fallback 或规则没写严谨，极易发生海外域名向国内 DNS 泄露。"
  - q: "为什么配置海外 DNS 后，淘宝、B 站或网易云音乐反而变慢甚至算作海外流量扣费？"
    a: "这是典型的「国内域名误送海外 DNS 解析」导致的国内 CDN 绕路。当你把所有 DNS 请求（含国内网站）一律丢给 8.8.8.8 或 1.1.1.1 解析时，海外服务器会返回一个距离海外机房较近的美国或新加坡边缘节点 IP，导致本地 GEOIP,CN 匹配失效，国内流量白白绕道境外再回国。正确做法是用 nameserver-policy 让 geosite:cn 严格走国内加密 DoH。"
  - q: "Mihomo 配置里的 respect-rules: true 到底有什么用，为什么防 DNS 泄露少不了它？"
    a: "默认情况下，Mihomo 自己向外发出上游 DNS 查询（例如请求 https://dns.google/dns-query）时可能直接从本地直连物理网卡出去，这不仅在国内经常连不上，而且查询行为本身就会直连暴露。开启 respect-rules: true 后，核心对上游 DNS 服务器的请求也必须遵守你的分流规则（配合 proxy-server-nameserver 防止死锁），从而让海外 DoH 请求安全走代理节点出站。"
  - q: "为什么用 nslookup 测试海外域名时返回了 198.18.0.x，这是中病毒还是劫持了？"
    a: "既不是病毒也不是恶意劫持，而是 Clash / Mihomo 正常工作的标志。198.18.0.0/16 是 IETF 专门保留给基准测试的私有保留 IP 段，不会出现在真实互联网公网路由上。Mihomo 在 Fake-IP 模式下用它作为本地临时占位符，等你把数据发往 198.18.0.x 时再反查还原出真实域名发往代理服务器。"
  - q: "退出 Clash 客户端后，浏览器突然所有网站都打不开，只有微信能聊文字是怎么回事？"
    a: "这是 Fake-IP 缓存未及时清空的典型症状。浏览器和操作系统把刚才分配到的 198.18.0.x 假地址缓存了几分钟；当你退出软件销毁 TUN 网卡后，浏览器还在往不存在的 198.18.0.x 发包。规范操作应点击软件正常退出而非强杀进程，Windows 执行 ipconfig /flushdns，macOS 执行 sudo killall -HUP mDNSResponder，同时在 fake-ip-filter 中加入 geosite:cn 即可根治。"
  - q: "我平时只开系统代理（System Proxy）不开 TUN 模式，还会有 DNS 泄露的风险吗？"
    a: "取决于具体软件的代理协议实现。现代浏览器使用 SOCKS5h 或 HTTP CONNECT 时，会直接把域名字符串交给 Clash，由 Clash 决定在哪里解析，泄露概率较低；但大量桌面客户端、终端工具或使用标准 SOCKS5（不带远程解析）的应用会先在本地调系统 DNS 查完 IP 再把 IP 交给代理端口，若无 TUN 接管，这类应用在本地查询那一步就已经发生明文 DNS 泄露与污染。"
relatedLinks:
  - label: "返回故障排查中心总览"
    href: "/help/"
  - label: "TUN 模式与 Fake-IP DNS 原理百科"
    href: "/wiki/tun-and-dns/"
  - label: "TUN 模式无法联网与内网冲突修复"
    href: "/help/tun-mode-issues/"
  - label: "系统代理冲突排查手册"
    href: "/help/system-proxy-conflict/"
  - label: "Clash 分流规则与 GEOIP 逻辑"
    href: "/clash/routing-rules/"
  - label: "免费网络测速与 DNS 诊断工具"
    href: "/resources/network-diagnostics/"
---

# DNS 泄露与劫持排查指南：ISP 污染、浏览器 DoH 冲突、IPv6 旁路与 Mihomo 防泄露 YAML

## 一、Answer-First 核心排查结论与自诊入口

许多用户在使用跨境代理时都有过这样的迷惑经历：客户端里节点明明显示绿色低延迟，油管和谷歌也能打开，可偏偏遇到部分海外小众站点死活打不开、流媒体频频识别错误、AI 服务反复触发风控拦截，甚至连国内淘宝、B 站加载图片都变得慢如蜗牛。

这类症状八成以上不是节点线路坏了，而是本地的 **DNS 解析路径** 发生了泄露或错配劫持。总结起来，DNS 故障集中在四大核心环节：
1. **运营商明文 DNS 污染**：本地 `53` 端口 UDP 查询未走加密或代理，在本地宽带侧就被强行塞入伪造的错误 IP，或明文暴露访问域名。
2. **浏览器自带安全 DNS 旁路冲突**：Chrome、Edge 与 Firefox 开启独立 DoH 后，直接架空了 Clash 的 `53` 端口劫持与 `Fake-IP` 规则引擎。
3. **IPv4 单栈隧道下的 IPv6 DNS 旁路泄露**：代理工具只接管了 IPv4 流量，系统却优先拿着路由器下发的运营商 IPv6 DNS 地址悄悄往外发 AAAA 解析请求。
4. **`Fake-IP` 与 `Redir-Host` 配置失衡**：海外域名走错国内解析导致泄露，或国内域名错走海外 DNS 导致 CDN 绕路，以及缺少 `fake-ip-filter` 引发退出断网。

先在下方交互诊断工具中选择「部分海外网站或 AI / 流媒体异常（DNS 异常）」，核对基础排错路径：

<DecisionToolsSuite single-tool="trouble" />

---

## 二、DNS 泄露、ISP 污染与国内 CDN 绕路的三重病灶拆解

要彻底治好 DNS 问题，不能靠网上随便复制一段乱七八糟的参数盲试，必须先看懂请求在系统里到底是如何走丢的。

### 2.1 病灶一：ISP 运营商明文 DNS 污染与劫持

在没有正确接管 DNS 之前，操作系统默认会通过物理网卡向本地宽带路由器（最终指向中国电信、联通、移动省网 DNS，或常见的明文公共 DNS）发出标准 **UDP 53 端口明文查询报文**。这种查询存在两个致命缺陷：
- **虚假 IP 投毒与劫持**：针对大量常见境外域名，明文 UDP 53 查询会在途中被抢答返回一个毫无关联的错误公网 IP、保留地址（如 `127.0.0.1`）或运营商防诈/拦截提示页 IP。即使你随后打算走代理连接，一旦客户端使用的是旧版规则或非远程域名解析模式，拿到的已经是死地址，网页自然打开失败。
- **明文隐私泄露**：哪怕你用加密的 VLESS 或 Trojan 传输网页正文，只要域名的第一步解析是在本地明文发出的，本地运营商网关就能完整记录下你在什么时候查询过哪一个敏感海外域名。

### 2.2 病灶二：浏览器内置 DoH（`chrome://settings/security`）架空 Clash

这是最近两年极易被忽略的头号干扰源。为了提升普通用户的加密隐私，现代主流桌面浏览器（Google Chrome、Microsoft Edge、Mozilla Firefox）纷纷默认启用了名为「**使用安全 DNS**（DNS-over-HTTPS / DoH）」的独立功能。

这在日常不挂代理时是好事，但在使用 Clash / Mihomo / sing-box 进行精细规则分流时，它会直接变成破坏者：

```text
[正常健康接管路径]
Chrome 请求域名 ──> 系统/本地 DNS ──> 被 Mihomo TUN (dns-hijack: any:53) 截获
                                          │
                       ┌──────────────────┴──────────────────┐
                       ▼                                     ▼
            [国内域名 geosite:cn]                 [海外域名 / 代理规则]
         走国内阿里/腾讯 DoH 拿本地最优CDN      返回 Fake-IP 198.18.x.y 交远端节点解析

[开启浏览器独立 DoH 后的绕路冲突路径]
Chrome 请求域名 ──> 浏览器内置 DoH 客户端（完全不经过系统 53 端口！）
                       │
                       ▼
       直接通过浏览器自身封装成 HTTPS 发向某个公共 DoH（如运营商/第三方）
       结果：绕开了 Mihomo Fake-IP 分配，甚至导致域名误判或本地解析失败！
```

当浏览器自己绕开系统 DNS 拿到真实公网 IP 后直接往外发包，Clash 只能看到一串干巴巴的目标 IP 地址，失去了原本清晰的域名规则上下文（除非额外依赖 `sniffer` 嗅探 TLS SNI 补救，而部分非标准加密或加密扩展帧往往嗅探不到）。

### 2.3 病灶三：IPv4 单栈隧道下的 IPv6 DNS 旁路泄露

中国内地目前绝大多数家庭宽带光猫和路由器已经默认向内网设备下发了原生 IPv6 地址及 IPv6 DNS 服务器（在 `ipconfig /all` 或 `scutil --dns` 中常见以 `fe80::` 开头或 `240e:`、`2408:`、`2409:` 开头的地址）。

然而，**绝大多数商业机场的落地节点和默认配置仅提供完整的 IPv4 转发隧道**（或者用户并未在客户端开启 IPv6 TUN 接管）。这就制造了一个隐蔽的漏洞：
- 根据操作系统的 RFC 6724 地址选择优先级，现代 Windows 与 macOS 在拿到双栈网卡后，往往优先使用 IPv6 DNS 去查询目标域名的 AAAA 与 A 记录。
- 如果你的 Clash TUN 配置只接管了 IPv4 路由（`0.0.0.0/1` 和 `128.0.0.0/1`）而没有同时封堵或接管 IPv6 流量，系统发给光猫的 IPv6 DNS 查询报文就会**彻底绕过 Clash 虚拟网卡，直接顺着物理网卡飞向本地运营商机房**。
- 结果就是在各种 `DNS Leak Test` 网站上，明明流量走了香港节点，DNS 出口列表里却赫然挂着你家所在地市电信或联通的 IPv6 解析器地址。

---

## 三、浏览器与操作系统层快速排障操作（先清扫外部干扰）

在动手修改复杂的 Mihomo YAML 配置文件之前，请先花两分钟把浏览器和操作系统的底层干扰开关彻底清理干净，否则再完美的 YAML 也会被浏览器绕过去。

### 3.1 关闭 Chrome / Edge / Firefox 内置独立安全 DNS

1. **Google Chrome**：
   - 在地址栏直接输入并回车打开：`chrome://settings/security`
   - 向下滚动找到「**使用安全 DNS**（Use secure DNS）」开关。
   - **将其彻底关闭** —— 确保浏览器不再绕开系统代理与本地 53 端口劫持去直连外部公共 DoH。注意关闭后顺手访问一次 `chrome://net-internals/#dns`，点击 **Clear host cache** 按钮清空浏览器内部可能残留的污染 IP 或旧 Fake-IP 缓存。
2. **Microsoft Edge**：
   - 在地址栏直接输入并回车打开：`edge://settings/privacy`
   - 向下滚动至「安全性」区域，关闭「**使用安全 DNS 指定如何查找网站的网络地址**」。
3. **Mozilla Firefox**：
   - 打开「设置」→「隐私与安全」→ 拖到底部「**基于 HTTPS 的 DNS**（DNS over HTTPS）」→ 选择「**关闭**（Off）」，将解析权完整交还给操作系统与代理客户端。

### 3.2 排查与封堵本地 IPv6 DNS 旁路泄露

如果你的机场并未明确提供全链路原生 IPv6 代理支持，在日常排错与防泄露场景下建议按两层收口：
1. **在代理内核层显式收口**：在 Mihomo 的 `dns:` 配置块中设置 `ipv6: false`，同时在 `tun:` 配置块下只接管需要处理的路径并避免无端放行未接管的 IPv6 DNS 泄漏。
2. **验证物理网卡是否仍在偷偷优先走 IPv6 DNS**：
   - **macOS 终端检查**：运行 `scutil --dns`，仔细查看排在最前面的 `resolver #1`。如果在连接代理后 `nameserver[0]` 依然是 `fe80::1%en0` 或 `240e:...`，说明系统仍在向物理网卡路由器的 IPv6 DNS 发请求。可在「系统设置 → 网络 → Wi-Fi/以太网 → 详细信息 → TCP/IP」中将 **配置 IPv6** 设为「仅本地链路（Link-local only）」或暂时在路由器后台关闭 IPv6 DNS 下发测试（若确需国内 IPv6 访问，需选用完整支持 IPv6 TUN 双栈劫持的 Clash/sing-box 规则配置）。
   - **Windows 检查**：在 PowerShell 运行 `ipconfig /all`，核查物理网卡是否分配了非代理的 IPv6 DNS 服务器；若仅使用 IPv4 机场节点，可在当前使用的物理网卡属性中临时取消勾选 `Internet 协议版本 6 (TCP/IPv6)`，或者在无线路由器后台的 LAN 口 IPv6 设置里关闭 DHCPv6/RA 向下游设备通告运营商 DNS 服务器，从广播源头切断旁路泄露。

---

## 四、`Fake-IP`（`198.18.0.0/16`）vs `Redir-Host` 泄露面与风险对比

搞懂 Clash 里的两种 DNS 工作模式（更多底层机制解析可参考 [TUN 与 Fake-IP DNS 原理百科](/wiki/tun-and-dns/)），是配置出零泄露、不绕路 YAML 的基础。下表从泄露风险角度对两种模式做彻底拆解：

| 对比维度 | `Fake-IP` 模式（`198.18.0.0/16`） | `Redir-Host` 模式 |
|---|---|---|
| **本地向外发送 DNS 请求的时机** | 仅当域名命中 `fake-ip-filter` 跳过列表时才在本地真实解析；其余域名全部返回本地内存分配的假 IP，**根本不在本地发起真实海外解析** | 所有域名都会在本地真实向配置的上游 `nameserver` / `fallback` 发起解析，拿回真实 IP 后再交给规则匹配 |
| **海外域名向国内 ISP 泄露风险** | **极低** —— 默认海外域名根本不离开本机，直接封装域名字符串交由远端落地节点在当地解析 | **中高** —— 如果 `nameserver` 列表里混入了国内 DNS，或者 `fallback-filter` 规则漏判，海外域名会瞬间泄露给国内 DNS |
| **恶意配置或混合列表泄露风险** | 若错误地把 `geosite:cn` 以外的常见域名加进了 `fake-ip-filter`，或者缺少 `respect-rules: true` 导致本地发出明文查询，才可能泄露 | 必须严格依赖 DoH/DoT 加密上游 + `respect-rules: true` + 精准的 `nameserver-policy` 分流，配置容错率更低 |
| **对国内 CDN 的友好程度** | 配合 `nameserver-policy` + `fake-ip-filter` 放行 `geosite:cn`，国内域名直连拿本地电信/联通/移动最近 CDN IP | 若全部域名错配给了海外 `8.8.8.8`，国内电商与视频站点全部拿到海外边缘 IP 造成绕路卡顿 |
| **异常退出后的副作用** | 若客户端崩溃强杀未清理系统缓存，浏览器可能把 `198.18.x.y` 缓存几分钟导致暂时断网 | **无假 IP 缓存残留**，客户端退出即恢复本地原状 |
| **适用建议** | **2026 年日常与防泄露绝对首选** | 仅适合必须拿到真实公网 IP 的特殊企业内网调试、特定 P2P 或极度介意假 IP 缓存场景 |

### 4.1 逐帧跟踪：Fake-IP 与 Redir-Host 的数据包生命周期差异

要真正做到心中有数，不妨对比一次访问 `www.youtube.com` 时两种模式下数据包经历的完整时序路径：

```text
[路径 A：Fake-IP 模式（198.18.0.0/16）零本地海外解析链路]
  1. 浏览器查询 www.youtube.com ──> Mihomo 拦截 53 端口 DNS 查询
  2. 命中规则非豁免名单 ──> 1ms 内从 198.18.0.0/16 池分配假地址 198.18.0.88 并记录映射表
  3. 浏览器立刻向 198.18.0.88:443 发 TCP SYN ──> 数据包进入 TUN 网卡
  4. Mihomo 查映射表反推出域名 "www.youtube.com" ──> 匹配海外代理规则
  5. 直接将域名字符串封装进 VLESS/Trojan 协议发给香港落地节点 ──> 由香港服务器在海外解析并直连 YouTube
  ★ 结论：全程本地零境外 DNS 请求，天然免疫本地 ISP 污染与 DNS 泄露。

[路径 B：Redir-Host 模式（依赖加密分流与回退校验）]
  1. 浏览器查询 www.youtube.com ──> Mihomo 拦截 53 端口 DNS 查询
  2. 本地等待向上游 DoH（如 dns.google）查询真实公网 IP（若未开 respect-rules 则易直连报错或泄露）
  3. 拿到真实 IP（如 142.250.x.y）后记录 "IP -> 域名" 映射，并返回给浏览器
  4. 浏览器向真实 IP 发 SYN 包进 TUN ──> Mihomo 根据记录或 TLS SNI 匹配代理规则并转发
  ★ 结论：多出一次本地跨海查询等待；且若并发查询或混合污染节点设置不当，极易发生泄露。
```

### 4.2 为什么 `Fake-IP` 模式里必须有严格的 `fake-ip-filter`？

虽然 `Fake-IP` 防泄露效果最好，但如果不配合一份精细的 `fake-ip-filter` 白名单，它会把一些**绝对不能拿假 IP** 的应用搞崩溃：
- **局域网与本地主机域名** —— 如 `*.lan`、`*.local`、`*.localhost`、`*.home.arpa`：访问家庭 NAS 或路由器后台必须拿到真实内网 IP。
- **NTP 时间同步域名** —— 如 `time.*.com`、`pool.ntp.org`、`time-ios.apple.com`：如果开机对时拿到了假 IP，时间同步失败进而反过来引发前面 [全节点超时手册](/help/node-timeout/) 里提到的 TLS 握手失败。
- **系统联网状态探针** —— 如 `+.msftconnecttest.com`、`+.msftncsi.com`、`connectivitycheck.gstatic.com`：Windows 靠它判断电脑有没有网，如果拿了假 IP 很容易出现任务栏变成「小地球无连接」图标。
- **游戏 STUN 与特定国内服务** —— 如 `stun.*.*`、`geosite:cn`：把 `geosite:cn` 纳入 `fake-ip-filter`，可以让全部明确的国内常用网站直接拿到真实国内 CDN IP 并走物理网卡直连，既能跑满宽带，又能保证万一软件异常退出时国内网页绝不会因假 IP 缓存而打不开。

---

## 五、可直接复制的 Mihomo 防泄露完整 `dns` 生产级 YAML 配置

下面这份配置严格依照新版 **Mihomo**（Clash Meta）官方语法编写，完整集成了 `default-nameserver`、`proxy-server-nameserver`、`nameserver`、`fallback`、`fallback-filter`、`nameserver-policy`、`respect-rules` 与生产级 `fake-ip-filter`。

你可以直接复制到 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)、[Clash Party](/clients/clash-party/)、[Clash Mi](/clients/clash-mi/)、[OpenClash](/clients/openclash/) 或 [Nikki](/clients/nikki/) 的全局覆写（Merge / Overwrite）配置中使用：

```yaml
# ==============================================================================
# Mihomo (Clash Meta) 防 DNS 泄露、防运营商污染、防国内 CDN 绕路完整配置
# 适用核心：Mihomo 1.18+ / 1.19+（Clash Verge Rev / FlClash / Clash Party / Nikki）
# ==============================================================================

# 建议开启域名嗅探：哪怕部分应用或浏览器绕过系统 DNS 直接连 IP，也能从 TLS SNI 嗅探还原域名
sniffer:
  enable: true
  parse-pure-ip: true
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

dns:
  enable: true
  listen: 0.0.0.0:1053
  # 若你的机场未明确提供全链路 IPv6 代理能力，强烈建议保持 false，彻底封死 IPv6 AAAA 旁路泄露
  ipv6: false
  enhanced-mode: fake-ip
  fake-ip-range: 198.18.0.1/16

  # 【关键防泄露开关】强制 Mihomo 自身向外发送的加密 DNS 查询也严格遵循 rules 分流规则
  # 配合下方 nameserver-policy 与 proxy-server-nameserver，既能防止死锁，又确保海外 DoH 必走代理
  respect-rules: true

  # 1. 引导解析器（必须全部写纯 IP，禁止写域名！专用于解析后续 DoH 服务器域名本身）
  default-nameserver:
    - 223.5.5.5
    - 119.29.29.29

  # 2. 机场节点自身域名专用解析器（必须走国内纯净加密 DoH，确保中转入口服务器解析准确且不死锁）
  proxy-server-nameserver:
    - https://dns.alidns.com/dns-query
    - https://doh.pub/dns-query

  # 3. 直连域名专用解析器（当规则判定为 DIRECT 时优先使用，避免走海外 DNS 拖慢国内网站）
  direct-nameserver:
    - https://dns.alidns.com/dns-query
    - https://doh.pub/dns-query

  # 4. 默认上游解析器（Fake-IP 下未命中豁免名单的域名不会真实查询；命中 Redir 或豁免时用于安全兜底）
  nameserver:
    - https://dns.google/dns-query
    - https://cloudflare-dns.com/dns-query

  # 5. 策略定向分流（核心核心护栏：把明确的国内域名与局域网域提前交给国内加密 DoH，拿到本地最佳 CDN）
  nameserver-policy:
    "geosite:cn,private":
      - https://dns.alidns.com/dns-query
      - https://doh.pub/dns-query

  # 6. Fallback 备援解析与污染过滤（主要服务于 Redir-Host 模式或部分直连解析校验防污染）
  fallback:
    - https://dns.google/dns-query
    - https://cloudflare-dns.com/dns-query
    - tls://8.8.4.4:853
    - tls://1.0.0.1:853

  fallback-filter:
    geoip: true
    geoip-code: CN
    geosite:
      - gfw
    ipcidr:
      - 240.0.0.0/4
      - 0.0.0.0/32
    domain:
      - "+.google.com"
      - "+.facebook.com"
      - "+.youtube.com"

  # 7. Fake-IP 白名单豁免清单（匹配以下域名的请求将返回真实 IP 而非 198.18.x.y）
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
    - "+.msftconnecttest.com"
    - "+.msftncsi.com"
    - "connectivitycheck.gstatic.com"
    - "mesu.apple.com"
    - "swscan.apple.com"
    - "+.qq.com"
    - "+.tencent.com"
    - "+.weixin.qq.com"
    - "localhost.ptlogin2.qq.com"
    - "localhost.sec.qq.com"
    - "geosite:cn"
```

### 5.1 配置生效前的三个关键联动提醒

1. **确保 `tun.dns-hijack` 已同时开启**：如果你使用的是桌面客户端 TUN 模式或路由器透明代理，必须在 `tun:` 配置块下保留 `dns-hijack: ["any:53", "tcp://any:53"]`，否则局域网设备或系统进程发往 `53` 端口的查询根本进不到上面这段监听在 `1053` 端口的 `dns` 引擎里。
2. **确认 `geodata-mode` 或内置规则数据库可用**：上述配置引用了 `geosite:cn`、`geosite:private` 与 `geosite:gfw`。现代 Mihomo 客户端（如 Clash Verge Rev 与 FlClash）默认已内置或自动拉取规则库；如果你使用的是精简版或低内存路由器，需要确认本地目录下存在有效的 GeoSite 数据库，或把规则替换成对应的规则集（Rule Providers）。
3. **如果你习惯使用 `Redir-Host` 而非 `Fake-IP`**：只需把上面配置中的 `enhanced-mode: fake-ip` 改为 `enhanced-mode: redir-host`，并保留完整的 `nameserver`、`nameserver-policy`、`respect-rules: true` 与 `fallback-filter`，同样能够通过 DoH 加密隔离和防污染校验实现高准确度防泄露。

### 5.2 Mihomo `dns` 核心字段工程职责逐行速查表

很多网上流传的「万能防泄露配置」之所以越改越慢甚至直接断网，是因为作者把不同职责的解析器混填在了一起（例如把 `8.8.8.8` 填进 `default-nameserver`，或者把 `223.5.5.5` 填进海外兜底队列）。下表梳理了 Mihomo `dns` 模块九大核心参数的严格分工与禁止踩坑红线：

| 配置字段 | 核心工程职责 | 合法填写示例 | 常见错误填法与灾难后果 |
|---|---|---|---|
| `default-nameserver` | **冷启动引导解析器**，专门用于把后续 `nameserver` 里的 DoH 域名解析成 IP | 必须纯 IP：`223.5.5.5`、`119.29.29.29` | 填写 `https://...` 域名形式，导致内核启动第一秒鸡生蛋死锁、全部 DoH 无法启动 |
| `proxy-server-nameserver` | 专用于解析机场配置文件中节点服务器自身的域名（中转入口域） | 国内高速 DoH：`https://dns.alidns.com/dns-query` | 留空导致误走海外 DoH，或者用海外 DNS 解析国内中转入口域产生循环死锁 |
| `direct-nameserver` | 专门解析分流规则判定为 `DIRECT` 直连的域名 | 国内干净 DoH：`https://doh.pub/dns-query` | 错填 `8.8.8.8` 导致所有直连国内应用拿到海外 CDN IP，访问国内变卡 |
| `nameserver` | 默认主解析队列（当请求未命中任何前置策略时使用） | 海外安全 DoH：`https://dns.google/dns-query` | 填入明文国内 `114.114.114.114` 导致海外域名查询瞬间泄露并在本地被污染 |
| `nameserver-policy` | 按域名集或后缀精准切流指定解析器（优先级高于默认 `nameserver`） | `"geosite:cn,private": [...]` | 遗漏 `geosite:cn` 导致淘宝、微信与网银走海外解析，触发 `GEOIP,CN` 绕路失效 |
| `respect-rules` | 控制 Mihomo **自己向外查询上游 DNS 时** 是否遵守下方 `rules:` 分流 | 生产环境推荐设为 `true` | 保持默认 `false` 时，访问海外 DoH 服务器不走代理，国内宽带下直接超时并泄露查询行为 |
| `fallback` | 当 `nameserver` 疑似返回污染结果或非国内 IP 时触发验证的备援海外加密队列 | `tls://8.8.4.4:853`、`https://cloudflare-dns.com/dns-query` | 与 `nameserver` 填写完全相同的国内明文地址，导致防污染机制形同虚设 |
| `fallback-filter` | 决定何时采信 `fallback` 返回结果的判断条件（如 `geoip: true`） | `geoip-code: CN` + `ipcidr` 黑洞列表 | 错把 `geoip-code` 留空或误封正常段，导致所有海外结果被国内污染返回值覆盖 |
| `fake-ip-filter` | 声明哪些域名跳过 `198.18.x.y` 假地址、必须拿回真实 IP | 内网后缀、`time.*`、`msftconnecttest`、`geosite:cn` | 完全不写跳过列表，导致公司内网、Windows 联网探针、游戏联机与退出后网页全挂 |

---

## 六、三段式实战验证 SOP：`nslookup` / `dig` / 浏览器在线泄露核查

配置写完、客户端重载成功后，绝不能「凭感觉网页能开了就算修好了」。必须通过命令行与浏览器双维度验证，确保没有任何暗藏的明文或 IPv6 泄漏路径。

### 6.1 第一步：终端命令行 `nslookup` 与 `dig` 局部测试（验证本地接管是否成功）

在开启客户端规则模式（及 TUN 模式）的状态下，打开终端依次运行以下命令：

```bash
# 1. 验证系统默认 DNS 解析海外域名：在 Fake-IP 模式下应当精准返回 198.18.x.y 地址
nslookup www.google.com

# 2. 验证系统默认 DNS 解析国内域名：因为 fake-ip-filter 放行了 geosite:cn，应当返回真实国内公网 IP（而非 198.18.x.y）
nslookup www.taobao.com

# 3. 直接向 Mihomo 本地监听的 1053 DNS 端口发起 dig 验证（macOS / Linux），确认上游解析响应正常
dig @127.0.0.1 -p 1053 github.com
dig @127.0.0.1 -p 1053 baidu.com

# 4. 校验系统底层实际激活的 DNS 服务器顺序
# macOS：查看 resolver #1 是否被接管
scutil --dns | head -n 30
# Windows PowerShell：查看当前各网卡 DNS 服务器列表，排查是否残留未接管的 IPv6 DNS
# ipconfig /all | Select-String -Pattern "适配器|adapter|DNS Servers|DNS 服务器" -Context 0,3
```

**正常合规结果特征**：
- `nslookup www.google.com` 返回 `198.18.0.x`（Fake-IP 模式）或准确的境外公网段（Redir-Host 模式），绝不能返回 `127.0.0.1`、`0.0.0.0` 或明显错误的跨国污染 IP。
- `nslookup www.taobao.com` 返回位于中国内地的真实阿里/CDN 公网 IP，绝不返回 `198.18.x.y` 或美国节点 IP，证明国内域名没有误走海外节点绕路。

### 6.2 第二步：浏览器在线 DNS 泄露深度测试（验证真实出口 DNS 归属）

命令行只证明了本地返回结果正确，最终是否发生旁路泄露，需要让浏览器加载一次动态生成的随机子域名（只有真正触发向上游发起递归查询，才能抓到最终向互联网根域提问的那台 DNS 服务器的真实 IP）：

1. **打开专业公开 DNS 泄露检测站点** —— 站内 [网络诊断工具合集](/resources/network-diagnostics/) 亦可配合用于出口与 ASN 复核：
   - 访问公开检测工具页如 `dnsleaktest.com`（点击 **Extended Test** 执行多轮随机子域探测）或 `browserleaks.com/dns`。
2. **判读检测页面列出的 DNS Server 列表与 ASN 归属**：
   - **完全健康且零泄露**：页面列出的全部 DNS 出口服务器均属于**你当前选中代理节点的落地所在国家或地区**（例如香港、新加坡、美国落地机自带的本地解析，或者 Google Public DNS / Cloudflare DNS 境外节点），列表中**完全不出现**中国内地任何省份的电信、联通、移动运营商 DNS IP，也不出现 `223.5.5.5` 或 `119.29.29.29`（因为国内 DNS 只负责内部直连域名，绝不该出现在海外随机测试域名的递归链路里）。
   - **存在明文或 DoH 泄露**：如果测试结果里出现了你家所在省市的 `China Telecom`、`China Unicom`、`China Mobile` 的 IPv4 或 IPv6 地址，或者出现了与你当前节点位置毫无关系的本地国内 DNS，说明泄露依然存在——立刻回头复查浏览器是否漏关了「使用安全 DNS」、物理网卡是否仍在发 IPv6 DNS 查询，以及 `dns:` 配置里是否漏掉了 `respect-rules: true`。

### 6.3 终端 `dig` 输出报文实战判读示例

在 macOS 或 Linux 下执行 `dig @127.0.0.1 -p 1053 www.google.com` 或直接运行 `dig www.taobao.com` 时，不需要看懂全部协议头，只需紧盯输出结果里的三处关键区块：
1. **`ANSWER SECTION`**（最终应答记录）：测试海外域名且处于 Fake-IP 模式时，应看到类似 `www.google.com. 1 IN A 198.18.0.15` 的极短 TTL（通常为 `1` 秒）保留 IP 记录；测试国内域名 `www.taobao.com` 时，由于命中 `fake-ip-filter` 中的 `geosite:cn`，应看到真实公网 IP 与正常几十到几百秒的 CDN TTL，证明分流精准无误。
2. **`Query time`**（查询耗时）：Fake-IP 命中的本地生成响应通常显示为 `0 msec` 或 `1 msec`；如果海外域名在 Fake-IP 模式下耗时依然达到几百毫秒，说明它意外漏进了跳过名单或者根本没有走 Clash DNS 引擎。
3. **`SERVER`**（实际响应你的 DNS 服务器地址）：开启 TUN 模式并启用 `dns-hijack` 后，终端直接运行不带 `@` 参数的 `dig www.google.com` 时，哪怕系统默认配置原本写着路由器 IP，返回报文也会被 TUN 透明劫持并由本地内核直接响应。若在 `scutil --dns` 中看到本地客户端发往外部 IPv6 服务器且 `dig` 直接返回了国内运营商 IP，则是典型的 `tun` 未劫持 IPv6 旁路信号。

### 6.4 第三步：退出清理缓存回归测试（验证关掉代理后本地不断网）

做完上述测试后，点击客户端的「正常退出」，随后直接用浏览器打开两个国内常用站点并测试联网状态。
- 如果正常秒开，说明你的 `fake-ip-filter`（含 `geosite:cn` 与微软/苹果连接探针）配置健康无残留。
- 万一因之前测试遗留了旧假 IP 缓存导致网页打不开，立即在终端执行对应系统清缓存命令即可秒级恢复：
  ```powershell
  # Windows 刷新 DNS 缓存：
  ipconfig /flushdns
  ```
  ```bash
  # macOS 刷新 DNS 缓存：
  sudo dscacheutil -flushcache && sudo killall -HUP mDNSResponder
  ```

---

## 七、跨生态与跨设备补充排查清单（sing-box / OpenWrt / 移动端）

除了桌面端的 Mihomo 客户端外，其他常用环境遇到 DNS 泄露或国内绕路时，对应的核心排查抓手如下：
- **sing-box 生态客户端**：包括 [Karing](/clients/karing/)、[Hiddify](/clients/hiddify/)、[SFA](/clients/sing-box-android/)、[SFI](/clients/sing-box-ios/) 与 [HomeProxy](/clients/homeproxy/)，底层同样采用 `198.18.0.0/15`（或 `/16`）Fake-IP 与远程/本地 DNS 分流路由策略。排查要点完全一致——检查配置 JSON 中 `dns.rules` 是否将 `geosite-cn` / `rule_set` 国内规则定向到了国内加密 DNS（`local`），并将 `strategy` 在单栈环境下设为 `ipv4_only`，避免 AAAA 查询穿透泄漏。
- **OpenWrt 软路由端**：包括 [OpenClash](/clients/openclash/)、[Nikki](/clients/nikki/) 与 [PassWall2](/clients/passwall2/)，路由器环境下最常见的泄露发生在局域网客户端（手机、电脑）自身配置了静态第三方 DNS 或路由器 `dnsmasq` 与核心 `1053` 端口之间的转发环路。建议用终端 `nft list ruleset` 核对防火墙 `53` 端口劫持链是否生效，并关闭局域网 DHCP 下发的冗余外部 IPv6 DNS 通告。
- **iOS / Android 移动端**：苹果手机开启 [Shadowrocket](/clients/shadowrocket/) 或 [Stash](/clients/stash/) 后若发生个别 App 地区识别漂移，请检查是否同时开启了「iCloud 专用代理（Private Relay）」，并确认在客户端 DNS 设置里开启了「转发加密 DNS（DoH）」与兼容的本地跳过列表。如在修复 DNS 后依然遇到整体网络端口打架或系统接管失效，可联动排查 [系统代理冲突修复手册](/help/system-proxy-conflict/) 与 [TUN 模式无法联网解决指南](/help/tun-mode-issues/)。

### 7.1 企业内网、开发容器与游戏场景的 DNS 隔离补充规则

在实际长期运行中，很多用户发现「照着教程配好了零泄露 YAML，可一进公司内网系统或开启游戏语音就无法解析」。这并非防泄露配置本身有缺陷，而是三类特殊场景必须与企业或本地私有 DNS 联动：
1. **公司内部私有域后缀解析**：如果公司内网服务使用了诸如 `*.corp.internal`、`*.oa.company` 或 `*.git.local` 等内部域名，这些域名在公网的 `223.5.5.5` 和 `dns.google` 上都不存在记录。正确做法是在 `nameserver-policy` 中显式指定一条高优先级规则（例如 `"+.corp.internal": "10.0.0.53"` 指回公司内网 DHCP 下发的内网 DNS IP），同时把该后缀一并加入 `fake-ip-filter` 与置顶 `DIRECT` 规则，既能丝滑访问公司系统，又完全不影响外部域名的防泄露隔离。
2. **Docker 容器与 WSL2 开发环境 DNS 穿透异常**：Windows 下的 WSL2 虚拟机和 Docker Desktop 容器默认通过宿主机自动生成的 `/etc/resolv.conf` 发起 DNS 查询。当宿主机开启了 Clash Fake-IP + TUN 模式后，如果 WSL2 拿到的默认网关 DNS 无法穿越宿主机防火墙，容器内部就会在 `apt update` 或 `docker pull` 时报错 `Temporary failure in name resolution`。解决方式是在 Clash 端开启 `dns.listen: 0.0.0.0:1053` 并允许局域网/虚拟网桥访问，同时结合 `tun.route-exclude-address` 放行 Docker 虚拟子网，或在 WSL2 内将解析指向宿主机虚拟网卡的监听地址。
3. **游戏联机与 P2P 语音房间的 STUN 穿透失败**：Steam、PlayStation、Nintendo Switch 与 Xbox 联机时，游戏客户端往往需要通过 STUN 协议探测公网真实 UDP 映射地址。如果核心域名被 Fake-IP 替换成 `198.18.x.y`，NAT 类型会直接变成最严格的未知或对称阻塞型，导致语音房掉线。务必完整保留前文 YAML 模板中的 `stun.*`、`xbox.*`、`playstation.net`、`nintendo.net` 白名单条目，让主机与联机探测包始终拿到真实公网解析。

### 7.2 主流客户端配置与生效位置速查（别在错误的入口改配置）

最后，不同客户端图形外壳对手动修改 YAML 的加载入口略有区别，改错文件很容易导致配置被机场下次更新订阅时直接覆盖清空：
- **[Clash Verge Rev](/clients/clash-verge-rev/) 与 [Clash Party](/clients/clash-party/)**：切勿直接硬改从机场下载回来的原始订阅配置文件！正确的做法是在订阅列表里右键点击对应档案选择「覆写」或使用「全局扩展配置（Merge / Script）」，把上文第 5 节中的 `dns:` 与 `sniffer:` 片段写入覆写规则中，这样哪怕机场每 24 小时自动更新一次节点列表，你的防泄露 DNS 规则依然永久保留生效。
- **[FlClash](/clients/flclash/) 与 [Clash Mi](/clients/clash-mi/)**：可在客户端内置的「覆写（Overwrite）」或「网络 / DNS 设置」面板里直接开启 Fake-IP、修改 `nameserver-policy` 并补充自定义 `fake-ip-filter` 条目，变更后重新切换一次配置文件或重启内核即可实时生效。
- **[Stash](/clients/stash/) 与 [OpenClash](/clients/openclash/)**：Stash 可通过独立的覆写配置文件（Stoverride）精准覆盖 `dns:` 字段；OpenClash 则直接在插件的「覆写设置 → DNS 设置」与「开发者选项 / 自定义上游 DNS 服务器」中勾选对应选项并保存应用，注意避免与 OpenWrt 原生 `dnsmasq` 上游服务器形成循环互指。

### 7.3 不同 DNS 故障症状与快速定位对照表

为方便日常快速复盘，下表将 DNS 泄露与劫持相关的典型网页症状直接映射到具体修复抓手：

| 用户看到的现象 | 优先怀疑根因 | 直接修复路径 |
|---|---|---|
| Google 与 YouTube 正常，特定小众海外站打开空白或超时 | 浏览器独立 DoH 绕过系统 DNS，或本地残留污染 IP | 关闭 `chrome://settings/security` 安全 DNS 并清空 `chrome://net-internals/#dns` |
| 淘宝、B 站或国内视频加载图片极慢，甚至消耗代理流量 | 国内域名未配置 `nameserver-policy` 误走海外 DNS 拿境外 CDN | 在 `nameserver-policy` 固定 `geosite:cn,private` 走阿里/腾讯 DoH，并纳入 `fake-ip-filter` |
| 在线 DNS 泄露检测页显示本地电信/联通/移动 IPv6 服务器 | IPv4 单栈代理下物理网卡仍通过 IPv6 发出了 AAAA 查询 | 设置 `dns.ipv6: false`，并用 `scutil --dns` / `ipconfig /all` 核查收口 IPv6 DNS |
| 退出客户端后整个电脑网页打不开，但聊天软件还能收发消息 | Fake-IP（`198.18.x.y`）结果仍缓存在系统 DNS 缓存池中 | 规范正常退出客户端，执行 `ipconfig /flushdns` 或 `sudo killall -HUP mDNSResponder` |
