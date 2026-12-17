---
title: "Clash 分流规则配置详解：Rule-Providers、国内直连与 AI 专属策略组"
h1: "Clash 分流规则配置详解：Rule-Providers、国内直连与 AI 专属策略组"
breadcrumbTitle: "Clash 分流规则配置详解"
description: "掌握 Mihomo 自上而下短路求值顺序，精通 PROCESS-NAME、RULE-SET（MRS 二进制）、GEOSITE、GEOIP 与 no-resolve 防泄露原理，直接套用分离 CN 直连、香港低延迟 url-test、新日美 AI 专属组及流媒体解锁组的生产级 YAML 与 Clash Verge Rev JavaScript 覆写脚本。"
category: "Clash 技术专题"
evidenceBadge: "规则工程与脚本实战"
sourceNote: "客户端知识库 V2.0 + Mihomo 官方规则规范 + 生产环境排错实务"
schemaType: "TechArticle"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "Clash 规则列表是从上往下匹配还是谁更精确谁优先？"
    a: "Clash 与 Mihomo 严格按照 rules 数组从上往下依次匹配并执行短路求值，一旦某条规则命中就立即停止后续匹配并转发流量。因此越精准、优先级越高的规则（如内网 CIDR、进程名、AI 专属域名、广告拦截）必须排在最上方，而 GEOSITE,cn、GEOIP,CN 与兜底的 MATCH 必须放在底部。"
  - q: "为什么 GEOIP,CN,DIRECT,no-resolve 后面一定要加上 no-resolve 参数？"
    a: "如果不加 no-resolve，当客户端收到一个域名请求时，内核会在执行到这条 GEOIP 规则的瞬间强制在本地触发一次真实 DNS 解析，只为了拿回 IP 去比对归属地。这不仅会拖慢每个代理域名的首包连接速度，还会导致海外域名向本地 DNS 泄露查询意图；加上 no-resolve 后，内核只在请求本来就是纯 IP 或已经拥有解析结果时才检查该 IP 规则。"
  - q: "为什么不能把 ChatGPT、Claude 或 Gemini 放进 load-balance 负载均衡策略组？"
    a: "load-balance 会把同一用户在几秒内发出的并发请求分散到多个不同节点的出口 IP 上。OpenAI、Anthropic、Google 以及海外银行和流媒体风控系统一旦检测到同一账号会话在短时间内频繁跨越不同自治系统甚至不同国家 IP 跳变，就会立即触发人机验证、会话吊销甚至账号封禁。AI 组必须使用 select 手动固定或长周期 fallback。"
  - q: "香港节点的 url-test 策略组经常在几个节点之间来回切换导致网页断连怎么办？"
    a: "这是容差值（tolerance）过小或测速间隔（interval）过短引起的抖动切线。在 Mihomo 的 url-test 策略组中，建议将 interval 设为 300 秒（5 分钟），并将 tolerance 容差设为 50 到 80 毫秒，只有当备选节点比当前节点快出 50 毫秒以上时才触发切换，大幅降低频繁断流概率。"
  - q: "我在 Clash Verge Rev 里直接修改订阅 YAML 后，为什么第二天全部恢复原样了？"
    a: "因为订阅文件会在自动更新或手动刷新时被机场服务器返回的最新 YAML 整体覆写。所有持久化个性化规则、新增 AI 策略组和 DNS 微调都应该通过客户端的全局扩展脚本（JavaScript Script）或合并配置（Merge YAML）注入，每次订阅更新后客户端会自动重跑覆写逻辑。"
  - q: "rule-providers 中 format: mrs 和 format: yaml 有什么区别？"
    a: "yaml 格式是明文文本列表，包含数万条规则时加载慢且内存开销高；mrs 是 Mihomo 专用的预编译二进制规则集，启动解析速度在数十毫秒级，占用内存大幅降低，且支持自动定期远程更新。只要行为类型属于纯域名（domain）或纯网段（ipcidr），就应该优先选用 mrs 格式。"
  - q: "同时写了 GEOSITE,cn,DIRECT 和 GEOIP,CN,DIRECT,no-resolve 会冲突吗？"
    a: "不会冲突，反而构成标准双保险。GEOSITE,cn,DIRECT 在域名层就能秒级拦截绝大部分中国大陆主流网站与 CDN 走直连；对于极少数未被域名库收录的小众国内站点或纯 IP 发起的国内连接（例如部分桌面软件或 P2P 传输），下方的 GEOIP,CN,DIRECT,no-resolve 会完成二次兜底直连。"
  - q: "为什么规则里已经把 openai.com 分流到美国节点，打开 ChatGPT 桌面端依然提示地区不可用？"
    a: "常见原因有三点：一是桌面 App 不遵循系统代理，必须开启 TUN 模式；二是客户端开启了本地 DNS 缓存或网页之前用香港 IP 登录过，需清理浏览器 Cookie 并重启应用；三是部分登录鉴权域名（如 auth0.com、oaistatic.com、oaiusercontent.com）未同步放进 AI 规则组，导致主站走美国而静态或验证接口走了默认香港组。"
  - q: "使用远程 rule-providers 时，第一次启动如果规则文件下载失败怎么办？"
    a: "如果规则源位于 GitHub Raw 且当前机器尚未连上代理，就会出现先有鸡还是先有蛋的拉取失败问题。解决方式是在 rule-providers 中使用可直连的国内镜像源、开启 proxy 字段指定通过某个节点拉取，或在首次运行前保持基础规则可用并点击面板中的规则集更新按钮。"
relatedLinks:
  - label: "返回 Clash 梯子完全指南"
    href: "/clash/"
  - label: "Clash 订阅导入与配置新手教程"
    href: "/clash/subscription-guide/"
  - label: "Clash 内核演进：Mihomo 与 sing-box"
    href: "/clash/mihomo-core/"
  - label: "TUN 模式与 DNS 原理百科"
    href: "/wiki/tun-and-dns/"
  - label: "原生 IP 与流媒体解锁百科"
    href: "/wiki/native-ip/"
  - label: "DNS 泄露与劫持排查指南"
    href: "/help/dns-leak-hijack/"
  - label: "Clash Verge Rev 官方档案"
    href: "/clients/clash-verge-rev/"
---

# Clash 分流规则配置详解：Rule-Providers、国内直连与 AI 专属策略组

## 一、分流工程总览：为什么“买好节点却体验差”往往卡在规则引擎

很多用户在买到一条延迟低、带宽足的优质专线机场后，实际体验依然不尽如人意：国内网银和支付宝偶尔报错、微信图片转圈、ChatGPT 频繁弹出“当前地区不支持或触发风控”，而月度 200 GB 套餐却在几天内莫名其妙见底。

这 90% 不是节点服务器的问题，而是 **分流规则**（Routing Rules） 与 **策略组**（Proxy Groups） 架构失配所致。一个合格的现代 Mihomo 分流体系，必须同时完成四项工程目标：

1. **内网与国内全直连**（CN DIRECT）：所有局域网设备访问、国内主流网站、国内 CDN、微信支付宝与银行系统一律不经过任何境外节点，确保零延迟且不消耗机场付费流量。
2. **日常浏览低延迟自动择优**（HK Auto）：把 Google 搜索、GitHub 代码拉取、技术文档与常规国际网站交给香港、台湾等低延迟亚洲节点集群，用带有容差保护的 `url-test` 自动切换。
3. **高风控 AI 与金融业务物理隔离**（AI Select）：明确将 OpenAI（ChatGPT）、Anthropic（Claude）、Google Gemini、Perplexity 与海外支付入口从香港节点剥离，强制绑定到新加坡、日本或美国且 **手动固定出口**（`select`），严禁跨区或高频轮询跳 IP。
4. **流媒体解锁按需分组**（Streaming）：让 Netflix、Disney+ 与 YouTube 各自指向具备原生流媒体解锁能力或大带宽低倍率特性的地区节点组。

<DataVisualCharts mode="topology" />

---

## 二、Mihomo 规则匹配顺序与短路求值完整链路

配置分流规则的第一铁律，是彻底摒弃“谁写得更长谁优先”的错觉。在 Mihomo（及原版 Clash）内核中，`rules:` 列表采用的是严格 **自上而下顺序遍历、首次命中即短路终止**（Short-Circuit Evaluation） 的执行机制。

当一个数据包或连接请求穿过入站与嗅探器抵达规则引擎时，内核会从 `rules:` 的第 1 行开始逐条比对。只要某一行返回真，内核就立刻将连接移交给该行指定的策略组（如 `DIRECT`、`REJECT` 或 `🤖 AI 专用`），后面的成千上万行规则全部跳过不再检查。

### 2.1 工程级规则排序金字塔（从顶部到底部）

为了保证规则既不误伤、也不出现 DNS 泄露或性能瓶颈，生产环境的 `rules:` 排序应当严格遵循以下八层金字塔结构：

1. **第 1 层：本机进程白名单或特定进程定向**（`PROCESS-NAME` / `PROCESS-PATH`） — 只在桌面端与 Android 生效，用于强制指定 BT 下载器直连、SSH 工具直连，或确保某个不走域名的专属客户端定向转发。
2. **第 2 层：私有地址与局域网绕过**（`RULE-SET` 私有库 / `GEOIP,LAN` / `IP-CIDR` 内网段） — 把 `127.0.0.0/8`、`10.0.0.0/8`、`172.16.0.0/12`、`192.168.0.0/16` 与 `.local` / `.lan` 域名第一时间放行 `DIRECT`，防止访问路由器后台、NAS 或公司内网时走代理超时。注意此类 IP 规则建议带上 `no-resolve`。
3. **第 3 层：广告与遥测拦截**（`RULE-SET,category-ads-all,REJECT`） — 只有放在所有代理和直连白名单之上（同时注意排在必要的业务白名单之下），拦截规则才能在命中业务分流前截断广告请求。
4. **第 4 层：高优先级个人精确域名覆写**（`DOMAIN` / `DOMAIN-SUFFIX` / `DOMAIN-KEYWORD`） — 用来覆盖远程规则集尚未收录的新兴域名、强制修正机场规则中的误判，或为个人自建服务器域名放行直连。
5. **第 5 层：专项业务远程规则集**（`RULE-SET`） — 按严格业务紧迫性依次排列：**AI 平台（OpenAI / Claude / Gemini）→ 开发者生态（GitHub）→ 即时通讯（Telegram）→ 流媒体（Netflix / Disney+ / YouTube）→ 通用海外代理白名单**（Proxy / Geolocation-!cn）。把 AI 放在通用代理规则之前极其关键，否则像 `chatgpt.com` 可能会被下方的通用“海外网站”规则提前截胡，错误送往香港节点！
6. **第 6 层：苹果与微软等跨国大厂国内 CDN 优化**（`RULE-SET,apple-cn` / `microsoft-cn`） — 让 iCloud 中国区、App Store 大文件下载、Windows Update 与 OneDrive 国内高速边缘服务器直连本地宽带，避免几 GB 系统更新走光机场流量。
7. **第 7 层：国内直连双保险**（`GEOSITE,cn` / `RULE-SET,cn` + `GEOIP,CN,DIRECT,no-resolve`） — 先在域名层匹配中国大陆常见域名，再对纯 IP 连接或遗漏域名用带 `no-resolve` 的国内 IP 库兜底直连。
8. **第 8 层：兜底策略**（`MATCH,🚀 节点选择`） — 位于规则表绝对最后一行，捕获前面七层全部未命中的未知海外小众站点，统一送入日常代理主力策略组。

### 2.2 Mihomo 全量规则关键字语法与匹配代价对照表

| 规则类型 | 标准写法示例 | 匹配对象与数据结构 | 性能开销与注意事项 |
|---|---|---|---|
| `DOMAIN` | `DOMAIN,api.openai.com,🤖 AI 专用` | 精确完整域名匹配（哈希表查找） | 极快（O(1)），最适合单点微调与应急修正 |
| `DOMAIN-SUFFIX` | `DOMAIN-SUFFIX,anthropic.com,🤖 AI 专用` | 域名后缀匹配，同时匹配主域与所有子域名 | 极快，最推荐手写覆盖的规则形式 |
| `DOMAIN-KEYWORD` | `DOMAIN-KEYWORD,claude,🤖 AI 专用` | 子串关键词匹配，域名任意位置包含即命中 | 中等开销，容易误伤包含相同词根的无关域名，慎用于通用词 |
| `DOMAIN-REGEX` | `DOMAIN-REGEX,^stun\..*,DIRECT` | Go 正则表达式匹配域名 | 开销较高，仅在常规后缀无法表达动态命名规律时使用 |
| `PROCESS-NAME` | `PROCESS-NAME,qbittorrent.exe,DIRECT` | 发起连接的本地可执行程序名称（区分大小写/平台） | 桌面端极好用，但在路由器透明代理环境下无效（路由器看不到终端进程名） |
| `RULE-SET` | `RULE-SET,openai,🤖 AI 专用` | 引用 `rule-providers` 中声明的本地或远程规则集（强烈推荐 `.mrs`） | 极快（尤其是二进制 `.mrs`），大型规则组织的核心手段 |
| `GEOSITE` | `GEOSITE,cn,DIRECT` | 直接检索本地 `geosite.dat` 地理域名数据库分组 | 需开启 `geodata-mode: true`；注意内存受限设备开启 `memconservative` |
| `IP-CIDR` / `IP-CIDR6` | `IP-CIDR,91.108.56.0/22,📲 Telegram,no-resolve` | IPv4 / IPv6 网段匹配 | 遇到域名请求时，**几乎所有情况都应附带 `no-resolve`** |
| `GEOIP` | `GEOIP,CN,DIRECT,no-resolve` | 检索本地 `geoip.dat` 或 MMDB 国家归属 IP 库 | 务必加 `no-resolve` 并放在域名规则下方 |
| `DST-PORT` | `DST-PORT,22,DIRECT` | 目标 TCP/UDP 端口号 | 常用于强制 SSH(22) 直连、SMTP 邮件端口分流或屏蔽 QUIC UDP 443 |
| `NETWORK` | `NETWORK,udp,DIRECT` | 匹配传输层协议 `tcp` 或 `udp` | 可与 `AND` 逻辑组合使用，例如阻断特定应用走 UDP 强制降级回 TCP |
| `MATCH` | `MATCH,🐟 漏网之鱼` | 无条件全匹配兜底规则 | **必须放在 `rules:` 绝对最后一行**，其后任何规则都永远不会被执行 |

### 2.3 进阶规则语法：`AND`/`OR`/`NOT` 逻辑组合与 `SUB-RULE` 子规则树

当单一维度的域名或端口规则无法满足精细控制需求时，Mihomo 提供了原版 Clash 不具备的布尔逻辑组合规则与子规则嵌套引擎，非常适合处理两类真实痛点：

1. **精准阻断 HTTP/3（QUIC UDP 443）解决视频卡顿**：部分宽带运营商在晚高峰对跨省或跨境 UDP 流量实施激进丢包限速，而 YouTube、Chrome 默认优先通过 UDP 443 端口尝试 QUIC 协议，导致视频加载转圈。此时可以在 `rules` 中写入一条基于 `AND` 组合的拒绝规则：

```yaml
rules:
  - AND,((NETWORK,UDP),(DST-PORT,443),(RULE-SET,youtube)),REJECT
```

当客户端尝试用 UDP 443 连接 YouTube 时，这条组合规则会瞬间返回 `REJECT`，浏览器在数十毫秒内自动平滑回退到更稳定的 TCP TLS 隧道，而不会误杀正常的语音通话或游戏 UDP 流量。

2. **用 `SUB-RULE` 构建结构化多条件分支**：在大型规则表中，如果你需要对同一个来源网段或同一个规则集做多路细分（例如“来自公司内网 IP 的流量中，访问开发域名走节点 A，其余走直连”），传统平铺写法极易写出大量重复规则。利用 `sub-rules` 可以先用主规则命中大类，再进入子规则树二次分发，让主规则表保持极高可读性与匹配速度。需要注意的是，子规则内部同样遵循自上而下短路求值原则，且子规则末尾通常也应保留 `MATCH` 兜底，防止匹配悬空回落错误。

---

## 三、`no-resolve` 参数与 DNS 分流防泄露机制

如果只记住一条关于 Clash 规则的高阶知识点，那一定是：**为什么绝大多数 `IP-CIDR` 与 `GEOIP` 规则末尾都必须加上 `,no-resolve`，以及它如何与 `dns:` 模块协同防止 DNS 泄露**。

### 3.1 不加 `no-resolve` 会发生什么“灾难性连锁反应”？

假设你的 `rules:` 列表里把 `GEOIP,CN,DIRECT` 写在了中间靠上的位置，而且 **忘记加 `no-resolve`**。现在你在浏览器里输入一个并没有命中上面任何域名规则的海外小众网站 `rare-research.org`：

1. 当浏览器在 System Proxy 或 Fake-IP TUN 模式下把 `rare-research.org` 交给 Mihomo 时，此时内核手里只有域名，根本不知道它的真实 IP。
2. 规则引擎自上而下扫描到 `GEOIP,CN,DIRECT` 这一行时，发现规则要求核对 IP 国家归属，于是 **强行暂停规则匹配，立刻在本地向默认 DNS 发起一次同步解析查询**！
3. 如果你的本地默认 DNS 是国内宽带 DNS（或配置不当），`rare-research.org` 的查询请求就在这一步直接暴露给了本地运营商（即发生了典型的 **DNS 泄露**），甚至拿回一个被污染的虚假 IP；同时，每次连接都要白白等待一次额外的本地 DNS 往返，导致所有未在前面命中的海外网站加载额外慢上几十到几百毫秒。

而当你加上 `,no-resolve` 之后（例如 `GEOIP,CN,DIRECT,no-resolve`）：

- 当请求带着“域名”经过这一行时，内核不会为了这条 IP 规则去强行解析 DNS，而是 **直接跳过它**，继续向下走完域名规则直到命中代理或 `MATCH`；真实域名解析交由远端代理服务器完成，零本地 DNS 泄露。
- 只有当客户端发出的请求本身就是一个 **纯 IP 连接**（例如 Telegram 客户端直连服务器 IP、游戏直连 IP、或者在 `Redir-Host` 模式下前序步骤已经查出过真实 IP）时，内核才会利用已有 IP 去比对这条 `GEOIP,CN` 规则，精准放行国内 IP 直连。

### 3.2 `dns:` 模块与 `respect-rules` 的黄金配合

为了让 **域名规则** 与 **DNS 解析** 彻底对齐（即：国内域名必须用国内 DNS 解析出最快的本地 CDN 节点，代理域名绝不触碰国内 DNS），生产级 Mihomo 配置推荐开启 `fake-ip` 并配合 `respect-rules: true`（或清晰的 `nameserver-policy`）：

```yaml
dns:
  enable: true
  ipv6: false
  listen: 0.0.0.0:1053
  enhanced-mode: fake-ip
  fake-ip-range: 198.18.0.1/16
  fake-ip-filter-mode: blacklist
  fake-ip-filter:
    - "+.lan"
    - "+.local"
    - "time.*.com"
    - "ntp.*.com"
    - "+.pool.ntp.org"
    - "localhost.ptlogin2.qq.com"
    - "+.msftconnecttest.com"
    - "+.msftncsi.com"
  respect-rules: true
  proxy-server-nameserver:
    - https://223.5.5.5/dns-query
    - https://119.29.29.29/dns-query
  direct-nameserver:
    - https://223.5.5.5/dns-query
    - https://119.29.29.29/dns-query
  nameserver:
    - https://1.1.1.1/dns-query
    - https://8.8.8.8/dns-query
  nameserver-policy:
    "geosite:cn,private":
      - https://223.5.5.5/dns-query
      - https://119.29.29.29/dns-query
```

这段配置中有三个关键工程细节：

1. **`proxy-server-nameserver`**：专门用来解析机场服务器自身域名（比如节点配置里的 `hk01.example.com`），强制走国内 DoH，防止“想连接代理节点却先需要通过代理去查节点域名”的死锁问题。
2. **`direct-nameserver` + `nameserver-policy`**：所有被规则判定为 `DIRECT` 或命中 `geosite:cn` 的域名，全部使用阿里 DNS (`223.5.5.5`) 与腾讯 DNSPod (`119.29.29.29`) 的加密 DoH 解析，确保国内淘宝、B站、阿里云等站点拿到就近的本地运营商 CDN IP。
3. **`fake-ip-filter`**：把局域网域名、NTP 时间校对服务器、Windows 网络连通性探测域名（避免任务栏显示无 Internet 访问黄叹号）以及腾讯 QQ 本地快速登录域排除出 Fake-IP，让它们返回真实 IP。

想深入探究 TUN 模式下的 DNS 劫持链路，可延伸阅读 [TUN 模式与 DNS 原理百科](/wiki/tun-and-dns/) 与 [DNS 泄露与劫持排查指南](/help/dns-leak-hijack/)。

---

## 四、Rule-Providers 架构详解：MRS 二进制与 YAML 文本规则集实战

在旧教程时代，配置文件里动辄复制粘贴五千行规则，不仅文件臃肿、难以维护，而且规则过期后无法自动同步。现代 Mihomo 推荐完全通过 `rule-providers` 托管外部预编译规则库，并统一选用 **`format: mrs`**（Mihomo Rule Set 二进制格式）。

### 4.1 为什么 2026 年 `rule-providers` 应全面转向 `.mrs`？

| 特性对比 | `format: yaml`（传统文本规则集） | `format: mrs`（二进制预编译规则集） |
|---|---|---|
| 支持的 `behavior` 类型 | `domain`、`ipcidr`、`classical` | `domain`（纯域名集）、`ipcidr`（纯 IP 网段集） |
| 冷启动反序列化速度 | 解析数万行 YAML 文本耗时数秒，弱性能路由器耗时更久 | 直接加载预编译 Trie/Radix 树字节流，通常在 **几十毫秒内完成** |
| 内存与硬盘空间占用 | 明文体积大，加载瞬间产生大量 Go 堆临时对象与 GC 压力 | 体积紧凑，运行态内存驻留大幅降低，对路由器与 iOS 极度友好 |
| 跨平台兼容性 | 所有版本 Clash/Mihomo 与 Stash 均支持 | 现代 Mihomo 核心全面支持（如使用不兼容 `.mrs` 的独立端需核对版本，可保留 `.yaml` 备用） |

### 4.2 生产级通用 `rule-providers` 清单设计

以下配置基于活跃维护的开源 `MetaCubeX/meta-rules-dat`（Mihomo 官方规则组织仓库的 `meta` 分支），涵盖了内网、广告、三大主流 AI、常用开发者服务、流媒体、即时通讯以及中国大陆直连库，均采用高速二进制 `.mrs` 格式：

```yaml
rule-providers:
  private:
    type: http
    behavior: domain
    format: mrs
    path: ./ruleset/private.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/private.mrs"
    interval: 86400

  category-ads-all:
    type: http
    behavior: domain
    format: mrs
    path: ./ruleset/category-ads-all.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/category-ads-all.mrs"
    interval: 86400

  openai:
    type: http
    behavior: domain
    format: mrs
    path: ./ruleset/openai.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/openai.mrs"
    interval: 86400

  anthropic:
    type: http
    behavior: domain
    format: mrs
    path: ./ruleset/anthropic.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/anthropic.mrs"
    interval: 86400

  google-gemini:
    type: http
    behavior: domain
    format: mrs
    path: ./ruleset/google-gemini.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/google-gemini.mrs"
    interval: 86400

  github:
    type: http
    behavior: domain
    format: mrs
    path: ./ruleset/github.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/github.mrs"
    interval: 86400

  telegramcidr:
    type: http
    behavior: ipcidr
    format: mrs
    path: ./ruleset/telegramcidr.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geoip/telegram.mrs"
    interval: 86400

  youtube:
    type: http
    behavior: domain
    format: mrs
    path: ./ruleset/youtube.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/youtube.mrs"
    interval: 86400

  netflix:
    type: http
    behavior: domain
    format: mrs
    path: ./ruleset/netflix.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/netflix.mrs"
    interval: 86400

  disney:
    type: http
    behavior: domain
    format: mrs
    path: ./ruleset/disney.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/disney.mrs"
    interval: 86400

  apple-cn:
    type: http
    behavior: domain
    format: mrs
    path: ./ruleset/apple-cn.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/apple-cn.mrs"
    interval: 86400

  microsoft-cn:
    type: http
    behavior: domain
    format: mrs
    path: ./ruleset/microsoft-cn.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/microsoft@cn.mrs"
    interval: 86400

  cn:
    type: http
    behavior: domain
    format: mrs
    path: ./ruleset/cn.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/cn.mrs"
    interval: 86400

  cncidr:
    type: http
    behavior: ipcidr
    format: mrs
    path: ./ruleset/cncidr.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geoip/cn.mrs"
    interval: 86400
```

> [!TIP]
> 如果你所在网络环境访问 `cdn.jsdelivr.net` 不稳定，可以把上述 URL 替换为自己可访问的镜像前缀，或者在 `rule-providers` 每个条目中增加 `proxy: 🚀 节点选择`（新版 Mihomo 支持指定通过哪个策略组拉取远程规则文件）。

---

## 五、策略组（Proxy-Groups）工程设计：AI 防风控、香港低延迟与流媒体隔离

光有规则还不够，规则最后指向的是 **策略组**（`proxy-groups`）。很多人在配策略组时喜欢把所有节点一股脑丢进一个 `url-test` 或 `load-balance`，结果日常体验极其混乱。

### 5.1 四大策略组类型适用边界（含 AI 风控红线）

| 策略组类型 (`type`) | 调度机制 | 工程适用场景 | 严禁使用的场景 |
|---|---|---|---|
| `select` | 手动点选固定单一节点或嵌套子策略组，完全不会自动跳转 IP | **主节点总开关**、**AI 专属组**（ChatGPT / Claude / Gemini）、**海外银行与 PayPal**、特定地区流媒体 | 仅当某条线路宕机需要无人值守自动切备用时不如 `fallback` |
| `url-test` | 按设定 `interval` 并发测速，挑选延迟最低且超出 `tolerance` 容差的节点 | **香港/台湾日常网页浏览低延迟组**、常规海外资讯与文档访问 | **严禁用于 AI、网银与长会话风控账号**，哪怕带容差仍可能在高峰波动时跳 IP |
| `fallback` | 按列表顺序自上而下测试可用性，永远死守第 1 个节点，仅当其完全超时不可用时才顺延切换第 2 个 | **主备双机场高可用切换**、稳定性优先于绝对延迟的生产办公主通道 | 无明显禁用场景，是最被低估的高稳定性策略组 |
| `load-balance` | 按 `round-robin`（轮询）或 `consistent-hashing`（一致性哈希）把请求打散到多个节点 | 多线程超大文件下载、非登录态公开爬虫并发抓取 | **绝对禁止用于 ChatGPT、Claude、Gemini、银行、电商卖家后台与任何强会话账号** |

### 5.2 业务场景与地区节点隔离映射表

| 业务分流目标 | 建议策略组名称 | 推荐策略组类型 | 节点筛选地域建议 | 关键避坑提醒 |
|---|---|---|---|---|
| 中国大陆及内网 | `DIRECT`（内置直连） | 系统内置 | 本地宽带 | 配合 `GEOSITE,cn` 与 `GEOIP,CN,DIRECT,no-resolve` 双重保底 |
| 日常网页 / Google / GitHub | `🇭🇰 香港低延迟` | `url-test` (`interval: 300`, `tolerance: 60`) | 香港节点（`港\|HK\|Hong Kong`） | 容差不要设太小，避免晚高峰抖动 10ms 就触发重连 |
| ChatGPT / Claude / Gemini | `🤖 AI 专用` | `select`（手动锁定） | 新加坡 / 日本 / 美国（**排除香港/台湾/俄罗斯**） | 一旦选定一个干净低风控落地 IP，非故障不要轻易来回切换；如需了解落地纯净度可参考 [原生 IP 百科](/wiki/native-ip/) |
| Netflix / Disney+ | `🎬 国际流媒体` | `select` | 新加坡 / 台湾 / 香港 / 日本 / 美国（视片库与解锁情况） | 若使用含非原生 IP 解锁的中转节点，以实际测通 4K 播放为准 |
| YouTube | `📺 YouTube` | `select`（可嵌套 `🇭🇰 香港低延迟` 与其它地区） | 香港 / 新加坡 / 台湾 / 日本 | 若关注流量配额，优先避开机场里标记为高倍率的稀缺家宽节点，详见 [流量倍率百科](/wiki/traffic-multiplier/) |
| 广告与恶意遥测 | `REJECT`（内置拒绝） | 系统内置 | 直接丢弃连接 | 若发现个别网站统计或短链被误杀，可在 `rules` 顶部加一条 `DOMAIN-SUFFIX` 放行 |

### 5.3 双机场高可用容灾架构：`proxy-providers` 合并与 `fallback` 调度

对于依赖稳定跨境网络的开发者、科研人员与远程办公团队而言，把所有工作流押注在单一机场订阅上是高风险行为——任何一家服务商都可能遭遇入口 IP 临时维护、光缆波动或突发断联。借助 Mihomo 的 `proxy-providers` 外部节点源合并机制，你可以在同一份配置里同时挂载“主力专线机场 A”与“备用性价比机场 B”，并实现毫秒级故障接管：

1. **利用 `override` 添加前缀避免重名冲突**：两家机场很可能都有名为“香港 01”“新加坡 01”的节点，直接混在一起会导致策略组引用混乱。在 `proxy-providers` 中通过 `override.additional-prefix` 分别为两家机场加上 `[主力] ` 与 `[备用] ` 前缀，即可让节点名全局唯一。
2. **主备策略组结构化编排**：分别基于 `filter` 与 `use` 字段把两家机场的节点聚合成 `🏢 主力机场优选` 与 `🛟 备用机场兜底` 两个底层组，再在顶层建立一个 `type: fallback` 的容灾主组，按先后顺序填入这两大子组。正常情况下流量 100% 走主力机场；只有当主力通道连续健康检查超时，内核才会自动无缝切换到备用通道；一旦主力恢复正常，流量又会自动回切，避免白白消耗备用机场的珍贵流量包。更多双机场兼容筛选与防跑路分散策略，可参考 [兼容 Clash 订阅的机场品牌汇总](/clash/compatible-airports/)。

---

## 六、完整可复制 Mihomo 分流配置模板（Providers + Proxy-Groups + Rules）

下面是一份结构完整、可直接用于 Mihomo 内核（如 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)、[OpenClash](/clients/openclash/)）的生产级核心配置骨架。它利用了现代 Mihomo 的 `include-all: true` 与正则 `filter` 语法，你只需把订阅节点或机场链接填进 `proxy-providers` 中即可自动完成地区分组，不再需要手动逐个复制几十上百个节点名字！

```yaml
mixed-port: 7897
allow-lan: false
mode: rule
log-level: info
ipv6: false
unified-delay: true
tcp-concurrent: true
find-process-mode: strict

geodata-mode: true
geodata-loader: memconservative
geo-auto-update: true
geo-update-interval: 24

sniffer:
  enable: true
  parse-pure-ip: true
  force-dns-mapping: true
  override-destination: true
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

tun:
  enable: false
  stack: mixed
  dns-hijack:
    - "any:53"
    - "tcp://any:53"
  auto-route: true
  auto-detect-interface: true

dns:
  enable: true
  ipv6: false
  listen: 0.0.0.0:1053
  enhanced-mode: fake-ip
  fake-ip-range: 198.18.0.1/16
  fake-ip-filter:
    - "+.lan"
    - "+.local"
    - "time.*.com"
    - "ntp.*.com"
    - "+.pool.ntp.org"
    - "+.msftconnecttest.com"
    - "+.msftncsi.com"
    - "localhost.ptlogin2.qq.com"
  respect-rules: true
  proxy-server-nameserver:
    - https://223.5.5.5/dns-query
    - https://119.29.29.29/dns-query
  direct-nameserver:
    - https://223.5.5.5/dns-query
    - https://119.29.29.29/dns-query
  nameserver:
    - https://1.1.1.1/dns-query
    - https://8.8.8.8/dns-query
  nameserver-policy:
    "geosite:cn,private":
      - https://223.5.5.5/dns-query
      - https://119.29.29.29/dns-query

# 1. 将此处 URL 替换为你自己的机场 Clash 订阅链接（注意保护令牌安全）
proxy-providers:
  MainAirport:
    type: http
    url: "https://example-airport.com/api/v1/client/subscribe?token=YOUR_TOKEN_HERE&flag=clash"
    path: ./proxy_providers/main_airport.yaml
    interval: 86400
    health-check:
      enable: true
      url: https://www.gstatic.com/generate_204
      interval: 300

# 2. 基于正则 filter 自动拆分香港、AI（新/日/美）、流媒体策略组
proxy-groups:
  - name: "🚀 节点选择"
    type: select
    proxies:
      - "🇭🇰 香港低延迟"
      - "🇸🇬 新加坡节点"
      - "🇯🇵 日本节点"
      - "🇺🇸 美国节点"
      - "♻️ 全局自动测速"
      - "DIRECT"
    include-all: true

  - name: "🤖 AI 专用"
    type: select
    proxies:
      - "🇸🇬 新加坡节点"
      - "🇯🇵 日本节点"
      - "🇺🇸 美国节点"
    include-all: true
    filter: "(?i)(新|坡|SG|Singapore|日|本|JP|Japan|东京|大阪|美|US|United States|洛杉矶|圣何塞)"

  - name: "🎬 国际流媒体"
    type: select
    proxies:
      - "🇭🇰 香港低延迟"
      - "🇸🇬 新加坡节点"
      - "🇯🇵 日本节点"
      - "🇺🇸 美国节点"
      - "🚀 节点选择"

  - name: "📺 YouTube"
    type: select
    proxies:
      - "🇭🇰 香港低延迟"
      - "🇸🇬 新加坡节点"
      - "🇯🇵 日本节点"
      - "🇺🇸 美国节点"
      - "🚀 节点选择"

  - name: "📲 Telegram"
    type: select
    proxies:
      - "🇭🇰 香港低延迟"
      - "🇸🇬 新加坡节点"
      - "🚀 节点选择"

  - name: "🇭🇰 香港低延迟"
    type: url-test
    url: https://www.gstatic.com/generate_204
    interval: 300
    tolerance: 60
    include-all: true
    filter: "(?i)(港|HK|Hong Kong|HongKong)"

  - name: "🇸🇬 新加坡节点"
    type: select
    include-all: true
    filter: "(?i)(新|坡|狮城|SG|Singapore)"

  - name: "🇯🇵 日本节点"
    type: select
    include-all: true
    filter: "(?i)(日|JP|Japan|东京|大阪|Tokyo|Osaka)"

  - name: "🇺🇸 美国节点"
    type: select
    include-all: true
    filter: "(?i)(美|US|USA|United States|洛杉矶|圣何塞|西雅图)"

  - name: "♻️ 全局自动测速"
    type: url-test
    url: https://www.gstatic.com/generate_204
    interval: 300
    tolerance: 80
    include-all: true
    exclude-filter: "(?i)(官网|剩余|流量|到期|重置|过期|群|公告)"

  - name: "🐟 漏网之鱼"
    type: select
    proxies:
      - "🚀 节点选择"
      - "🇭🇰 香港低延迟"
      - "DIRECT"

# 3. 挂载二进制 MRS 规则集（同第四节清单，略去重复声明时务必确保与下方 rules 对应）
rule-providers:
  private:
    type: http
    behavior: domain
    format: mrs
    path: ./ruleset/private.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/private.mrs"
    interval: 86400
  category-ads-all:
    type: http
    behavior: domain
    format: mrs
    path: ./ruleset/category-ads-all.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/category-ads-all.mrs"
    interval: 86400
  openai:
    type: http
    behavior: domain
    format: mrs
    path: ./ruleset/openai.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/openai.mrs"
    interval: 86400
  anthropic:
    type: http
    behavior: domain
    format: mrs
    path: ./ruleset/anthropic.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/anthropic.mrs"
    interval: 86400
  google-gemini:
    type: http
    behavior: domain
    format: mrs
    path: ./ruleset/google-gemini.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/google-gemini.mrs"
    interval: 86400
  github:
    type: http
    behavior: domain
    format: mrs
    path: ./ruleset/github.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/github.mrs"
    interval: 86400
  telegramcidr:
    type: http
    behavior: ipcidr
    format: mrs
    path: ./ruleset/telegramcidr.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geoip/telegram.mrs"
    interval: 86400
  youtube:
    type: http
    behavior: domain
    format: mrs
    path: ./ruleset/youtube.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/youtube.mrs"
    interval: 86400
  netflix:
    type: http
    behavior: domain
    format: mrs
    path: ./ruleset/netflix.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/netflix.mrs"
    interval: 86400
  disney:
    type: http
    behavior: domain
    format: mrs
    path: ./ruleset/disney.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/disney.mrs"
    interval: 86400
  apple-cn:
    type: http
    behavior: domain
    format: mrs
    path: ./ruleset/apple-cn.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/apple-cn.mrs"
    interval: 86400
  microsoft-cn:
    type: http
    behavior: domain
    format: mrs
    path: ./ruleset/microsoft-cn.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/microsoft@cn.mrs"
    interval: 86400
  cn:
    type: http
    behavior: domain
    format: mrs
    path: ./ruleset/cn.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite/cn.mrs"
    interval: 86400
  cncidr:
    type: http
    behavior: ipcidr
    format: mrs
    path: ./ruleset/cncidr.mrs
    url: "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geoip/cn.mrs"
    interval: 86400

# 4. 严格自上而下短路求值规则表
rules:
  # 第一层：本地进程例外（按需删改）
  - PROCESS-NAME,qbittorrent.exe,DIRECT
  - PROCESS-NAME,aria2c,DIRECT

  # 第二层：私有地址与局域网直连
  - RULE-SET,private,DIRECT
  - GEOIP,LAN,DIRECT,no-resolve

  # 第三层：广告与追踪拦截
  - RULE-SET,category-ads-all,REJECT

  # 第四层：个人精准覆盖（补充各 AI 鉴权与边缘域名）
  - DOMAIN-SUFFIX,oaistatic.com,🤖 AI 专用
  - DOMAIN-SUFFIX,oaiusercontent.com,🤖 AI 专用
  - DOMAIN-SUFFIX,auth0.com,🤖 AI 专用
  - DOMAIN-SUFFIX,cursor.sh,🤖 AI 专用
  - DOMAIN-SUFFIX,cursor.com,🤖 AI 专用
  - DOMAIN-SUFFIX,claude.ai,🤖 AI 专用

  # 第五层：高优先级 AI 与业务 MRS 规则集
  - RULE-SET,openai,🤖 AI 专用
  - RULE-SET,anthropic,🤖 AI 专用
  - RULE-SET,google-gemini,🤖 AI 专用
  - RULE-SET,github,🚀 节点选择
  - RULE-SET,telegramcidr,📲 Telegram,no-resolve
  - RULE-SET,youtube,📺 YouTube
  - RULE-SET,netflix,🎬 国际流媒体
  - RULE-SET,disney,🎬 国际流媒体

  # 第六层：跨国大厂国内高速 CDN 直连
  - RULE-SET,apple-cn,DIRECT
  - RULE-SET,microsoft-cn,DIRECT

  # 第七层：国内直连双保险（先域名后带 no-resolve 的 IP）
  - RULE-SET,cn,DIRECT
  - RULE-SET,cncidr,DIRECT,no-resolve

  # 第八层：最终兜底
  - MATCH,🐟 漏网之鱼
```

---

## 七、Clash Verge Rev 订阅覆写实战：JavaScript 脚本 vs Merge YAML

很多新手照着网上的 YAML 改好了，结果第二天机场自动更新订阅后，辛苦加进去的 AI 策略组与自定义规则全部消失。根本原因在于 **直接修改订阅缓存文件会被下一次 HTTP 拉取全量覆盖**。

正确且一劳永逸的做法，是使用客户端内置的 **配置覆写**（Profiles Override / Script） 机制。每次订阅更新完成后，客户端会自动把机场发来的原始 `config` 对象喂给你的覆写逻辑进行二次加工，再提交给 Mihomo 内核运行。

### 7.1 Merge YAML 与 JavaScript Script 怎么选？

- **Merge**（合并 YAML）：适合简单地在顶部或底部追加几条 `rules`（如 `prepend-rules` / `append-rules`），写起来像普通 YAML，但它无法根据机场节点名称动态筛选节点，也难以安全处理“如果某个机场订阅没有新加坡节点怎么办”的边界判断。
- **Script**（JavaScript 扩展脚本）：在 [Clash Verge Rev](/clients/clash-verge-rev/) 等支持 JS 覆写的桌面端（[Clash Party](/clients/clash-party/)、[Stash](/clients/stash/) 也支持各自对应语法的脚本或覆写），通过 `function main(config, profileName)` 可以编程式地读写整个配置树——自动过滤掉机场里的“官网/剩余流量/到期时间”信息行节点、智能筛选地区生成策略组、无损注入 `rule-providers` 并用 `unshift` 把自定义规则顶置到规则列表最前方。

### 7.2 完整可复制 Clash Verge Rev 全局扩展脚本（JS）

在 Clash Verge Rev 左侧进入 **订阅**（Profiles） → 点击右上角或右下角 **全局扩展脚本**（Global Extend Script）（若只想对单一机场生效，可右键对应订阅卡片选择 **编辑脚本**），清空模板后粘贴以下经过边界防护的脚本并保存启用：

```javascript
// Clash Verge Rev 全局扩展覆写脚本
// 功能：保留机场全部节点，自动清洗信息节点，注入 AI 专属组、香港低延迟组、MRS 规则集与自定义前置规则
function main(config, profileName) {
  // 1. 基础安全校验：若订阅本身无任何节点，原样返回避免崩溃
  const proxies = Array.isArray(config.proxies) ? config.proxies : [];
  if (proxies.length === 0) {
    return config;
  }

  // 2. 过滤掉常见的机场状态提示假节点，提取真实可用节点名称
  const infoPattern = /官网|剩余|流量|到期|重置|过期|网址|通知|群|客服|套餐/i;
  const realProxyNames = proxies
    .map((p) => p.name)
    .filter((name) => name && !infoPattern.test(name));

  // 3. 按地域正则提取香港节点与低风控 AI 节点（新/日/美，严密排除香港）
  const hkNames = realProxyNames.filter((n) => /港|HK|Hong\s?Kong/i.test(n));
  const aiNames = realProxyNames.filter(
    (n) =>
      /新|坡|狮城|SG|Singapore|日|本|JP|Japan|东京|大阪|美|US|USA|United\s?States|洛杉矶|圣何塞/i.test(n) &&
      !/港|HK|台|TW|俄|RU/i.test(n)
  );

  // 兜底：防止小机场没有对应地区节点导致策略组空数组报错
  const safeHk = hkNames.length > 0 ? hkNames : realProxyNames;
  const safeAi = aiNames.length > 0 ? aiNames : realProxyNames;

  // 4. 注入或合并二进制 MRS rule-providers
  const mrsBase = "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geosite";
  const mrsIpBase = "https://cdn.jsdelivr.net/gh/MetaCubeX/meta-rules-dat@meta/geo/geoip";

  config["rule-providers"] = {
    ...(config["rule-providers"] || {}),
    "custom-openai": {
      type: "http",
      behavior: "domain",
      format: "mrs",
      path: "./ruleset/custom-openai.mrs",
      url: `${mrsBase}/openai.mrs`,
      interval: 86400,
    },
    "custom-anthropic": {
      type: "http",
      behavior: "domain",
      format: "mrs",
      path: "./ruleset/custom-anthropic.mrs",
      url: `${mrsBase}/anthropic.mrs`,
      interval: 86400,
    },
    "custom-gemini": {
      type: "http",
      behavior: "domain",
      format: "mrs",
      path: "./ruleset/custom-gemini.mrs",
      url: `${mrsBase}/google-gemini.mrs`,
      interval: 86400,
    },
    "custom-cn": {
      type: "http",
      behavior: "domain",
      format: "mrs",
      path: "./ruleset/custom-cn.mrs",
      url: `${mrsBase}/cn.mrs`,
      interval: 86400,
    },
    "custom-cncidr": {
      type: "http",
      behavior: "ipcidr",
      format: "mrs",
      path: "./ruleset/custom-cncidr.mrs",
      url: `${mrsIpBase}/cn.mrs`,
      interval: 86400,
    },
  };

  // 5. 构建自定义策略组并前置插入现有 proxy-groups
  const customGroups = [
    {
      name: "🤖 AI 专用",
      type: "select",
      proxies: safeAi,
    },
    {
      name: "🇭🇰 香港低延迟",
      type: "url-test",
      url: "https://www.gstatic.com/generate_204",
      interval: 300,
      tolerance: 60,
      proxies: safeHk,
    },
  ];

  const existingGroups = Array.isArray(config["proxy-groups"]) ? config["proxy-groups"] : [];
  const customNames = new Set(customGroups.map((g) => g.name));
  config["proxy-groups"] = [
    ...customGroups,
    ...existingGroups.filter((g) => !customNames.has(g.name)),
  ];

  // 6. 在原有 rules 顶部注入高优先级规则（unshift 保证最高短路优先级）
  const prependRules = [
    "GEOIP,LAN,DIRECT,no-resolve",
    "DOMAIN-SUFFIX,oaistatic.com,🤖 AI 专用",
    "DOMAIN-SUFFIX,oaiusercontent.com,🤖 AI 专用",
    "DOMAIN-SUFFIX,cursor.sh,🤖 AI 专用",
    "DOMAIN-SUFFIX,cursor.com,🤖 AI 专用",
    "RULE-SET,custom-openai,🤖 AI 专用",
    "RULE-SET,custom-anthropic,🤖 AI 专用",
    "RULE-SET,custom-gemini,🤖 AI 专用",
    "RULE-SET,custom-cn,DIRECT",
    "RULE-SET,custom-cncidr,DIRECT,no-resolve",
  ];

  const existingRules = Array.isArray(config.rules) ? config.rules : [];
  config.rules = [...prependRules, ...existingRules];

  // 7. 确保开启 sniffer 嗅探，配合 TUN 防止纯 IP 连接逃逸域名规则
  config.sniffer = {
    ...(config.sniffer || {}),
    enable: true,
    "parse-pure-ip": true,
    "override-destination": true,
  };

  return config;
}
```

配置完成后，回到 **代理**（Proxies） 页面，你会立刻看到最上方多出了 **🤖 AI 专用** 与 **🇭🇰 香港低延迟** 两个新策略组，且以后每次机场更新节点列表时，脚本都会自动重新筛出最新的新加坡/日本/美国与香港节点填入其中，既安全又省心。

### 7.3 跨端覆写思路对照：Clash Party、Stash 与 OpenClash 如何持久化自定义规则

如果你在多台设备上分别使用不同的 Clash 生态客户端，除了上文演示的 [Clash Verge Rev](/clients/clash-verge-rev/) 之外，另外几款主力客户端也各自提供了等价的覆写持久化入口，其核心设计逻辑完全相通：

1. **[Clash Party](/clients/clash-party/)**（原 Mihomo Party）：同样原生支持订阅级与全局级的 JavaScript 覆写（`override` 脚本）以及 YAML 覆写面板。它与 Clash Verge Rev 的 `function main(config)` 函数签名高度一致，上述脚本几乎无需修改逻辑即可直接移植运行，建议开启覆写日志开关方便初次调试验证。
2. **[Stash](/clients/stash/)**（iOS / iPadOS）：在苹果移动端通过 **覆写**（Overrides） 机制实现规则持久化。你可以编写一段轻量 `.stoverride` 文件（结构与 YAML 类似，包含 `rules:` 顶部插入与 `proxy-groups:` 扩展），在 Stash 中启用后，无论底层机场配置如何自动刷新，你的 AI 隔离规则与国内直连例外都会自动叠加生效；注意在移动端控制外部规则集总数，防范突破系统 50 MB 内存限制。
3. **[OpenClash](/clients/openclash/)**（OpenWrt 路由器）：提供 **配置管理 → 开发者选项** 与 **覆写设置 → 自定义规则** 两个强力入口。在路由器上不建议把全部逻辑写进复杂的长文本，更推荐直接在 OpenClash 的覆写设置界面开启“仅匹配自定义规则（第三方规则增强）”或“覆盖 DNS 设置”，并在自定义规则框里按自上而下顺序填入顶置规则，保存后每次机场订阅更新都会由后台 Shell/Ruby 脚本自动合并输出最终运行配置。
4. **[FlClash](/clients/flclash/)**（桌面与 Android）：支持在配置与全局规则覆写模块中注入自定义规则条目与扩展配置，适合习惯在手机与电脑之间保持同一套简化分流策略的跨端用户。

---

## 八、分流规则验证与常见误分流排查清单

规则配好之后，千万不要靠“感觉页面打开了”来验证。Clash Verge Rev、FlClash 以及 Yacd / MetaCubeXD 网页控制台都提供了极其直观的实时连接追踪面板，30 秒就能定位任何规则漏配或劫持问题。

### 8.1 三步实测观察法：利用连接面板与规则命中计数

1. **打开连接（Connections）实时追踪**：在浏览器中打开目标网站（例如 `chatgpt.com` 或 `bilibili.com`），立刻切回客户端的 **连接** 标签页，在顶部搜索栏输入域名关键词 `chatgpt` 或 `bili`。
2. **核对三列关键字段**：
   - **Rule**（命中规则）：确认它是否精准命中了你期望的那一行规则（如 `RuleSet(custom-openai)` 或 `RuleSet(custom-cn)`），而不是掉进了 `MATCH` 漏网之鱼。
   - **Chains**（策略链路）：确认它最终落在了哪一个具体节点或 `DIRECT` 上。例如看到 `🤖 AI 专用 -> 新加坡 02`，即代表 AI 隔离完全成功。
   - **Type / Sniffer 域名**：如果这里显示的是裸 IP 而没有识别出域名，通常意味着软件自带 DoH 或未开启 `sniffer`。
3. **检查规则（Rules）页面的命中计数器**：在 **规则** 选项卡里可以看到每一条规则右侧的累计命中次数。如果你发现某条放在顶部的个人规则始终显示 `0 hits`，先检查是否写错域名拼写，或者上面存在一条范围更大的规则（如关键词或父域名规则）提前把它截胡了。

### 8.2 高频误分流与规则加载故障排错表

| 异常现象 | 最可能触发的规则或配置错误 | 快速修复方法 |
|---|---|---|
| 国内常用软件或公司内网打开变慢甚至断连 | 自定义规则把 `GEOIP,CN` 删掉了，或误将国内云服务商域名塞进了通用代理列表；也可能是 `direct-nameserver` 被配置成了海外 DNS 导致 CDN 分配到海外边缘 | 检查 `rules:` 底部是否存在 `RULE-SET,cn,DIRECT` 与 `RULE-SET,cncidr,DIRECT,no-resolve`，并在 `dns.nameserver-policy` 中强制 `geosite:cn` 走阿里或腾讯 DoH |
| 打开 ChatGPT 报错地区不受支持或频出人机验证 | `🤖 AI 专用` 策略组里残留了香港节点，或 `auth0.com` / `oaiusercontent.com` 等关联域名漏出，或者误使用了 `load-balance` | 检查正则过滤条件是否排除了 HK/TW；把 `🤖 AI 专用` 类型改死为 `select`；开启 TUN 模式确保桌面 App 流量全被接管 |
| 规则集刷新提示下载超时，配置卡住无法生效 | 首次加载时 `rule-providers` 指向了被拦截的 GitHub Raw 域名，此时代理尚未建立导致死锁 | 将 `url` 切换为可直连的 CDN 地址，或先在仅含基础内置规则的机场配置下联网启动代理，再在规则集页面点击“全部更新” |
| 覆写脚本保存后点击刷新节点，界面报错 `Script Error` | JS 覆写脚本中直接访问了未判空的数组（例如某份订阅没有 `rules` 字段导致 `.unshift` 崩溃），或修改了不存在的策略组名 | 严格使用本文提供的 `Array.isArray(...)` 防护写法，并在 Clash Verge Rev 的日志中查看具体报错行号；若只是临时测试，先关闭全局脚本开关即可一键恢复原始订阅运行 |
| 游戏或视频通话（UDP）走规则不生效 | 仅开了系统代理而未开启 TUN 模式，且未开启 `sniffer` 对 UDP 流量嗅探 | 开启客户端 **TUN 模式**（协议栈推荐 `mixed`），并确保 `sniffer` 处于开启状态 |

掌握了规则匹配金字塔、`no-resolve` 与 DNS 协同原理以及 Clash Verge Rev 的 JavaScript 覆写脚本后，你就真正从“被动套用机场预设模板”升级到了“按业务安全与延迟需求自主编排全机流量”。如果在实际落地过程中遇到订阅拉取、多机场容灾合并或订阅转换安全问题，可以继续搭配阅读 [Clash 订阅导入新手完整教程](/clash/subscription-guide/) 与 [兼容 Clash 订阅的机场品牌汇总](/clash/compatible-airports/)。
