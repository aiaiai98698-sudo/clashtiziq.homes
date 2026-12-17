---
title: "VLESS 协议原理、REALITY 特点与 Clash / Mihomo 适配指南"
h1: "VLESS 协议原理、REALITY 特点与 Clash / Mihomo 适配指南"
breadcrumbTitle: "VLESS 协议原理、REALITY 特点与 Clash / Mihomo 适配指南"
description: "深度解析 VLESS 无状态轻量代理协议架构，拆解 VLESS+TLS、VLESS+XTLS-Vision 与 VLESS+REALITY 的核心演进，说明原版 Clash 为什么无法解析 VLESS，对比 VMess/Trojan/Shadowsocks/Hysteria 2/AnyTLS 迁移细节，并对照 28 款客户端与 34 家机场档案提供可复制 Mihomo YAML 语法及系统时钟偏差 TLS 排错方案。"
category: "网络技术百科"
evidenceBadge: "核心协议词条 · 22/34 品牌采用"
sourceNote: "protocols.json + clients.json (28 款) + brands.json (34 家) + EV-009/016/017/018/023/024"
schemaType: "TechArticle"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "VLESS 协议和早期的 VMess 到底有什么本质区别？"
    a: "VMess 协议自带复杂的内置对称加密、动态时间验证与较重的协议头开销，当外层再套上一层 TLS 时会产生「双重加密」的性能浪费且容易暴露特定数据包长度特征。VLESS 彻底剥离了内置加密，改为无状态轻量指令头并完全依赖外层 TLS 或 REALITY 保障传输安全，大幅降低了客户端与服务器的 CPU 开销并消除了冗余加密延迟。"
  - q: "为什么手机和电脑上的老版 Clash（如 Clash for Windows 或 ClashX）无法导入 VLESS 订阅？"
    a: "原版 Clash 核心（Dreamacro/clash 及早期闭源 Premium）在 2023 年 11 月归档停更前从未正式合入 VLESS 解析器。当你用老版 Clash 导入 2025–2026 年主流机场的 VLESS 订阅时，程序会直接报错提示 Unknown proxy type vless 或静默丢弃所有 VLESS 节点。必须升级为基于 Mihomo（原 Clash Meta）、sing-box 或 Xray 内核的现代客户端。"
  - q: "VLESS + TLS、VLESS + XTLS-Vision 和 VLESS + REALITY 三种组合有什么区别？"
    a: "VLESS + TLS 是基础架构，需服务器拥有域名与受信任的 TLS 证书，在直连公网时容易被识别出「TLS 内嵌 TLS」的握手与数据包分片特征；XTLS-Vision 通过外层流控与包长混淆消除了 TLS-in-TLS 指纹并提升转发效率；REALITY 则进一步省去了服务端域名与自有证书，直接向真实高信誉目标网站借用正常 TLS 握手特征，使主动探测极难识别代理服务。"
  - q: "在本站收录的 34 家机场品牌和 24 份实测证据中，VLESS 的普及度有多高？"
    a: "非常高。在 34 家机场品牌档案中，共有 22 家明确标注支持 VLESS（涵盖光速云、微风网络、极连云、速界、光年梯、快狸、宇宙云、一翻云、SOGO云、可信云、闪跃等）。同时在 24 份原始实测截图中，快狸（EV-009）、宇宙云（EV-016）、微风网络（EV-017）、无忧链接（EV-018/019）以及光速云 70 节点批次（EV-023/024）均以 VLESS 作为主力测试协议。"
  - q: "光速云 EV-024 单线程跑出 424 MB/s 的 VLESS 速度，是不是说明 VLESS 天生比 Shadowsocks 快？"
    a: "不能这样直接画等号。EV-024 测出 375–424 MB/s 是在珠海联通 9Gbps 万兆数据中心单线程下测得的，而同日 Shadowsocks 批次（EV-020–022）用的是 2Gbps 接入后端并叠加了多项解锁并发探测，两端测试带宽上限与任务负载完全不同。VLESS 的真正优势在于省去双重加密后对移动设备功耗、高并发连接以及外层抗探测能力的综合平衡。"
  - q: "目前哪些主流客户端确定支持 VLESS、XTLS-Vision 与 REALITY？"
    a: "依据 clients.json 档案，桌面端首选 Mihomo 系的 Clash Verge Rev、FlClash、Clash Mi、Clash Party 以及多核心的 v2rayN、Hiddify、Karing；Android 端可用 v2rayNG、FlClash、Clash Meta for Android、Hiddify、Karing 与官方 SFA；iOS 端可用 Shadowrocket、Stash（需按新版核对字段）、SFI（sing-box）与 Streisand；OpenWrt 路由器可用 OpenClash、Nikki、PassWall2 与 HomeProxy。"
  - q: "为什么导入格式完全正确的 VLESS + TLS / REALITY 节点后，依然无法连接且日志提示 tls handshake 或验证失败？"
    a: "排在第一位的高频隐藏元凶是「本地设备系统时钟偏差」。无论是基于标准 TLS 证书有效期校对，还是 REALITY 与内层会话时间同步，只要电脑或手机的系统时间与世界标准时间（UTC）误差超过 90 秒（常见于 Windows 双系统切换后时钟错乱或长期未联网虚拟机），TLS 握手和协议校验就会直接失败，校准系统自动 NTP 时间即可恢复。"
  - q: "在 Mihomo YAML 节点配置里，client-fingerprint、flow 和 short-id 分别应该怎么填？"
    a: "client-fingerprint 建议设为 chrome 或 ios 等主流浏览器 uTLS 指纹，避免暴露标准 Go TLS 库特征；使用 VLESS + XTLS-Vision 或 REALITY 时，flow 必须严格填写 xtls-rprx-vision，且严禁与 mux 多路复用同时启用；reality-opts 下的 public-key 与 short-id 必须与服务端完全一致，且 short-id 为十六进制字符串，建议在 YAML 中用双引号包裹防止被误解析成数值。"
  - q: "在配置 VLESS 节点时，开启 skip-cert-verify: true 安全吗？"
    a: "仅建议在临时排错时对照验证，不建议长期开启。跳过证书验证会关闭客户端对服务器 TLS 证书链与域名的合法性核验，使连接在理论上暴露于中间人劫持风险之下。正规部署的 VLESS + TLS 节点应当拥有合法有效的证书与匹配的 servername（SNI），而 VLESS + REALITY 本身通过公钥验证身份，无需也不应依赖 skip-cert-verify 绕过校验。"
relatedLinks:
  - label: "返回网络技术百科中心"
    href: "/wiki/"
  - label: "Clash 内核演进与 Mihomo 全史"
    href: "/clash/mihomo-core/"
  - label: "Trojan 协议技术解析"
    href: "/wiki/trojan/"
  - label: "Shadowsocks 在专线中的作用"
    href: "/wiki/shadowsocks/"
  - label: "Hysteria 2 协议原理与局限"
    href: "/wiki/hysteria2/"
  - label: "Clash Verge Rev 官方客户端档案"
    href: "/clients/clash-verge-rev/"
  - label: "v2rayN 多核心客户端档案"
    href: "/clients/v2rayn/"
  - label: "订阅导入与客户端格式排错"
    href: "/help/client-format-error/"
---

# VLESS 协议原理、REALITY 特点与 Clash / Mihomo 适配指南

## 一、Answer-First 核心结论：为什么 VLESS 成为现代代理生态的事实标准

在 2020 年代初期，代理协议还由 Shadowsocks 与 VMess 主导；到了 2026 年，只要打开主流开源代理内核或者机场订阅配置，**VLESS** 已经成为出场率最高的现代传输协议。在本站归档的 **34 家机场品牌** 中，多达 **22 家** 明确标注支持 VLESS；在 **24 份原始实测截图** 中，快狸（`EV-009`）、宇宙云（`EV-016`）、微风网络（`EV-017`）、无忧链接（`EV-018`、`EV-019`）以及光速云 70 节点批次（`EV-023`、`EV-024`）均跑在 VLESS 协议之上。

理解 VLESS 为何能在短短几年内取代老一代 VMess、并把原版 Clash 甩在身后的关键，在于以下四个核心工程事实：

1. **无状态极简协议头，彻底消除双重加密**：早期 VMess 协议内置了一套相对繁重的对称加密与基于时间戳的动态认证机制，可是在实际部署中为了对抗深度包检测，外层又往往套了一层标准 TLS。这就导致每个数据包都要加密两次、解密两次，既浪费手机与路由器的 CPU 电量，又增加了高并发下的微秒级排队延迟。VLESS 果断放弃内置加密，仅保留一个极简、无状态的指令头（传递 UUID 鉴权、目标地址与端口），把全部数据加密与完整性校验职责完全交给外层 **TLS** 或 **REALITY**。
2. **XTLS-Vision 与 REALITY 补齐了抗主动探测短板**：过去纯 TLS 代理容易遭遇「TLS 套娃」包长特征识别以及域名证书被主动探针查验的问题；Xray 生态围绕 VLESS 推出的 **XTLS-Vision** 流控与 **REALITY** 无自有域名和无自有证书伪装方案，使公网直连抗阻断能力实现跃升。
3. **老版 Clash 彻底无法解析 VLESS**：Dreamacro 维护的原版 Clash（及停更的 Clash for Windows 0.20.x、ClashX）从未内置 VLESS 解析器。拿老软件去导入如今的 VLESS 订阅，必然会遭遇报错或节点消失；你必须使用基于 **Mihomo（Clash Meta）**、**sing-box** 或 **Xray-core** 的现代客户端。
4. **本地系统时钟精度对传输握手极其敏感**：除了内核代差外，工程支持中最常见的隐形杀手是设备时间偏差——只要系统时钟偏离 UTC 标准时间超过几十秒，大量 VLESS 节点就会集体 TLS 握手失败。

下面这张全景架构图展示了 VLESS 数据包如何剥离冗余加密，并与外层 TLS、REALITY 以及本地现代内核衔接。

<DataVisualCharts mode="topology" />

---

## 二、VLESS 协议栈拆解：从原生协议头到 Vision 与 REALITY

要真正配置好一个 VLESS 节点，必须把「内层应用指令（VLESS 本身）」和「外层传输伪装（TLS / XTLS-Vision / REALITY / WS / gRPC）」分开看待。

### 2.1 VLESS 协议帧的极简结构与无状态优势

在客户端通过 TCP 或其他安全通道建立连接后，VLESS 在首包发送的请求头极为紧凑，核心仅包含：
- **1 字节协议版本号**（当前为 `0`）；
- **16 字节用户唯一标识 UUID**（等价于访问密码，无须依赖类似早期 VMess 的前后 120 秒强同步时间哈希生成 AlterID）；
- **附加信息长度与扩展字段**（如标记流控策略 `addons`）；
- **指令类型、目标端口与目标地址**（支持 IPv4、域名或 IPv6）。

随后的所有业务载荷直接以明文形态交给外层安全传输层去加密，VLESS 自身不再做二次 AES 或 ChaCha20 运算。这种「职责单一化」带来了三个立竿见影的工程收益：
1. **对移动端和低算力 OpenWrt 路由器极其友好**：消除了双层对称加解密，在百兆至千兆转发时 CPU 占用显著下降、发热更少。
2. **协议本身无状态**：服务端无需维护复杂的历史时间滚动状态表，高并发横向扩展与负载均衡变得异常简单。
3. **传输方式高度解耦**：VLESS 可以跑在原生 `TCP + TLS` 上，也可以无缝承载于 `XTLS-Vision`、`REALITY`、`WebSocket`（用于过 Cloudflare CDN 回源）、`gRPC`（支持 HTTP/2 多路复用）甚至 `SplitHTTP / XHTTP` 之上。

### 2.2 三种核心传输安全形态的深度对比

在当前消费级机场订阅与极客自建节点中，最常碰到的 VLESS 传输组合有以下三种，它们的工程特性与适用场景截然不同：

| 传输组合模式 | 服务端域名与证书要求 | 是否存在嵌套 TLS 指纹特征 | 抗公网主动探测能力 | 常见典型应用场景 |
|---|---|---|---|---|
| **VLESS + 标准 TLS** | **必须**拥有自己的独立域名，并申请签发合法 TLS 证书（如 Let's Encrypt） | 存在（当内部载荷也是 HTTPS 时，外层会透出内层 TLS 握手包长分布） | 中等（若配合 CDN 回源或规范 Web 回落站较好，裸端口易被特征识别） | 搭配国内中转入口或 IEPL 专线、以及套用 CDN 救援被阻断 IP 的通用架构 |
| **VLESS + XTLS-Vision** | **必须**拥有自己的域名与受信任 TLS 证书（通常监听 `443` 端口） | **已消除**（Vision 通过内层握手包填充与流控破坏嵌套指纹，并在握手后直通外层加密） | 较强（须配合合法回落网站应付主动 HTTP/TLS 探测，避免暴露代理特征） | 自建高吞吐直连 VPS（如 CN2 GIA / 9929 / 干净直连节点），兼顾隐蔽与低 CPU 开销 |
| **VLESS + REALITY** | **无需购买域名，也无需申请或续期 TLS 证书** | **已消除**（内置强制结合 `xtls-rprx-vision` 流控机制） | **极强**（把无效探测或未知客户端直接无痕转发至真实知名网站，借用其合法证书链呈现给审计方） | **2026 年公网直连环境下抗检测与部署便捷度的代表方案**，极适合个人独立节点与无专线直连机场 |

### 2.3 REALITY 究竟是怎么借用目标站真证书而不露馅的？

很多初学者第一次看到 REALITY 配置时都会觉得不可思议：「服务器自己没有域名、也没有证书，客户端连上去怎么能通过严格的 TLS 证书校验？」

REALITY 的精妙之处在于对 **TLS 1.3 握手认证流程的双向密码学接管**：
1. 服务端与合法客户端提前约定好一对非对称椭圆曲线密钥（服务端存私钥 `PrivateKey`，客户端配置公钥 `PublicKey` 以及可选的 `ShortId`）以及一个真实存在、高信誉、支持 TLS 1.3 与 H2 的目标借用网站（`dest` / `servername`，例如某知名大型海外科技官网或正规云服务页面，注意不能选自己用不到的冷门小站或已被屏蔽站）。
2. 当**正规授权客户端**发起 TLS ClientHello 时，它会在原本无害的 `SessionId` 或随机字段里用预共享公钥秘密嵌入一段合法鉴权密文。服务端收包校验密文通过后，**瞬间在本地伪造并返回符合该真实目标站特征的临时证书（由双方密钥衍生认证，而非假冒 CA 签名）**，客户端收到后用本地配置的 `PublicKey` 反向验真，确认是自己人而不是中间人后，开始正常的加密高速传输。
3. 当**第三方主动探测扫描器或普通浏览器**访问这个服务器端口时，由于它们发出的 ClientHello 里没有合法的私钥签名密文，REALITY 服务端会直接像一根透明网线一样，把扫描器与真实目标网站之间的数据原封不动来回透传。扫描器拿到的是 100% 正版官方真实证书、正版网站 HTML 网页和真实响应时序，根本无法区分这台服务器到底是代理还是普通的网络反向代理或 CDN 镜像！

---

## 三、与其他四大协议的定位差异及 34 品牌实证观察

很多人选协议时会产生一个误解，以为「既然 VLESS 这么先进，是不是所有机场和所有线路都该只保留 VLESS，把 Shadowsocks、Trojan、Hysteria 2 都删掉？」从网络工程和本站真实数据来看，答案恰恰相反。

### 3.1 为什么 VLESS 与 Shadowsocks、Trojan、Hysteria 2、AnyTLS 并存？

对照 `data/protocols.json` 与 34 家机场档案的实测样本，五种协议各自守着不同的工程阵地：

1. **VLESS vs VMess**：这是一次彻底的**代际替换**。凡是过去使用 VMess + WS + TLS 的场景，今天都可以无缝迁移至 VLESS，不仅消除了时间偏移严格锁死带来的 AlterID 麻烦，还节省了内层重复对称加解密功耗。
2. **VLESS vs Trojan**：两者在「基于标准 TLS 1.3 的 HTTPS 拟态伪装」思路上高度接近，但 Trojan 的认证密码直接随载荷写在明文请求首行、依赖外层完整 TLS 保护且早期生态缺少对内层 `TLS-in-TLS` 特征的专门流控消除（尽管后续也有新演变，但生态重心已向 VLESS + Vision 倾斜）。不过在跨客户端兼容性上，老牌 [Trojan](/wiki/trojan/) 在较旧版本固件里依然有很高存量。
3. **VLESS vs Shadowsocks**：在 **IEPL/IPLC 私有内网专线** 内部，因为跨境通道并不经过公网主动探测防火墙，省去外层 TLS 握手的纯对称加密 [Shadowsocks](/wiki/shadowsocks/) 依然具备极低算力开销优势（这也是为什么 2026-08-11 批次有 14 家实测品牌、以及 2026-08-19 光速云 62 节点三网测试均采用 Shadowsocks，而同日光速云 70 节点测试及微风网络 `EV-017`、无忧链接 `EV-018`、快狸 `EV-009`、宇宙云 `EV-016` 则使用 VLESS）。
4. **VLESS vs Hysteria 2**：VLESS 主体架构承载在 TCP 之上，在遇到 5%–15% 高丢包的跨洲际公网直连链路时，依然受制于操作系统 TCP 拥塞控制与队头阻塞；此时基于 UDP/QUIC 定制拥塞算法的 [Hysteria 2](/wiki/hysteria2/) 能拉高吞吐，但它反过来在限速 UDP 的校园网和企业网里不如 443 端口的 VLESS + TLS/REALITY 稳定。
5. **VLESS vs AnyTLS**：在光速云 `EV-023`（70 节点流媒体测试）中，我们同时观测到了 `60 个 VLESS 节点 + 10 个电信优化 AnyTLS 节点`。AnyTLS 专为进一步缓解嵌套 TLS 数据包长度指纹而设计，目前正作为前沿试点协议进入新版 Mihomo 与 sing-box 生态，同时部分老旧测速探测脚本对 AnyTLS 存在识别盲区（在 `EV-023` 中表现为多项 `N/A`），需要用最新版图形客户端实机验证。

### 3.2 `EV-024` 中的 UDP FullCone 实测意义

在 `EV-024`（2026-08-19 珠海联通 9Gbps 单线程 70 节点 VLESS 测试）中，MiaoKo 工具还重点检测了 VLESS 节点的 UDP NAT 映射属性：香港 20/20、新加坡 10/10、美国 10/10 均显示为最友好的 **`FullCone`**，台湾 02 为 `RestrictedCone`，日本 06/10 与台湾 09 为 `Unknown`。这证明只要机场服务端配置妥当、并在客户端节点定义里保留了 `udp: true` 与正确的 `packet-encoding`（如 `xudp`），VLESS 不仅能跑出高吞吐 TCP 下载，同样能够完美承载 Discord/Zoom 实时语音、DNS 查询与游戏联机等 UDP 业务。

同时把视野放回全站多品牌实测样本：在 2026-07-19 [微风网络](/brands/breezenet/) 的 50 节点 VLESS 测速（`EV-017`）与 2026-07-18 [无忧链接](/brands/worryfree/) 的 50 节点 VLESS 测速（`EV-018`）中，同一份 VLESS 协议列表下同样真实记录到香港节点吞吐突出、而个别台湾或日本节点出现 `0B` 或 `KB` 级异常并完整保留的事实；在 2026-08-11 [快狸](/brands/kuaili/)（`EV-009`）与 [宇宙云](/brands/yuzoucloud/)（`EV-016`）的 9Gbps 测速中，也清晰展示了多地区 VLESS 节点在延迟与 UDP 状态上的差异。这再次说明：**选用 VLESS 协议解决的是加密效率与抗探测兼容性，但具体单节点的晚高峰稳定性依然受机场带宽冗余与地域路由支配，配置策略组时务必结合 `url-test` 自动筛选剔除个别失效编号**。

---

## 四、生态断代坑：为什么原版 Clash 彻底不能用 VLESS，哪些客户端真正支持？

尽管 VLESS 在技术上已经极其成熟，但在真实用户咨询中，「导入订阅报错」「节点列表是空的」「明明别人能用我却连不上」依然每天都在发生。绝大部分问题都卡在**客户端与底层内核的版本断代**上。

### 4.1 原版 Clash 停更造成的认知错位

由 Dreamacro 开发的原版 Clash 内核在 **2023 年 11 月归档停更**，随之退出历史舞台的还有 **Clash for Windows**（最高版本停在 0.20.39）与 **ClashX**。这些老牌软件发布于 VLESS 尚未全面普及入 Clash 规范的年代，它们的配置文件校验器根本不认识 `type: vless`、`flow: xtls-rprx-vision` 或 `reality-opts` 这些 YAML 字段。

当用户从搜索引擎广告下载了老版「绿色汉化版 Clash for Windows」，并把诸如 [光速云](/brands/guangsuyun/)、[微风网络](/brands/breezenet/)、[极连云](/brands/jilianyun/)、[速界](/brands/speedworld/) 或 [快狸](/brands/kuaili/) 等采用 VLESS 的订阅链接粘贴进去时，会出现两种典型故障：
- **整份订阅解析失败**：老内核在反序列化 YAML 时碰到未知的字段校验异常，直接弹窗报错退出。
- **节点被静默过滤**：机场的订阅下发面板为了兼容老客户端，或者客户端遇到不认识的 `type: vless` 直接跳过，导致订阅虽然导入成功了，但打开代理列表一看只有零星几个节点甚至空空如也。

### 4.2 28 款客户端 VLESS 支持度全景核查表（基于 `data/clients.json`）

为了确保你下载的软件 100% 原生支持 VLESS、XTLS-Vision 与 REALITY，请直接对照下表核对本站从 `data/clients.json` 中审计的各平台现代客户端：

| 操作系统平台 | 推荐客户端（站内档案链接） | 底层运行内核 | VLESS / REALITY 支持状态 | 选型与避坑特别提示 |
|---|---|---|---|---|
| **Windows / macOS / Linux** | [Clash Verge Rev](/clients/clash-verge-rev/) | `Mihomo`（原 Clash Meta） | **完整原生支持** | 桌面主力首选，直接消费机场 Clash YAML 订阅，注意及时在设置里保持 Mihomo 内核为较新发行版 |
| **Windows / macOS / Android / Linux** | [FlClash](/clients/flclash/) | `ClashMeta` / `Mihomo` | **完整原生支持** | 跨桌面与 Android 的现代 Flutter 界面方案；注意官方仓库已迁移至 `concord-net/FlClash`，核对正版签名 |
| **Windows / macOS / Linux** | [Clash Party](/clients/clash-party/) | `Mihomo` 系 | **完整原生支持** | 原名 Mihomo Party，已正式更名为 Clash Party，延续 Clash YAML 与覆写生态 |
| **Windows / macOS / Linux** | [Clash Nyanpasu](/clients/clash-nyanpasu/) | 多内核架构（含 Mihomo） | **按所选内核版本支持** | 支持在客户端内切换核心二进制，确保当前激活的是新版 Mihomo 或兼容核心 |
| **Windows / macOS / Linux** | [v2rayN](/clients/v2rayn/) | `Xray` / `sing-box` / `V2Ray` | **完整原生支持**（Xray / sing-box 核心） | 如果选了老的 V2Ray core 可能欠缺 REALITY/Vision，切换核心为最新 **Xray** 或 **sing-box** 即可完整支持 |
| **全五平台（Win/Mac/iOS/Android/Linux）** | [Karing](/clients/karing/) · [Clash Mi](/clients/clash-mi/) · [Hiddify](/clients/hiddify/) | `sing-box`（Karing/Hiddify）/ `Mihomo`（Clash Mi） | **完整原生支持** | Clash Mi 与 Karing 同属 KaringX 体系但内核不同；Hiddify 支持直接导入多种格式与通用链接 |
| **Android** | [v2rayNG](/clients/v2rayng/) · [SFA](/clients/sing-box-android/) · [CMFA](/clients/clash-meta-for-android/) | `Xray` / `sing-box` / `Clash Meta` | **完整原生支持** | 安装 CMFA 认准包名 `com.github.metacubex.clash.meta`；**切勿再使用已归档且曾有同名风险提示的 [NekoBox](/clients/nekobox-android/)** |
| **iOS / iPadOS** | [Shadowrocket](/clients/shadowrocket/) · [Stash](/clients/stash/) · [SFI](/clients/sing-box-ios/) · [Streisand](/clients/streisand/) · [Potatso](/clients/potatso/) | 独立原生或兼容引擎 | **支持**（需核对当前 App Store 版本与协议参数） | 苹果端软件均为独立代理工具，不附送任何节点；Stash 需使用新版以识别完整 Mihomo VLESS 字段 |
| **OpenWrt 路由器** | [OpenClash](/clients/openclash/) · [Nikki](/clients/nikki/) · [PassWall2](/clients/passwall2/) · [HomeProxy](/clients/homeproxy/) | `Mihomo` / `Xray` / `sing-box` | **完整原生支持** | Nikki 官方要求 OpenWrt 不低于 24.10 及 `firewall4`；HomeProxy 定位 ImmortalWrt（ARM64/AMD64） |

---

## 五、VLESS 节点 YAML 与 JSON 语法解剖（可直接对照排错）

如果你正在自己搭建节点、编写订阅覆写脚本，或者排查机场下发的 YAML 为什么导入报格式错误，对照下面两份标准生产级配置骨架逐字段排查，几乎可以解决 99% 的语法异常。

### 5.1 Mihomo（Clash Meta）YAML 标准节点写法

```yaml
proxies:
  # 形态一：VLESS + XTLS-Vision + 标准 TLS（适合有域名证书的专线入口或自建节点）
  - name: "HK-VLESS-Vision-01"
    type: vless
    server: hk.example.com
    port: 443
    uuid: "12345678-1234-1234-1234-1234567890ab"
    network: tcp
    tls: true
    udp: true
    flow: xtls-rprx-vision
    servername: hk.example.com
    client-fingerprint: chrome
    skip-cert-verify: false

  # 形态二：VLESS + REALITY（无需自有域名与证书，强抗公网主动探测）
  - name: "JP-VLESS-REALITY-01"
    type: vless
    server: 198.51.100.10
    port: 443
    uuid: "12345678-1234-1234-1234-1234567890ab"
    network: tcp
    tls: true
    udp: true
    flow: xtls-rprx-vision
    servername: learn.microsoft.com
    client-fingerprint: chrome
    reality-opts:
      public-key: "YourRealityBase64UrlPublicKeyHere"
      short-id: "01ab23cd"

  # 形态三：VLESS + WebSocket + TLS（常见于过 CDN 或常规中转复用）
  - name: "US-VLESS-WS-01"
    type: vless
    server: us.example.com
    port: 443
    uuid: "12345678-1234-1234-1234-1234567890ab"
    network: ws
    tls: true
    udp: true
    servername: us.example.com
    client-fingerprint: chrome
    ws-opts:
      path: "/vless-ws"
      headers:
        Host: us.example.com
```

### 5.2 sing-box JSON 对应结构（用于 Karing / Hiddify / SFA / SFI）

```json
{
  "type": "vless",
  "tag": "JP-VLESS-REALITY-01",
  "server": "198.51.100.10",
  "server_port": 443,
  "uuid": "12345678-1234-1234-1234-1234567890ab",
  "flow": "xtls-rprx-vision",
  "packet_encoding": "xudp",
  "tls": {
    "enabled": true,
    "server_name": "learn.microsoft.com",
    "utls": {
      "enabled": true,
      "fingerprint": "chrome"
    },
    "reality": {
      "enabled": true,
      "public_key": "YourRealityBase64UrlPublicKeyHere",
      "short_id": "01ab23cd"
    }
  }
}
```

### 5.3 八个极易写错的关键字段与进阶调优红线

1. **`short-id` 千万不要漏加双引号**：在 YAML 语法里，如果一个 16 进制的 `short-id` 刚好全是数字（例如 `01234567` 或 `1234e567`），不加双引号会被 YAML 解析器强行识别成八进制整数或科学计数法浮点数！在客户端里会立刻报类型错误或悄悄把前缀 `0` 吞掉导致 REALITY 校验全军覆没。**所有 `uuid` 与 `short-id` 必须用引号包裹为字符串**。
2. **`flow` 字段与 `network` 必须匹配**：`flow: xtls-rprx-vision` **只能搭配原生 `network: tcp` 使用**！绝对不能在 `network: ws` 或 `network: grpc` 的节点里强行写上 `flow: xtls-rprx-vision`，否则 Mihomo 与 sing-box 内核在启动校验阶段就会直接拒绝加载该节点。
3. **严禁对 `xtls-rprx-vision` 节点同时开启 `mux` 多路复用**：部分进阶用户在编写覆写脚本时喜欢全局开启 `smux` / `mux` 多路复用以期降低建连延迟，但 XTLS-Vision 本身设计的流控接管机制与外层多路复用存在根本互斥——一旦在启用 `flow: xtls-rprx-vision` 的节点上强行开启 `mux`，内核要么直接报错拒绝建立连接，要么导致流控失效退化为普通嵌套流量。
4. **`udp: true` 与 `packet-encoding: xudp`**：如果你希望通过 VLESS 节点顺畅使用 HTTP/3（QUIC）、游戏联机、Discord 语音，或在 `EV-024` 测试中所见的 `FullCone` UDP 穿透，务必确认节点块内显式声明了 `udp: true`；在 sing-box 中建议保留 `packet_encoding: xudp` 以提升多并发 UDP 会话复用与 NAT 穿透兼容性。
5. **`client-fingerprint` 指纹伪装**：在现代 Mihomo、sing-box 与 Xray 中，如果不配置 `client-fingerprint`，程序默认使用 Go 语言原生 `crypto/tls` 库发出 ClientHello，其加密套件顺序与扩展指纹极易被防火墙辨认为程序化连接。推荐明确设定为 `chrome`、`safari`、`ios` 或 `randomized`。
6. **`servername` 必须与证书或 REALITY 伪装目标一致**：当 `server` 填写的是国内中转机的 IP 或中转域名，而后台指向的境外落地 TLS 证书签发给另一个域名时，必须在 `servername` 显式填入**境外落地证书对应的真实域名**，否则 TLS 握手必定报错。
7. **`tfo`（TCP Fast Open）的谨慎态度**：尽管开启 `tfo: true` 理论上可以节省一次 TCP 建连往返时间，但在国内家庭宽带光猫、部分校园网与运营商中间防火墙上，携带载荷的 SYN 数据包极易被当作异常报文直接丢弃，因此消费级配置默认不建议强行开启 TFO。
8. **警惕来路不明的在线订阅转换把 VLESS 转坏或泄密**：如果机场已经提供原生 Mihomo / Clash Meta YAML 或通用订阅，绝对不要把私密订阅链接扔进野鸡免费在线订阅转换站。一方面老旧公网转换后端可能丢失 VLESS 的 `flow` 或 `reality-opts` 参数，另一方面你的订阅令牌会被对方明文记录。安全方案参见 [订阅转换原理与私密链接安全手册](/clash/subconverter-safety/)。

---

## 六、订阅链接格式对照：VLESS URI、Base64、Mihomo YAML 与 sing-box JSON 转换实务

在实际使用机场订阅或管理自建节点时，许多用户最大的困惑不是协议本身，而是**为什么同一个 VLESS 节点，在 v2rayN、Shadowrocket 里能直接扫码导入，放进 Clash Verge Rev 却提示格式不合法**。理解四种主流格式之间的字段映射，能帮你彻底摆脱盲目依赖在线转换网站的被动局面。

### 6.1 标准 VLESS 分享 URI 的逐字段拆解

无论是 `v2rayN`、`v2rayNG`、`Shadowrocket` 还是机场通用的 Base64 订阅列表，单条 VLESS 节点的标准传输文本都遵循以 `vless://` 开头的统一 URI 规范。以下面一条典型的 VLESS + REALITY 链接为例（已做脱敏占位演示）：

```text
vless://12345678-1234-1234-1234-1234567890ab@198.51.100.10:443?encryption=none&flow=xtls-rprx-vision&security=reality&sni=learn.microsoft.com&fp=chrome&pbk=YourPublicKeyHere&sid=01ab23cd&type=tcp#JP-REALITY-01
```

其中每一个参数都与前文的 Mihomo YAML 与 sing-box JSON 存在严格的一一对应关系：
1. **`uuid@server:port`**：对应配置文件里的 `uuid`、`server` 与 `port`，决定连往哪一台服务器及鉴权身份。
2. **`encryption=none`**：URI 规范中的必选显式声明，代表 VLESS 内层协议本身不做加密，把加密职责交给外层 `security=tls` 或 `security=reality`。若手写 URI 漏掉 `encryption=none`，部分严格校验器（如早期 v2rayNG 或 Xray 解析端）会直接报错拒绝导入。
3. **`security=reality` / `security=tls`**：决定外层传输安全类型；当为 `reality` 时，必须附带 `pbk`（对应 YAML 中的 `public-key`）与 `sid`（对应 `short-id`）。
4. **`sni` 与 `fp`**：分别对应 YAML 中的 `servername` 与 `client-fingerprint`，决定 TLS ClientHello 伪装的目标域名与 uTLS 浏览器指纹。
5. **`type=tcp` 与 `flow=xtls-rprx-vision`**：声明底层承载方式与流控模式；若跑在 WebSocket 之上则变成 `type=ws&path=%2Fvless-ws&host=us.example.com`，且此时必须去掉 `flow` 参数。

### 6.2 从原版 Clash 或旧版 VMess 迁移到现代 VLESS 生态的检查清单

如果你此前长期使用老版 Clash for Windows、ClashX 或老式 Base64 VMess 节点，准备在 2026 年全面平滑过渡到支持 VLESS、XTLS-Vision 与 REALITY 的现代环境，按以下五步操作即可实现零数据丢失迁移：

1. **卸载停更旧客户端并清理残留服务**：彻底退出原版 Clash 进程，若曾安装过旧版系统虚拟网卡服务（Service Mode），先在旧端卸载服务模式避免端口 `7890` 或虚拟路由表残留冲突，然后从官方发布页安装 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/) 或 [Karing](/clients/karing/)。
2. **路由器固件前置条件核查**：如果你打算在 OpenWrt 软路由上运行 VLESS 订阅，部署 [OpenClash](/clients/openclash/) 时务必在插件设置中把内核版本切换到最新版 **Mihomo**；若选用轻量新一代 [Nikki](/clients/nikki/)，需核实路由器已升级至 `OpenWrt 24.10` 及以上且基于 `firewall4`；若选用 [HomeProxy](/clients/homeproxy/)，注意官方定位主要面向 `ImmortalWrt` 的 ARM64 与 AMD64 架构。
3. **保留旧有分流规则而不重写轮子**：你原有的规则列表（如 `DOMAIN-SUFFIX`、`GEOIP,CN` 以及 AI 分区策略组）在 Mihomo 中 100% 向下兼容，只需在客户端的全局覆写（Merge 或 JavaScript 脚本）中保留你的个人分流规则即可。
4. **本地隔离处理跨格式转换需求**：如果某家服务商仅提供 Base64 节点列表却未提供 Clash YAML 订阅，推荐优先换用原生支持双格式的 [Karing](/clients/karing/)、[Hiddify](/clients/hiddify/) 或 [v2rayN](/clients/v2rayn/)；若确需转换为 YAML 供路由器使用，应在本地 Docker 容器或本机运行开源 `subconverter` 或 `Sub-Store`，绝不把带有有效鉴权凭据的 VLESS 订阅直接粘贴进公网陌生网页。
5. **同时兼顾 AnyTLS 等前沿演进协议的兼容余量**：正如光速云 `EV-023` 测试所示，部分机场已经开始在同一份订阅中混发 VLESS 与 AnyTLS 节点。保持本地 Mihomo 或 sing-box 核心处于较新的稳定发行版，不仅能完整加载 VLESS + REALITY，也能无缝承接新一代 TLS 混淆填充协议的演进。

---

## 七、VLESS 连接失败与 TLS 握手故障五步排查清单

当你确认自己已经换上了最新版 Clash Verge Rev、FlClash 或 v2rayN，但导入 VLESS 订阅后依然全部节点超时或日志大面积标红时，请严格按下面五个步骤从高频到低频依次排查：

### 第一步：立即校准本地系统时间（头号隐藏故障）

在网络工程排查中，**Windows 与 macOS 双系统切换导致的硬件时钟偏差**、长期未联网唤醒的电脑、或者未同步 NTP 的虚拟机与 OpenWrt 路由器，是引起 VLESS + TLS 与 REALITY 集体断连的头号元凶。

- **为什么时间错几分钟就会全挂**：无论是标准 X.509 证书有效期校验，还是 REALITY 在握手扩展字段嵌入的 Unix 时间戳验证（服务端默认允许最大时间差通常在 `±60` 秒至 `±90` 秒左右），一旦客户端系统时间与真实 UTC 时间偏差超过阈值，服务器要么直接静默丢弃数据包（表现为你端一直 `Timeout`），要么将其当作探测扫描包直接透传给借用网站导致握手失败。
- **解决动作**：打开 Windows「时间和语言 → 立即同步」，或 macOS「系统设置 → 通用 → 日期与时间 → 自动设置日期与时间」，确保系统时间误差控制在 **1 秒以内**，随后重启代理核心测试。

### 第二步：查看内核运行日志里的真实报错关键词

不要只盯着测速列表里的红色 `Timeout` 干等，打开客户端「日志（Logs）」面板（将日志级别暂时切到 `debug` 或 `info`），对照关键词定位故障点：

| 日志报错关键词 | 真实工程含义 | 对应修正动作 |
|---|---|---|
| `x509: certificate is valid for A, not B` | TLS 证书域名与当前 `servername`（SNI）不匹配 | 检查订阅是否过旧，或手工在覆写中修正 `servername`；切勿盲目全局开启 `skip-cert-verify` |
| `unknown proxy type: vless` 或 `unsupported flow` | 图形壳自带的底层代理核心版本过老（或仍误用原版内核） | 在客户端设置中将核心切换或升级至最新版 **Mihomo**、**Xray** 或 **sing-box** |
| `i/o timeout` / `connection reset by peer` | 到 `server:port` 的网络路径被阻断、端口未放行或中转入口 IP 已更换 | 第一时间点「更新订阅」拉取最新入口 IP；检查本地是否残留其他 VPN 或杀毒软件拦截 |
| `reality verification failed` / `handshake failure` | REALITY `public-key`、`short-id` 或 `servername` 与服务端不一致 | 核对是否复制漏掉字符、YAML 是否把纯数字 `short-id` 解析成数值、或者服务端更换了密钥 |

### 第三步：核查旧订阅残留、系统代理端口冲突与分流死循环

若更新过电脑里的多个代理软件，先排查是否有旧版 Clash 进程、加速器驱动或残留的环境变量（`HTTP_PROXY` / `HTTPS_PROXY`）占用了本地 `7890` / `7897` 监听端口。如果你是从第三方订阅转换工具转换后才无法连接 VLESS，则极可能是老旧的公网转换后端版本停留在原版 Clash 时代，**在转换过程中把 VLESS 节点全部过滤删掉了**——此时应换用支持 Mihomo 原生格式的自建 Subconverter 或直接导入机场官方提供的原生 Mihomo 订阅链接。

### 第四步：排查运营商对 UDP/443 或特定端口的临时干扰

虽然 VLESS 主体跑在 TCP 上，但部分基于 VLESS + HTTP/3 或同时开启了 `udp: true` 的应用（如浏览器 QUIC 流量）在校园网或严格限制 UDP 的企业网环境下会出现表面连上、网页却加载半截卡死的情况。遇到此类情况，可先在本地浏览器临时测试关闭 QUIC 试验，或检查是否因为中转入口端口被本地防火墙封锁，具体全套排错流程可直达 [客户端格式报错排错](/help/client-format-error/) 与 [节点超时排查手册](/help/node-timeout/)。

---

## 八、跨平台移动端与桌面端导入 VLESS 的实务差异

在日常使用 `data/clients.json` 所收录的 28 款全平台客户端导入 VLESS 订阅时，除了核心引擎版本外，不同操作系统的软件定位与分发机制也存在明显差异。提前摸清这些细节，可以避免买错付费软件或误入山寨应用陷阱：

1. **苹果端（iOS / iPadOS / macOS）商业工具与开源工具边界**：在 Apple App Store 上架的 [Shadowrocket](/clients/shadowrocket/)（俗称小火箭）、[Stash](/clients/stash/)、[Quantumult X](/clients/quantumult-x/)、[Surge 5](/clients/surge-ios/) 以及 [Potatso](/clients/potatso/) 均属于独立付费或含内购的网络配置工具软件，**软件本身不包含任何代理服务器、节点或机场订阅额度**。其中 Shadowrocket 偏向通用节点链接、Base64 与规则兼容，适合绝大多数机场订阅兜底；Stash 高度延续 Clash YAML 策略组与覆写语法，但对部分 Mihomo 新增 VLESS 扩展字段仍需按版本核对；[sing-box for iOS](/clients/sing-box-ios/)（简称 SFI）与 macOS 版（简称 SFM）则对应官方原生 JSON 配置，分发入口与商店名称可能随版本调整，务必从官方 Apple 平台文档确认。此外，[Surge Mac](/clients/surge-mac/) 官方购买 FAQ 明确说明其独立安装包并非通过 Mac App Store 分发，且 iOS 与 Mac 授权相互独立。
2. **Android 端多分支并存下的选型与安全警戒线**：Android 用户在使用 VLESS 时主要分为两条路线——直接导入 Clash YAML 的 [FlClash](/clients/flclash/)、[Clash Meta for Android](/clients/clash-meta-for-android/) 与 [Clash Mi](/clients/clash-mi/)，以及采用 Xray / sing-box 核心的 [v2rayNG](/clients/v2rayng/)、[Hiddify](/clients/hiddify/)、[Karing](/clients/karing/) 与官方 [sing-box for Android](/clients/sing-box-android/)。需要格外注意两点：第一，v2rayNG 面向 Android，不要与桌面端 [v2rayN](/clients/v2rayn/) 的配置文件操作习惯完全混同；第二，老牌项目 [NekoBox for Android](/clients/nekobox-android/) 原仓库已于 2026-11-21 归档，且档案明确记录了同名 Google Play 应用曾被第三方控制的安全警告，新装设备应坚决避开未核实的同名商店安装包，优先从官方 GitHub Releases 核验签名后安装活跃维护的客户端。
3. **Linux 无桌面主机与轻量网关场景**：对于需要长期运行 VLESS + REALITY 作为家庭透明代理或服务器出站网关的 Linux 设备，除了直接使用命令行的 sing-box 或 Mihomo 二进制外，[v2rayA](/clients/v2raya/) 提供了开箱即用的 Web 管理界面与多核心透明代理接入能力；而桌面 Linux 用户则可直接使用 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/) 或 [Clash Party](/clients/clash-party/) 获得与 Windows/macOS 完全一致的策略组体验。
