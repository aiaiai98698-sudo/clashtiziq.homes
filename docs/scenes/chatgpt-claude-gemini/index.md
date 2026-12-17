---
title: "ChatGPT、Claude、Gemini 网络访问条件与节点地区排查指南"
h1: "ChatGPT、Claude、Gemini 网络访问条件与节点地区排查指南"
breadcrumbTitle: "ChatGPT / Claude / Gemini 网络条件"
description: "严格区分代理网络连通性、平台地区与账号合规政策、出口 IP 风险评分三层边界，结合光速云 2026-08-19 实测取证拆解新加坡、日本、美国与香港节点差异，附 Mihomo 隔离分流规则。"
category: "场景决策指南"
evidenceBadge: "含实测 ASN 与解锁取证"
sourceNote: "2026-08-19 光速云 EV-020 至 EV-023 实测截图 + 平台合规边界"
schemaType: "TechArticle"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "机场节点能秒开 Google 且测速很高，为什么打开 ChatGPT、Claude 或 Gemini 依然报错不可用？"
    a: "因为代理连通性只是第一道门槛，大模型平台还会独立核验出口 IP 所在合规地区与账号风控等级。例如香港专线延迟极低、吞吐极强，但 OpenAI、Anthropic 与 Google 均未将香港列入常规网页端服务支持区，使用香港出口就会直接触发地区拒绝。"
  - q: "按照光速云 2026-08-19 实测截图，为什么新加坡节点能同时解锁 OpenAI 与 Gemini，而日本和美国节点却在 Gemini 检测中失败？"
    a: "在 EV-020 至 EV-022（62 节点 Shadowsocks 三网实测）中，新加坡 01 至 10 节点（ASN 为 US-KOMI-NET-AS401243）在三网检测下均对 OpenAI 与 Gemini 亮起绿标；而同为 AS401243 的日本段（LOW 9）与美国段（US-Yancy-AS138415，LOW 1）在 OpenAI 检测均显示解锁，但在该批次 Gemini 脚本检测中全线失败。这体现了 Google Gemini 对特定 IP 广播段的独立地理/机房判定策略，必须通过规则将 Gemini 单独定向到新加坡节点组。"
  - q: "为什么光速云 62 节点截图里香港节点标注为「仅APP(HK)」，而在 70 节点 VLESS 截图里香港却测出了「解锁(US/JP)」？"
    a: "62 节点 Shadowsocks 批次中香港节点直接从香港出口访问 OpenAI，受官方地区限制仅限移动端 App 部分接口放行，网页版不可用；而 70 节点 VLESS 批次中，上游在服务端对部分香港节点的 OpenAI 流量进行了后端落地转发至美国或日本。尽管如此，为了防止上游临时撤回落地转发导致账号异常，客户端最稳妥的做法仍是直接用规则把 OpenAI 绑定至日本或美国节点。"
  - q: "为什么强烈建议不要把 Claude（Anthropic）放进 url-test 自动测速或 load-balance 负载均衡策略组？"
    a: "Anthropic 对会话期间出口 IP 变化的风控容忍度极低。load-balance 会让并发请求在几秒内横跨多个不同国家与 ASN，短间隔的 url-test 也会在晚高峰反复切换节点。短时间多国跳变极易触发人机验证、账号强退甚至封号。正确方案是为 Claude 建立单一国家、手动固定（select）或长周期故障转移（fallback）策略组。"
  - q: "实测中的 IPrisk 风险值 LOW(1)、LOW(9) 与 MEDIUM(30) 对实际使用三大 AI 平台有什么影响？"
    a: "IPrisk 数值越低，代表该出口 IP 所属子网与 ASN 在反欺诈数据库中的历史滥用记录越少。美国节点 LOW(1) 与日本节点 LOW(9) 在登录 ChatGPT、Claude 时明显更少遭遇 Cloudflare 无限转圈或 Arkose 拼图验证；而新加坡与香港节点虽然标为 MEDIUM(30)，只要未被目标平台拉黑，新加坡仍可正常使用 Gemini，但长期维护高敏感付费 Claude 账号时仍推荐优先使用 LOW(1) 或 LOW(9) 分组。"
  - q: "机场商家宣传「解锁 ChatGPT 与 Claude」，是否代表它可以帮我绕过海外手机号或国际信用卡验证？"
    a: "绝不代表。机场与代理客户端仅负责网络传输层的链路可达与出口地区匹配，无法也不应绕过任何 AI 平台官方设定的手机号验证、支付卡发卡行风控、实名资质或地区合规审核。账号注册与付费资格必须严格遵守对应平台的服务条款。"
  - q: "已经在 Clash 规则里把 openai.com 指向美国节点了，为什么桌面版 ChatGPT 或浏览器还是提示地区限制？"
    a: "通常有三个遗漏点：一是遗漏了鉴权与静态资源域名（如 chatgpt.com、auth0.com、oaistatic.com、oaiusercontent.com），导致主站走美国而登录接口走了香港；二是浏览器残留了之前香港 IP 写入的 Cookie 与 LocalStorage，且未开启无痕或清理缓存；三是桌面客户端未受系统代理管辖，必须在客户端内开启 TUN 模式。"
  - q: "为什么光速云 70 节点批次里的 AnyTLS 电信优化节点在流媒体/AI 检测图中大量显示 N/A？"
    a: "EV-023 中序号 61 至 70 的 AnyTLS 节点在 MiaoKo 4.7.0 自动化探测脚本下大多输出 N/A，这主要反映出该版本探测脚本与 AnyTLS 协议握手之间存在适配盲区。在实际使用三大 AI 工具时，优先分配经过充分探测验证的 VLESS 或 Shadowsocks 节点更加可控、可预期。"
  - q: "如果只用来文字对话与代码提问，每天使用 ChatGPT、Claude 和 Gemini 大约需要多少月流量？"
    a: "纯文本与结构化代码响应流量非常轻量，即使全天高频对话、附带图片识图与文件上传，每日消耗通常仅在 0.2 至 0.8GB，每月合计约 6 至 25GB。光速云轻量版 ¥99/年（69GB/月）即可从容应对纯对话需求；若同时叠加重度编程工具或流媒体，建议选择极速版 ¥25/月（168GB/月）。"
relatedLinks:
  - label: "返回使用场景全景指南"
    href: "/scenes/"
  - label: "AI 办公与编程开发指南"
    href: "/scenes/ai-office/"
  - label: "光速云 6 份实测原图取证"
    href: "/brands/guangsuyun/speedtest/"
  - label: "光速云 AI 与流媒体分析"
    href: "/brands/guangsuyun/ai-streaming/"
  - label: "原生 IP 与机房 IP 百科"
    href: "/wiki/native-ip/"
  - label: "Clash 分流规则配置详解"
    href: "/clash/routing-rules/"
  - label: "DNS 泄露与劫持排查"
    href: "/help/dns-leak-hijack/"
  - label: "海外流媒体解锁场景指南"
    href: "/scenes/streaming/"
---

# ChatGPT、Claude、Gemini 网络访问条件与节点地区排查指南

## 一、Answer-First 核心结论：先拆解三层独立门槛，再选地区节点

许多用户在尝试访问 ChatGPT、Claude 与 Google Gemini 时，习惯只问一句「哪家机场能用 AI」。这种粗颗粒度的提问往往导致买完即踩坑——因为三大模型平台对网络环境的审查已经进入精细化风控阶段。想要长期、稳定、低验证码地使用三大主流 AI 工具，必须先在认知上把问题拆解为 **三个互不替代的独立层**：

1. **第一层：代理网络连通性**——本地客户端能否成功建立加密隧道，把请求数据包经由稳定节点送出境并拿回响应。这解决的是「打不打得开网站」的问题。
2. **第二层：平台地区与账号合规政策**——OpenAI、Anthropic 与 Google 各自维护严格的支持国家/地区白名单及账号资质审核（如支付卡发卡地区、账号注册属地与合规验证）。**代理工具仅解决网络传输路径，无法也不会绕过平台官方账号验证与合规条款**；若出口 IP 落在未获支持的地区（例如中国香港），即便线路再快也会被平台直接拒绝访问。
3. **第三层：出口 IP 风险评分与共享污染度**——同一支持地区内的不同机房 IP，其风控表现天差地别。大量用户共享的高污染机房 IP 或短时间内跨国跳变的会话，即便地区合规，也会触发 Cloudflare 无限转圈、手机号二次验证乃至账号封禁。

对照本站归档的 [光速云 2026-08-19 实测证据](/brands/guangsuyun/speedtest/)（`EV-020` 至 `EV-023`），在单一机场内部通过 **Mihomo（Clash Meta）地区隔离规则** 就可以精准适配三大模型：Gemini 定向新加坡（`US-KOMI-NET-AS401243`）、ChatGPT 与 Claude 定向日本 `LOW(9)` 或美国 `LOW(1)`、同时将香港节点彻底剥离出网页 AI 策略组。

<div class="ct-disclosure">
  AI 节点实证说明：本站唯一主推品牌 <strong>光速云（Guangsuyun）</strong> 完整归档了 2026-08-19 长沙电信、广西移动、河北联通 62 节点及珠海联通 70 节点 OpenAI/Gemini 实测截图，并支持 Clash / Shadowrocket 第三方规则分流。你可通过 <a href="https://sahude.gsyvipaff.com/#/?code=keqgvT5Y" target="_blank" rel="nofollow sponsored noopener">光速云推广注册入口（含邀请参数）↗</a> 核验极速版（¥25/月 · 168GB/月）或轻量版（¥99/年 · 69GB/月），结账时可确认新人优惠码 <code>AMM</code> 适用范围（轻量版与 147 永久套餐不打折）。含推广链接，通过链接注册可能为本站带来佣金。
</div>

---

## 二、三层诊断模型：为什么「节点能翻墙」不等于「AI 能稳用」

在实际排错中，95% 的 AI 访问故障都可以被精准归因到以下三层框架中的某一个环节。对照下表，能在 30 秒内分清到底是机场节点不行、规则配置漏了，还是账号与平台政策本身限制：

| 诊断层级 | 核心检查对象 | 典型报错或异常表现 | 决定因素与排查手段 | 机场与代理工具的能力边界 |
|---|---|---|---|---|
| **第 1 层：代理网络连通性** | 本地设备到代理服务器的 TCP/UDP/TLS 链路及 DNS 解析 | `ERR_CONNECTION_TIMED_OUT`、`TLS handshake timeout`、终端 CLI 直连报错 | 客户端内核是否支持 VLESS/AnyTLS、是否开启 **TUN 模式** 接管桌面应用、本地时钟是否误差超 60 秒 | 机场与客户端 **完全负责** 这一层的通道稳定性与低延迟传输 |
| **第 2 层：平台地区与账号合规政策** | 出口 IP 所属国家代码、平台官方服务可用区、账号注册/支付资格 | `OpenAI's services are not available in your country`、Gemini 提示「您所在的国家/地区尚不支持」、支付被拒 | 出口国家是否位于支持列表（如避开香港）、账号注册环境与合法支付渠道是否符合平台 TOS | 机场 **仅能提供合规支持地区的网络出口**；绝不提供、也不可用于绕过平台账号资质验证 |
| **第 3 层：出口 IP 风险评分与会话连续性** | ASN 归属、IPType（机房对照住宅）、`IPrisk` 分值、同出口并发人数与 IP 跳变频率 | Cloudflare Turnstile 反复验证、Arkose 拼图、登录即强退或 Anthropic 刚充值即触发风控 | 对照实测 `IPrisk` 选择 `LOW(1)`/`LOW(9)` 子网、禁用 `load-balance`、固定单国家节点避免多国横跳 | 共享机场均属 `商宽/机房IP`，风控敏感度显著高于独享静态 IP，需靠 **精准选区与锁定单节点** 大幅降低触发概率 |

### 2.1 四大风控信号联动机制拆解

很多用户疑惑：「我明明已经选了美国或日本节点，为什么有时丝滑直出，有时却频繁弹出人机验证？」这是因为 AI 平台的安全网关（如 Cloudflare、Arkose Labs 与平台自研反欺诈引擎）并不是只看一个 IP 地址，而是同时交叉核验四组信号：

1. **ASN 所属主体与 IPType 属性**：在全网反欺诈库中，数据中心托管商（Hosting / Datacenter）与商业宽带网段本身就带有比普通家庭住宅宽带更高的基础风险权重。同一个机场节点如果正有上百名用户同时向 `chatgpt.com` 发起请求，单个 IP 的并发会话数瞬间飙升，平台就会自动下发 Turnstile 人机验证来甄别自动化脚本。
2. **DNS 解析归属与出口 IP 地理一致性**：如果本地客户端没有开启 `respect-rules` 或 `dns-hijack`，就会出现「TLS 连接走日本节点，但域名 DNS 查询却发给了本地电信 DNS」的分裂状态；或者浏览器开启了不匹配的加密 DNS（DoH）直连，暴露 EDNS 客户端子网特征，引发平台地域冲突判定。
3. **会话周期内的 IP 国家与子网稳定性**：OpenAI 与 Anthropic 会将用户的登录 Session 与初始签发时的地理坐标、ASN 做弱绑定。当你开启 `url-test` 且 `tolerance` 容差设置过小时，晚高峰延迟哪怕波动 10ms，客户端就可能在几分钟内把流量从美国切到新加坡又切回日本，极易被识别为「凭据泄露或代理池自动化攻击」。
4. **浏览器指纹、时区与账号固有属性**：如果浏览器时区、语言环境或历史 Cookie 中残留了之前香港节点的记录，就算当前切到美国 `LOW(1)` 节点，前端 JS 采集到的矛盾指纹依然会直接触发拦截。此外，账号本身的手机号归属、账单地址与发卡行风控完全由平台后台独立判定，**任何代理线路都不存在「免验证或绕过平台审核」的功能**。

### 2.2 必须破除的两个高频误区

- **误区一：认为品牌资料写了支持 ChatGPT 和 Claude 就能直接点自动选择节点**。打开全库 `data/serviceAvailability.json` 可以看到，绝大多数品牌（如 **暮光加速**、**飞猫云**、**微风网络**、**星岛梦**、**U1S1**、**唯兔云**、**一翻云** 等）在文字资料中均记录为「ChatGPT / Claude 支持，Gemini 视节点而定」，但只有 **光速云** 目前留存了跨三网 62 节点逐行标明 OpenAI 与 Gemini 解锁状态及 ASN 风险值的原始截图。哪怕在有截图的节点池里，自动测速（`url-test`）也会因为香港节点延迟最低（`20–32ms`）而默认把请求送去香港，直接导致网页端 AI 报地区不可用。
- **误区二：认为遇到人机验证就疯狂切换节点可以解决**。恰恰相反！在同一个浏览器登录会话周期内，短短两分钟连续从香港切到新加坡、再到日本和美国，在 OpenAI 和 Anthropic 的风控模型里属于高危异常行为。正确的排错方式是：**先在策略组锁定低风险国家与单节点，清理该站点 Cookie 与本地存储（或开新无痕窗口），再发起一次干净的登录请求**。

---

## 三、光速云 2026-08-19 实测截图逐项取证：新、日、美、港真实差异

为了避免纸上谈兵，下面直接引用本站归档的 **光速云 2026-08-19 两批真实截图**（62 节点 Shadowsocks 三网实测 `EV-020` / `EV-021` / `EV-022`，以及 70 节点 VLESS/AnyTLS 实测 `EV-023`），对四大核心地区的真实表现做精确的取证级解读：

| 地区与节点数量 | 截图实录 ASN 与 IPType | `IPrisk` 风险评级 | OpenAI / ChatGPT 实测表现 | Google Gemini 实测表现 | Claude 长期适用性评估 |
|---|---|---|---|---|---|
| **新加坡 01–10** | `US-KOMI-NET-AS401243`（商宽/机房IP） | `MEDIUM(30)` | SS 批次：`10/10` 全绿 `解锁(SG)`；VLESS 批次：`9/10` 绿标（08 为失败） | **SS 批次：`10/10` 全绿 `解锁(SG)`**（主力地区中唯一全绿） | 可用，但 IP 风险分居中（30），长期主力登录优先级排在美国与日本之后 |
| **日本 01–10** | `US-KOMI-NET-AS401243`（商宽/机房IP） | **`LOW(9)`** | SS 批次：普遍 `解锁(JP)`；VLESS 批次：`9/10` 绿标（08 失败） | SS 批次：**全线显示失败** | **高性价比首选**：南方延迟仅 71–86ms，风险分低至 `LOW(9)` |
| **美国 01–10** | `US-Yancy-AS138415`（商宽/机房IP） | **`LOW(1)`**（全表最低） | SS 批次：普遍 `解锁(US)`；VLESS 批次：`10/10` 全绿 `解锁(US)` | SS 批次：**全线显示失败** | **风控最严场景首选**：全表最低风险分 `LOW(1)`，适合新号与强校验长会话 |
| **香港专线 01–20** | `HK-LSHIY-USER-CONTENT-AS32167`（商宽/机房IP） | `MEDIUM(30)` | SS 批次：**全员显示 `仅APP(HK)`**；VLESS 批次：多数转落地测出 `US`/`JP` | SS 批次：**全线显示失败** | **禁止直连使用**：香港不在官方支持区，不可寄望于服务端动态落地映射 |
| **马来西亚 01–02** | `SC-Abccloud Sdn.bhd.-AS139923`（商宽/机房IP） | `MEDIUM(30)` | SS 批次：`解锁(MY)` | **SS 批次：全绿 `解锁(MY)`**（均速约 `10–12 MB/s`） | 仅作新加坡拥堵时访问 Gemini 的低频备用节点 |
| **台湾 01–05 / 01–10** | `TW-Peg Tech-AS398993`（商宽/机房IP） | `MEDIUM(30)` | SS 批次测出 `解锁(US)`，VLESS 批次部分 `解锁(TW)` | SS 批次：**全线显示失败** | 仅作常规日常备份，不建议作为主力 AI 分组 |

### 3.1 取证深度解读：三个反直觉却决定成败的技术事实

1. **为什么同为 `US-KOMI-NET-AS401243`，新加坡解 Gemini 而日本不解？**
   观察 `EV-020` 至 `EV-022` 的 ASN 列会发现一个非常有趣的现象：新加坡 01–10 和日本 01–10 标注的 ASN 都是 `US-KOMI-NET-AS401243`。这是因为上游机房将同一个美国注册的 ASN 下属的不同 IPv4 子网分别广播部署在了新加坡与日本数据中心。Google Gemini 的服务端地理校验与机房屏蔽列表是按 **具体子网段**（Prefix）与实时路由信誉动态判定的——在 2026-08-19 这轮检测中，新加坡子网与马来西亚 `AS139923` 完整通过了 Gemini 的网页访问探测，而日本子网、美国 `AS138415`、香港 `AS32167` 与台湾 `AS398993` 则全部被拦截。这直接说明：**千万不要用同一个「AI 策略组」既跑 ChatGPT/Claude 又跑 Gemini**！一旦你把通用 AI 分组选到了日本 `LOW(9)` 或美国 `LOW(1)`，ChatGPT 和 Claude 顺滑无比，但打开 `gemini.google.com` 就会立刻报错不支持。
2. **为什么香港节点不能因为 VLESS 批次测出「解锁(US/JP)」就拿来跑 AI？**
   对比 `EV-020`（Shadowsocks 62 节点）和 `EV-023`（VLESS 70 节点），香港节点出现了截然不同的结果：在 Shadowsocks 批次中，20 个香港专线节点全部在 `AI_openai` 列印出黄色警告 **`仅APP(HK)`**——这是 OpenAI 针对香港 IP 的典型策略（网页版拒绝访问，仅原生移动端 App 存在部分历史接口宽松）；而在同日 VLESS 批次中，多数香港节点却在 `AI_openai` 列显示绿色 `解锁(US)` 或 `解锁(JP)`。背后的技术原因是机场运营方在 VLESS 节点的出口侧对 OpenAI 域名配置了服务端分流，将香港机房收到的 OpenAI 请求二次转送至美国或日本落地机。但对消费者来说，**服务端规则属于运营黑盒，可能随时调整或因多用户并发挤爆单一落地出口**。在自己的 Clash 客户端里直接把 OpenAI 指向日本或美国分组，远比赌香港节点后端转发更安全可控。
3. **不同运营商宽带下新、日、美三区的延迟与速度取舍**
   对照 2026-08-19 同日三网数据（`EV-020` 长沙电信、`EV-021` 广西移动、`EV-022` 河北联通），三大 AI 适用区在三网下的延迟与带宽表现如下：
   - **新加坡组**：南方电信/移动 TLS RTT 在 `58–69ms`，北方河北联通在 `92–142ms`，均速普遍处于 `35–53 MB/s` 第一梯队，Gemini 与 OpenAI 交互几乎零卡顿；
   - **日本组**（`LOW(9)`）：南方电信/移动 TLS RTT 在 `71–86ms`，北方河北联通在 `111–157ms`，均速 `30–49 MB/s`，是兼顾低风控与亚洲低延迟的最佳折中点；
   - **美国组**（`LOW(1)`）：南方电信/移动 TLS RTT 在 `204–221ms`，河北联通部分节点 RTT 正常、但美国 `01`（544ms）与 `07`（580ms）在当次测试偏高，同时 `EV-024` 单线程测试中暴露了 `美国 02` 当次跌至 `1.60 KB/s` 的异常样本。但需要明白：大模型对话采用的是按字输出的 SSE 流式传输，即便 210ms 首包延迟，在阅读体验上也仅仅慢于日本约 0.13 秒，**完全不影响打字对话节奏，却能换来全库最低的 `LOW(1)` 风险分**。对于北方联通用户，只需用延迟测速避开 500ms+ 的个别高波动编号即可。
4. **关于 `EV-023` 中 AnyTLS 节点探测局限的防御配置**
   在 `EV-023` 70 节点测试的末尾（61–70 号 `电信-HK/台湾/日本/新加坡/美国` AnyTLS 节点），MiaoKo 4.7.0 自动化脚本绝大多数列返回 `N/A`。因此，在构建 AI 专属策略组时，既要优先匹配已经充分验证过的 VLESS 或 Shadowsocks 节点（必要时用 `exclude-filter` 排除尚未验证适配的标签或已知慢速异常节点），也要配置合理的 `health-check` 超时阈值，防止浏览器请求卡死在个别挂起的节点上。

---

## 四、可复制的 Mihomo（Clash Meta）AI 三分离 YAML 配置

下面这套策略组与规则配置专为 **同时重度使用 ChatGPT、Claude 与 Google Gemini** 的用户设计。它的工程核心在于：
- **三模型物理拆组**：`✨ Gemini-新马专属`（首选新加坡，马来备用）、`🟣 Claude-固定防跳`（采用 `fallback` + 600s 长间隔，锁定日本 `LOW(9)` 或美国 `LOW(1)` 单一出口防 IP 横跳）、`🟢 ChatGPT-美日新`（排除香港，兼顾延迟与可用性）。
- **补全鉴权与桌面 App 域名**：把 `auth0.com`、`oaistatic.com`、`oaiusercontent.com`、`aistudio.google.com`、`alkalimakersuite-pa.clients6.google.com` 全部纳入精准分流，并附带 `PROCESS-NAME`（针对 ChatGPT 与 Claude 官方桌面客户端）。
- **规则置顶优先**：全部 AI 规则排在通用 Google、GitHub 与 `GEOSITE,cn` 之前，防止被下方的泛化规则提前截胡到香港节点。

```yaml
# =====================================================================
# ChatGPT / Claude / Gemini 专项防风控隔离配置 (Mihomo / Clash Meta)
# 依据：光速云 2026-08-19 实测 ASN/IPrisk 与地区解锁分化规律
# =====================================================================

mixed-port: 7890
allow-lan: false
mode: rule
log-level: info
ipv6: false                  # 建议关闭 IPv6，避免隧道外泄双栈地址导致地区判定矛盾
unified-delay: true

tun:
  enable: true
  stack: system
  auto-route: true
  auto-detect-interface: true
  dns-hijack:
    - "any:53"

dns:
  enable: true
  ipv6: false
  listen: 0.0.0.0:1053
  enhanced-mode: fake-ip
  fake-ip-range: 198.18.0.1/16
  respect-rules: true        # 必须开启：避免 AI 域名经由本地/国内 DNS 解析
  fake-ip-filter:
    - "*.lan"
    - "*.local"
    - "localhost.ptlogin2.qq.com"
    - "time.*.com"
    - "ntp.*.com"
    - "+.pool.ntp.org"
    - "+.msftconnecttest.com"
    - "+.msftncsi.com"
  proxy-server-nameserver:
    - https://223.5.5.5/dns-query
    - https://119.29.29.29/dns-query
  nameserver:
    - https://dns.alidns.com/dns-query
    - https://doh.pub/dns-query
  fallback:
    - https://1.1.1.1/dns-query
    - https://dns.google/dns-query

proxy-providers:
  my_airport:
    type: http
    url: "https://你的机场订阅链接"
    interval: 86400
    path: ./providers/my_airport.yaml
    health-check:
      enable: true
      url: https://cp.cloudflare.com/generate_204
      interval: 300
      timeout: 3000

proxy-groups:
  # 1. 日常常规浏览入口（可用香港低延迟）
  - name: "🌐 日常常规浏览"
    type: select
    proxies:
      - "🇭🇰 HK-日常低延迟"
      - "🇯🇵 JP-低风控节点"
      - "🇸🇬 SG-新马节点"
      - "🇺🇸 US-最低风险节点"
      - DIRECT

  # 2. Claude 专属：必须防 IP 频繁跳变，推荐只选单个稳定地区（美 LOW 1 或日 LOW 9）
  - name: "🟣 Claude-固定防跳"
    type: select
    proxies:
      - "🇺🇸 US-稳定故障转移"
      - "🇯🇵 JP-稳定故障转移"

  # 3. ChatGPT / OpenAI 专属：美/日优先，新加坡备选（绝对禁止包含香港！）
  - name: "🟢 ChatGPT-美日新"
    type: select
    proxies:
      - "🇯🇵 JP-低风控节点"
      - "🇺🇸 US-最低风险节点"
      - "🇸🇬 SG-新马节点"

  # 4. Google Gemini / AI Studio 专属：实测仅新加坡与马来全绿
  - name: "✨ Gemini-新马专属"
    type: select
    proxies:
      - "🇸🇬 SG-新马节点"
      - "🇲🇾 MY-马来备用"

  # --- 底层地区筛选组（exclude-filter 可按需排除 AnyTLS 或异常高倍率字样） ---
  - name: "🇭🇰 HK-日常低延迟"
    type: url-test
    use: [my_airport]
    filter: "(?i)港|hk|hongkong|hong kong"
    url: https://cp.cloudflare.com/generate_204
    interval: 300
    tolerance: 30
    lazy: true

  - name: "🇯🇵 JP-低风控节点"
    type: url-test
    use: [my_airport]
    filter: "(?i)日|jp|japan|tokyo|osaka"
    exclude-filter: "(?i)anytls|电信"
    url: https://cp.cloudflare.com/generate_204
    interval: 600
    tolerance: 50
    lazy: true

  - name: "🇯🇵 JP-稳定故障转移"
    type: fallback           # 按订阅顺序固定使用首个可用节点，仅在彻底失联时才切换，保护 Claude 会话
    use: [my_airport]
    filter: "(?i)日|jp|japan|tokyo|osaka"
    exclude-filter: "(?i)anytls|电信"
    url: https://www.anthropic.com/
    interval: 600
    lazy: true

  - name: "🇺🇸 US-最低风险节点"
    type: url-test
    use: [my_airport]
    filter: "(?i)美|us|united states|america"
    exclude-filter: "(?i)anytls|电信"
    url: https://cp.cloudflare.com/generate_204
    interval: 600
    tolerance: 80
    lazy: true

  - name: "🇺🇸 US-稳定故障转移"
    type: fallback
    use: [my_airport]
    filter: "(?i)美|us|united states|america"
    exclude-filter: "(?i)anytls|电信"
    url: https://www.anthropic.com/
    interval: 600
    lazy: true

  - name: "🇸🇬 SG-新马节点"
    type: url-test
    use: [my_airport]
    filter: "(?i)新|狮城|sg|singapore"
    exclude-filter: "(?i)anytls|电信"
    url: https://cp.cloudflare.com/generate_204
    interval: 300
    tolerance: 40
    lazy: true

  - name: "🇲🇾 MY-马来备用"
    type: url-test
    use: [my_airport]
    filter: "(?i)马|my|malaysia"
    url: https://cp.cloudflare.com/generate_204
    interval: 600
    lazy: true

rules:
  # 第一步：内网直连放行
  - GEOIP,private,DIRECT,no-resolve

  # 第二步：AI 桌面客户端进程强制定向（防系统代理漏网）
  - PROCESS-NAME,ChatGPT,🟢 ChatGPT-美日新
  - PROCESS-NAME,ChatGPT.exe,🟢 ChatGPT-美日新
  - PROCESS-NAME,Claude,🟣 Claude-固定防跳
  - PROCESS-NAME,Claude.exe,🟣 Claude-固定防跳

  # 第三步：Google Gemini / AI Studio 域名（必须排在通用 Google 与代理规则之上！）
  - DOMAIN-SUFFIX,gemini.google.com,✨ Gemini-新马专属
  - DOMAIN-SUFFIX,aistudio.google.com,✨ Gemini-新马专属
  - DOMAIN-SUFFIX,generativelanguage.googleapis.com,✨ Gemini-新马专属
  - DOMAIN-SUFFIX,alkalimakersuite-pa.clients6.google.com,✨ Gemini-新马专属
  - DOMAIN-SUFFIX,makersuite.google.com,✨ Gemini-新马专属
  - DOMAIN-SUFFIX,bard.google.com,✨ Gemini-新马专属
  - DOMAIN-SUFFIX,proactivebackend-pa.googleapis.com,✨ Gemini-新马专属
  - DOMAIN-SUFFIX,deepmind.com,✨ Gemini-新马专属
  - DOMAIN-SUFFIX,deepmind.google,✨ Gemini-新马专属

  # 第四步：Anthropic / Claude 全套域名（走固定防跳组）
  - DOMAIN-SUFFIX,anthropic.com,🟣 Claude-固定防跳
  - DOMAIN-SUFFIX,claude.ai,🟣 Claude-固定防跳
  - DOMAIN-SUFFIX,claude.com,🟣 Claude-固定防跳
  - DOMAIN-SUFFIX,claudeusercontent.com,🟣 Claude-固定防跳

  # 第五步：OpenAI / ChatGPT 全套域名与鉴权/静态资源
  - DOMAIN-SUFFIX,openai.com,🟢 ChatGPT-美日新
  - DOMAIN-SUFFIX,chatgpt.com,🟢 ChatGPT-美日新
  - DOMAIN-SUFFIX,oaistatic.com,🟢 ChatGPT-美日新
  - DOMAIN-SUFFIX,oaiusercontent.com,🟢 ChatGPT-美日新
  - DOMAIN-SUFFIX,auth0.com,🟢 ChatGPT-美日新
  - DOMAIN-SUFFIX,identrust.com,🟢 ChatGPT-美日新
  - DOMAIN-SUFFIX,sora.com,🟢 ChatGPT-美日新

  # 第六步：国内直连与兜底规则
  - GEOSITE,cn,DIRECT
  - GEOIP,CN,DIRECT,no-resolve
  - MATCH,🌐 日常常规浏览
```

### 4.1 iOS 移动端与浏览器环境隔离实务

如果你不仅在 Windows/macOS 上调用 AI，还要在 iPhone/iPad 上使用官方 App，或者需要在同一台电脑上登录高敏感的工作账号，以下两条移动端与浏览器工程实践能大幅降低意外封控概率：

1. **iOS 端的 Stash 与 Shadowrocket 区别对待**：在 iOS 平台上，**[Stash](/clients/stash/)** 完整兼容上方的 Mihomo YAML 语法，你可以直接借助覆写功能启用同样的三分离策略组；而 **[Shadowrocket](/clients/shadowrocket/)** 不解析 Clash 的 `fallback` 与正则过滤 YAML，你应在 Shadowrocket 的「配置」页面里编辑本地规则模块，手动创建三个分组（`ChatGPT`、`Claude`、`Gemini`）并分别勾选日本、美国和新加坡节点，千万不要把全部 AI 域名丢进单一的「延迟测试」总开关里。
2. **Chrome / Edge 独立 Profile 隔离**：日常用来刷国内视频网站、装满各种比价与脚本插件的浏览器环境，往往留有大量本地存储痕迹与复杂的扩展指纹。建议为 Claude、ChatGPT 与 Gemini 单独新建一个干净的浏览器用户配置文件（Profile），不安装无关扩展插件、关闭定位权限（Location Ask -> Block），专门用于生产力 AI 访问，能显著减少莫名其妙的 Cloudflare 盾弹窗。

---

## 五、三大平台高频报错的精准排障 SOP

即便已经把节点切到日本、美国或新加坡，浏览器仍可能因为 **本地缓存污染** 或 **辅助特征泄露** 弹出报错。请按以下顺序逐项排除：

1. **报错：`Something went wrong` 或 `403 Forbidden`**（Cloudflare / Auth0 拦截）：
   - 先打开客户端「连接（Connections）」面板，确认 `chatgpt.com` 与 `auth0.com` 均命中非香港策略组，且没有混杂部分走直连或走香港的碎片请求；
   - 打开浏览器「设置 -> 隐私和安全 -> 清除浏览数据」，**勾选删除目标站点的 Cookie 与站点数据**（仅刷新网页无法清除之前用香港 IP 种下的风控标记 Cookie）；
   - 开启一个新的浏览器无痕窗口重新登录测试。
2. **报错：`Gemini isn't currently supported in your country`**：
   - 90% 是因为 Mihomo 规则中通用的 `Google` 规则排在了 `gemini.google.com` 的上方，把流量送去了香港或日本；请核对 `gemini.google.com`、`aistudio.google.com` 与 `alkalimakersuite-pa.clients6.google.com` 是否全部位于规则表最顶部并指向 `✨ Gemini-新马专属`；
   - 同时检查你的 Google 账号「付款资料或账号地区」是否被长期锁定在不支持地区（Google 支持依据合规记录判定账号地区，纯网络切换无法更改账号后台固化的受限归属）。
3. **报错：WebRTC 泄露或代理扩展冲突**：
   - 保持浏览器处于合规的默认状态，若使用过 Chrome 的 Proxy SwitchyOmega 扩展，开 Clash 时务必将扩展切换为「系统代理」或彻底停用，避免浏览器扩展与 Clash TUN 之间发生双重代理环路。
4. **报错：桌面端 App 一直转圈或报地区不支持**：
   - macOS 与 Windows 版 ChatGPT 或 Claude 桌面原生客户端经常绕过系统 HTTP 代理，或者调用了 `UDP` 与 `HTTP/3` 直连。务必开启 **TUN 模式**，并保留上方配置中的 `PROCESS-NAME` 进程匹配规则；遇到顽固故障时完全退出桌面客户端，切换好规则后再重新启动。
5. **报错：官方 API 密钥调用成功但网页端或图像生成连续触发验证码**：
   - 许多开发者发现自己用 `api.openai.com` 或 `api.anthropic.com` 调用接口完全正常，一打开 `chatgpt.com` 或 `claude.ai` 网页版就卡在 Cloudflare 盾或 Arkose 拼图上。这是因为 API 接口通常依据企业或开发者账单密钥校验、并发特征与网页前端独立，而网页端同时依赖高敏感的浏览器反爬虫网关。遇到网页端反复弹盾时，切勿用脚本暴力刷新页面，应立即在策略组里将出口从 `MEDIUM(30)` 的新加坡切往 `LOW(1)` 的美国节点（如光速云 `US-Yancy-AS138415`），静置几分钟后在新开无痕窗口重新登录。
6. **报错：手机端官方 App 提示地区受限或无法通过登录跳转**：
   - 移动端（iOS 与 Android）应用不仅查看出口 IP，还会读取设备当前的系统语言、时区乃至后台残留的定位权限。更常见的问题是用户只开了「规则模式」却没有把第三方登录鉴权域名（如苹果登录回调或 Google OAuth 回调域名）纳入代理列表，导致主 App 走了美国节点而登录授权页却走了本地直连或香港节点，两段 IP 归属国不一致直接被鉴权网关拒之门外。使用 iOS [Stash](/clients/stash/) 或 Android [FlClash](/clients/flclash/) 时，请确认全局规则库完整包含 `auth0.com`、`identrust.com` 与 `accounts.google.com` 等基础认证域名，并保持整个登录流都在同一低风险出口下完成。

---

## 六、全库 AI 证据分层对照、流量预算与高可用备线

在对比全库 34 家品牌的 AI 适用性时，消费者务必看清 `data/serviceAvailability.json` 中的两类证据标签：**本站真实实测** 对照 **用户提供资料**。截至当前归档，全库只有 **光速云** 拥有 2026-08-19 针对 OpenAI 与 Gemini 的多地区逐行实测截图；其余在文本清单中提及支持 ChatGPT/Claude、且标注「Gemini 视节点而定」的品牌（例如 **暮光加速**、**飞猫云**、**微风网络**、**星岛梦**、**U1S1**、**唯兔云**、**一翻云** 等），尚未取得本站独立的 AI 逐节点解锁截图。因此，若你选择其他对照品牌，建议先购买单月最低档，自行在浏览器无痕模式下用上述三层排查法验证其日本、美国与新加坡节点实际解锁表现。

| 品牌与参考入门档位 | 线路与协议记载 | Clash 订阅支持 | OpenAI / Claude 证据状态 | Gemini 证据状态 | 购前验真重点 |
|---|---|---|---|---|---|
| **光速云**（¥25/月 168GB 或 ¥99/年 69GB/月） | IEPL / IPLC · VLESS / SS / AnyTLS | **支持**（兼备自研客户端） | **实测部分节点解锁**（`EV-020`~`023` 美/日/新解锁） | **实测部分节点解锁**（SG 与 MY 全绿，其余区当次失败） | 须通过规则剥离香港直连，并锁定低风险美/日节点 |
| **暮光加速**（¥20/月 120GB） | BGP · 协议待核实 | 部分支持 | 资料记载支持（未独立实测） | 资料记载视节点而定 | 购前确认是否开放标准 Clash 订阅与日本/美国节点可用率 |
| **微风网络**（¥27/月 200GB） | IEPL · VLESS | 待核实 | 资料记载支持（未独立实测） | 资料记载视节点而定 | 具备 `EV-017` 测速截图，但缺少 AI 解锁逐节点截图需自行测试 |
| **星岛梦**（¥25/月 150GB） | IEPL · 协议待核实 | 待核实 | 资料记载支持（未独立实测） | 资料记载视节点而定 | 具备 `EV-014` 测速截图，需月付自测美/日/新三区风控表现 |
| **一翻云**（¥20/月 150GB） | IEPL · VLESS / SS / Hysteria 2 | 待核实 | 资料记载支持（未独立实测） | 资料记载视节点而定 | 具备 `EV-015` 测速截图，多协议支持须配合新版 Mihomo 内核 |
| **飞猫云**（¥25/月 150GB） | 线路与协议待核实 | 专属客户端为主 | 资料记载支持（未独立实测） | 资料记载视节点而定 | 主打专属客户端，难以通过 Mihomo YAML 做精细三区隔离分流 |
| **无忧链接**（¥19/月 100GB） | 直连 · 协议待核实 | 专属客户端为主 | 资料记载支持（未独立实测） | 资料记载视节点而定 | `EV-019` 仅包含御三家流媒体实测，暂缺 OpenAI/Gemini 截图 |

### 6.1 大模型使用者的流量预算与套餐组合

相比动辄每小时数 GB 的 4K 流媒体，日常以 ChatGPT、Claude 和 Gemini 为主的文字对话、文档总结、图文多模态交互非常节省流量。按平均每天深度交互 3–4 小时、配合少量图片与 PDF 附件上传计算，每月消耗大约只有 **`10–35 GB`**（仅当高频下载生成的长视频或批量生成高分辨率图像时才会增加至 `40–80 GB`）。

结合消费预算与可用性需求，有三种非常务实的套餐组合：
- **高频轻量对话主选**：**光速云轻量版 ¥99/年**（69GB/月，折合 ¥8.25/月，不打折）。69GB 月配额对于纯文本与日常 AI 网页办公绰绰有余；不过切记须一次性支付 ¥99，且不适合同步看大量 4K 视频。
- **综合办公与流媒体兼顾**：**光速云极速版 ¥25/月**（168GB/月，全节点 ×1 倍率，不限设备）。可先月付 ¥25 实测本地晚高峰连通性，再按需决定是否利用长周期折扣。
- **防单一机场波动的热备方案**：如果你本身已经买了一家大流量主力机场，但那家机场的节点频频无法解锁 Gemini 或经常被 OpenAI 弹盾，完全可以叠加一份 **光速云致敬斯诺克147永久套餐**（¥147/次 · 247GB 不过期总流量）。通过 Clash 的多订阅 `proxy-providers`，只把 `Claude`、`ChatGPT` 和 `Gemini` 这几十个域名精准分流到光速云低风控/解锁组上，每月可能只消耗 5–10GB 备用流量，247GB 额度能作为长期稳定的 AI 专用应急通道持续待命（注：不过期指流量不按月清零，不代表无限期运营担保）。

你可以使用下方计算器估算自己每天的对话、网页浏览与日常并发所需月流量：

<DecisionToolsSuite single-tool="traffic" />

---

## 七、平台合规红线与长期账号安全备忘

最后必须重申一条常被商业评测刻意淡化的行业底线：**再干净的网络线路，也只能保证你的「传输路径」合规与低风险，绝不构成对平台账号本身合规性的担保**。无论是 OpenAI、Anthropic 还是 Google，在账号封控与订阅审核上始终遵循「网络环境 + 账号资质 + 支付链路 + 使用行为」四维联合评估：

1. **严守平台区域与支付合规**：不要试图借助任何代理节点或第三方代充渠道去绕过官方设置的地区验证、国际信用卡 BIN 属地核验或手机短信验证；保持账号注册信息与合法支付工具的真实、一贯性，是避免充完会员即遭封号的第一前提。
2. **明确共享节点与独享定制的边界**：即便在 `EV-020`–`EV-022` 中美国节点的风险评级低至 `LOW(1)`，它本质上依然属于 **商宽/机房IP** 共享出口。对于极度依赖单账号长期资产积累的高价值团队或高并发 API 生产环境，建议对照评估具备独立 IP 隔离能力的定制方案（如光速云定制版 ¥680/月 500GB，需线下核对独立部署规格），或直接通过云厂商官方合规企业 API 通道接入，切忌将核心生产业务完全捆绑在低价共享机场之上。
3. **养成周期性自检出口与定期续订前复测习惯**：各家云服务商的机房 IP 段每月都可能被上游重新广播或被 AI 平台安全团队刷新风控评分。因此，哪怕在今天用着非常稳定的节点组，在续费半年付、年付或遇到新版客户端更新后，也建议先用无痕浏览器配合目标平台官方网页测试一次，并在 Clash 连接面板确认没有发生规则逃逸或本地 DNS 泄漏。对于重度依赖大模型辅助工作的个人与团队，始终保持一份不按月清零的小额备用订阅（或提前记录好品牌官网备份渠道与工单联系路径），才能在极端网络波动期间把工作中断的风险压到最低。
