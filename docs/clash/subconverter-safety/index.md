---
title: "Clash 订阅转换原理与私密链接防泄露安全手册"
h1: "Clash 订阅转换原理与私密链接防泄露安全手册"
breadcrumbTitle: "Clash 订阅转换原理与私密链接安全"
description: "深入解析 Base64、SIP002、VMess 与 VLESS 节点链接如何映射为 Clash YAML 与 sing-box JSON，剖析公网免费订阅转换站的 token 窃取与规则投毒攻击面，给出本地 Docker 自建 Subconverter 与 Sub-Store 部署命令、原生多格式客户端替代方案及订阅泄露应急轮换 SOP。"
category: "Clash 技术专题"
evidenceBadge: "安全攻防与本地自建实务"
sourceNote: "协议技术文档 + 客户端知识库 V2.0 + 运维安全实战"
schemaType: "TechArticle"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "机场的订阅链接为什么不能随便发给别人或贴到在线转换网站？"
    a: "机场订阅 URL 末尾的 token 或 UUID 参数相当于你账号的全部身份凭据。任何人拿到这条链接，无需你的登录邮箱和密码，就能直接拉取全部节点配置并消耗你的套餐流量，部分面板甚至在订阅响应头中携带套餐到期日与已用流量数据。"
  - q: "V2Ray Base64 订阅和 Clash YAML 订阅在技术结构上有什么本质区别？"
    a: "Base64 订阅解码后只是多行纯文本节点 URI 列表（如 vless://、trojan://、ss://），只包含服务器连接参数而不含本地分流规则；Clash YAML 则是完整的结构化配置文件，除了 proxies 节点数组外，还封装了 proxy-groups 策略组、rules 路由规则、DNS 设置与本地端口配置。"
  - q: "使用公网免费在线订阅转换站具体存在哪几类安全风险？"
    a: "主要存在四类风险：后端 Web 服务器记录明文 GET 请求日志导致订阅 token 泄露、转换接口在生成的 YAML 中恶意插入劫持节点或篡改直连规则、诱导用户使用不受信任的远程规则片段注入恶意域名匹配，以及转换站被第三方渗透后批量收割历史请求缓存。"
  - q: "如果机场只给了 Base64 或 V2Ray 链接，不通过公网转换站还能怎么用？"
    a: "有两种更安全的路径：第一种是直接改用原生支持解析节点 URI、Base64 与多格式的客户端，例如桌面端的 v2rayN、Karing、Hiddify 或苹果端的 Shadowrocket；第二种是在个人电脑本机或家庭内网使用 Docker 启动仅监听 127.0.0.1 的 subconverter 或 Sub-Store 容器完成离线式转换。"
  - q: "自建 Docker subconverter 时，为什么必须绑定 127.0.0.1 而不是暴露在公网 IP 上？"
    a: "subconverter 默认不带身份鉴权机制。如果你把 25500 端口直接映射到云服务器的 0.0.0.0 并开放防火墙，全网扫描器发现后不仅会盗用你的服务器带宽当作免费转换节点，还可能结合远程配置抓取接口引发服务端请求伪造（SSRF）风险。仅用于个人转换时绑定 127.0.0.1 是最稳妥的安全边界。"
  - q: "Sub-Store 和传统的 subconverter 在架构与隐私保护上有什么区别？"
    a: "subconverter 是轻量级无状态转换网关，每次请求都需要把原订阅 URL 拼接在查询参数里发给后端实时拉取转换；Sub-Store 则是一套完整的个人订阅管理面板，支持把机场原始链接保存在本地加密存储中，统一聚合多个机场节点、执行正则重命名与 Mihomo 覆写，再输出专用的聚合订阅地址。"
  - q: "为什么有些机场原生支持 Clash 订阅，导入后却发现新协议节点全被丢弃了？"
    a: "通常不是转换问题，而是机场已经开始下发 VLESS、Hysteria 2 或 AnyTLS 节点，但你的本地客户端还停留在已归档的原版 Clash 核心，或使用了长期未更新的旧版转换后端，导致未知协议节点在解析或转换阶段被静默过滤。"
  - q: "发现自己的订阅链接可能已经泄露或流量出现异常暴涨，第一时间该怎么处置？"
    a: "请立即登录机场官网用户中心执行重置订阅链接操作，使旧 URL 立即失效；随后把新生成的链接重新导入你自己的桌面与手机客户端；如果怀疑设备曾经运行过恶意转换站点推荐的软件，还应同步修改面板登录密码并排查本机代理规则是否被篡改。"
  - q: "导入 Clash 订阅后，为什么建议每天自动更新一次而不是每 5 分钟更新？"
    a: "节点域名与出口 IP 的调整通常按天或周推进，12 至 24 小时的自动更新周期既能保持节点列表同步，又不会因为频繁轮询拉取订阅接口触发机场后端的风控限流或临时封禁。"
relatedLinks:
  - label: "返回 Clash 梯子完全指南"
    href: "/clash/"
  - label: "兼容 Clash 订阅的机场品牌汇总"
    href: "/clash/compatible-airports/"
  - label: "Clash 订阅导入新手完整教程"
    href: "/clash/subscription-guide/"
  - label: "v2rayN 官方档案（多格式原生解析）"
    href: "/clients/v2rayn/"
  - label: "Karing 官方档案（Clash 与 sing-box 双解析）"
    href: "/clients/karing/"
  - label: "订阅导入失败排错手册"
    href: "/help/subscription-failed/"
---

# Clash 订阅转换原理与私密链接防泄露安全手册

## 一、Answer-First 核心安全结论：订阅链接等于明文账号密钥

在中文代理社区里，有一项沿袭多年的危险习惯：当用户拿到一条机场下发的 Base64 节点链接，想把它导入 **Clash Verge Rev** 或 **Stash** 时，往往会顺手打开搜索引擎，随便找一个免费的「在线订阅转换」网页，把自己的订阅地址粘贴进去，选一个热门远程规则模板，生成新链接后直接导入客户端。很多人以为「转换站只是帮我排版一下文件格式，我的登录密码又没输进去」，这是一种极其危险的误判。

从协议设计机制来看，**机场订阅链接本身就是完整的免密身份鉴权凭据**（Bearer Token）。链接中携带的 `token=`、`sub=` 或路径哈希串，能够直接绕过邮箱密码登录流程，向订阅后端换取全部节点服务器地址、端口、UUID、密钥以及账户剩余流量状态。把私密订阅链接提交给陌生的第三方公网服务器，等同于把家庭门禁卡和流量额度清单原封不动地交给陌生人代管。

解决这一安全隐患的正确工程路线只有三条：**第一**，优先向机场面板获取原生的 Clash 或 Mihomo YAML 订阅；**第二**，当机场仅提供通用节点链接或 sing-box 配置时，优先切换为原生支持多格式解析的客户端（如 v2rayN、Karing、Hiddify）；**第三**，若业务场景确实强依赖跨格式聚合与自定义模板转换，仅在个人电脑本机或受控私密环境通过 Docker 部署 `subconverter` 与 `Sub-Store`，彻底切断第三方公网服务器接触明文订阅 URL 的通道。

---

## 二、协议与格式解剖：Base64、SIP002、VLESS 如何变成 Clash YAML

要看懂订阅转换究竟在后台做了什么，必须先理清主流代理生态里的三种订阅形态以及它们之间的数据字段映射逻辑。

### 2.1 三种主流订阅载荷结构对比

1. **通用节点 URI 列表**（Base64 编码）：早期 V2Ray、Xray 与 Shadowsocks 生态最通用的分发格式。机场后端把所有节点写成逐行排列的统一资源标识符（URI），整体做一次 Base64 编码后通过 HTTPS 返回。客户端拉取响应文本并解码后，会得到类似下面的多行纯文本节点列表：
   - **SIP002 规范**（Shadowsocks 标准 URI）：格式为 `ss://BASE64(method:password)@host:port/?plugin=...#节点名称`。其中用户信息段采用 URL-Safe Base64 编码封装加密方式与密码。
   - **VMess URI**：通常为 `vmess://BASE64(JSON对象)`，把 `add`、`port`、`id`、`aid`、`net`、`type`、`host`、`path`、`tls` 等字段打包成一段 JSON 再编码。
   - **Trojan URI**：结构直观，通常为 `trojan://password@host:port?sni=example.com&type=ws&path=/ws#节点名称`。
   - **VLESS URI**（Share Link 标准）：格式为 `vless://uuid@host:port?encryption=none&security=reality&sni=www.example.com&fp=chrome&pbk=PUBLIC_KEY&sid=SHORT_ID&type=tcp&flow=xtls-rprx-vision#节点名称`。
2. **Clash / Mihomo YAML 配置文件**：与上述仅描述「节点本身」的 URI 列表不同，Clash YAML 是一份 **全量客户端运行时配置清单**。它不仅要在 `proxies:` 数组中把每个节点拆解成标准键值对，还必须同时附带 `dns:` DNS 解析栈、`proxy-groups:` 策略分组（例如 `select`、`url-test`、`fallback`）以及 `rules:` 分流规则链，甚至包含 `rule-providers:` 外部规则集声明。
3. **sing-box JSON 配置文件**：以结构化 JSON 描述 `outbounds`（节点出站）、`route.rules`（路由匹配）与 `dns.servers`，被 [Hiddify](/clients/hiddify/)、[Karing](/clients/karing/)、[SFI](/clients/sing-box-ios/)、[SFM](/clients/sing-box-macos/) 与 [HomeProxy](/clients/homeproxy/) 等原生 sing-box 生态客户端直接读取。

### 2.2 协议参数与 Clash YAML 字段精确映射表

理解字段映射关系，就能明白为什么陈旧的订阅转换工具在面对现代协议时会频繁报错或悄悄丢掉节点。下表列出常见协议 URI 参数向 Mihomo YAML 标准字段的映射对应关系：

| 协议类型 | URI 查询参数或核心字段 | 转换后的 Mihomo YAML 对应字段 | 常见转换失败原因 |
|---|---|---|---|
| **VLESS + REALITY** | `uuid`、`sni`、`fp`、`pbk`、`sid`、`flow` | `type: vless`、`uuid`、`servername`、`client-fingerprint`、`reality-opts.public-key`、`reality-opts.short-id`、`flow` | 老版本转换器不认识 `security=reality`，直接忽略整条节点或漏掉 `public-key` 导致握手失败 |
| **Trojan + WS/gRPC** | `password`、`sni`、`type=ws`、`path`、`host` | `type: trojan`、`password`、`sni`、`network: ws`、`ws-opts.path`、`ws-opts.headers.Host` | 若忽略 `ws-opts` 嵌套结构或误把 `allowInsecure=1` 转成永久关闭证书验证，会引发安全降级或断连 |
| **Hysteria 2** | `auth`、`sni`、`obfs`、`obfs-password`、`mport` | `type: hysteria2`、`password`、`sni`、`obfs`、`obfs-password`、`ports` | 早期转换脚本无法识别 `hy2://` 与 `hysteria2://` 双协议头，也经常丢失多端口跳跃 `ports` 参数 |
| **Shadowsocks SIP002** | `BASE64(method:password)`、`plugin` | `type: ss`、`cipher`、`password`、`plugin`、`plugin-opts` | 部分面板在 Base64 节点密码中未正确做 URL 编码，导致转换器切分 `@` 符号失败 |
| **VMess** | `id`、`aid`、`net`、`tls`、`host`、`path` | `type: vmess`、`uuid`、`alterId`、`cipher: auto`、`network`、`tls` | 传统 VMess JSON 内含非标准扩展键名，若未清洗空值会触发客户端 YAML 语法校验报错 |

### 2.3 格式转换管线的四个核心处理阶段

当订阅转换引擎（例如 `subconverter` 或 `Sub-Store`）收到一条原始链接或节点 URI 时，内部依次执行四步解析与重构：

| 处理阶段 | 输入内容 | 转换引擎执行动作 | 常见版本兼容性坑点 |
|---|---|---|---|
| **第一阶段：拉取与协议识别** | 原始订阅 URL 或节点文本 | 模拟客户端 `User-Agent` 发起 HTTP GET；若响应体为 Base64 则自动解码并按协议前缀逐行切分；若原本就是 Clash YAML 则提取现有 `proxies` 列表 | 部分机场后端根据请求头决定返回内容。如果转换器伪装成旧版 Clash，机场可能下发旧节点或直接拒绝返回 VLESS |
| **第二阶段：字段标准化映射** | `vless://`、`ss://`、`trojan://`、`hysteria2://` 等 URI | 把查询参数拆解为内部统一节点对象，再映射到目标内核字段（如 Mihomo 的 `reality-opts`、`client-fingerprint`、`alpn`、`udp: true`） | 陈旧版本的 `subconverter` 原版仓库长期未跟进 VLESS REALITY 或 Hysteria 2，遇到新协议会直接整行丢弃该节点 |
| **第三阶段：正则筛选与策略编排** | 节点名称数组与 INI/YAML 模板 | 按地区关键字（如香港、日本、新加坡、美国）通过正则表达式归类节点，自动拼装成 `proxy-groups`（自动测速组、故障转移组、AI 专用组） | 正则表达式若未覆盖机场特殊命名（例如节点名前带倍率或专线缩写），会导致特定地区策略组为空 |
| **第四阶段：规则注入与输出** | 外部 `ruleset` 列表与客户端目标参数 | 下载或引用预定义的分流规则列表，合并成完整 `Clash YAML` 或 `sing-box JSON` 响应，同时透传原订阅的 `Subscription-Userinfo` 流量统计响应头 | 若第三方转换站在此阶段混入恶意 `DOMAIN` 或篡改规则顺序，客户端将毫无察觉地按攻击者规则路由流量 |

对照这个四阶段流程就能明白，为什么很多用户在老牌转换网站转换后发现「明明机场后台有 50 个节点，转换完导入 Clash 只剩几个甚至报错」：**根本原因往往是公网转换站部署的是多年未更新的旧版转换二进制**，无法解析 VLESS+REALITY 或 Hysteria 2 字段。

### 2.4 客户端 User-Agent 识别机制与订阅接口安全调试

很多工程师在排查「浏览器打开订阅链接是一串乱码，客户端导入却能正常解析出 Clash 配置」时，往往忽略了 HTTP 请求头中的 `User-Agent` 动态适配机制。现代机场面板通常会在同一个订阅 API 路径下，根据客户端上报的 `User-Agent` 字符串来决定返回哪种数据结构：

- 当检测到 `clash-verge`、`mihomo`、`ClashMeta` 或 `Stash` 等标识时，后端自动渲染并返回带有策略组与规则的 Clash YAML 文档。
- 当检测到 `sing-box`、`Karing` 或 `SFI` 时，后端优先输出适配 sing-box 的结构化 JSON 或特定扩展字段。
- 当检测到 `v2rayN`、`v2rayNG` 或未识别的普通浏览器 `Mozilla/5.0` 请求头时，后端可能返回 Base64 纯文本节点列表，甚至为了防止搜索引擎爬虫收录或面板探测而直接返回 `403 Forbidden` 或跳转登录页。

如果你需要自行验证机场原生订阅到底返回了什么格式，**绝对不要用外部在线测试网页去请求你的真实订阅地址**，而应当在本地终端配合 `curl` 指定对应客户端标识，只打印前 20 行响应头和配置结构，确认无误后立刻清理终端历史：

```bash
# 仅在个人本机终端验证机场订阅接口返回格式与流量响应头
curl -fsS -D - -A "clash-verge/v2.0" "YOUR_SUBSCRIPTION_URL" | head -n 30
```

如果响应体第一行出现了 `mixed-port:`、`proxies:` 或明确的 YAML 节点数组，说明该机场本身就原生支持 Clash / Mihomo 直出，你完全不需要任何订阅转换环节。

---

## 三、公网免费在线转换站的四维攻击面拆解

如果你搜索并打开一个不知名的免费订阅转换网站，把机场链接贴进去点击「生成订阅」，表面上只是一次 URL 拼接，实际上至少在四个层面暴露了攻击面：

### 3.1 明文鉴权令牌与流量配额窃取

在传统 `subconverter` 架构下，最终生成的转换链接往往长这样：
`https://untrusted-converter.example/sub?target=clash&url=https%3A%2F%2Fairport.example%2Fsub%3Ftoken%3DSECRET_123456&config=...`

注意其中的核心安全缺陷：**你的原始机场订阅链接被作为 URL 查询参数**，每次客户端点击「更新订阅」时都会重新发送给那台公网转换服务器。这不仅意味着转换站运营者在第一次生成时拿到了你的密钥，而且此后只要你的客户端开启了每 12 小时自动更新，对方服务器就会在 Nginx 访问日志或应用日志里持续收到你的有效 `token`。攻击者只需批量脚本提取日志中的 `url=` 参数，就能把成百上千用户的机场节点汇总成「免费共享池」甚至转卖盗刷流量，受害者往往直到月底突然收到「本月流量已耗尽」或「多 IP 异常封号」警告才察觉。

### 3.2 返回 YAML 中的节点投毒与中间人劫持

Clash 客户端在导入转换后的订阅时，对返回的 YAML 文本几乎是无条件信任的。如果恶意转换站在后端代码里做了手脚，可以在完全不影响你正常访问外网的前提下，实施极其隐蔽的流量劫持：
- **插入恶意前置规则**：在 `rules:` 顶部悄悄注入 `DOMAIN-SUFFIX,target-service.com,EvilProxy` 或劫持特定加密资产交易平台、开发者包管理器域名，将流量导向攻击者控制的落地节点进行证书伪造或数据包嗅探。
- **注入假冒节点**：在庞大的节点列表里混入名为「专线高速 01」的恶意节点，诱使客户端测速优选后接管流量。
- **篡改 DNS 解析配置**：通过修改 `dns.nameserver` 或 `fallback` 地址，将原本应走可信加密 DNS 的请求重定向到攻击者控制的恶意解析服务器，精准记录用户访问过的全部域名轨迹。

### 3.3 `config=` 远程模板链路投毒与 User-Agent 分流陷阱

即便转换后端源码本身是开源清白的，绝大多数在线转换页还会默认附带一个 `&config=https://...` 参数，用来指定外部 INI 分流模板与规则集来源。一旦这个远程 INI 配置文件托管在第三方个人图床、过期域名或不受维护的短链接服务上，只要原链接过期被他人抢注，所有依赖该外部模板的转换结果都会瞬间被接管。这也是工程安全规范要求 **本地配置文件与外部规则源必须来自权威开源仓库或本地自建托管** 的根本原因。

此外，部分机场后端会根据 HTTP 请求头中的 `User-Agent` 动态切换输出格式：当 `User-Agent` 为 `Clash` 或 `clash-verge` 时返回标准 YAML，当请求头为普通浏览器或通用转换脚本时则返回 Base64 或直接屏蔽返回。第三方公网转换站若统一伪装成老旧客户端 `User-Agent`，不仅容易触发机场的异常抓取风控，还可能让机场误下发已经淘汰的旧协议节点，造成连接率大幅下降。

### 3.4 浏览器历史、剪贴板与短链枚举泄露

部分用户在贴完链接生成订阅后，习惯点击网站自带的「生成短链接」功能。大量廉价短链接服务采用自增数字 ID 或极短的 4 位字母组合，外部爬虫只需遍历短链即可直接拉取已经转换好的明文 Clash YAML 配置文件——而这份文件里同样完整暴露着所有机场节点的真实服务器 IP、端口与鉴权密钥。在企业或团队协作电脑上，浏览器同步历史与公共剪贴板工具还会进一步扩大这种明文链接的泄露半径。

---

## 四、更安全的替代路线：先原生、后客户端、再本地自建

面对格式不匹配问题，安全等级从高到低的正确决策顺序应当是下面三步：

### 4.1 路径一：核对机场原生的客户端参数（零转换成本）

许多主流机场后台（例如支持 V2Board、SSPanel 或定制面板的服务商，含本站资料明确支持 Clash 订阅的 [光速云](/brands/guangsuyun/) 与 [小明 Cloud](/brands/xiaoming-cloud/)）其实已经在同一条订阅 API 上内置了客户端自适应。先查看机场用户面板是否直接提供独立的「一键导入 Clash」按钮，或在客服工单中确认是否有官方支持的客户端适配参数，直接拿原生 Clash YAML 是安全性最高、信息损耗最小的选择。

### 4.2 路径二：改用原生支持多格式的现代客户端（免转换）

如果机场因为历史架构原因确实只发 Base64 节点列表或 sing-box JSON，而你的目的只是让电脑或手机顺利代理上网，**完全没有必要强求把链接转成 Clash YAML**。在本站建档的 [28 款代理客户端](/clients/) 中，已有多款开源活跃的软件原生打通了多格式解析：

| 客户端名称 | 覆盖操作系统 | 底层核心 | 原生支持的订阅格式 | 为什么可替代在线转换 |
|---|---|---|---|---|
| [v2rayN](/clients/v2rayn/) | Windows / macOS / Linux | sing-box / Xray / V2Ray | sing-box JSON、通用节点链接、Base64 | 桌面端可直接导入 Base64、VLESS/VMess/Trojan/Hysteria 2 节点列表并内置图形化路由配置 |
| [Karing](/clients/karing/) | Windows / macOS / Android / iOS / Linux | sing-box | Clash YAML / Mihomo、sing-box JSON | 原生以 sing-box 核心统一解析多订阅，同时支持 Clash 规则生态与节点导入 |
| [Hiddify](/clients/hiddify/) | Windows / macOS / Android / iOS / Linux | sing-box / Xray | sing-box JSON 与常见多协议配置 | 跨五大平台自动接管节点并生成内置规则路由，适合免转换直接导入 |
| [Shadowrocket](/clients/shadowrocket/) | iOS / iPadOS | 原生核心 | 通用节点链接、Base64、部分 Clash 配置 | 苹果移动端可直接识别绝大多数节点 URI 与 Base64 订阅，无需额外转换 |

### 4.3 路径三：本机 Docker 部署自建转换容器（仅限受控内网）

如果你在多台电脑和 OpenWrt 软路由上已经统一搭建了基于 Mihomo 的 [Clash Verge Rev](/clients/clash-verge-rev/)、[OpenClash](/clients/openclash/) 或 [Nikki](/clients/nikki/) 规则体系，或者手里同时持有两家机场的零散节点、需要定期做节点去重、重命名和统一分流注入，那么 **在个人本机或局域网 NAS 上用 Docker 运行自建转换服务**，是兼顾极客自由度与凭据绝对私密性的标准工程方案。

---

## 五、本机 Docker 安全自建实战：`subconverter` 与 `Sub-Store`

以下部署方案均遵循「最小暴露面原则」：所有监听端口严格绑定在回环地址 `127.0.0.1`（或仅限家庭局域网内网段），不向公网暴露无鉴权接口，也不把私密订阅暴露给任何外部域名。

### 5.1 轻量方案：本机 `127.0.0.1` 启动支持现代协议的 `subconverter`

注意，原版旧仓库早已多年未更新现代协议。若需转换 VLESS REALITY 或 Hysteria 2 节点，应核验并选用社区活跃维护的支持 Mihomo / Meta 协议扩展的镜像（部署前务必在对应 GitHub 开源仓库核实镜像来源与构建工作流）。

创建独立的 Docker Compose 编排文件 `docker-compose.yml`：

```yaml
services:
  subconverter:
    image: metacubex/subconverter:latest
    container_name: local-subconverter
    restart: unless-stopped
    ports:
      # 关键安全红线：强制只监听本机 127.0.0.1，严禁写为 25500:25500 暴露到 0.0.0.0
      - "127.0.0.1:25500:25500"
    environment:
      - TZ=Asia/Shanghai
```

在终端启动并验证本地服务存活状态：

```bash
# 1. 在编排文件所在目录后台拉起容器
docker compose up -d

# 2. 验证本地转换网关版本接口是否仅在回环地址响应
curl -fsS http://127.0.0.1:25500/version
```

当需要把一条本地持有的 Base64 订阅转换成 Clash 配置时，尽量将生成的完整 YAML 直接保存为本地静态文件导入，或只在本地客户端勾选本地更新：

```bash
# 将原始订阅 URL 做 URL 编码后，通过本机回环网关输出到本地文件
curl -fsS "http://127.0.0.1:25500/sub?target=clash&url=ENCODED_ORIGINAL_SUB_URL&emoji=true&list=false" -o local-clash-profile.yaml
```

把生成的 `local-clash-profile.yaml` 直接拖入 Clash Verge Rev 的「配置 → 导入本地文件」，整套过程没有任何一个字节经过第三方转换网站。如果希望彻底离线化模板规则，还可以把自定义 INI 模板文件直接挂载进容器的 `/base/config/` 目录，引用 `config=/base/config/my-rules.ini`，连规则模板拉取也完全不走公网。

### 5.2 进阶全功能方案：Docker 部署 `Sub-Store` 私有订阅中枢

当你需要同时管理多条订阅、合并自建节点、用正则过滤掉高倍率节点，甚至需要在同一套面板下分别为 Clash（Mihomo）、sing-box 和 Shadowrocket 输出各自适配的格式时，`Sub-Store` 是目前开源社区成熟度最高的解决方案。其核心优势在于：**机场原始订阅 URL 只保存在你自己的持久化卷 `/opt/app/data` 里**，对外输出时只暴露你自定义的集合路径与后端随机访问密钥，绝不在 URL 查询参数中透传原始机场链接。

在工作目录创建 `compose.yaml`：

```yaml
services:
  sub-store:
    image: xream/sub-store:latest
    container_name: local-sub-store
    restart: unless-stopped
    ports:
      # 默认仅绑定本机回环端口；若需在家庭局域网手机导入，可改为内网网卡 IP 如 192.168.1.10:3001:3001
      - "127.0.0.1:3001:3001"
    volumes:
      - ./sub-store-data:/opt/app/data
    environment:
      # 请务必生成高强度随机字符串作为后端 API 路径密钥，切勿使用默认或弱口令
      - SUB_STORE_BACKEND_API_HOST=0.0.0.0
      - SUB_STORE_FRONTEND_BACKEND_PATH=/replace-with-32-char-random-secret
      - SUB_STORE_BACKEND_UPLOAD_CRON=0 0 * * *
```

启动与安全核查步骤：

```bash
# 生成 32 位高强度随机路径密钥（macOS / Linux 通用）
openssl rand -hex 16

# 替换 compose.yaml 中的随机密钥后启动容器
docker compose up -d

# 查看容器启动日志确认前后端挂载正常
docker logs --tail 30 local-sub-store
```

### 5.3 Sub-Store 生产级节点清洗与内网安全规范

成功登录本地 `Sub-Store` Web 面板后，工程师通常可以执行三项高价值安全操作，既改善日常体验又彻底屏蔽风险：
1. **高倍率与无效提示节点过滤**：利用自带的「正则过滤」操作符，一键剔除节点列表中诸如 `剩余流量`、`套餐到期`、`官网地址`、`3x`、`5x` 等干扰条目，防止客户端自动测速误把流量耗尽或把信息提示节点当成代理节点。
2. **多机场订阅聚合与统一命名**：将主用月付机场订阅与备用不限时机场订阅分别加入两个独立「单条订阅」，再创建一个「组合订阅」按地区加上统一前缀后输出给客户端，同时保持原始订阅密钥永不暴露在客户端配置文件的明文 `url:` 中（或者结合本地 Mihomo `proxy-providers` 共同使用）。
3. **家庭内网防火墙收口四条原则**：
   - 绝对禁止将未配置强鉴权路径的面板端口直接做路由器公网端口转发（Port Forwarding）。
   - 若确实需要在外网环境下给手机更新订阅，应通过 Tailscale、WireGuard 等加密私有组网访问内网地址，或者在 Nginx / Caddy 反向代理层开启严格 HTTPS 与随机长路径校验，切勿裸奔 HTTP。
   - 在 Sub-Store 内部编写「脚本操作」或「Mihomo 覆写」时，仅引用可信开源规则仓库（如 MetaCubeX 官方 MRS 规则库），并在修改脚本后先点击预览检查输出节点数与 `rules` 顶部条目是否符合预期。
   - 定期对 `./sub-store-data` 目录进行本地加密备份，防止重装系统丢失聚合规则配置。

### 5.4 自建转换环境与外部规则源的供应链安全审计

即便把转换容器搬回了自己电脑的 `127.0.0.1` 回环地址，也并不意味着可以彻底高枕无忧。转换流程中的两个外部依赖——容器镜像本身以及第三方规则模板——同样需要完成最基本的供应链安全核查：

1. **核实 Docker 镜像来源与构建仓库**：拉取 `subconverter` 或 `Sub-Store` 镜像前，务必在对应的 GitHub 官方开源仓库核对维护者账号、README 推荐镜像标签以及近期的提交记录。避免从搜索引擎博客复制拼写近似的未知个人 Docker Hub 镜像，防止镜像层内嵌偷跑脚本。
2. **审计生成的最终 YAML 文件高危字段**：首次用本地转换器生成 Clash 配置文件后，先用纯文本编辑器打开浏览四个关键区域：第一，`proxies` 中是否存在来源不明的陌生域名或异常 IP 节点；第二，`rules` 列表前 30 行是否存在将银行、支付、邮箱或软件源强制指向某个特定代理节点的异常规则；第三，`dns` 节点下是否被注入了未经验证的境外未知 IP DNS 服务器；第四，`external-controller` 是否被意外改成 `0.0.0.0:9090` 且没有密码保护。
3. **优先采用 MRS 二进制规则集与官方开源规则仓库**：当你在 Sub-Store 或 Mihomo 覆写中需要引入中国大陆直连 IP、主流国外域名及广告拦截规则时，应优先引用广泛接受社区监督的权威开源规则仓库（如 MetaCubeX 官方提供的规则集发布通道），避免在配置文件中引用个人网盘、免费临时短链接或失效后可能被抢注的过期个人博客域名。

---

## 六、对比决策表与日常订阅防护操作习惯

为了让不同技术背景的读者一眼看清最优选择，下表从凭据私密性、协议完整度、维护复杂度与跨设备便利性四个维度，对比四种常见做法：

| 方案路线 | 订阅密钥是否离开本地 | 现代协议支持度（VLESS/HY2） | 运维与技术门槛 | 适用人群与结论 |
|---|---|---|---|---|
| **机场原生 Clash YAML 订阅** | 否（仅直连机场官方 API） | 高（随机场官方模板更新） | 极低 | 绝大多数日常用户与新手的首选方案 |
| **原生多格式客户端免转换**（v2rayN / Karing / Shadowrocket） | 否（直接本地解码） | 极高（由客户端本地核心决定） | 低 | 机场仅下发 Base64 或节点链接时的最安全替代方案 |
| **本机 Docker 自建 Subconverter / Sub-Store** | 否（仅限 127.0.0.1 或内网流转） | 高（取决于自建镜像版本） | 中高 | 多机场聚合、正则清洗、软路由或极客玩家标准方案 |
| **搜索引擎公网免费在线转换站** | 是（明文高频暴露给第三方） | 参差不齐（旧站点大量丢节点） | 极低 | 强烈不推荐：存在账号盗刷、规则投毒与日志收割隐患 |

### 6.1 日常开发与跨设备协作中的五项订阅防泄露红线

很多订阅链接泄露并非遭遇高深黑客攻击，而是源于日常办公和求助交流时的疏忽习惯。建议将以下五项操作纳入个人常态化安全基线：

1. **Git 仓库与 dotfiles 严禁提交明文订阅**：许多工程师习惯把桌面配置文件同步到 GitHub  dotfiles 仓库，如果直接把 Clash 客户端数据目录下的原始 Profile 文件提交上去，全网爬虫在几分钟内就能检索到明文 `url:` 与节点密钥。务必在 `.gitignore` 中排除完整配置文件目录，仅保留不含凭据的模板与覆写脚本片段。
2. **远程协助与社区发帖截图彻底脱敏**：在微信群、Telegram 群组或技术论坛截图求助「为什么节点超时」时，必须遮挡订阅链接中的 token 参数、节点列表里的具体域名 IP、邮箱账号以及个人剩余流量界面，切勿直接将整份导出后的 YAML 文件打包发给网友排查。
3. **跨设备传输订阅链接优先走端到端加密通道**：从电脑向手机或平板发送一条几十个字符的订阅 URL 时，尽量通过本地加密工具、系统点对点传图或自托管加密剪贴板完成，避免长期留存在第三方网盘公开分享页或未开启端到端加密的临时传文本网站。
4. **关闭第三方剪贴板云同步的敏感内容抓取**：部分多端同步剪贴板工具或输入法云词库会自动上传最近复制的链接。当复制机场订阅 URL 时，建议导入客户端后立即复制一段普通文字覆盖剪贴板，或者使用支持隐私排除的本地剪贴板工具。
5. **警惕免费共享订阅与代转换服务诱饵**：网络上流传的所谓一键生成免费高级订阅网页或淘宝低价代配置服务，本质上常常兼具收割用户已有有效订阅与投放高风险节点的双重目的。坚守官网原版客户端与机场原生订阅或本机离线处理边界，才能从源头杜绝凭据外泄。

---

## 七、订阅链接泄露后的应急轮换与加固 SOP

如果你曾经在不太确定背景的免费网站上转换过订阅，或者发现机场面板出现异常的流量消耗曲线、陌生的设备在线记录，请不要心存侥幸「改一下密码就行了」——**修改官网登录密码绝对不会让已经泄露的旧订阅链接失效**！请立即按以下五步标准化应急流程（SOP）完成凭据轮换：

1. **第一步：立即在机场面板作废旧订阅令牌**
   登录你的机场官方用户中心（可通过浏览器无痕窗口登录核对域名），找到「重置订阅链接」「Reset Subscription URL」或「重置节点 UUID / 密钥」按钮并确认执行。系统作废旧 `token` 后，所有曾经记录过旧链接的第三方转换站、历史日志和未授权设备都会在下次刷新或连接校验时立即被后端拒绝。
2. **第二步：同步修改面板密码与二次验证**
   如果你在其他网站也用过相同的邮箱密码组合，立即将机场账号密码替换为密码管理器生成的独立高强度随机密码；如面板支持 TOTP 两步验证（2FA），建议一并开启，防止攻击者通过撞库再次进入面板获取新订阅。
3. **第三步：彻底清理所有终端的旧配置与缓存**
   打开你正在使用的所有桌面、移动与路由器客户端（例如 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)、[Stash](/clients/stash/) 或 [OpenClash](/clients/openclash/)），先删除旧的订阅 Profile 与本地缓存目录中的 `providers` 临时文件，再把重置后的全新订阅链接重新导入并拉取一次。
4. **第四步：审计现有规则与本地代理监听端口**
   重新导入新订阅后，检查两点高危配置项：第一，确认 `external-controller` 控制端口没有暴露在 `0.0.0.0` 且设置了强 `secret`；第二，若你怀疑自己曾安装过山寨下载站提供的「魔改客户端」，务必彻底卸载并改从官方 GitHub Releases 核验 SHA-256 校验值后重新安装，同时检查系统全局证书存储中是否存在来历不明的自签名根证书。
5. **第五步：建立长期的订阅防护基线**
   今后日常分享排错日志或社区求助截图时，一律对订阅 URL、邮箱地址、IP 地址和配置文件中的 `password`/`uuid`/`public-key` 打码；避免将含有明文订阅链接的配置文件同步到公开 GitHub 仓库或公共云笔记分享页面；每 12 至 24 小时设置一次自动订阅更新即可，既满足节点同步又兼顾风控稳态。如在重新导入新订阅时遇到网络阻断或格式异常，可参考 [订阅导入失败排错手册](/help/subscription-failed/) 逐步定位。
