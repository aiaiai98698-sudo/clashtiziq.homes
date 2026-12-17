---
title: "Clash 内核演进全史：从原版 Clash 到 Clash Meta 与 Mihomo、sing-box"
h1: "Clash 内核演进全史：从原版 Clash 到 Clash Meta 与 Mihomo、sing-box"
breadcrumbTitle: "Clash 内核演进全史"
description: "深度拆解 2023 年原版 Clash 归档前后的生态断代、Clash Meta 到 Mihomo 的工程重构、VLESS/REALITY/Hysteria 2/AnyTLS 协议代差、MRS 二进制规则集与 GeoSite/GeoIP 内存占用实测逻辑，以及 Mihomo、sing-box 与 Xray 三大现代内核架构对比。"
category: "Clash 技术专题"
evidenceBadge: "内核架构深度研究"
sourceNote: "客户端知识库 V2.0 + 协议技术文档 + 开源核心工程档案"
schemaType: "TechArticle"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "原版 Clash 归档停止更新后，为什么早期的 Clash for Windows 和 ClashX 无法再导入新机场订阅？"
    a: "原版 Clash（含开源核心与闭源 Premium 核心）在 2023 年 11 月归档后不再支持任何后续新协议与新字段。当今主流机场广泛使用的 VLESS、REALITY、Hysteria 2 以及试点中的 AnyTLS，原版内核均无解析器，强行导入会直接触发配置解析报错或节点被静默丢弃。"
  - q: "Clash Meta 和 Mihomo 是两个不同的内核吗？"
    a: "不是。Mihomo 就是原 Clash.Meta 项目的正式更名与延续版本，由 MetaCubeX 开源社区持续维护。它既保留了对经典 Clash YAML 配置文件格式的高度兼容，又移除了早期闭源 Premium 分支的黑盒限制，并补齐了现代代理协议、嗅探引擎和二进制规则集等关键基础设施。"
  - q: "什么是 MRS 二进制规则集，它比传统 YAML 文本规则集好在哪里？"
    a: "MRS（Mihomo Rule Set）是 Mihomo 专用的预编译二进制规则格式，内部采用前缀树（Trie）或基数树存储数万条域名与 IP CIDR 网段。相比每次启动都要逐行反序列化文本的 YAML 规则集，MRS 在启动加载耗时和 Go 运行时堆内存占用上均有大幅下降，特别利好路由器与低内存设备。"
  - q: "OpenWrt 路由器运行 Mihomo 内核时，内存经常暴涨甚至 OOM 重启该怎么解决？"
    a: "常见原因是开启了 geodata-mode 却将加载器保留为默认 standard，导致完整的 geosite.dat 与 geoip.dat 一次性常驻内存。在 64MB 或 128MB 内存路由器上，应将 geodata-loader 切换为 memconservative，或用精简的按需 .mrs rule-providers 替代庞大的全量地理库。"
  - q: "Mihomo 和 sing-box 哪个更先进，普通用户应该怎么二选一？"
    a: "两者是并行演进的现代开源内核而非淘汰关系。Mihomo 延续 Clash YAML 生态，桌面客户端（如 Clash Verge Rev、FlClash）与机场开箱即用订阅最丰富；sing-box 采用严格的 JSON 结构化配置与统一路由管线，在移动端内存控制和统一协议实现上极具优势。消费现成机场 YAML 订阅优先选 Mihomo 系客户端。"
  - q: "为什么说 Xray-core 依然在 VLESS 与 REALITY 技术演进中扮演核心角色？"
    a: "VLESS 协议、XTLS-Vision 流控以及 REALITY 无证书反主动探测伪装方案最早均在 Xray-core 生态中提出并形成参考实现。Mihomo 与 sing-box 随后跟进实现了客户端侧的完全兼容，使三者共同支撑起当今主流的无特征 TLS 传输生态。"
  - q: "Mihomo 的 TUN 模式里，system、gvisor 和 mixed 三种协议栈有什么区别？"
    a: "system 栈直接交由操作系统内核处理 TCP/IP 协议，吞吐最高、CPU 开销最低；gvisor 栈在用户态通过 Go 语言模拟完整网络栈，隔离性好但高并发下 CPU 与内存开销偏高；mixed 栈折中采用 system 处理 TCP、gvisor 处理 UDP，兼顾高吞吐与 UDP NAT 稳定性，是当前多数桌面客户端的默认推荐值。"
  - q: "AnyTLS 协议解决了什么问题，目前哪些客户端能够识别它？"
    a: "AnyTLS 主要用于缓解传统代理中嵌套 TLS（TLS-in-TLS）引起的数据包长度分布与时序指纹特征问题，通过内层填充混淆提升专线与复杂链路下的传输隐蔽性。由于属于较新协议，老旧原版客户端普遍无法识别，必须使用新版 Mihomo（如 Clash Verge Rev、FlClash）或新版 sing-box 内核。"
  - q: "为什么同样宣称使用 Clash 核心的客户端，有的版本支持 sub-rules，有的却提示未知字段？"
    a: "客户端图形壳和底层内核版本是解耦发行的。例如 Clash Verge Rev、Clash Nyanpasu 或 OpenClash 都允许用户在设置中切换或升级独立内核二进制文件；若图形端打包的 Mihomo 版本停留在早期阶段，就无法识别新版本加入的 sub-rules、MRS 或 AnyTLS 等配置字段。"
relatedLinks:
  - label: "返回 Clash 梯子完全指南"
    href: "/clash/"
  - label: "Clash 订阅导入与配置教程"
    href: "/clash/subscription-guide/"
  - label: "Clash 分流规则与 AI 策略组配置"
    href: "/clash/routing-rules/"
  - label: "订阅转换与私密链接安全边界"
    href: "/clash/subconverter-safety/"
  - label: "28 款客户端官方档案库"
    href: "/clients/"
  - label: "VLESS 协议技术百科"
    href: "/wiki/vless/"
  - label: "Hysteria 2 协议技术百科"
    href: "/wiki/hysteria2/"
  - label: "TUN 模式与 DNS 原理百科"
    href: "/wiki/tun-and-dns/"
---

# Clash 内核演进全史：从原版 Clash 到 Clash Meta 与 Mihomo、sing-box

## 一、核心结论先行：2026 年内核选型坐标系与断代原因

如果你在 2026 年打开搜索引擎检索代理工具，很容易在老旧博客、网盘资源站和开源项目之间迷失方向。理解今天整个中文代理工具生态的唯一钥匙，是看清 **内核引擎**（Core Engine） 与 **图形外壳**（GUI Client） 的分离现实：客户端界面只是按钮和系统托盘，真正决定“能不能解析最新机场订阅”“网络吞吐快不快”“内存会不会爆掉”的，是藏在后台进程里的二进制代理内核。

经过过去几年的剧烈洗牌，2026 年现代代理内核已经形成三足鼎立的稳定格局：**Mihomo**（原 Clash Meta）、**sing-box** 与 **Xray-core**。与此同时，曾经统治桌面端多年的 **原版 Clash 核心**（含原版开源 Clash 与闭源 Clash Premium）、**Clash for Windows** 以及 **ClashX** 已经在 2023 年底全面归档退出历史舞台。

继续停留在原版 Clash 内核上，不仅意味着彻底失去对 [VLESS](/wiki/vless/)、REALITY、[Hysteria 2](/wiki/hysteria2/) 和 AnyTLS 等现代协议的兼容能力，而且意味着使用存在已知漏洞且长期无人修补的陈旧运行时。下文将从代码归档事件、架构分叉脉络、协议代差、规则编译格式、内存开销以及跨核心客户端映射六个维度，还原这段影响数百万用户的技术演进史。

---

## 二、原版 Clash 生态归档全脉络：2023 年 11 月发生了什么

要理解为什么今天必须用 Mihomo，首先要回溯原版 Clash 的双轨架构及其归档节点。

### 2.1 早期的双轨结构：开源标准版与闭源 Premium 版

在 2018 年至 2023 年期间，由 Dreamacro 发起的 Clash 凭借开创性的 **YAML 声明式配置**、**策略组（Proxy Groups）嵌套调度** 以及 **规则分流模型**，一举把代理配置从早期“只能手动切单一节点”的原始时代带入了“全自动按域名/IP 精细路由”的现代工作流。

然而，原版 Clash 在后期维持着一种特殊的双轨模式：

1. **开源标准版**（Dreamacro/clash）：代码完全开源，包含基础的入站监听、Shadowsocks/VMess/Trojan/Snell 等经典协议以及基础域名/CIDR 规则匹配，但缺少当时最被进阶用户看重的高级能力。
2. **闭源加强版**（Clash Premium）：仅以预编译二进制文件形式发布，并不公开全部源码。包括 **TUN 虚拟网卡模式**、**Script 脚本分流**、**Rule Providers 远程规则集**、**Fake-IP 增强** 以及部分高级网络特性，最初都独占于闭源的 Premium 二进制核心之中。

正是这种“关键特性闭源绑定 Premium”的机制，在当时催生了两个必然的副作用：一方面，围绕原版内核构建起来的 Clash for Windows、ClashX、Clash for Android 等图形客户端高度依赖上游提供二进制构建；另一方面，开源社区中希望完全公开源码、加入 VLESS 等新协议的开发者，开始酝酿独立分支。

### 2.2 2023 年 11 月归档风暴与供应链仿冒危机

2023 年 11 月，原版 Clash 核心仓库连同多款经典图形客户端在极短时间内陆续删库或标记为归档（Archived）停止维护。这一事件导致整个桌面代理生态出现了一次剧烈的“版本时间冻结”：

- **软件版本定格**：停更前的 Clash for Windows 0.20.x、ClashX 等经典安装包彻底失去官方更新通道与安全补丁。
- **技术文档滞后**：互联网上存量极高的图文教程、视频攻略与站内索引依然大量指向老软件名字，新手顺着搜索结果去下载时，早已找不到官方源头。
- **仿冒站点与投毒风险激增**：大量 SEO 引流站点乘虚而入，批量注册带有“clash”“cfw”字样的域名称自己为“中文官方下载站”。用户从这些来路不明的页面下载的所谓“汉化版”“绿色版”，轻则是内置了早已过时的老内核，重则被第三方重新打包植入了剪贴板替换木马、Chrome Cookie 窃取器或后台静默挖矿模块。

---

## 三、Clash Meta 到 Mihomo 的工程演化：为什么不只是改名

原版 Clash 归档后，真正承接起整套 Clash YAML 生态并将其推向全开源现代化的，正是从 **Clash.Meta** 演进而来的 **Mihomo** 内核（由 MetaCubeX 组织开源维护）。

### 3.1 从“功能补丁分支”到全栈开源重构

早在原版 Clash 尚在维护的 2021–2022 年间，社区分支 Clash.Meta 就已经针对原版保守的协议策略进行了大量突破，包括补全 VLESS、嗅探（Sniffer）与 Geodata 地理数据库支持，并将闭源 Premium 中原本缺失在开源版的 TUN 虚拟网卡、Rule Providers 等核心功能以完全开源的代码重新实现并持续优化。

2023 年底之后，项目为了彻底摆脱原品牌名带来的历史包袱与合规混淆，正式更名为 **Mihomo**，在保留既有 YAML 配置习惯的同时，完成了从底层架构到工程性能的代际跨越：

1. **彻底消除闭源黑盒**：所有 TUN 协议栈、DNS 解析器、规则引擎与多协议出站均在开放源码仓库中透明迭代，任何桌面、移动端和路由器前端项目都可以直接审计并编译集成。
2. **多入站监听器体系（`listeners`）与链式代理**（`dialer-proxy`）：不再局限于单一的 `mixed-port`，支持在配置文件中同时声明多组独立的 HTTP、SOCKS5、TProxy、Redirect 或隧道入站，并原生支持通过 `dialer-proxy` 参数将前置国内中转节点与落地节点直接串联成双跳链路。
3. **精细化并发 DNS 与分流规则联动**：在原版粗糙的 `nameserver` / `fallback` 模型之上，完善了 `proxy-server-nameserver`（专门用于解析节点自身域名的 DNS，避免死锁）、`direct-nameserver`（专门服务直连域名的 DNS，防 CDN 偏离）以及 `respect-rules` 与 `nameserver-policy` 的深度配合。
4. **高性能嗅探器**（`sniffer`）：能够直接读取 TLS 握手包中的 SNI（Server Name Indication）、HTTP 请求头中的 Host 以及 QUIC Initial 加密帧中的域名信息。即便客户端发出的只有目标 IP 地址（如绕过系统 DNS 的硬编码应用或自带 DoH 的浏览器），内核也能从传输帧里“嗅探”出真实域名，再重新喂给规则引擎执行精准分流。

### 3.2 外部控制 API、面板生态与 `dialer-proxy` 链式代理工程能力

在日常运维和桌面客户端交互中，Mihomo 与图形界面的通信高度依赖内建的 **RESTful 外部控制接口**（External Controller）。通过在配置文件中声明 `external-controller: 127.0.0.1:9090` 与 `secret: "你的高强度随机密钥"`，客户端前端或浏览器控制台（如 MetaCubeXD、Yacd-meta、Zashboard）便能实时读取内核的连接列表、内存占用、流量统计速率，并下发节点切换、测速触发与配置热重载指令。

这里存在一条极易被新手忽略的安全红线：**当你在路由器或局域网共享主机上开启 `allow-lan: true` 且把控制端口监听在 `0.0.0.0:9090` 时，必须同时配置高强度 `secret` 密钥**。早期原版 Clash 用户在校园网、咖啡厅公共 Wi-Fi 或公司内网下若未设置鉴权密钥，同网段下的任意扫描器都能直接调用外部控制 API 读取你的代理服务器配置，甚至通过 API 接口篡改分流规则或把你的机器当作免费跳板流量出口。现代桌面客户端（如 [Clash Verge Rev](/clients/clash-verge-rev/)）默认仅绑定本地回环接口或使用命名管道/Unix Socket 通信，正是为了从源头消除这一暴露面。

此外，Mihomo 相比原版 Clash 的另一项杀手级架构特性，是原生的 **`dialer-proxy` 链式代理**（前置代理）。在传统方案中，如果你既想享受国内大厂/专线机场的高速跨境隧道，又因为业务合规或 AI 风控需求必须从自己部署在美国家宽 VPS 上的落地节点（例如原生静态住宅 IP 的 VLESS 或 Socks5 落地）出口，原版内核很难优雅串联两跳节点。而在 Mihomo 中，只需在落地节点的 YAML 配置里加上一行 `dialer-proxy: "🚀 机场高速通道"`，内核就会自动先经由第一跳高速中转隧道建立加密连接，再在隧道内部嵌套完成第二跳落地节点的 TLS/REALITY 握手。这彻底解耦了“跨境链路传输质量”与“最终目标出口 IP 纯净度”两个工程难题。

---

## 四、协议代际鸿沟：VLESS、REALITY、Hysteria 2 与 AnyTLS 拆解

在真实用户排错中，“为什么新买的机场在老软件上导入报错或节点全消失”占了极高比例。下面结合本站协议技术文档，从数据包结构与流量流向的角度拆解新旧内核之间的协议鸿沟。

<DataVisualCharts mode="topology" />

### 4.1 协议演进谱系与原版 Clash 的能力断层

根据站内协议档案库追踪的五大现代主流传输协议，各协议的技术特征与客户端内核边界如下：

1. **[Shadowsocks（SS / SS-2022）](/wiki/shadowsocks/)**：轻量级流加密/AEAD 代理协议，计算资源占用极低，搭配 IEPL 或 IPLC 专线中转入口时延迟与吞吐极其均衡；SS-2022 进一步引入基于 BLAKE3 的会话密钥派生与严格防重放窗口。原版 Clash 仅支持早期 Shadowsocks 算法，对完整版 SS-2022 的高阶加密套件支持残缺，而 Mihomo 与 sing-box 均提供了完整支持。
2. **[Trojan](/wiki/trojan/)**：直接运行于标准 HTTPS/TLS 通道之上，通过握手首包中的密码哈希区分正常网页访问与代理流量。虽然原版 Clash 支持基础 Trojan，但面对现代常见的多传输变体（如 gRPC、WebSocket 多路复用参数、自定义 uTLS 指纹伪装）以及高丢包弱网下的 TCP 队头阻塞问题，原版实现缺乏调优手段。
3. **[VLESS](/wiki/vless/)**（搭配 TLS 或 REALITY）：无状态的轻量代理协议，彻底剥离了协议层重复加密开销，完全依赖外层 TLS 或 **REALITY** 保障安全性。其中 REALITY 是近年最具颠覆性的传输防探测方案——它允许服务端直接“借用”目标知名大厂网站的真实 TLS 证书特征响应外部探测，连域名和自购证书都不再必须，并配合客户端 uTLS 模拟真实 Chrome / Safari / Firefox 的 TLS ClientHello 指纹。**原版 Clash 内核完全不支持 VLESS 与 REALITY**，这是老客户端淘汰最直接的技术死结。
4. **[Hysteria 2](/wiki/hysteria2/)**：彻底抛弃 TCP、基于 UDP/QUIC 与定制 Brutal 拥塞控制算法的高速传输协议，并伪装为标准 HTTP/3 流量。由于 UDP/QUIC 从根本上绕开了 TCP 在跨境高丢包链路上的队头阻塞（Head-of-Line Blocking）和慢启动退避惩罚，Hysteria 2 往往能在丢包率 5%–15% 的直连晚高峰把带宽拉满到普通 TCP 协议的数倍。同时需要注意，部分严格限制或对 UDP 实施激进 QoS 限速的校园网、企业网环境下，Hysteria 2 可能出现断流或降速，需要与 TCP/TLS 节点互补。**原版 Clash 内核完全不支持 Hysteria 2**。
5. **AnyTLS**：面向缓解多层嵌套加密（TLS-in-TLS）产生的数据包长度与时序指纹特征的新型传输协议。目前部分品牌专线节点已开始试点部署。由于该协议推出时间很晚，不仅原版 Clash 完全无法识别，即便是早期的 Clash Meta 1.15–1.17 老旧版本也不支持，必须升级到现代版 Mihomo 或 sing-box 核心。

### 4.2 四代核心协议与传输特性支持矩阵

| 协议 / 传输特性 | 原版 Clash（已归档） | Mihomo（Clash Meta 延续） | sing-box | Xray-core |
|---|---|---|---|---|
| Shadowsocks（传统 AEAD） | 支持 | 支持 | 支持 | 支持 |
| Shadowsocks 2022（2022-blake3-*） | 不支持或残缺 | 完整支持 | 完整支持 | 完整支持 |
| Trojan + 基础 TLS | 支持 | 支持 | 支持 | 支持 |
| VMess + AEAD / WS / gRPC | 支持基础形态 | 完整支持 | 完整支持 | 完整支持 |
| VLESS + TLS / XTLS-Vision | **不支持** | 完整支持 | 完整支持 | 原生参考实现 |
| VLESS + REALITY + uTLS 指纹 | **不支持** | 完整支持 | 完整支持 | 原生参考实现 |
| Hysteria 2（UDP/QUIC + 端口跳跃） | **不支持** | 完整支持 | 完整支持 | 暂无或非主力重点 |
| AnyTLS（长度填充抗 TLS-in-TLS） | **不支持** | 新版内核支持 | 新版内核支持 | 需核对特定版本 |
| ECH（加密客户端问候）实验支持 | **不支持** | 支持配置 | 支持配置 | 支持配置 |

---

## 五、MRS 二进制规则集与 GeoSite / GeoIP 内存占用工程评测

除了协议断代之外，原版 Clash 在大型规则运行时的性能短板同样在硬件受限设备（如 64MB/128MB 内存路由器、受限的 iOS Network Extension）上被无限放大。Mihomo 引入的 **MRS**（Mihomo Rule Set） 与分层加载机制，是解决这一工程难题的关键。

### 5.1 文本 YAML 规则集为什么会拖垮启动速度与内存？

在传统 Clash 配置体系里，用户经常通过 `rule-providers` 挂载诸如 `reject`（数万条广告域名）、`cncidr`（数千条国内 IP 网段）或 `proxy`（上万条海外域名）规则。早期这些规则集全都是明文 `.yaml` 或 `.txt` 文件：

- **解析阶段高 CPU 尖峰**：每次 Mihomo 启动或重载配置，YAML 解析器必须读取数万行纯文本字符串，执行词法分析、切片分配临时字符串对象，再逐一插入内存数据结构中，最后依赖 Go GC 回收海量临时垃圾内存。在性能较弱的 ARM 路由器上，冷启动一次往往需要十余秒，峰值内存瞬间飙升至正常稳态的 2–3 倍，极易触发 Linux 内核 OOM Killer 直接杀进程。
- **文件体积庞大**：几万条域名的纯文本 YAML 动辄数 MB，不仅拉取更新消耗带宽，保存在 Flash 容量只有几十 MB 的路由器里也捉襟见肘。

### 5.2 MRS 二进制预编译规则集的工作原理

为了终结明文文本反序列化的开销，Mihomo 推出了专用的 **`.mrs`**（Mihomo Rule Set） 二进制格式（在 sing-box 生态中对应的等价物则是 **`.srs`** 二进制规则集）。

MRS 在构建阶段（通常由 GitHub Actions 在云端预先执行 `mihomo convert-ruleset`）就把文本域名与 IP 列表编译成高度紧凑的二进制索引结构：

1. **域名类型**（`behavior: domain`）：在二进制内部直接构建压缩前缀树（Trie）或后缀匹配结构。内核读取 `.mrs` 文件时，不需要再逐行切割字符和反复申请堆内存，而是直接映射读取结构化字节流，初始化耗时从数秒级骤降到 **数十毫秒级**，且驻留内存呈数倍缩减。
2. **IP 网段类型**（`behavior: ipcidr`）：内部预编译为有序基数树（Radix Tree / IPSet），匹配一条数据包目标 IP 的时间复杂度接近常数级，几乎不随规则数量增长而退化。
3. **使用边界限制**：需要注意的是，`.mrs` 仅支持纯域名（`domain`）与纯 IP 网段（`ipcidr`）两类同构规则集，不支持将 `DOMAIN-KEYWORD`、`PROCESS-NAME`、`DST-PORT` 混写在一起的 `classical`（混合经典规则）。不过在现代工程实践中，95% 以上的大体积规则恰恰就是纯域名集（如广告域名库、国内域名库、AI 域名库）和纯 IP 库（如 `cn`、`telegramcidr`、`lancidr`），把它们全部替换为 `format: mrs` 就能收获最明显的加速与省内存红利。

### 5.3 GeoSite / GeoIP 数据格式与 `memconservative` 内存调度

当你直接在 `rules:` 中书写 `GEOSITE,cn,DIRECT` 或 `GEOIP,CN,DIRECT,no-resolve` 时，Mihomo 需要加载完整的地理数据库文件（`geosite.dat`、`geoip.dat` 或 `Country.mmdb`）。这类全量库文件通常包含全球数百个国家地区和数百个互联网厂商分组，体积高达十余 MB。

Mihomo 为此提供了两个核心调优参数来控制内存占用：

```yaml
geodata-mode: true
geodata-loader: memconservative
geo-auto-update: true
geo-update-interval: 24
```

- **`geodata-loader: standard`**（默认标准模式）：将整个 `geosite.dat` 与 `geoip.dat` 解包并完整缓存进内存，查询速度极快，适合内存充裕（8GB–64GB RAM）的 Windows、macOS、Linux 桌面电脑，通常多占用几十 MB 内存无关痛痒。
- **`geodata-loader: memconservative`**（内存保守模式）：专门为 OpenWrt 软路由、树莓派以及内存敏感的移动端准备。它采用按需流式检索或最小索引策略，不再把不使用的国家和分类全量常驻堆内存，能显著削减闲置内存峰值，代价仅是单次首次查询多出微秒级开销。

**极简内存最佳实践**：如果你的设备内存极其吃紧（例如只有 64MB–128MB 可用 RAM 的路由器，或只有 50MB Network Extension 上限的 iOS 设备），甚至可以彻底不依赖庞大的 `geosite.dat`，而是全部改用“只包含需要用到的那几个分组”的按需 `.mrs` 规则集（如只挂载 `cn.mrs`、`private.mrs`、`openai.mrs`），把规则内存占用压到极致。

### 5.4 GeoSite / GeoIP 上游规则源演进与 `geox-url` 自定义策略

在实际工程配置中，许多用户会困惑为什么相同的 `GEOSITE,cn` 在不同年代的教程里行为偶尔存在细微差异。这是因为地理域名库本身也在持续演进：原版时期社区普遍使用通用格式的 `Country.mmdb` 与早期文本派生的 `geosite.dat`；进入 Clash.Meta 与 Mihomo 时代后，内核开始原生适配多数据源融合架构，主流社区逐步形成以 `MetaCubeX/meta-rules-dat`（专门为 Mihomo 优化并同步编译输出 `.mrs`、`.dat` 与 `.db` 格式）以及 `Loyalsoldier/v2ray-rules-dat` 为代表的高频更新上游。

Mihomo 允许管理员通过 `geox-url` 字段显式接管这几类基础数据库文件的拉取来源：

```yaml
geodata-mode: true
geodata-loader: memconservative
geo-auto-update: true
geo-update-interval: 24
geox-url:
  geoip: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@release/geoip.dat"
  geosite: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@release/geosite.dat"
  mmdb: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@release/country.mmdb"
```

在路由器或无桌面 Linux 主机上，建议将 `geo-update-interval` 控制在 24 至 168 小时之间，避免频繁覆盖磁盘闪存。同时，在内存仅有 64MB–128MB 的嵌入式路由器上，尽量避免在同一份配置文件里既启用全量 `geosite.dat`、又叠加数十个大型明文 `classical` 规则集，因为两者叠加极易突破硬件物理内存上限；改用纯 `.mrs` 按需规则集后，即便只有几十兆可用内存的设备也能保持长期稳定不重启。

---

## 六、TUN 协议栈与嗅探引擎：`system`、`gvisor` 与 `mixed` 的底层差异

随着桌面开发工具、CLI 客户端、Docker 容器和游戏联机对代理接管需求的普及，**TUN 虚拟网卡** 已成为现代代理内核比拼稳定性的核心战场。理解 Mihomo 中 `tun.stack` 三个可选值的底层机制，能帮你直接解决 80% 的 TUN 断流、高 CPU 占用或端口回环问题。

```yaml
tun:
  enable: true
  stack: mixed          # 可选 system / gvisor / mixed
  dns-hijack:
    - "any:53"
    - "tcp://any:53"
  auto-route: true
  auto-detect-interface: true
```

### 6.1 三种协议栈的工程机制对比

| 协议栈模式 | 数据包处理路径 | 吞吐与延迟表现 | CPU 与内存特征 | 适用场景与典型坑点 |
|---|---|---|---|---|
| `system` | 直接使用宿主机操作系统的内核 TCP/IP 协议栈（Windows Wintun 配合系统栈、macOS `utun`、Linux 内核转发） | 吞吐性能最高，大流量测速最容易跑满千兆宽带，几乎无额外协议封包转换延迟 | CPU 与内存占用最低，最省电 | 适合绝大多数 Windows 与 macOS 主力桌面设备；但在部分定制 Linux 容器或存在严格本地防火墙钩子的环境下，可能与系统防火墙规则冲突 |
| `gvisor` | 数据包从虚拟网卡进入后，全部在用户态由 Go 语言编写的 gVisor 网络协议栈完成 TCP 状态机重组与 UDP 拆包 | 兼容性与隔离性极强，不依赖宿主机内核特定网桥特性，极端网络环境下稳定性稳健 | 高并发下载（如 BT 或多线程测速）时用户态内存拷贝较多，CPU 与内存峰值高于 `system` | 适合 Docker 容器内部署、无高权限内核网络调优的受限环境，或用于解决特定 Windows 网卡驱动与 `system` 栈不兼容的蓝屏/断流问题 |
| `mixed` | 混合架构：**TCP 流量交由 `system` 系统栈处理以榨取高吞吐，UDP 流量交由 `gvisor` 用户态栈处理以规避不同系统对 UDP NAT 映射的奇葩限制** | TCP 高速下载与流媒体播放表现接近 `system`，同时 UDP 语音通话、QUIC（Hysteria 2 / HTTP3）与 DNS 劫持极其稳定 | 综合资源消耗适中，处于前两者之间的甜点区间 | **Mihomo 当前在桌面客户端（如 Clash Verge Rev）上的首选推荐默认栈** |

### 6.2 `sniffer` 嗅探引擎如何与 TUN + Fake-IP 协同工作？

在开启 TUN 模式后，内核面对的一个巨大挑战是：**很多应用程序并不走系统常规 DNS，而是自带了 DoH（例如 Chrome 安全 DNS）、或者直接向硬编码的 IP 地址发起连接**（例如部分即时通讯软件或游戏）。当数据包进入 TUN 网卡时，内核看到的只有“目标 IP:端口”，没有域名，这就导致基于域名的规则（如 `DOMAIN-SUFFIX,openai.com`）面临失效风险。

Mihomo 的 `sniffer` 模块通过在握手阶段拦截前几个数据包来破解这一难题：

1. **TLS SNI 提取**：识别 TLS ClientHello 报文中的 SNI 字段，还原出客户端真正想访问的域名。
2. **HTTP Host 提取**：识别明文 HTTP 请求头中的 `Host:` 字段。
3. **QUIC 帧解密提取**：解析 UDP 443 端口的 QUIC Initial 报文（使用公开固定盐值解密初始载荷）以提取内部的 SNI 域名，这对于现代浏览器默认开启 HTTP/3 访问 Google / YouTube / Cloudflare 站点至关重要。
4. **`skip-domain` 白名单避坑**：某些使用私有加密握手或对证书强校验的系统推送服务（如 Apple Push `Mijia`、`push.apple.com` 等）若被错误嗅探改写目标可能会引起异常，因此生产配置中通常会配合 `skip-domain` 跳过这些特殊域名。

---

## 七、三大现代内核横向对比：Mihomo vs sing-box vs Xray-core

当你在客户端列表里同时看到 Clash、sing-box 与 v2rayN 时，很容易疑惑它们之间究竟是不是竞争淘汰关系。事实上，2026 年的三大现代开源内核各有极其清晰的生态定位，没有谁能单方面取代另外两个。

| 对比维度 | Mihomo（原 Clash Meta） | sing-box | Xray-core |
|---|---|---|---|
| 核心开发语言 | Go | Go | Go |
| 配置文件语法 | YAML（强可读性，支持锚点、别名、外部客户端 JS/Merge 覆写） | 严格 JSON（强类型结构化，无隐式行为，对程序生成极度友好） | 模块化 JSON（支持分片配置与路由对象） |
| 策略组与交互生态 | 原生内建 `select`、`url-test`、`fallback`、`load-balance` 策略组及成熟 External Controller RESTful API（支持 Yacd / MetaCubeXD） | 原生支持 `selector` 与 `urltest`，通过 `clash_api` 兼容部分面板，但核心设计哲学偏重配置确定性 | 以底层路由出站标签（`outboundTag`）和负载均衡器为主，传统交互重度依赖外部 GUI（如 v2rayN）封装 |
| 规则集二进制格式 | `.mrs`（Mihomo Rule Set） | `.srs`（sing-box Rule Set） | `.dat`（`geosite.dat` / `geoip.dat`） |
| 新协议研发引领度 | 紧跟社区前沿，第一时间兼容主流新协议与机场刚需特性 | 更新节奏极快，协议体系极其完整统一，原生支持服务端与客户端双向部署 | **底层传输协议创新源头**（VLESS、XTLS-Vision、REALITY、SplitHTTP/XHTTP 等均首发于此） |
| 内存占用与移动端表现 | 桌面与中高配软路由表现极佳；通过 `.mrs` 与 `memconservative` 可大幅瘦身 | **全平台内存控制与模块化架构标杆**，在 iOS/Android 与低配路由器上表现尤为轻盈 | 偏重传输隧道本身的性能与抗探测极限，规则路由生态相对简洁 |
| 中文机场订阅开箱度 | **最高**：绝大多数支持第三方客户端的中文机场直接原生提供 Clash/Mihomo 订阅 URL | 中高：部分现代机场开始同时下发 sing-box JSON，也可通过客户端或本机转换工具适配 | 多以 Base64 URI 节点订阅形式由 v2rayN/v2rayNG 消费，需注意格式对应 |

### 7.1 一句话总结三者架构哲学差异

- **Mihomo 是**“策略路由与 Clash YAML 生态的集大成者”：如果你每天需要面对几十上百个机场节点，依赖复杂的香港自动测速、AI 地区隔离、流媒体分组以及可视化的 Yacd / MetaCubeXD 连接面板，Mihomo 的配置文件语义与机场生态成熟度依然无人能出其右。
- **sing-box 是**“面向未来的统一通用代理平台”：由 SagerNet 社区打造的 sing-box 从零开始用统一抽象重写了入站、出站、DNS 与规则引擎，消除了历史包袱，在全平台官方客户端、极低内存运行以及复杂路由编排（如 `auto_redirect` nftables 透明代理）方面极具工程美感。
- **Xray-core 是**“底层抗探测与协议创新的实验室与基石”：如果你自己购买境外 VPS 搭建个人节点，追求最前沿的 VLESS + XTLS-Vision + REALITY 或 XHTTP 抗封锁特性，服务端与硬核单节点客户端往往绕不开 Xray-core。

---

## 八、2026 年主流客户端与底层内核映射全景

为了让选型彻底落地，下表将本站 [28 款客户端档案库](/clients/) 中最核心的跨平台与路由器软件，按其底层引擎阵营进行精准映射（全部名称与官方入口均经过核对，谨防同名山寨包）：

| 底层内核阵营 | 代表性客户端（站内档案） | 覆盖平台 | 官方项目核验入口 | 核心选型建议 |
|---|---|---|---|---|
| Mihomo / Clash Meta | [Clash Verge Rev](/clients/clash-verge-rev/) | Windows / macOS / Linux | [GitHub 官方仓库](https://github.com/clash-verge-rev/clash-verge-rev) | 桌面端综合实力最均衡的首选开源端，支持服务模式 TUN 与 JS 覆写 |
| Mihomo / Clash Meta | [FlClash](/clients/flclash/) | Windows / Android / macOS / Linux | [GitHub 官方仓库](https://github.com/concord-net/FlClash) | 基于 ClashMeta，桌面与手机端操作逻辑一致（注意原仓库已迁至 `concord-net/FlClash`） |
| Mihomo / Clash Meta | [Clash Nyanpasu](/clients/clash-nyanpasu/) | Windows / macOS / Linux | [GitHub 官方仓库](https://github.com/LibNyanpasu/clash-nyanpasu) | 支持多内核管理与配置链增强，适合喜欢细粒度微调的桌面玩家 |
| Mihomo / Clash Meta | [Clash Party](/clients/clash-party/) | Windows / macOS / Linux | [GitHub 官方仓库](https://github.com/mihomo-party-org/clash-party) | 由原 Mihomo Party 更名而来，界面友好，按旧教程升级前建议先备份配置 |
| Mihomo / Clash Meta | [Clash Mi](/clients/clash-mi/) | Windows / Android / iOS / macOS / Linux | [GitHub 官方仓库](https://github.com/KaringX/clashmi) | 五平台统一覆盖的 Mihomo 系工具（注意与同作者的 sing-box 系 Karing 区分） |
| Mihomo / Clash Meta | [Clash Meta for Android](/clients/clash-meta-for-android/) | Android | [GitHub 官方仓库](https://github.com/MetaCubeX/ClashMetaForAndroid) | 官方包名 `com.github.metacubex.clash.meta`，纯正轻量的 Android 规则隧道客户端 |
| Mihomo / Clash Meta | [OpenClash](/clients/openclash/) | OpenWrt | [GitHub 官方仓库](https://github.com/vernesong/OpenClash) | OpenWrt 老牌主力 Clash 透明代理插件，部署后记得切换内置 Meta（Mihomo）核心 |
| Mihomo / Clash Meta | [Nikki](/clients/nikki/) | OpenWrt | [GitHub 官方仓库](https://github.com/nikkinikki-org/OpenWrt-nikki) | 新一代轻量原生 Mihomo 插件，官方明确要求 OpenWrt 不低于 24.10、Linux 内核不低于 5.13 及 `firewall4` |
| sing-box | [Karing](/clients/karing/) | Windows / Android / iOS / macOS / Linux | [GitHub 官方仓库](https://github.com/KaringX/karing) | 底层基于 sing-box，同时对 Clash YAML 路由规则与 sing-box JSON 具备良好适配 |
| sing-box + Xray | [Hiddify](/clients/hiddify/) | Windows / Android / iOS / macOS / Linux | [GitHub 官方仓库](https://github.com/hiddify/hiddify-app) | 跨平台极简配置导入工具，适合偏爱自动选优与极简界面的用户 |
| sing-box 官方系列 | [SFA](/clients/sing-box-android/) / [SFI](/clients/sing-box-ios/) / [SFM](/clients/sing-box-macos/) / [Desktop](/clients/sing-box-desktop/) | Android / iOS / macOS / Windows / Linux | [sing-box 官方客户端目录](https://sing-box.sagernet.org/clients/) | 官方原生图形客户端家族，直接消费标准 sing-box JSON 配置，轻巧低耗 |
| sing-box（路由器） | [HomeProxy](/clients/homeproxy/) | OpenWrt / ImmortalWrt | [GitHub 官方仓库](https://github.com/immortalwrt/homeproxy) | 面向 ImmortalWrt（ARM64/AMD64）的现代 sing-box 透明代理，不承诺适配全部第三方 OpenWrt 分支 |
| Xray + sing-box | [v2rayN](/clients/v2rayn/) / [v2rayNG](/clients/v2rayng/) | 桌面三端 / Android | [v2rayN 官方仓库](https://github.com/2dust/v2rayN) | 通用节点链接（VLESS/Trojan/SS/Hysteria 2）与 Xray 核心生态的绝对主力 |
| Apple 独立兼容端 | [Stash](/clients/stash/) / [Shadowrocket](/clients/shadowrocket/) / [Potatso](/clients/potatso/) | iOS / iPadOS | 见各自 App Store 正版产品页 | Stash 高度兼容 Clash YAML 策略组与覆写；Potatso 当前商店资料亦已标注兼容 Mihomo；Shadowrocket 偏重通用节点与自有规则体系 |

### 8.1 最终决策建议：普通用户与进阶玩家的内核切换路径

1. **如果你目前还在电脑上运行老版 Clash for Windows 或 ClashX**：立刻备份当前的自定义规则与节点订阅 URL，卸载旧软件，迁移到 [Clash Verge Rev](/clients/clash-verge-rev/) 或 [FlClash](/clients/flclash/)。原有的 Clash 订阅链接可以直接无缝导入，而你将立即解锁 VLESS、REALITY、Hysteria 2、AnyTLS、MRS 规则与现代 Sniffer 能力。
2. **如果你是手机多开党或路由器折腾党**：Android 放弃已归档的旧工具直接用 FlClash 或 Clash Meta for Android；OpenWrt 路由器新装系统（24.10+）可优先对比 [Nikki](/clients/nikki/) 与 [OpenClash](/clients/openclash/)，注意开启 `memconservative` 与 `.mrs` 规则集以压低内存占用。
3. **如果你打算系统化编排个人分流规则**：在理解完内核与协议能力之后，下一步最值得掌握的就是如何用现代 Mihomo 规则引擎把国内直连、香港低延迟测速与 AI/流媒体节点彻底隔离——请继续阅读 [Clash 分流规则配置详解：Rule-Providers、国内直连与 AI 专属策略组](/clash/routing-rules/)。

### 8.2 从原版 Clash / ClashX 平滑迁移的五步工程检查单

如果你或团队成员的电脑里仍然遗留着 2023 年之前的老旧原版客户端与手写配置文件，建议严格按以下五步完成无损迁移，避免旧字段导致新内核报错拒绝启动：

1. **提取核心资产而非整目录拷贝**：首先导出或复制保存你原有的机场订阅 URL，以及你自己手写的自定义域名规则列表；不要把老版 Clash for Windows 安装目录下的整个缓存文件夹直接复制到新软件中，因为老版的 `cfw-settings`、`parsers` 预处理脚本语法与现代 Mihomo 客户端并不兼容。
2. **清理已废弃或冲突的旧配置字段**：如果是一份手动维护的本地 YAML，检查并移除原版闭源 Premium 时代特有的旧 `script:`（Python/Starlark 规则脚本段）与部分老版客户端专属 `cfw-bypass` 占位配置；在现代 Mihomo 中，内网绕过统一交给 `tun` 与 `rules` 处理，订阅自动加工则交给客户端覆写脚本。
3. **验证配置语法合法性**：对于 Linux 服务器、OpenWrt 路由器或高级桌面玩家，在正式覆盖线上配置文件之前，可以使用命令行参数 `mihomo -t -f config.yaml` 对新配置做一次离线预检（Dry-Run 语法校验）。只要终端输出 `configuration file config.yaml test is successful`，即说明所有 `proxies`、`rule-providers`、`dns` 与 `rules` 字段均可被当前内核版本无误解析。
4. **分阶段启用新协议与 MRS 规则**：确认基础连通性恢复后，再将订阅参数切换为包含 VLESS、REALITY 或 Hysteria 2 的完整输出，并逐步把旧的明文 YAML `rule-providers` 替换为 `format: mrs` 二进制规则集，观测内存下降与加载提速效果。
5. **彻底卸载老旧客户端并清理残留端口与服务**：完成迁移后，务必在系统软件列表卸载停更的原版软件，检查操作系统代理设置与 Windows 服务列表中是否残留了旧版虚拟网卡服务（如早期未卸载干净的旧版 Clash Service），防止双服务争抢监听端口或劫持本地路由表。详情可对照 [系统代理冲突排查手册](/help/system-proxy-conflict/) 逐项核对。
