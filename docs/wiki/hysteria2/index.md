---
title: "Hysteria 2（QUIC）高速协议原理与局限：弱网吞吐飞跃、Brutal 拥塞控制与 UDP QoS 边界"
h1: "Hysteria 2（QUIC）高速协议原理与局限：弱网吞吐飞跃、Brutal 拥塞控制与 UDP QoS 边界"
breadcrumbTitle: "Hysteria 2 协议原理与局限"
description: "深度拆解 Hysteria 2 基于 UDP/QUIC 与 HTTP/3 伪装的传输架构、BBR 与 Brutal 拥塞控制在高丢包跨洲长距离直连链路的加速机制，客观揭示校园网/企业网 UDP QoS 限速断流边界与端口跳跃（Port Hopping）缓解方案，并提供 Mihomo YAML up/down 带宽配置规范及 28 款客户端兼容矩阵。"
category: "网络技术百科"
evidenceBadge: "QUIC 弱网高速协议 · 需防 UDP 限速"
sourceNote: "protocols.json + clients.json (28 款) + brands.json (34 家)"
schemaType: "TechArticle"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "为什么同样一条丢包率 5% 的普通美国直连 VPS，用 Trojan 或 VLESS 只有几 Mbps，换上 Hysteria 2 却能拉到上百 Mbps？"
    a: "原因在于 TCP 队头阻塞与传统拥塞控制退避的叠加惩罚。Trojan 和常规 VLESS 跑在单条 TCP 上，只要丢包就会迫使发送窗口大幅缩水并冻结后续并发流；而 Hysteria 2 基于 UDP 之上的 QUIC 协议，天然实现了多流独立传输无跨流阻塞，同时配合专门针对高丢包线路调校的 Brutal 拥塞控制，能够按设定带宽上限补偿丢包损耗并持续高速发包。"
  - q: "Hysteria 2 的 Brutal 拥塞控制和常见的 BBR 有什么区别，为什么说它是一把双刃剑？"
    a: "Google BBR 通过测量瓶颈带宽与最小往返延迟来动态探测网络容量，遇到持续丢包或严重队列波动时仍会保持相对克制以维护公网公平性；Hysteria 2 的 Brutal 则直接根据用户填写的 up/down 物理带宽目标以及服务端实时反馈的包到达确认率，主动提升发包补偿比例（例如丢包 10% 时把发送速率推高约 1/(1-0.1) 倍）强行塞满可用带宽。它对单用户弱网体验提升巨大，但如果带宽参数设得远超实际宽带，反而会引发严重本地缓存膨胀（Bufferbloat）与丢包加剧。"
  - q: "为什么很多大学校园网、公司内网或部分家庭宽带用户在晚高峰用 Hysteria 2 会出现频繁断流甚至彻底连不上？"
    a: "这是因为运营商骨干网、校园网网关与企业防火墙普遍对持续大流量的 UDP 连接极其敏感。为了防止 P2P 下载或 UDP 泛洪攻击拖垮路由器状态表，很多省网运营商或校园网关会在晚间直接对单端口高吞吐 UDP 实施严苛的 QoS 令牌桶限速甚至直接丢包阻断（UDP Blocking），导致完全依赖 UDP 的 Hysteria 2 断流。"
  - q: "什么是 Hysteria 2 的端口跳跃（Port Hopping），它真的能绕开所有 UDP 限速吗？"
    a: "端口跳跃（如 ports: 20000-50000）是指客户端在保持当前 QUIC 会话不断线的前提下，每隔几十秒自动把发送数据报的目标 UDP 端口切换到预设端口段中的另一个随机端口，通过服务端防火墙 NAT 映射回主服务端口。这能有效缓解运营商针对单一固定 UDP 端口长时间大流量的精准限速；但如果网络环境是全局封锁所有外部高位 UDP 端口，例如部分严格企业网，端口跳跃同样无法生效。"
  - q: "在 Mihomo YAML 里配置 Hysteria 2 时，up 和 down 带宽参数应该填服务器带宽还是我家里的本地宽带？"
    a: "必须填写你当前所处终端本地宽带的真实上行与下行物理上限（或略低于测速实测值 10% 左右），而不是填写服务器机房的 1000 Mbps。例如家里是下行 300M、上行 30M 宽带，客户端配置就应写 down: \"300 Mbps\"、up: \"30 Mbps\"。胡乱填写 1000 Mbps 会让 Brutal 在上行仅有 30M 的光猫出口制造恐怖的排队拥塞，导致网页彻底打不开、延迟飙升到上千毫秒。"
  - q: "Hysteria 2 宣传支持伪装 HTTP/3 流量，那还需要买域名和配置 TLS 证书吗？"
    a: "标准的 Hysteria 2 部署仍然依赖 TLS 1.3（内置于 QUIC 握手），因此服务端通常需要域名与证书，或者像早期测试一样通过客户端声明 sni 配合特定指纹（部分自建环境会配置自签证书并在客户端配 fingerprint 固定校验，切忌长期无脑使用 skip-cert-verify: true）。同时 Hysteria 2 支持配置 salamander 混淆密码进一步打乱 QUIC 握手明文特征。"
  - q: "既然 Hysteria 2 在弱网下这么快，为什么本站 34 家机场品牌里只有极少数提供它，而多数专线机场仍用 VLESS 或 Shadowsocks？"
    a: "在 brands.json 档案中，明确列出 Hysteria 2 的品牌目前仅有「一翻云」等极少数代表，主流 IEPL / IPLC 专线机场仍然以 VLESS（22 家）与专线内 Shadowsocks 为绝对主力。原因有三点：第一，专线本身丢包极低，用不着 Brutal 暴力发包，反而怕 UDP 并发挤占其他用户专线余量；第二，不少国内中转入口机房干脆不转发或不保障大流量 UDP；第三，三大运营商对家庭宽带的 UDP QoS 导致纯 Hysteria 2 节点售后工单居高不下。"
  - q: "哪些主流客户端已经完整支持 Hysteria 2，老版 Clash 能导入吗？"
    a: "Dreamacro 原版 Clash 与停更的 Clash for Windows 彻底无法识别 type: hysteria2。根据 data/clients.json 档案，全面支持 Hysteria 2 的现代客户端包括桌面端的 Clash Verge Rev、v2rayN（需切换至 sing-box 核心）、FlClash、Clash Mi、Clash Party、Hiddify、Karing，移动端的 v2rayNG（新版）、SFA、SFI、Shadowrocket、Stash，以及路由器端的 OpenClash（Mihomo 核心）、Nikki、PassWall2 与 HomeProxy。"
  - q: "Hysteria 2 节点里如果设置了 obfs: salamander，是不是代表更安全、完全不会被屏蔽？"
    a: "salamander 混淆的作用是通过预共享密码对每一个 QUIC 数据包载荷进行异或加扰，抹除标准 QUIC 握手包的固定头部格式，使深度包检测无法一眼认出这是 QUIC/HTTP3 流量。然而抹除 QUIC 特征的另一面，是流量变成高熵纯随机 UDP 包，在部分只允许白名单协议或对未知高流量 UDP 实施一刀切限速的网关环境下，反而可能比标准 HTTP/3 更容易触发 UDP 限速。"
relatedLinks:
  - label: "返回网络技术百科中心"
    href: "/wiki/"
  - label: "VLESS 协议原理与 REALITY 对比"
    href: "/wiki/vless/"
  - label: "Shadowsocks 在专线中的作用"
    href: "/wiki/shadowsocks/"
  - label: "延迟、抖动与丢包率指标解读"
    href: "/wiki/latency-jitter-loss/"
  - label: "BGP 多线中转与公网直连解析"
    href: "/wiki/bgp-transit/"
  - label: "Clash 核心演进与 Mihomo 全史"
    href: "/clash/mihomo-core/"
  - label: "28 款客户端与协议兼容检索"
    href: "/tools/client-finder/"
  - label: "节点超时与降速排查手册"
    href: "/help/slow-speed-diagnosis/"
---

# Hysteria 2（QUIC）高速协议原理与局限：弱网吞吐飞跃、Brutal 拥塞控制与 UDP QoS 边界

## 一、Answer-First 核心结论：弱网救星的物理逻辑与现实天花板

如果你手头有一台跨太平洋的普通美国公网直连 VPS，在晚高峰八点到十一点使用常规基于 TCP 的协议（例如标准 [Trojan](/wiki/trojan/) 或未走专线的 VLESS）测速时，单线程下载往往只能挣扎在 `2–8 Mbps`；但只要在同一台服务器、同一条物理光缆上启用 **Hysteria 2**，几秒钟后你的测速曲线很可能瞬间飙升至 `100–300 Mbps`，甚至跑满本地百兆家庭宽带。

这种看似违反物理常识的性能飞跃，并不是因为 Hysteria 2 变出了额外的海底光缆带宽，而是它从传输层底座和拥塞控制哲学两个维度，彻底推翻了传统 TCP 协议在长距离高丢包公网上的保守逻辑。依据 `data/protocols.json`、28 款客户端资料与 34 家机场档案，可以把 Hysteria 2 的全部工程价值与客观边界凝练为四句话：

1. **基于 UDP/QUIC 彻底绕开 TCP 队头阻塞**：Hysteria 2 运行在现代化 **QUIC 协议**，遵循 RFC 9000 规范，内嵌 TLS 1.3 加密并原生伪装为 HTTP/3 流量。你在浏览器里打开几十个并发资源请求时，每一条请求对应 QUIC 内部各自独立的流；某一个 UDP 数据报在太平洋海缆上丢了，只影响它所在的单条流重传，其余流继续高速向前交付，从根源上消除了单条 TCP 连接一损俱损的冻结效应。
2. **Brutal 拥塞控制专为高丢包长距离链路而生**：传统 TCP 拥塞控制（CUBIC 甚至 BBR）只要监测到丢包就会保守降速；而 Hysteria 2 独创的 **Brutal** 算法依据用户声明的本地 `up` 与 `down` 物理带宽上限以及服务端实时传回的 ACK 到达率，主动增加冗余发包率来硬吃丢包损耗，在 `1%–10%` 丢包的恶劣公网上实现近乎奇迹的可用带宽拉升。
3. **UDP QoS 限速与封锁是它无法回避的阿喀琉斯之踵**：正是因为 Hysteria 2 必须依托高速持续的 **UDP** 发包来压榨吞吐，一旦遇到中国三大运营商部分省网晚高峰的 UDP QoS 令牌桶限速、高校校园网防火墙、酒店 Wi-Fi 或企业级网关的 UDP 阻断，Hysteria 2 就会立即出现严重丢包断流甚至完全无法握手。**端口跳跃** ，即 Port Hopping，可以缓解针对单端口的限速，却无法突破全面封禁高位 UDP 的内网。
4. **品牌与客户端阵营分化显著**：原版 Clash 彻底无法解析 Hysteria 2，必须依赖 Mihomo（Clash Meta）、**sing-box** 等现代核心（覆盖 28 款客户端中的绝大部分现代软件）；而在 34 家机场品牌中，公开标注提供 Hysteria 2 的仅有 [一翻云](/brands/yifanyun/) 等少数品牌，绝大多数 IEPL / IPLC 专线机场出于防止拥塞互抢与降低 UDP 售后故障率的考虑，依然坚守 VLESS 与专线内 Shadowsocks。

下面这张全景架构图清晰展示了 Hysteria 2 数据包在 QUIC 多流并发、Brutal 速率控制以及潜在运营商 UDP QoS 限速节点之间的传输路径。

<DataVisualCharts mode="topology" />

---

## 二、协议栈底层解剖：UDP/QUIC、HTTP/3 伪装与 Brutal 拥塞控制真相

要驾驭好 Hysteria 2（注意不要与已淘汰的第一代 Hysteria 混淆），必须先弄懂它与传统 TCP 代理截然不同的两大底层引擎：QUIC 多流传输底座与 Brutal 速率补偿引擎。

### 2.1 从 Hysteria 1 到 Hysteria 2：拥抱标准 HTTP/3 伪装体系

早期的 Hysteria 1 采用了一套相对粗糙的自定义 QUIC 头部格式与自定义 UDP 封包规则，与市面上真实的网页 HTTP/3 流量在报文结构上存在明显差异，也容易被特定流量识别规则直接识别。到了 **Hysteria 2**，开发者完全重构了协议栈，直接建立在标准 **QUIC v1 与 HTTP/3** 帧格式之上：
- **标准 TLS 1.3 与快速建连**：QUIC 把传输层连接建立与 TLS 1.3 密钥协商融合在了一起，相比「TCP 三次握手加 TLS 握手」节省了至少 1 到 2 个网络往返（RTT），在长距离跨洋环境下首包打开网页的响应速度明显更干脆。同时由于 QUIC 加密范围覆盖了几乎整个传输层头部，中间路由器无法像窥探 TCP 那样读取序列号与拥塞标志位。
- **HTTP/3 认证与回落伪装**：连接建立后，客户端向服务端发送一个符合规范的 HTTP/3 `POST /auth` 请求并在请求头携带身份密钥；只有校验通过的连接才会被提升为高速代理隧道，任何没有携带合法鉴权的探测请求或普通访问，服务端会直接以真实的 HTTP/3 网页响应、静态文件站点或反向代理知名网站回应。这与 [Trojan 协议](/wiki/trojan/) 的 Web 回落思想一脉相承，只不过舞台从 TCP 443 换成了 UDP 443 端口上的 HTTP/3。
- **多流无阻塞复用与原生连接迁移**：HTTP/3 与 QUIC 在传输层直接管理多条独立的逻辑流，任何一条连接的数据包在半路丢失，都不阻碍其他并发网页资源或后台请求的顺畅交付。此外，由于 QUIC 会话通过 64 位 Connection ID 而不是固定的「IP 加端口」四元组标识身份，手机从客厅 Wi-Fi 走到楼下自动切换到 5G 移动数据时，Hysteria 2 理论上还能保持原有隧道会话平滑迁移而不断开，减少了移动端换网瞬间所有页面集体报错重连的撕裂感。
- **QUIC 独立 UDP Datagram 转发**：面对游戏语音或内部再嵌套 QUIC 流量时，Hysteria 2 支持直接走 HTTP/3 UDP Datagram 帧快速中继，不需要像早期方案那样重新拆包封装，保证游戏连麦在弱网上依旧跟手。

### 2.2 为什么 TCP BBR 在高丢包跨境线路仍会掉链子，而 Brutal 能拉满带宽？

很多用户听说过 Linux 服务端开了 Google BBR 就很快，因此好奇：既然服务器已经开了 BBR，为什么还要专门用一个 Hysteria 2 的 Brutal？把它们对丢包的响应机制放在一起比对，高下立判：

1. 传统丢包感知型算法（TCP CUBIC 与 Reno）：把任何一次数据包丢失都直接当作「链路已经塞满了，赶紧踩刹车」。丢包率只要达到 `2%`，发送窗口就会在短时间内频繁减半，根本跑不出速度。
2. 现代拥塞控制（BBR v1/v2/v3）：通过持续探测链路的物理瓶颈带宽（BtlBw）和最小往返延迟（RTprop），对少量随机丢包有很强的免疫力，但它依然受制于底层 TCP 的有序交付和全局公平性约束。当跨境公网运营商网关在晚高峰主动对跨境路由采取队列随机早检测丢包或轻微整形时，单条 TCP 连接在 `180ms` 高延迟下即便跑着 BBR，单线程也很难长期维持数百兆的满速并发。
3. **Hysteria 2 Brutal 拥塞控制**：Brutal 的核心哲学极其务实——跳过漫长试探，由两端直接约定物理带宽上限，并按实际丢包率精准加量补偿。
   - **工作闭环与数学原理**：假设用户在客户端设置 `down: "200 Mbps"`，服务端也允许最大下行达到该速率。Brutal 每隔极短时间窗口统计对端返回确认（ACK）的实际到达率，设当前跨海链路丢包率为 $p$（即包到达率 $PDR = 1 - p$），为了让接收端最终稳定收到目标速率 $R_{\text{target}}$ 的有效业务载荷，Brutal 会依据服务端反馈算出补偿发送速率：
     $$R_{\text{send}} = \frac{R_{\text{target}}}{1 - p}$$
     例如当公网丢包率高达 `15%`（$p = 0.15$）时，算法会将底层平滑发包（Pacing）速率推高至约 `200 ÷ 0.85 ≈ 235 Mbps`（内部设有防雪崩安全倍增上限，通常不无节制地放大导致彻底淹没链路），把被中间公网随机丢掉的 `15%` 数据直接通过速率余量补齐。
   - **没有写 `up` 或 `down` 时会发生什么**？现代 Hysteria 2 规范做得很聪明：如果客户端或者机场下发的 YAML 里完全省略了 `up` 和 `down`（或者设为 `0`），Hysteria 2 会自动回退采用标准 **BBR** 拥塞控制，既保留了 QUIC 无队头阻塞的红利，又不会在共享带宽的机场里制造恶意抢占，非常适合大多数普通消费级环境。

### 2.3 三大协议拥塞机制与弱网实战表现对照

| 技术特性维度 | Hysteria 2 Brutal 模式 | Hysteria 2 BBR 自动模式 | 常规 TCP + TLS（Trojan / VLESS） |
|---|---|---|---|
| 底层传输载体 | UDP（QUIC / HTTP3） | UDP（QUIC / HTTP3） | TCP（有序字节流） |
| 跨流队头阻塞 | **完全消除** | **完全消除** | 严重存在（一包丢失全流等待） |
| 对 `3%–8%` 随机丢包的响应 | **主动补偿发包速率**，维持接近设定目标的满速 | 依靠 BBR 探测平稳抗住轻度丢包，但极端丢包仍会降速 | 频繁触发重传与窗口收缩，单线程吞吐断崖跌落 |
| 对宽带真实上限的依赖 | **高度敏感**，填错 `up`/`down` 极易触发拥塞自杀 | 低（自动探测瓶颈，安全省心） | 低（由操作系统内核协议栈接管） |
| 对公网共享资源的侵略性 | 强（多人共用一台服务器同时开大额 Brutal 极易互挤） | 温和（遵循标准拥塞公平性） | 温和 |
| 对本地网络 UDP 环境的敏感度 | **极高**，遭 UDP QoS 即卡顿或断流 | **极高**，遭 UDP QoS 即卡顿或断流 | 低（标准 TCP 443 几乎全环境放行） |

---

## 三、现实物理边界：ISP / 校园网 UDP QoS 限速与 Port Hopping 端口跳跃

既然 Hysteria 2 在高丢包弱网上拥有近乎降维打击般的表现，为什么它没有一统江湖、把所有 VLESS 和 Shadowsocks 都消灭掉？答案就藏在全网复杂多变的 **UDP 网络策略** 里。

### 3.1 为什么国内部分运营商、校园网和公司内网对 UDP 极其不友好？

在互联网底层基础设施的治理逻辑里，TCP 和 UDP 从来不是平等的一等公民：
1. **运营商省网与家宽的 UDP QoS 整形**：部分地区运营商在晚间高峰期为了压制大量 P2P 直播软件、网盘加速器和潜在 UDP 洪水攻击对骨干交换机造成的负担，会在城域网 BRAS 或国际出口网关上针对「长时间、单端口、大流量 UDP 会话」配置严格的令牌桶限速（例如单流 UDP 直接锁死在 `1–5 Mbps`），或者直接提高 UDP 队列的丢包优先级。这导致你晚上用家宽连 Hysteria 2，前 5 秒能飙到 `200 Mbps`，随后突然掉到 `0` 或断断续续彻底卡死。
2. **高校校园网与企业政企防火墙**：许多大学宿舍网（特别是采用认证计费系统的锐捷、深信服网关）和公司办公网，为了防止内网穿透或限制游戏 P2P 流量，干脆只放行 DNS（UDP 53）与少量已知端口，对外部高位 UDP 端口（如 `443` 以外的 UDP 流量，甚至包含 `UDP 443` 本身）一律实施严厉限流或直接拦截，这就会出现 **Hysteria 2 延迟测试超时、完全连不上，但切回 TCP 的 VLESS 或 Trojan 秒连** 的典型对比。
3. **公共 Wi-Fi 与路由器 NAT 状态表老化**：机场、高铁站或某些老旧家用路由器的 NAT 会话表项容量很小，高并发的 QUIC 连接或频繁建连极易把老路由器的 NAT 映射表撑爆，表现为断流后需要等待十几秒甚至重启路由器才能恢复。

### 3.2 端口跳跃（Port Hopping）的工作原理与效果边界

为了破解「运营商针对单一固定 UDP 端口实施长期大流量识别与 QoS 限速」的困局，Hysteria 2 生态广泛引入了 **Port Hopping 端口跳跃机制**：

```text
服务端配置 iptables / nftables DNAT:
  将进站 UDP 端口 20000 ~ 50000 全部转发至本机 Hysteria 2 主监听端口 443

客户端持续通信过程 (保持同一条 QUIC Session ID 不断开):
  00:00 ~ 00:30  ──> 目标 UDP 端口 23418 ──> 遭遇轻度 QoS 前主动退场
  00:30 ~ 01:00  ──> 自动切换至 UDP 端口 41905 ──> 获取全新五元组与独立限速桶!
  01:00 ~ 01:30  ──> 自动切换至 UDP 端口 30882 ──> 网页/下载全程无感知不断流
```

这项技术在工程上非常巧妙：利用 QUIC 协议基于 **Connection ID 连接标识符**而非传统四元组绑定会话的先天特性，客户端只需每隔 30 秒更换一次目标 UDP 端口（`hop-interval: 30`），在中间路由器眼里这就变成了一条全新的短暂流，从而成功躲过单端口持续大流量的限速惩罚。

然而消费者必须清楚 Port Hopping 的三道工程局限：
- **它解决不了全局 UDP 封锁**：如果校园网或企业网是把所有外部高位 UDP 统统屏蔽，你跳几万个端口依然全军覆没。
- **可能触发家用老旧光猫 NAT 表溢出**：高频端口跳跃会在家里光猫的 NAT 状态表里不断创建新条目；如果 `hop-interval` 设得太短（例如 5 秒跳一次），性能较弱的光猫或便宜路由器反而会提前死机或丢包，工程实践中通常建议设在 **30 秒至 60 秒** 之间。
- **不是所有客户端和面板都完整透传端口跳跃字段**：部分早期机场转换后端或特定版本第三方图形客户端在转换订阅时，可能会丢失 `ports` 与 `hop-interval` 字段，导致表面连上、实则全程死守单个 `port` 端口挨打。

### 3.3 Salamander 混淆的字节代价与 MTU 敏感性

为了彻底隐藏 QUIC 协议特征，Hysteria 2 提供了 `obfs: salamander` 可选混淆层：它在每个 UDP 数据报外层叠加 8 字节随机盐值与 BLAKE2b 密钥流异或，使任何探测设备都无法从报头读出 QUIC 版本号与 Connection ID。但消费者需权衡两个代价：第一，每包多出的 8 字节头部进一步压榨了有效载荷空间，在 PPPoE 宽带上更要留意控制传输层 MTU 防止分片；第二，完全变成高熵随机载荷的 UDP 流在某些只放行白名单协议（HTTP/3、DNS、WireGuard 等）的企业防火墙眼里，反而更容易被当成未知 UDP 杂包一刀切拦截。

### 3.4 校园网与家庭宽带 UDP QoS 快速自测诊断法

如果你不确定当前网络环境是否对 Hysteria 2 友好的话，可以在一分钟内用交叉对比法验证：
1. 在同一个客户端里，分别测试同一台服务器的 Hysteria 2（UDP）节点与标准 VLESS 或 Trojan（TCP）节点；
2. 如果 VLESS 秒开而 Hysteria 2 完全不通，属于**外网 UDP 端口直接封禁**，此时端口跳跃也无解，应直接改用 TCP 协议；
3. 如果 Hysteria 2 前十秒飙到几百 Mbps，随后断崖掉零并在几十秒后重新连通又掉零，这是最典型的 **ISP 单端口 UDP 令牌桶限速**——此时开启 `ports` 端口跳跃（`hop-interval: 30`）往往立竿见影；如果跳端口后依然周期性断流，说明运营商开启了跨端口整机 UDP 整形，建议切换到专线节点。

### 3.5 Hysteria 2 与 TUIC、KCP 及专线中转的工程选型对照

在解决高丢包弱网问题时，消费者和自建玩家有时还会听到 **TUIC v5** 或早期 **KCPTun** 的名字。将它们放在同一框架下对比，能更清晰看清 Hysteria 2 的适用范围：
- **对比 TUIC v5**：TUIC 同样建立在标准 QUIC 之上，支持多流无阻塞与 `0-RTT` 握手，但 TUIC 原生遵循标准 BBR 拥塞控制，对公网共享节点更温柔，在 1%–3% 轻度丢包下体验与不填带宽的 Hysteria 2 相近；但在 5%–15% 极端高丢包公网直连环境下，只有开启了 Brutal 补偿的 Hysteria 2 能够强行顶住吞吐不掉线。
- **对比早期 KCPTun**：早年 KCPTun 在 UDP 之上跑二倍甚至三倍重传冗余（FEC 前向纠错），虽然也能硬拉速度，却极易带来恐怖的流量浪费（用 10GB 真实流量换来 25GB 面板扣除）并因为没有标准 TLS 1.3 与 HTTP/3 伪装而秒遭阻断。Hysteria 2 只在收到服务端 ACK 反馈丢包后才动态补发丢失帧，既省流量又具备规范加密伪装。
- **对比 IEPL / IPLC 专线中转**：任何基于公网的拥塞补偿算法，都无法凭空降低光缆物理往返时间，也无法避免极端时段公网出口彻底切断。如果你的日常业务是低延迟竞技游戏、远程桌面敲代码或高频视频会议，一条丢包率趋近于零的 [IEPL 或 IPLC 专线](/wiki/iepl-vs-iplc/) 搭配 [Shadowsocks](/wiki/shadowsocks/) 或 [VLESS](/wiki/vless/) 永远比公网硬拉的 QUIC 隧道更跟手；Hysteria 2 真正的战场，是预算有限的直连大流量影音下载、学术资料同步与跨洲冷门直连补强。

---

## 四、Mihomo YAML 配置解剖与 `up`/`down` 带宽参数调校指南

在各种 Clash / Mihomo 教程中，最容易被小白填错、甚至导致「开了 Hysteria 2 比不开还慢」的参数，就是 `up` 和 `down`。下面结合生产级 YAML 模板逐项解剖。

### 4.1 Mihomo（Clash Meta）标准 YAML 配置骨架

```yaml
proxies:
  # 形态一：带 Brutal 速率目标与端口跳跃的典型 Hysteria 2 配置
  - name: "US-Hy2-Direct-01"
    type: hysteria2
    server: us-hy2.example.com
    port: 443
    ports: 20000-50000                # 可选：开启端口跳跃缓解单端口 UDP QoS（须服务端同步放行）
    hop-interval: 30                  # 端口跳跃间隔（秒），建议 30–60，避免过短撑爆光猫 NAT
    password: "YourStrongHy2Password"
    up: "30 Mbps"                     # 关键：填写你本地宽带的真实上行上限！勿填服务器端口！
    down: "200 Mbps"                  # 关键：填写你本地宽带的真实下行上限！若不清楚建议整行删掉以启用 BBR
    sni: us-hy2.example.com           # 与服务端 TLS 证书域名一致
    skip-cert-verify: false           # 生产环境严禁开启 true；若使用自签证书请使用 fingerprint 固定指纹
    alpn:
      - h3

  # 形态二：启用 Salamander 混淆的 Hysteria 2 节点（隐藏 QUIC 协议特征）
  - name: "JP-Hy2-Obfs-01"
    type: hysteria2
    server: jp-hy2.example.com
    port: 443
    password: "YourStrongHy2Password"
    obfs: salamander                  # 仅当服务端明确开启时才填写，否则必定握手失败
    obfs-password: "ObfsSecretKey123"
    sni: jp-hy2.example.com
    skip-cert-verify: false
    # 注意：此例特意省略了 up 与 down，Mihomo 将自动回退至更温和安全的 BBR 拥塞控制
```

### 4.2 sing-box JSON 对应结构（用于 Karing / Hiddify / SFA / SFI）

```json
{
  "type": "hysteria2",
  "tag": "US-Hy2-Direct-01",
  "server": "us-hy2.example.com",
  "server_port": 443,
  "up_mbps": 30,
  "down_mbps": 200,
  "password": "YourStrongHy2Password",
  "tls": {
    "enabled": true,
    "server_name": "us-hy2.example.com",
    "insecure": false,
    "alpn": ["h3"]
  }
}
```

### 4.3 `up`/`down` 带宽设置最致命的四个反直觉误区

1. **误区一：在客户端把 `up` 和 `down` 写成 `1000 Mbps`，以为写得越大跑得越快**
   这是使用 Hysteria 2 翻车率最高的操作。普通家庭宽带虽然号称千兆下行，但实际分配的物理上行带宽通常只有 `30–50 Mbps`，很多手机 5G/4G 网络上行甚至波动在 `10–30 Mbps` 之间。当你把客户端 `up` 强行写成 `1000 Mbps` 时，Brutal 会以为你家光猫有千兆上行能力，拼命往光猫上行缓存里猛灌数据报，直接制造灾难性的上行队列阻塞（Bufferbloat），把正常的 TCP ACK 确认包全部堵死，最终导致网页完全卡死、下载速度不升反降、延迟飙到 2000ms 以上。
   黄金法则：`up` 设为真实本地测速上行的 `80%–90%`（例如家宽 30M 上行填 `"25 Mbps"`）；在移动蜂窝网络与公共 Wi-Fi 等带宽剧烈波动的场景，直接删除 `up` 和 `down` 两行，让内核自动使用 BBR 反而最稳。
2. **误区二：忽略单位字符串引号与空格规范**
   在 Mihomo YAML 中，推荐带单位加引号写入（如 `"50 Mbps"` 或 `"200 Mbps"`）；而在 sing-box JSON 中则对应纯整数数字字段 `up_mbps` 与 `down_mbps`（单位固定为 Mbps，不要写字符串）。如果把机场给的 YAML 字段生搬硬套进 JSON，会立即报配置反序列化错误。
3. **误区三：把 `obfs: salamander` 当作万金油随便加**
   `salamander` 混淆密码必须客户端与服务端两端完全一致才能解包；在机场订阅里，服务端开没开混淆、用什么混淆密码完全由服务商决定，用户切勿自行在本地覆写里凭空加上 `obfs` 字段，否则会直接卡在无法握手的超时状态。
4. **误区四：单台千兆 VPS 多用户同时挂高额 `down` 引发内部踩踏**
   当机场把几十名用户塞进同一台 Hysteria 2 节点，如果每位用户都开着 `down: "500 Mbps"` 试图强制补偿丢包，所有人的 Brutal 会把中间网络拥塞丢包误判为链路损耗，继而集体加倍猛发，引发雪崩式的相互挤占与全节点卡死。因此正规多用户节点更常见由服务端强行限制单客户端带宽上限或默认关闭暴力模式让用户走 BBR。

---

## 五、28 款客户端支持矩阵与 34 家机场品牌采用实况

Hysteria 2 正式定稿并大规模进入开源工具链是在 2023 年下半年，恰好赶上原版 Clash 归档停更的历史分水岭。因此，它对客户端和内核版本有着非常明确的刚性门槛。

### 5.1 28 款客户端 Hysteria 2 支持度核查表（对照 `data/clients.json`）

| 操作系统平台 | 站内客户端档案链接 | 底层核心 | Hysteria 2 支持状态与避坑提示 |
|---|---|---|---|
| 桌面端节点列表 | [Clash Verge Rev](/clients/clash-verge-rev/) · [Clash Mi](/clients/clash-mi/) · [Clash Party](/clients/clash-party/) | `Mihomo` 系 | **完整原生支持**，支持 `ports` 端口跳跃、`obfs: salamander` 与 Brutal / BBR 自动切换 |
| 桌面跨安卓四端 | [FlClash](/clients/flclash/) | `ClashMeta` / `Mihomo` | **完整原生支持**；确保使用 `concord-net/FlClash` 最新签名版 |
| 桌面多核心 | [v2rayN](/clients/v2rayn/) · [Clash Nyanpasu](/clients/clash-nyanpasu/) · [v2rayA](/clients/v2raya/) · [sing-box for Desktop](/clients/sing-box-desktop/) | `sing-box` / `Mihomo` / `Xray` | **支持但需注意核心切换**：在 v2rayN 中请将默认核心切为 **sing-box** 或确认新版 Xray 版本；Clash Nyanpasu 需选择 Mihomo 内核 |
| 全五平台通用 | [Hiddify](/clients/hiddify/) · [Karing](/clients/karing/) | `sing-box` / `Xray` | **完整原生支持**；Hiddify 支持直接粘贴 `hysteria2://` 标准分享 URI 链接导入 |
| Android 移动端 | [v2rayNG](/clients/v2rayng/) · [SFA](/clients/sing-box-android/) · [CMFA](/clients/clash-meta-for-android/) | `Xray` / `sing-box` / `Clash Meta` | **完整原生支持**；CMFA 认准 `com.github.metacubex.clash.meta` 包名，远离已归档的 [NekoBox](/clients/nekobox-android/) |
| Apple 双平台生态 | [SFI](/clients/sing-box-ios/) · [SFM](/clients/sing-box-macos/) · [Potatso](/clients/potatso/) · [Shadowrocket](/clients/shadowrocket/) · [Stash](/clients/stash/) · [Streisand](/clients/streisand/) · [Surge iOS](/clients/surge-ios/) · [Surge Mac](/clients/surge-mac/) · [Quantumult X](/clients/quantumult-x/) · [OneClick](/clients/oneclick/) | `sing-box` / `Mihomo` / 原生引擎 | **注意核对版本与引擎**：SFI、SFM 与 Potatso 在档案明确支持 Hysteria 2；Shadowrocket、Stash、Streisand 与 Surge 具体支持特性及端口跳跃参数需核对当前 App Store 最新版本说明；Quantumult X 对部分新兴 QUIC 协议的历史支持差异较明显，导入前务必看发行说明 |
| OpenWrt 路由器端 | [OpenClash](/clients/openclash/) · [Nikki](/clients/nikki/) · [PassWall2](/clients/passwall2/) · [HomeProxy](/clients/homeproxy/) | `Mihomo` / `sing-box` / `Xray` | **完整原生支持**；路由器跑高吞吐 Hysteria 2 对 CPU 单核主频要求较高，弱网大流量建议优先配在高性能 ARM64 或 x86 软路由上 |

### 5.2 为什么 34 家机场品牌里只有少数标注 Hysteria 2？消费者该如何抉择？

翻看全站 `data/brands.json` 的 34 家品牌档案：
- 明确列出 `Hysteria 2` 的仅 [一翻云](/brands/yifanyun/) 一家（该品牌为 `IEPL + 住宅 IP` 混合定位，同时支持 `VLESS`、`Shadowsocks` 与 `Hysteria 2` 三协议，月付 `¥20/月`起，并于 `EV-015` 留下了测试记录）。
- 其余 **22 家** 明确标注以 `VLESS` 为主，**4 家** 标注 `Trojan`，**2 家** 明确标注 `Shadowsocks`（加上 14 家在 `EV-001`–`EV-015` 测速中实际跑在专线 Shadowsocks 下的订阅），**10 家** 为协议未公开待核实。

这背后的商业逻辑非常清晰：**Hysteria 2 是公网弱网救星，而不是 IEPL 专线刚需**。对于已经重金采购了 IEPL / IPLC 跨境专线的机场来说，专线本身几乎没有跨洲丢包，用轻量级的 Shadowsocks 或无状态 VLESS 就已经能跑到 `35–53 MB/s`（`2Gbps` 测试端）甚至 `400+ MB/s`（`9Gbps` 测试端），根本不需要在专线上跑充满不确定性的 UDP 抢占协议；而对于以直连 VPS、三网公网或低价大流量为主导的机场及个人自建用户而言，Hysteria 2 则是晚高峰突破跨洲公网丢包封锁的一把利剑。

### 5.4 OpenWrt 软路由、移动端蜂窝网与多客户端订阅参数核对实操细节

在将 Hysteria 2 部署进日常主力工具链时，还有三项实战细节常被普通教程忽略：
1. **OpenWrt 路由器运行 Hysteria 2 的 CPU 瓶颈预警**：在电脑上跑 300 Mbps 的 QUIC 加解密几乎不值一提，但把同样任务放到家用入门级路由器（如双核老旧 ARM 路由器）上运行 [OpenClash](/clients/openclash/)、[Nikki](/clients/nikki/) 或 [HomeProxy](/clients/homeproxy/) 时，由于 Linux 内核态 UDP 协议栈与用户态 Go 程序之间存在频繁的上下文切换与内存拷贝开销，QUIC 对路由器单核主频的消耗显著高于传统基于内核原生 TCP 转发的 Shadowsocks 或 VLESS。家里装有千兆宽带且重度依赖 Hysteria 2 的用户，建议路由器选用性能较强的多核 ARM64（如旗舰四核芯片）或 x86_64 软路由主机，并在内核设置中确保开启合适的 UDP 接收缓冲区调优（`net.core.rmem_max`）。
2. **订阅转换工具丢失 `ports` 字段的暗坑**：如果你从自建面板或机场复制了一条 `hysteria2://` 分享链接并贴进老旧第三方在线订阅转换器，转换出来的 Clash YAML 里非常容易把 `ports: 20000-50000` 和 `hop-interval: 30` 参数全部丢掉，或者把它们原封不动吐进错误字段导致节点加载失败。建议直接导入支持原生的现代客户端（如 Karing、Hiddify 或最新版 Clash Verge Rev 原生订阅），或使用自部署支持最新版 Mihomo 规范的订阅转换后端（安全准则见 [订阅转换安全指南](/clash/subconverter-safety/)）。
3. **蜂窝移动网络与双 Wi-Fi 漫游下的功耗与断流取舍**：由于 Hysteria 2 维持活跃会话的心跳及高频率 UDP 发包特性，在手机端长时间挂机高吞吐下载时的耗电量会略高于基于系统原生 TCP 的连接；同时在地铁、高铁等基站切换极为频繁的环境下，建议不要设置过于激进的 `up` 与 `down` 带宽，留空让其走稳健 BBR 模式，或者切换回带有多线 BGP 缓冲的专线节点，能明显减少切换基站瞬间的断流卡顿。

### 5.5 Hysteria 2 实用排错四步法

1. **导入后测速全超时**：先排查是否开启了不支持 Hysteria 2 的老版 Clash；其次把客户端切到移动手机 4G/5G 热点测一次——如果手机热点秒连、校园网或公司 Wi-Fi 死活连不上，说明 100% 遭遇了本地内网的 **UDP 端口封锁**，此时请老老实实切回基于 TCP 443 的 VLESS 或 Trojan 节点，不要在 Hysteria 2 上浪费时间。
2. **刚连上很快，过几十秒断流或变龟速**：极大概率触发了运营商的 **单端口 UDP QoS 限速**，或者你在配置文件里把 `up` 和 `down` 写得远超本地真实宽带。先尝试删掉 `up` 和 `down` 改用 BBR 观察；若问题依旧且机场提供了多端口区间，确认 YAML 中正确配置了 `ports` 与 `hop-interval: 30`。
3. **手机流量下频繁卡顿、网页时通时断**：检查是否同时在手机本地或订阅覆写里设了过短的 `hop-interval`（如 `5` 秒）或者开启了过大的 `up` 限速参数；在移动基站频繁切换小区的场景下，建议关闭暴力参数并保留纯净 BBR 策略。
4. **打开网页正常，但访问某些网站提示证书错误**：检查是否缺失或写错了 `sni`，并确认本地电脑时钟误差在正常范围内。

### 5.6 消费者视角下的 Hysteria 2 长期配置策略：把它放在第二防线而非唯一主线

对于大多数非专业运维背景的普通消费者，对待 Hysteria 2 最理性的姿态是把它当成「策略组里的弱网特种兵」，而不是在任何地点都死磕的唯一节点协议：
- **在固定光纤宽带加专线机场环境下**：如果手头主力 [IEPL 或 IPLC 专线](/wiki/iepl-vs-iplc/) 已经能提供低丢包、低抖动的稳定链路，日常浏览、4K 影音与游戏连麦优先把常规策略指向 VLESS、Trojan 或专线 Shadowsocks 即可，不仅连接兼容性更高，也能避开部分省网晚高峰对高并发 UDP 流的突发干扰。
- **在酒店差旅、远距离欧美冷门直连或自建服务器场景下**：当你在外地宾馆遇到跨国直线丢包严重、传统基于 TCP 的节点转圈半天打不开网页时，把策略切换到 Hysteria 2，往往能在几秒内立竿见影拉起百兆级的顺滑下载体验。如果遇到客户端兼容性疑惑，可以借助 [28 款客户端与协议检索工具](/tools/client-finder/) 确认当前设备所安装的内核支持版本，更多通用故障排错流程也可参考 [节点超时排查手册](/help/node-timeout/) 与 [网络诊断工具指南](/resources/network-diagnostics/)。
