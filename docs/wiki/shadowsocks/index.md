---
title: "Shadowsocks（SS / SS-2022）协议详解：为何在 IEPL/IPLC 专线机场依然稳居主力"
h1: "Shadowsocks（SS / SS-2022）协议详解：为何在 IEPL/IPLC 专线机场依然稳居主力"
breadcrumbTitle: "Shadowsocks（SS / SS-2022）协议详解"
description: "深度解析 Shadowsocks AEAD 加密套件与 SS-2022（BLAKE3 密钥派生、PSK 多用户与时间戳防重放）机制，结合 2026 年 8 月 17 份 MAI-TEST-BOT 与 MiaoKo 实测截图，揭示为何极简 SS 在 IEPL/IPLC 专线内部隧道依然是事实标准，以及公网直连威胁模型与 UDP FullCone 注意事项。"
category: "网络技术百科"
evidenceBadge: "经典轻量协议 · 17/24 实测截图采用"
sourceNote: "protocols.json + clients.json (28 款) + brands.json (34 家) + EV-001~008/010~015/020~022"
schemaType: "TechArticle"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "都 2026 年了，为什么很多高端 IEPL / IPLC 专线机场下发的 Clash 订阅里依然大量使用 Shadowsocks？"
    a: "因为在 IEPL 或 IPLC 专线架构下，跨境数据流走的是运营商二层以太网或点对点私有内网隧道，不经过公网国际出口的主动探测设备。在这种封闭隧道内部，再使用复杂的 TLS 握手或填充混淆纯粹属于性能浪费。Shadowsocks 没有额外 TLS 握手往返延迟、协议头极短且 CPU 硬件加速效率极高，所以在专线订阅里至今保持极高出场率。"
  - q: "在本站的 24 份原始实测截图证据中，Shadowsocks 的实际占比有多少？"
    a: "在 data/evidence.json 收录的 24 份实测截图中，有多达 17 份截图显示节点协议为 Shadowsocks。其中包括 2026-08-11 批次 MAI-TEST-BOT 测速中的 14 家机场样本（如 SOGO云、U1S1、二猫云、飞猫云、光年梯、光速云、极连云、可信云、灵猫网络、全球云、速界、唯兔云、星岛梦、一翻云），以及 2026-08-19 光速云长沙电信、广西移动、河北联通 62 节点三网实测（EV-020 至 EV-022）。"
  - q: "传统 SS AEAD 加密与新一代 Shadowsocks 2022（SS-2022）有什么本质区别？"
    a: "传统 SS AEAD（如 aes-256-gcm、chacha20-ietf-poly1305）虽然提供了数据加密与篡改校验，但缺乏原生的时间窗口与重放缓存防线，且早期密钥派生较简单。SS-2022（如 2022-blake3-aes-128-gcm）强制采用高强度 Base64 PSK 预共享密钥、BLAKE3 快速密码学哈希派生会话密钥，并在首包嵌入精确 Unix 时间戳与严格防重放过滤器，彻底堵住了基于重放探测包识别 SS 服务的漏洞。"
  - q: "为什么说绝对不要在公网直连环境下直接裸跑传统 Shadowsocks？"
    a: "因为传统 Shadowsocks 的数据包缺乏真实应用层协议（如 HTTPS 或 HTTP3）的外衣。在公网直连跨境时，早期流加密（如 rc4-md5、aes-256-cfb）甚至已被证实可通过主动重放探测在秒级识别；即便是 AEAD 版本，其首包长度分布、熵值特征与完全随机字节流外观在长期公网直连中也非常显眼，极易触发端口封锁或 IP 阻断，必须依托国内中转、IEPL/IPLC 专线或外层插件承载。"
  - q: "明明有的品牌页面写着 VLESS 或 Trojan，为什么 2026-08 测速图里却显示 Shadowsocks？"
    a: "许多成熟机场会在用户面板同时维护多套订阅协议或按专线组下发不同协议。例如光速云在 2026-08-19 同时留下了 62 节点 Shadowsocks 三网测速（EV-020 至 EV-022）与 70 节点 VLESS / AnyTLS 实测（EV-023、EV-024）；部分品牌则会为追求全客户端兼容的 Clash 专线订阅默认下发 Shadowsocks，而在新面板或专属客户端中提供 VLESS。"
  - q: "使用 SS-2022 节点时，为什么老旧客户端或某些低版本软件会无法导入或握手失败？"
    a: "SS-2022 是 2022 年后才陆续普及的新规范，原版旧式 Shadowsocks 客户端与早已停更的原版 Clash 内核并不认识 2022-blake3-aes-128-gcm 等新加密方式。同时 SS-2022 对本地系统时钟非常敏感（允许偏差通常仅为正负 30 秒），电脑或路由器时间不准会直接导致时间戳校验被服务端拒收，必须使用新版 Mihomo、sing-box、Shadowrocket 或 Stash 并校准 NTP 时钟。"
  - q: "Shadowsocks 的 UDP 转发与 FullCone NAT 对打游戏和开语音有什么影响？"
    a: "Shadowsocks 原生支持 UDP 数据包中继，但实际能否实现 FullCone（全锥型 NAT）穿透取决于客户端配置（是否开启 udp: true）、服务端内核实现以及机场中转隧道是否放行 UDP。部分国内中转由于防火墙策略会限制或丢弃大流量 UDP，导致节点在测速图上显示 RestrictedCone 或不支持 UDP，此时玩联机游戏或用 Discord 语音可能卡顿，可测试 UoT（UDP over TCP）或挑选标注 FullCone 的节点。"
  - q: "在 Mihomo YAML 里配置 Shadowsocks 时，aes-128-gcm、aes-256-gcm 和 chacha20-ietf-poly1305 该怎么选？"
    a: "对于近十年内发布的电脑桌面 CPU 与主流手机处理器（均带 AES-NI 或 ARMv8 Crypto 硬件指令集），aes-128-gcm 或 2022-blake3-aes-128-gcm 的加解密吞吐速度最快、功耗最低；只有在使用完全没有 AES 硬件加速指令的极早期廉价塑料路由器（部分老旧 MIPS 芯片 OpenWrt 设备）时，chacha20-ietf-poly1305 才会因为纯软件计算更友好而表现更快。"
  - q: "Shadowsocks 的 udp-over-tcp（UoT）选项是干什么用的，应该默认全局打开吗？"
    a: "UoT 是 sing-box 与 Mihomo 生态中将客户端 UDP 请求（如 DNS 或 QUIC）封装进 TCP 流里发给代理服务器的兼容技术，主要用于拯救当地网络或中转机拦截 UDP 端口的极端场景。但它并不建议在正常的 FullCone 专线上无脑全局开启，因为把实时 UDP 游戏包塞进 TCP 流同样会引入 TCP 队头阻塞，影响实时交互体感。"
relatedLinks:
  - label: "返回网络技术百科中心"
    href: "/wiki/"
  - label: "IEPL 与 IPLC 国际专线区别"
    href: "/wiki/iepl-vs-iplc/"
  - label: "VLESS 协议原理与客户端适配"
    href: "/wiki/vless/"
  - label: "Trojan 协议技术解析"
    href: "/wiki/trojan/"
  - label: "查看 2026-08-11 实测证据合集"
    href: "/evidence/speedtest-2026-08-11/"
  - label: "光速云 6 份实测证据拆解"
    href: "/brands/guangsuyun/speedtest/"
  - label: "28 款客户端与协议兼容检索"
    href: "/tools/client-finder/"
  - label: "节点测速方法论与环境说明"
    href: "/evidence/methodology/"
---

# Shadowsocks（SS / SS-2022）协议详解：为何在 IEPL/IPLC 专线机场依然稳居主力

## 一、Answer-First 核心结论：从公网退役到专线主力的工程反转

在中文互联网的技术讨论区里，隔三差五就会出现一种似是而非的论调：有人声称 Shadowsocks 是十年前的老古董协议，早就被 VLESS 和 Hysteria 2 淘汰了，现在还用 SS 的机场肯定技术落后。然而，在 24 份 2026 年原始测速截图证据（即 `data/evidence.json` 档案库）中，你会看到一个极其震撼的事实反转：多达 **17 份真实测速图里赫然写着 `Shadowsocks`**——涵盖 2026 年 8 月 11 日的 14 家机场统一后端实测（`EV-001` 至 `EV-008`、`EV-010` 至 `EV-015`），以及 2026 年 8 月 19 日光速云在长沙电信、广西移动、河北联通三网环境下的 62 节点测速图（`EV-020` 至 `EV-022`）。

为什么一个诞生于 2012 年的协议，在 2026 年的商业专线订阅里依然拥有不可替代的生命力？核心答案不在情怀，而在严密的**威胁模型迁移与系统开销算账**：

1. **公网直连与专线隧道是两套完全不同的战场**：早期直接面向公网国际出口的裸跑 Shadowsocks 确实因为缺乏标准应用层协议伪装而抗检测能力较弱；但在 [IEPL 与 IPLC 国际专线](/wiki/iepl-vs-iplc/) 架构下，跨境数据流走的是运营商二层以太网或点对点私有内网隧道，根本不面对公网主动探测与深度包检测。此时再给内网传输套上复杂的 TLS 握手或长度填充，纯属性能浪费。
2. **极简协议头、零握手延迟与极低算力占用的三重红利**：Shadowsocks 没有任何握手建连前的往返等待，支持 0-RTT 直接发送首包，协议头仅包含几十字节的盐值与加密目标地址，配合现代芯片的 AES-NI 硬件指令集，单核每秒即可轻松吞吐数 Gbps 流量。在同样跑在 `2Gbps` 后端测试机上的 `EV-020`、`EV-021` 实测中，Shadowsocks 专线节点依然跑出了 `35–53 MB/s` 均速与低至 `22–32ms` 的香港节点延迟。
3. **SS-2022 完成了现代密码学重构**：针对传统 SS 缺少严格重放防御与密钥长度偏弱的短板，新一代 **Shadowsocks 2022** 引入了 `BLAKE3` 高速密钥派生、强制高熵 Base64 预共享密钥（支持单节点多用户隔离）以及精确到秒的时间戳防重放窗口，使协议本身的密码学安全强度与现代传输层加密看齐。
4. **全时代客户端生态覆盖最广**：从早期路由器固件、停更的老软件到 2026 年最新的 **Mihomo**、**sing-box** 与 **Xray** 工具链，Shadowsocks 是唯一实现跨代际通用解析的代理协议，极大降低了消费者在多设备协同时的配置门槛。

下面的全景拓扑图对比了 Shadowsocks 在「公网直连」与「国内 BGP 加 IEPL/IPLC 专线隧道」两种截然不同的网络位置中如何承载数据流。

<DataVisualCharts mode="topology" />

---

## 二、密码学演进史：从传统流加密、AEAD 到 SS-2022 防重放架构

Shadowsocks 之所以能穿越十余年周期仍在核心基础设施中服役，全靠其底层加密规范经历过三次彻底的自我革命。理解这三代加密协议的字节布局与安全机制，也是辨别一家机场运维是否专业的重要试金石。

### 2.1 第一代流加密（已彻底淘汰）：为什么 `rc4-md5` 与 `aes-256-cfb` 绝不能再用

早期 Shadowsocks（2012 年至 2016 年）大量采用流加密算法，如 `rc4-md5`、`aes-256-cfb`、`chacha20`（非认证版本）。这一代协议的报文结构非常简单：首部发送一个 16 字节初始化向量 IV，后面全部采用流式异或加密目标地址与业务明文。然而，它在现代安全审计中存在致命缺陷：**只管加密，不管完整性认证**。

由于协议报文里完全没有消息认证码（MAC），主动探测攻击者只要截获一段合法密文、故意翻转其中几个比特再重放给服务器，就能观察服务端解密后是否把垃圾数据发往特定端口或直接报错关闭连接，从而在几秒内通过选择密文攻击精准识别出 Shadowsocks 服务器，甚至在极端条件下推断并还原部分明文载荷位置。此外，在长连接下流密码若不具备严谨防重放校验，极易暴露重放指纹特征。如今所有正规现代内核（包括 Mihomo、sing-box 与新版 Xray）均已彻底废弃或默认禁止使用无认证的旧式流加密，如果你在过时教程或未知来源订阅里看到 `rc4-md5` 或 `-cfb` 字样，应该立即停止使用。

### 2.2 第二代 AEAD 认证加密：目前专线订阅的最广泛基本盘

2017 年之后，Shadowsocks 全面转向 **AEAD 认证加密规范** ，也就是带关联数据的认证加密，三大标准套件至今仍是机场订阅里的常见主力：
- **`aes-128-gcm`**：采用 128 位密钥的 AES-GCM 算法，在消费级跨国传输场景下密码学安全余量已极其充足，同时少两轮轮变换，加解密吞吐速度最快；
- **`aes-256-gcm`**：256 位密钥版本，硬件加速环境下与 128 位性能非常接近，常用于对密钥长度有合规偏好或高安全要求的服务端；
- **`chacha20-ietf-poly1305`**：专为缺乏 AES 硬件加速指令集的老旧嵌入式 ARM 或 MIPS 路由器芯片优化，在纯软件运算环境下远快于 AES 算法。

AEAD 的帧封装结构相比第一代严密得多，每一个业务块都被独立验证：

```text
+------+-------------------------+-----+----------------------+-----+
| Salt | Encrypted Payload Len   | Tag |  Encrypted Payload   | Tag |
+------+-------------------------+-----+----------------------+-----+
| 16/32|        2 bytes          | 16B |     Variable (<=16KB)| 16B |
+------+-------------------------+-----+----------------------+-----+
```

每次建立新 TCP 连接时，客户端首先生成一个 16 字节（对应 128 位算法）或 32 字节（对应 256 位算法）的密码学随机盐值 `Salt`，随后利用 `HKDF-SHA1` 算法将预共享密码派生出的主密钥与随机盐值混合，生成仅用于本条连接的独立会话子密钥。接着将每个业务数据块拆分为「2 字节加密长度字段（附带 16 字节认证标签）加上加密载荷主体（同样附带 16 字节认证标签）」。只要密文在传输途中被篡改哪怕 1 个比特，接收端计算认证标签失败就会立刻静默丢弃或中断会话，彻底终结了针对密文篡改的选择密文攻击。

### 2.3 第三代 SS-2022：BLAKE3、PSK 隔离与时间戳防重放保护

尽管 AEAD 解决了密文篡改问题，但安全研究者很快指出了传统 AEAD 的三个深层工程隐患：
1. **重放攻击盲区**：如果探测者原封不动地把截获的某个历史合法请求首包（包含 Salt 与有效密文）再次重放给服务端，早期缺乏全局重放过滤或依赖有限长度布隆过滤器的服务端有可能重复受理或露出与普通服务不同的响应时间特征，进而被精准指纹定位。
2. **自定义口令熵值不足与单密码多用户瓶颈**：用户自己设置的普通字符串经过简单的 EVP 派生后抗字典穷举能力有限；更麻烦的是传统 SS 单个端口往往只能配一个主密码，机场面板想要为成千上万名用户独立统计流量与控制并发，只能为每位用户分配一个独立端口，管理极其笨重。
3. **UDP 每包派生密钥的算力浪费**：传统 SS AEAD 转发 UDP 时，每个独立 UDP 数据报都要完整跑一遍 `HKDF-SHA1` 密钥派生，在游戏联机、Discord 语音和 HTTP/3 高频小包场景下浪费大量服务器 CPU 周期。

**Shadowsocks 2022 规范** ，简称 SS-2022，由 `sing-box` 作者主导标准化，针对上述痛点完成了五项彻底的现代化重构：

| 核心机制 | 传统 SS AEAD 规范 | Shadowsocks 2022 规范 | 工程安全与性能收益 |
|---|---|---|---|
| 密码与密钥格式 | 任意字符串口令，经 EVP 与 HKDF-SHA1 派生 | **强制 Base64 编码的 16 字节或 32 字节高熵 PSK** | 彻底消除弱口令字典爆破隐患，可直接切入高速派生 |
| 密钥派生哈希算法 | 传统 HKDF-SHA1 | **BLAKE3 现代高速哈希** | 单核与 SIMD 并行指令集下密钥派生吞吐大幅领先 SHA1 |
| 多用户同端口复用 | 不原生支持，传统多需一人一端口 | **原生支持 `iPSK:uPSK` 双段隔离密钥** | 单一端口即可同时服务数万名用户并精准独立计费 |
| 防重放与时间校验 | 依赖服务端各自实现 Salt 缓存，无统一时间窗 | **首包嵌入 8 字节时间戳与 Salt 缓存**，允许正负 30 秒误差窗口 | 超过 30 秒的重放探测包会被直接拒绝，抗重放能力拉满 |
| UDP 独立加密结构 | 每包重新用 HKDF 派生子密钥，CPU 消耗大 | **AES-ECB 单块头加密会话标识加 AEAD 载荷**，ChaCha 版用 XChaCha20-Poly1305 | 大幅降低高并发 UDP 语音与游戏转发的服务端 CPU 占用 |
| 协议头首包填充 | 无强制填充规范，首包长度易暴露特征 | **支持显式随机 Padding 填充字段**，TCP 首包可填充至 900 字节内随机长度 | 掩盖典型网页握手首包发送大小的统计学特征 |

在 `iPSK:uPSK` 架构中，机场服务端只需在后端配置文件填入服务端的身份密钥与所有合法用户的独立 `uPSK` 列表；客户端导入节点时，配置文件里的密码字段是由服务端标识密钥和个人密钥用冒号拼接而成的完整字符串。客户端连接时先用服务端身份密钥派生外层校验头部，再无缝切换到个人密钥完成内部会话校验。这样既避免了传统一人一端口导致的端口资源枯竭，又省去了动态分发证书的繁琐开销。

需要特别提醒消费者的是：就像 [VLESS](/wiki/vless/) 一样，**SS-2022 强制要求客户端与服务器之间的系统时间误差不得超过 30 秒**。如果你的电脑刚从双系统重启过来时钟偏移了一小时，哪怕节点本身运行健康、机场面板流量充足，SS-2022 也会因为首包时间戳超出允许窗口而被服务端直接拒收。

---

## 三、深度实证：为什么 2026 年 8 月实测截图中 IEPL/IPLC 专线依然偏爱 Shadowsocks？

口说无凭，让我们把视角拉回本站真实归档的 `data/evidence.json`（共 24 份原始实测截图）。这些由 **MAI-TEST-BOT 2.0.0-dev** 与 **MiaoKo 主端 4.3.3** 分别在 `2026-08-11` 与 `2026-08-19` 现场采集的截图，为我们揭示了商业机场底层架构最真实的工程偏好。

### 3.1 24 份实测截图的协议分布铁证与 17 份样本明细

把 `data/evidence.json` 的全部 24 条记录按测速界面显示的协议分类统计，结果非常清晰：
- 显示 `Shadowsocks` 的实测记录共 17 份（占全库 24 份的 70.8%）：
  - 2026 年 8 月 11 日珠海联通 `5Gbps / 32 线程` 批次中的 **14 家品牌**：[SOGO云](/brands/sogoyun/)（`EV-001`）、[U1S1](/brands/u1s1/)（`EV-002`）、[二猫云](/brands/ermaoyun/)（`EV-003`）、[飞猫云](/brands/flycat/)（`EV-004`）、[光年梯](/brands/guangnianti/)（`EV-005`）、[光速云](/brands/guangsuyun/)（`EV-006`）、[极连云](/brands/jilianyun/)（`EV-007`）、[可信云](/brands/kexinyun/)（`EV-008`）、[灵猫网络](/brands/civetnet/)（`EV-010`）、[全球云](/brands/globalcloud/)（`EV-011`）、[速界](/brands/speedworld/)（`EV-012`）、[唯兔云](/brands/weitu/)（`EV-013`）、[星岛梦](/brands/xingdaomeng/)（`EV-014`）、[一翻云](/brands/yifanyun/)（`EV-015`）。
  - 2026 年 8 月 19 日 **光速云 62 节点三网实测批次**：长沙电信 `2Gbps · 6 线程`（`EV-020`）、广西移动 `2Gbps · 6 线程`（`EV-021`）、河北联通 `2Gbps · 6 线程`（`EV-022`）。
- **显示 `VLESS` 或 `AnyTLS` 的实测记录共 7 份**：[快狸](/brands/kuaili/)（`EV-009`）、[宇宙云](/brands/yuzoucloud/)（`EV-016`）、[微风网络](/brands/breezenet/)（`EV-017`）、[无忧链接](/brands/worryfree/)（`EV-018` 与 `EV-019`）以及光速云 70 节点 VLESS / AnyTLS 专线批次（`EV-023`、`EV-024`）。

如果进一步交叉核对 `data/brands.json` 的品牌档案与专线分布，会发现一个极其关键的规律：上述 8 月 11 日批次中呈现 `Shadowsocks` 的 14 家品牌，绝大多数明确标注采用 **IEPL 或 IPLC 专线**。虽然其中部分品牌（如光速云、二猫云、极连云、SOGO云、可信云、速界、光年梯）在介绍页面同时列出了 `VLESS`，[唯兔云](/brands/weitu/) 列出了 `Trojan`，[全球云](/brands/globalcloud/) 列出了 `Trojan` 与 `Shadowsocks`，[一翻云](/brands/yifanyun/) 列出了三协议并行，但当测试机器人拉取标准 Clash 专线订阅进行全量节点批测时，高达 14 家在 8 月 11 日批次以及光速云 62 节点三网实测中呈现的主力传输通道均是 **Shadowsocks**。

### 3.2 专线机场为什么死磕「国内入口 + IEPL/IPLC + Shadowsocks」这套组合？

站在机场系统架构师与专线运维工程师的角度，这套经典组合背后有四笔绕不开的工程硬账：

1. **零额外握手 RTT，把专线物理低延迟优势吃干榨净**：假设你人在广州或长沙，连接香港 IEPL 专线（如光速云 `EV-021` 广西移动实测香港 `TLS RTT` 低至 `22–32ms`）。如果每打开一个网页里的新域名都要走一遍额外的代理外层 TLS 握手，至少多耗费 `1` 到 `2` 个往返延迟；而 Shadowsocks 客户端与中转端建立连接后，把目标地址与首包业务数据打包在同一趟加密帧里直接送出（0-RTT），**首包响应比额外加挂代理握手层更加干脆**。
2. **彻底避免专线套娃 TLS 的 MTU 分片与算力损耗**：我们在 [IEPL 与 IPLC 国际专线百科](/wiki/iepl-vs-iplc/) 中拆解过，IEPL 本质上是二层以太网与 MPLS 标签封装通道，本身已经有外层封装字节开销。国内机场中转机往往需要同时并发处理成千上万名用户的数十 Gbps 吞吐，相比在入口端和落地端为每条连接做繁重的非对称证书握手计算（RSA/ECDSA 签名校验与 TLS 会话内存状态维持），纯对称加密的 **Shadowsocks AEAD 与 SS-2022 能够把单台高并发中转服务器的 CPU 负载压低数倍**，同时省下数百字节的 TLS 握手与证书链载荷，让宝贵的专线字节额度全部装进真实业务数据。
3. **最大限度降低老客户端与杂牌终端的客服工单**：大量非技术背景的消费者电脑里还装着用了三年的老版桌面软件、路由器里还是旧固件插件、或者苹果手机上装了多款不同客户端。只要下发标准 Shadowsocks AEAD 订阅，几乎不存在 `Unknown proxy type` 的兼容灾难，大幅降低了机场客服的售后排错成本。
4. **为什么又同时存在 VLESS 与 AnyTLS 订阅**？正如光速云在 `2026-08-19` 同日同时测试了 62 节点 `Shadowsocks`（`EV-020`–`EV-022`）与 70 节点 `VLESS / AnyTLS`（`EV-023`–`EV-024`）所展示的那样：当服务商需要接入部分直连补充节点、新架构面板，或者需要利用 VLESS、AnyTLS 的包长填充与流控能力应对特定地区运营商（例如某些省网电信在高峰期对高熵未知长连接的 QoS 识别）时，现代机场就会维护双协议栈供不同客户端按需拉取。

### 3.3 从 17 份 2026 年 8 月实测截图看三网运营商在 Shadowsocks 专线上的表现分化

很多消费者担心一个现实问题：既然这些专线节点走的是同一套 Shadowsocks 协议，为什么有人测出来延迟 22ms、下载 50 MB/s，而另外一些人却感觉速度只有人家一半？把 2026 年 8 月 19 日光速云同日同套 62 节点 Shadowsocks 订阅在电信、联通、移动三大宽带环境下的实测截图（`EV-020`、`EV-021`、`EV-022`）放在一起横向拆解，答案就非常直观了：

1. **南方电信与移动接入华南专线入口的物理红利**：在 `EV-020`（长沙电信 `2Gbps · 6 线程`）中，日本、新加坡与香港主力节点均速集中落在 `35–49 MB/s`（约 `280–392 Mbps`）；在 `EV-021`（广西移动 `2Gbps · 6 线程`）中，主力节点均速落在 `37–53 MB/s`（约 `296–424 Mbps`），且香港节点 TLS RTT 低至 `22–32ms`。这并非移动宽带平时比电信神勇，而是因为华南地区的移动与电信流量进入广州、深圳或厦门等沿海 BGP 入口时物理光程极短，进入 IEPL 专线之后全程不再绕道公网国际交换机。
2. **北方联通跨省传输带来的延迟与吞吐客观折损**：在同日同一分钟采集的 `EV-022`（河北联通 `2Gbps · 6 线程`）中，主力节点均速处于 `25–41 MB/s`（约 `200–328 Mbps`）区间，虽然依旧足以满足 4K 视频播放与开发办公，但整体比华南测试点低了一档。这是因为北方数据包在进入华南专线入口之前，要先经过约两千公里的国内骨干路由南下，在较高往返时延下对单条并发流的窗口填充速率产生了天然影响。
3. **异常节点如实留存揭示的运维真相**：同样值得注意的是，在 `EV-021` 广西移动 62 节点全量检测中，德国 01 节点当次跑出了仅 `43.08KB/s` 的低速异常并被完整保留在截图里；而在 8 月 11 日的 `EV-001`–`EV-015` 批次 `5Gbps / 32 线程` 实测中，多家采用 Shadowsocks 的品牌也都同时存在高速香港节点与个别偏远地区节点超时或低速并存的现象。这充分说明，Shadowsocks 协议本身不是限速瓶颈，真正决定每个节点能不能跑满的，永远是前端入口的跨网互联质量、后端专线冗余度以及单台落地机的实时负载健康度。

### 3.4 传统 AEAD、SS-2022 与历史混淆插件的排雷指南

在翻阅老旧社区博客或者对接历史遗留机场订阅时，部分用户还会碰到节点配置里写着 `plugin: obfs`（simple-obfs）或 `plugin: v2ray-plugin` 的 Shadowsocks 节点。从 2026 年的现代工程视角来看，关于插件与加密套件必须明确以下三条排雷边界：
- **simple-obfs 插件已过时且具备安全风险**：早年为了给直连 SS 套上一层 HTTP 或 TLS 假包头而推出的 `obfs-local`，因为并不做真正的密码学 TLS 校验，其固定特征报文早已在多年前被彻底识别，而且容易在新版客户端引发插件进程启动失败。今天如果在正经机场订阅里仍看到依靠 `simple-obfs` 在公网硬撑直连的节点，应将其视作老旧遗留配置；而在 IEPL/IPLC 专线内，根本不需要这种画蛇添足的虚假插件。
- **v2ray-plugin 仅适合特定 CDN 救援场景**：如果某台海外直连服务器的 IP 遭到阻断，站长把 SS 流量套进 WebSocket 并经由 Cloudflare CDN 中转，确实可以临时恢复连通，但代价是套用了双层加密、延迟暴增且高并发下不稳定，远不如直接部署原生单层加密的 [VLESS 协议](/wiki/vless/) 或标准 [Trojan](/wiki/trojan/) 简洁高效。
- **切勿在客户端覆写里乱改服务端约定的加密方式**：有的新手听说 `2022-blake3-aes-128-gcm` 比 `aes-128-gcm` 更安全，便手动去覆写文件里把机场下发的加密方式字面修改成 SS-2022。请记住，服务端与客户端必须使用完全一模一样的算法名称与密码格式，任何单方面擅自改动加密套件字段都会导致服务端无法解密首包并立即断开连接。

---

## 四、威胁模型红线：公网直连与内网专线下的本质安全边界

理解 Shadowsocks 最大的认知陷阱，就是把**协议放在专线里跑的表现**，误以为是**协议放在公网上裸奔的能力**。这两种环境对应完全不同的威胁模型，混为一谈极易在自建或买错直连机场时踩坑。

```text
[模型 A: 公网直连裸跑 Shadowsocks] —— 高危/易阻断
本地设备 ──(公网国际出口: 暴露随机高熵字节流与首包长度规律, 无 HTTPS 外衣)──> 境外 VPS
结果: 极易在晚高峰或敏感期遭流量统计模型识别, 触发端口封锁或 IP 阻断。

[模型 B: 国内中转 + IEPL/IPLC 专线内跑 Shadowsocks] —— 行业成熟稳态
本地设备 ──(国内城域网/BGP接入或外层合规转发)──> 国内边界机房 ──(IEPL/IPLC私有二层管道)──> 境外落地机房
结果: 跨境物理边界不进入公网路由与公网探测节点, 内部 SS 仅需承担轻量加密与极速转发职责。
```

把这条红线落到具体的消费与自建决策上，可以总结为三条不可逾越的原则：
- 如果你购买的是标注 IEPL、IPLC 或企业级内网专线的成熟机场（如光速云、星岛梦、全球云、唯兔云、二猫云等）：订阅里看到 `Shadowsocks` 节点完全不需要担心协议过时，恰恰相反，这说明服务商把服务器算力留给了低延迟与高并发转发，且内网专线本身就隔离了公网探测风险。
- **如果你打算自己购买海外 VPS 自建直连节点**：绝对不要在 `443` 或高位端口上裸跑传统 Shadowsocks！即便换用 SS-2022 并开启了随机首包填充，在长期纯公网直连环境下，缺乏合法域名证书和正常应用层协议外衣的纯对称加密流依然比 `VLESS + REALITY` 或标准 [Trojan](/wiki/trojan/) 更容易被熵值与连接行为模型标记。公网直连自建请优先选择 `VLESS + REALITY`、Trojan（配合有效域名证书与 Web 回落）或基于 QUIC 的 [Hysteria 2](/wiki/hysteria2/)。
- **如果购买的是便宜公网直连小机场且订阅全是裸 Shadowsocks**：要对它的长期抗封锁稳定性保持合理预期，频繁换端口或断联属于该威胁模型下的大概率事件，切勿一次性充值年付或长期大额套餐（参考 [长期套餐风险评估](/risks/long-term-plan-risk/)）。

---

## 五、UDP 转发、FullCone NAT 与 Mihomo / sing-box YAML 配置指南

在 2026 年的网络使用场景里，Shadowsocks 早已不只是用来转发网页 TCP 请求。浏览器的 HTTP/3（QUIC）、**Discord 语音**、**Zoom 会议** 以及主机和 PC 联机游戏，全部高度依赖 **Shadowsocks UDP 中继能力**。

### 5.1 看懂测速截图里的 UDP NAT 类型：`FullCone` 意味着什么？

在 `EV-018`（无忧链接）与 `EV-024`（光速云）的 `MiaoKo` 测试记录里，专门有一列标注节点的 UDP NAT 类型（绝大多数健康节点显示为 `FullCone`）。在代理工程中，NAT 类型直接决定实时 UDP 通信体验：
- **`FullCone` 全锥型 NAT**：客户端通过代理节点向外部发送一次 UDP 包后，节点打开的公网映射端口允许外部任意其他服务器主动向该端口回包。这对 STUN 与 P2P 语音、联机游戏大厅匹配以及 QUIC 多路连接是最理想的状态，能帮助游戏机获得更佳的 NAT 等级。
- **`RestrictedCone` 与 `Symmetric` 受限或对称 NAT**：部分机场为了防滥用或由于多层 NAT 转发限制，收紧了 UDP 映射规则，容易导致联机游戏提示 NAT 类型严格、语音房断续或需要额外走中继服务器。
- **`Unknown` 与不支持 UDP**：往往是因为节点配置遗漏了 `udp: true`，或者国内中转机房防火墙直接禁掉了 UDP 转发。此时不仅游戏联机受阻，而且当你在客户端开启 TUN 模式且电脑浏览器请求 HTTP/3 协议时，如果不支持 UDP 转发会导致浏览器先等待 UDP 超时再降级回 TCP，拖慢网页首开感官。

### 5.2 标准 Shadowsocks 与 SS-2022 Mihomo YAML 语法对比

```yaml
proxies:
  # 形态一：专线机场最常见的经典 AEAD Shadowsocks 节点
  - name: "HK-IEPL-SS-01"
    type: ss
    server: cn-gz-bgp.example.com
    port: 20443
    cipher: aes-128-gcm               # 现代带 AES-NI 芯片最优选；无硬件加速老路由可选 chacha20-ietf-poly1305
    password: "StrongPasswordHere"
    udp: true                         # 务必开启，确保语音、游戏与 HTTP/3 UDP 流量可转发
    udp-over-tcp: false               # 专线环境保持 false，避免引入 TCP 队头阻塞

  # 形态二：新一代 Shadowsocks 2022（SS-2022）节点
  - name: "SG-SS2022-01"
    type: ss
    server: sg.example.com
    port: 30443
    cipher: 2022-blake3-aes-128-gcm   # 若使用 256 版本，密钥必须对应 32 字节 Base64
    password: "uPSKBase64String16Bytes=="  # 单用户密钥或 iPSK:uPSK 拼接格式
    udp: true
    udp-over-tcp: false
```

如果导入至 `sing-box` 系列客户端（[Karing](/clients/karing/)、[Hiddify](/clients/hiddify/)、[SFA](/clients/sing-box-android/)、[SFI](/clients/sing-box-ios/)），对应的标准 JSON 写法如下：

```json
{
  "type": "shadowsocks",
  "tag": "SG-SS2022-01",
  "server": "sg.example.com",
  "server_port": 30443,
  "method": "2022-blake3-aes-128-gcm",
  "password": "uPSKBase64String16Bytes==",
  "network": "tcp",
  "udp_over_tcp": false
}
```

### 5.3 28 款客户端对标准 SS 与 SS-2022 的兼容分化提示

对照 `data/clients.json` 档案，必须区分「经典 SS AEAD」与「SS-2022」两代支持度，避免把新协议塞进老客户端导致解析失败：

| 平台类别 | 站内客户端档案链接 | 经典 SS AEAD 支持度 | SS-2022 支持与核对要点 |
|---|---|---|---|
| 桌面主流 Mihomo 系 | [Clash Verge Rev](/clients/clash-verge-rev/) · [FlClash](/clients/flclash/) · [Clash Mi](/clients/clash-mi/) · [Clash Party](/clients/clash-party/) · [Clash Nyanpasu](/clients/clash-nyanpasu/) | **100% 原生支持** | **支持**：只要底层为较新版 Mihomo 内核即原生支持，停更的旧版 Clash for Windows 彻底不支持 SS-2022 |
| 桌面多核心与原生 sing-box | [v2rayN](/clients/v2rayn/) · [v2rayA](/clients/v2raya/) · [sing-box for Desktop](/clients/sing-box-desktop/) · [Karing](/clients/karing/) · [Hiddify](/clients/hiddify/) | **100% 原生支持** | **完整原生支持**：`sing-box` 系本身即为 SS-2022 规范标准制定生态；v2rayN 建议采用 Xray 或 sing-box 核心 |
| Android 移动端 | [v2rayNG](/clients/v2rayng/) · [SFA](/clients/sing-box-android/) · [CMFA](/clients/clash-meta-for-android/) | **100% 原生支持** | **支持**：SFA 与新版 v2rayNG 及 CMFA 均支持；注意远离已归档且曾有风险警告的 [NekoBox](/clients/nekobox-android/) |
| iOS / iPadOS 与 macOS 苹果生态 | [Shadowrocket](/clients/shadowrocket/) · [Stash](/clients/stash/) · [Quantumult X](/clients/quantumult-x/) · [Surge iOS](/clients/surge-ios/) · [Surge Mac](/clients/surge-mac/) · [SFI](/clients/sing-box-ios/) · [SFM](/clients/sing-box-macos/) · [Streisand](/clients/streisand/) · [Potatso](/clients/potatso/) · [OneClick](/clients/oneclick/) | **100% 支持** | **分化核对**：SFI、SFM 与 Potatso 原生支持；Shadowrocket、Stash 与新版 Surge 依对应发行版本陆续支持，Quantumult X 及部分早期商店版须购前或更新前核对商店更新日志 |
| OpenWrt 路由器端 | [OpenClash](/clients/openclash/) · [Nikki](/clients/nikki/) · [PassWall2](/clients/passwall2/) · [HomeProxy](/clients/homeproxy/) | **100% 原生支持** | **完整原生支持**：四大现代路由器插件均已全面支持 SS-2022，老旧路由器注意关注内存与 AES 硬件加速能力 |

### 5.4 硬件加密芯片匹配与消费者排错五条清单

1. **老路由器跑不动高速专线？先看芯片有没有 AES 加速**：在家里部署 [OpenClash](/clients/openclash/) 或 [Nikki](/clients/nikki/) 软路由时，x86_64 软路由与主流 ARMv8（如 MT7981、MT7986、IPQ6000 等带 Crypto 硬件引擎的型号）处理器跑 `aes-128-gcm` 或 `2022-blake3-aes-128-gcm` 几乎零压力，单核就能跑到 1Gbps 以上；如果用的是十年前完全没有 AES 硬件加速指令的老旧 MIPS 或低端 ARMv7 路由器，发现跑满百兆宽带时 CPU 飙到 100% 导致网页卡顿，可优先选用机场提供的 `chacha20-ietf-poly1305` 节点（若有提供），或直接升级路由器硬件。
2. **遇上 SS-2022 全红，第一反应先对表**：记住正负 30 秒的时间铁律，比 VLESS REALITY 的 90 秒窗口还要严格！只要本地电脑、手机或 OpenWrt 路由器系统时间与 UTC 标准时间差了半分钟以上，服务端防重放网关就会把你当成重放攻击者直接静默丢包。开启系统自动 NTP 校时往往一秒解决。
3. SS-2022 提示无效密钥长度（Invalid PSK length）：检查配置文件中的 `password` 是否多复制了空格、或者机场面板为 `2022-blake3-aes-256-gcm`（需要 32 字节 Base64 密钥）错配了 16 字节长度的密钥；同时注意 Base64 末尾的等号 `=` 在部分订阅转换工具中如果未做 URL 转义，可能会被截断导致长度校验失败，遇到此类情况直接导入原始原生 YAML 或 JSON 即可恢复（参阅 [订阅转换安全指南](/clash/subconverter-safety/)）。
4. **校园网或公司网连接 SS 节点时网页慢、语音断？检查 UDP 阻断**：若测试发现 TCP 网页能开但游戏、Discord 语音和浏览器 QUIC 全挂，可在客户端内临时为对应节点测试开启 `udp-over-tcp: true`（仅作为应急手段，或搭配浏览器关闭 QUIC 验证），或联系管理员确认是否封锁了外部高位 UDP 端口。
5. **选购时不要唯协议论**：像 [光速云](/brands/guangsuyun/) 这样在 `2026-08-19` 同时留下 `Shadowsocks` 62 节点三网实测（`EV-020`–`EV-022`）与 `VLESS / AnyTLS` 70 节点实测（`EV-023`–`EV-024`）的成熟品牌，以及 [一翻云](/brands/yifanyun/)、[全球云](/brands/globalcloud/) 等兼顾多协议与专线的品牌，已经用客观数据证明：只要底层专线冗余充足、倍率透明、三网接入均衡，专线里的 Shadowsocks 依然能跑出不逊于任何新协议的顶级吞吐与超低延迟。更多测速与排错参考，可继续查阅 [2026-08-11 实测证据合集](/evidence/speedtest-2026-08-11/) 与 [降速排查手册](/help/slow-speed-diagnosis/)。
