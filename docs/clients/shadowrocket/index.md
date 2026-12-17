---
title: "Shadowrocket（小火箭）官方 App Store 下载入口、路由模式与内存优化配置指南"
h1: "Shadowrocket、小火箭 客户端详解：Apple设备规则代理、订阅及购买条件、平台兼容与常见问题"
breadcrumbTitle: "Shadowrocket、小火箭"
description: "核对 Shadowrocket（小火箭）官方美区 App Store 入口（id932747118）、防共享账号锁机提醒、全局路由四大模式（配置/代理/直连/场景）、iOS 15MB/50MB Network Extension 内存红线规避、原生 .conf 配置片段及机场订阅绑定指南。"
category: "代理客户端档案"
evidenceBadge: "官方入口已核对"
sourceNote: "客户端知识库 V2.0（核查日：2026-12-09）"
schemaType: "SoftwareApplication"
operatingSystem: "iOS/iPadOS"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "Shadowrocket（小火箭）官方下载入口在哪里？中国区 App Store 为什么搜不到？"
    a: "官方唯一正版下载入口为非中国大陆区 App Store，产品页地址为 https://apps.apple.com/us/app/shadowrocket/id932747118 。中国大陆区 App Store 已下架该类工具，切勿在国区商店下载同名高仿付费山寨应用，也不要使用来路不明的第三方签名网站安装包。"
  - q: "购买 Shadowrocket（小火箭）之后还需要另外购买机场服务吗？"
    a: "需要。Shadowrocket 是一款网络配置与规则代理工具，软件本身售价仅支付给 App Store 开发者，不包含任何服务器节点、境外 IP 或带宽流量。如果没有自建服务器，仍须自行向支持第三方订阅的合法服务商获取兼容配置。"
  - q: "可以使用网上免费分享的公共美区 Apple ID 登录下载小火箭吗？"
    a: "强烈不建议。在手机系统「设置 -> Apple ID」中登录陌生共享账号极易触发 iCloud 锁机、设备被远程锁定勒索或隐私照片同步泄露风险。即便仅在 App Store 商店内登录，也存在账号随时被封禁导致后续无法更新的问题，稳妥做法是自行注册非国区 Apple ID 并通过官方礼品卡购买。"
  - q: "Shadowrocket 主界面的「全局路由」选配置（Config）还是代理（Proxy）？"
    a: "日常使用务必选择「配置（Config）」，此时软件会按本地规则实现国内直连、境外及海外服务走代理；选择「代理（Proxy）」会将全部流量强行送入节点，导致访问微信、淘宝等国内服务变慢且浪费机场流量；「直连（Direct）」则绕过所有节点；「场景（Scene）」用于按 Wi-Fi 名称自动切换预设配置。"
  - q: "为什么 Shadowrocket 在 iOS 上开着大型分流规则时经常自动断流或 VPN 图标突然消失？"
    a: "这通常是触发了 iOS Network Extension（网络扩展）的严格内存上限（早期系统约 15MB，较新 iOS 版本约 50MB）。当配置文件挂载了数万条冗余去广告规则、庞大的 GeoIP 数据库或开启过多本地重写脚本时，系统会直接强制终止扩展进程导致断网。"
  - q: "Shadowrocket 支持哪些订阅格式和机场节点协议？"
    a: "Shadowrocket 支持通用节点链接（Base64 订阅、URI 单节点链接）以及专属配置导入。具体支持协议（如 Shadowsocks、VMess、VLESS、Trojan、Hysteria 2 等）取决于当前 App Store 在售版本说明，选购机场前应确认其提供 Shadowrocket 或通用订阅格式。"
  - q: "iPad 和 Apple Silicon 芯片的 Mac 可以共用在 iPhone 上购买过的 Shadowrocket 吗？"
    a: "使用同一个已购该应用的非国区 Apple ID 登录 App Store，通常可在同一账号下的 iPhone、iPad 以及商店支持列表中允许运行该 iOS 应用的 Apple Silicon Mac 上下载；具体可用设备范围与商店分发政策以 App Store 产品页实时说明为准。"
relatedLinks:
  - label: "返回 28 款代理客户端大全"
    href: "/clients/"
  - label: "iOS / iPadOS 客户端选型大全"
    href: "/clients/ios/"
  - label: "Stash 与小火箭对比及配置指南"
    href: "/clients/stash/"
  - label: "机场订阅导入失败排查手册"
    href: "/help/subscription-failed/"
  - label: "DNS 泄露与劫持排查指南"
    href: "/help/dns-leak-hijack/"
  - label: "光速云深度评测（支持小火箭订阅）"
    href: "/brands/guangsuyun/"
  - label: "小明 Cloud 兼容记录详情"
    href: "/brands/xiaoming-cloud/"
---

# Shadowrocket、小火箭 客户端详解：Apple设备规则代理、订阅及购买条件、平台兼容与常见问题

## 一、Answer-First 核心定位

**Shadowrocket**（中文社区俗称「**小火箭**」）是面向 **iOS/iPadOS** 生态历史最悠久、装机量最大的规则代理客户端。它采用轻量级原生 C/Objective-C 架构编写，凭借对 **通用节点链接 / Base64 订阅 / 原生 `.conf` 分流配置** 的极高兼容度，成为 Apple 移动端最常见的入口工具。

在消费认知上必须厘清一条核心边界：**Shadowrocket 是纯工具型 App Store 付费软件，不附带任何节点、机场套餐或流量额度**。在官方商店完成一次性付费购买后，仍需绑定自己维护的服务器或合法支持的机场订阅才能接入网络。

---

## 二、软件核心实体参数档案

| 属性维度 | 核对记录 |
|---|---|
| 客户端名称 / ID | **Shadowrocket、小火箭**（`shadowrocket`） |
| 支持操作系统 | iOS/iPadOS（其他 Apple 设备兼容性以商店实时说明为准） |
| 官方项目 / 商店入口 | [Shadowrocket 美区 App Store 官方页](https://apps.apple.com/us/app/shadowrocket/id932747118) |
| 核心与技术架构 | 自研多协议网络扩展引擎（具体能力详见官方商店版本说明） |
| 订阅格式支持 | 通用节点链接（URI / Base64）、Shadowrocket 原生 `.conf` 配置文件 |
| 典型协议覆盖 | 依商店实时版本核对（常见版本覆盖 Shadowsocks、VMess、VLESS、Trojan、Hysteria 2 等） |
| 获取与授权模式 | App Store 付费买断下载（具体标价以非中国大陆区商店实时为准） |
| 核心工程特性 | 全局路由四模式、Network Extension 内存控管、按需连接（On Demand） |
| 资料核查日期 | 2026-12-09（版本与商店兼容性请以官方页面实时为准） |

---

## 三、官方渠道核验与 Apple ID 安全防坑指南

### 3.1 严格核对 App ID 与开发者身份

由于 Shadowrocket 在中国大陆区 App Store 长期不可搜索，国内商店中冒出了大量使用近似蓝色火箭图标、起名「小火箭加速」「Shadow-Rocket」「Rocket Proxy」的李鬼软件。这些高仿应用通常套用高额连续周订阅（如每周扣费 68 元）并毫无代理功能。

下载正版前务必核实以下三个唯一标识：
1. **官方商店链接**：`https://apps.apple.com/us/app/shadowrocket/id932747118`（产品 ID 必须为 `id932747118`）。
2. **开发者名称**：**Shadow Launch Technology Limited**。
3. **付费方式**：一次性付费买断，不存在每周或每月自动续费订阅扣款陷阱。

### 3.2 坚决避开「共享账号」与第三方签名侧载

很多新手为了省去注册非国区 Apple ID 的步骤，会去网页搜索免费共享美区 ID 或购买几元钱的共享账号。这种操作隐含两项极高风险：
- **iCloud 锁机风险**：如果在系统顶部的「设置 -> Apple ID」登录了他人账号并开启查找我的 iPhone，对方可在后台将你的设备设为丢失模式从而远程锁砖并敲诈解锁费。即便只是在 App Store 商店内登录，一旦操作失误或被要求双重认证，依然极为麻烦。
- **第三方证书侧载风险**：通过企业证书签名的第三方网站安装未签名/重签名 `.ipa` 安装包，无法保证包体未被注入网络流量监听或账号窃取代码。最稳妥的长期方案是自行注册一个属于自己的美区或港区 Apple ID，并通过正规礼品卡充值自行购买。

---

## 四、分步安装、权限配置与 iOS 底层核心调优

完成 App Store 下载安装后，Shadowrocket 在 iOS 上的运行完全受制于苹果系统沙盒与 **Network Extension** 框架。把握以下四个核心设置，能彻底发挥它的稳定性。

### 4.1 首次启动授权与「全局路由」四模式详解

打开 Shadowrocket 并点击主界面顶部的连接开关时，iOS 系统会弹窗提示「“Shadowrocket”想要添加 VPN 配置」，点击「**允许**」并输入锁屏密码或通过 Face ID 授权。随后在主界面的「**全局路由**」（Global Routing）选项中，必须理解四个模式的差异：

1. **配置（Config）——日常主力首选**：流量先经过本地加载的 `.conf` 规则文件匹配。匹配国内 IP 段与常见国内域名时直接放行（`DIRECT`）；命中境外规则或远程列表时交由选中的节点转发（`PROXY`）。既不浪费流量，也不拖慢国内日常 App。
2. **代理（Proxy）——全量全局模式**：无视任何分流规则，将手机所有出站流量一股脑送往当前选定的境外节点。仅在排查某特定网站规则匹配失效或临时需要纯境外 IP 环境时使用。
3. **直连（Direct）——仅留管线不代理**：不通过任何境外节点，直接放行所有请求，仅在配合本地抓包或临时测试网络连通性时启用。
4. **场景（Scene）——自动化规则组**：允许用户绑定 Wi-Fi 名称（SSID）或蜂窝网络状态。例如在家连入已部署透明代理的软路由 Wi-Fi 时自动切换为直连或关闭，离开家切回蜂窝 5G 时自动激活代理连接。

### 4.2 破解 iOS Network Extension 内存红线（15MB / 50MB 限制）

这是 iOS 代理客户端区别于桌面与安卓端的最核心工程限制。苹果操作系统对后台运行 VPN 隧道的 `PacketTunnelProvider` 扩展进程实施极其严苛的硬性内存配额：早期 iOS 系统仅允许约 **15MB**，较新的 iOS 系统放宽至约 **50MB**。一旦超过上限，系统内核会直接触发 OOM Kill，表现为：**连接毫无征兆断开、状态栏 VPN 图标闪烁消失、网页突然打不开**。

防止 Shadowrocket 触发内存崩盘的四项实操规则：
1. **切勿堆叠数万条远程去广告 Rule-Set**：动辄包含 5 万至 10 万条域名的全量广告拦截规则集和完整 GeoSite 列表，是导致小火箭内存瞬间溢出、启动卡顿的首要元凶。日常分流保持 2,000–5,000 条核心精简规则即可。
2. **谨慎使用「HTTPS 解密（MITM）」与重型 JS 脚本**：非必要不开启全局 MITM 证书解密与大批量的重写脚本，每个挂载的脚本解释器都会持续吞噬 Network Extension 宝贵的内存配额。
3. **定期清理旧缓存与废弃配置**：在「配置」页面左滑删除长期不用的冗余 `.conf` 文件，只保留 1 到 2 套精简版配置。
4. **合理利用 `FINAL` 兜底策略**：在精简规则中对国内常见域名和 `GEOIP,CN,DIRECT` 做好直连放行，其余未匹配域名由 `FINAL,PROXY`（或配合国内白名单模式）兜底，无需枚举全宇宙的海外域名。

### 4.3 按需连接（On Demand）与 UDP / 延迟测试优化

进入底部菜单「**设置 -> 按需连接**」后，开启按需连接可以在切换 Wi-Fi 与蜂窝数据时自动维持或重连 VPN 隧道，防止手机锁屏唤醒后出现短时断流。在「**设置 -> 延迟测试方法**」中，推荐选用 `TCP` 或 `HTTP HEAD`（指向轻量 `generate_204` 测试地址），比单纯 ICMP Ping 更能真实反映节点在当前运营商网络下的 TLS 握手状态；如果使用 Hysteria 2 等基于 QUIC/UDP 的节点，注意在节点编辑页确认 UDP 转发已开启。

---

## 五、可直接复制的实战配置资产：轻量高稳原生 `.conf` 骨架

为了兼顾分流精准度与 **iOS 50MB 内存安全红线**，许多资深用户会替换掉过于臃肿的第三方大杂烩配置，改用精简可控的原生 `.conf` 文件。

你可以将下方配置文本保存为 `light-rule.conf` 后通过 iCloud Drive 导入 Shadowrocket「**配置**」Tab，或者在配置界面点击「新建本地文件」粘贴以下核心骨架（内置防泄露 DNS、Apple 服务优化、AI 专属放行与高效国内分流）：

```ini
# Shadowrocket 轻量稳定分流配置骨架 (严控规则体积，严防 Extension OOM)

[General]
bypass-system = true
skip-proxy = 192.168.0.0/16, 10.0.0.0/8, 172.16.0.0/12, localhost, *.local, captive.apple.com
tun-excluded-routes = 10.0.0.0/8, 100.64.0.0/10, 127.0.0.0/8, 169.254.0.0/16, 172.16.0.0/12, 192.168.0.0/16, 224.0.0.0/4, 255.255.255.255/32
dns-server = system, 223.5.5.5, 119.29.29.29
fallback-dns-server = 1.1.1.1, 8.8.8.8
ipv6 = false
prefer-ipv6 = false
dns-fallback-system = false
dns-direct-system = false
hijack-dns = 8.8.8.8:53, 8.8.4.4:53
update-url = 

[Rule]
# 1. 本地与局域网直连
IP-CIDR,192.168.0.0/16,DIRECT
IP-CIDR,10.0.0.0/8,DIRECT
IP-CIDR,172.16.0.0/12,DIRECT
IP-CIDR,127.0.0.0/8,DIRECT

# 2. 常用 AI 与开发平台明确走代理
DOMAIN-SUFFIX,openai.com,PROXY
DOMAIN-SUFFIX,chatgpt.com,PROXY
DOMAIN-SUFFIX,oaistatic.com,PROXY
DOMAIN-SUFFIX,oaiusercontent.com,PROXY
DOMAIN-SUFFIX,anthropic.com,PROXY
DOMAIN-SUFFIX,claude.ai,PROXY
DOMAIN-SUFFIX,gemini.google.com,PROXY
DOMAIN-SUFFIX,generativelanguage.googleapis.com,PROXY
DOMAIN-SUFFIX,github.com,PROXY
DOMAIN-SUFFIX,githubusercontent.com,PROXY

# 3. Apple 关键服务与推送走直连（避免通知延迟与 iCloud 同步慢）
DOMAIN-SUFFIX,ls.apple.com,DIRECT
DOMAIN-SUFFIX,push.apple.com,DIRECT
DOMAIN-SUFFIX,icloud.com,DIRECT
DOMAIN-SUFFIX,itunes.apple.com,DIRECT
DOMAIN-SUFFIX,mzstatic.com,DIRECT

# 4. 常见国内大厂域名与兜底 GeoIP 直连（轻量化，不加载万行冗余库）
DOMAIN-SUFFIX,cn,DIRECT
DOMAIN-SUFFIX,qq.com,DIRECT
DOMAIN-SUFFIX,weixin.qq.com,DIRECT
DOMAIN-SUFFIX,taobao.com,DIRECT
DOMAIN-SUFFIX,alicdn.com,DIRECT
DOMAIN-SUFFIX,jd.com,DIRECT
DOMAIN-SUFFIX,bilibili.com,DIRECT
DOMAIN-SUFFIX,hdslb.com,DIRECT
DOMAIN-SUFFIX,baidu.com,DIRECT
GEOIP,CN,DIRECT

# 5. 未命中上述任何规则的境外目标默认走代理
FINAL,PROXY

[Host]
localhost = 127.0.0.1

[URL Rewrite]
^https?://(www.)?g.cn https://www.google.com 302
^https?://(www.)?google.cn https://www.google.com 302
```

在 Shadowrocket「配置」页点击该 `.conf` 文件选择「**使用配置**」，即可立刻获得极低内存占用且毫秒级匹配的分流规则。

---

## 六、机场订阅绑定实操与协议兼容边界

结合本站 [兼容机场数据库](/clash/compatible-airports/)，Shadowrocket 解析的是通用节点订阅与原生 `.conf`，在机场面板复制链接时需要注意精准匹配。

### 6.1 规范导入流程与自动更新设置

1. 登录机场控制台，寻找标注为「**复制 Shadowrocket 订阅**」「**通用 Base64 订阅**」或「**一键导入小火箭**」的入口。切勿直接复制 Clash YAML 格式的订阅链接塞入小火箭添加订阅页，否则可能解析不到节点或报错。
2. 打开 Shadowrocket 首页右上角「`+`」号，类型选择「**Subscribe（订阅）**」，将链接粘贴至 `URL` 栏并在「备注」填上机场名称，点击右上角「完成」。
3. 强烈建议进入「**设置 -> 订阅**」，开启「**打开时更新**」或设定后台更新周期，并关闭或谨慎确认「根据订阅自动更新配置文件」，避免机场端不规范配置覆盖掉你精心调校的轻量本地 `.conf`。

### 6.2 机场品牌兼容性核对（基于 `compatibility.json`）

- **资料明确支持**：[光速云](/brands/guangsuyun/)（明确支持 Shadowrocket 等第三方客户端订阅导入，对小火箭一键配置友好）、[小明 Cloud](/brands/xiaoming-cloud/)（资料记录支持 Shadowrocket 第三方订阅）。
- **部分套餐或待核实品牌**：**快狸**（记录明确其 Shadowrocket 订阅仅限于一次性套餐，不涵盖常规按月套餐）、**暮光加速**、**Roxi**、**SOGO云**、**可信云**、[星岛梦](/brands/xingdaomeng/)、[微风网络](/brands/breezenet/) 均属于需要进入对应控制台核实是否开放通用 Base64/Shadowrocket 订阅、以及明确套餐同时在线设备数上限的商家。
- **受限或不支持第三方订阅**：**飞猫云**、**隐形人**、**灵猫网络**、**闪跃**、**全球云** 等仅提供专属自研 App 登录而不下发外部订阅地址的品牌，无法绑定至 Shadowrocket。

### 6.3 协议匹配提醒

当发现机场列表中有部分节点在小火箭中连接毫无响应或直接报握手错误时，检查是否涉及较新协议（例如 **VLESS** 搭配最新流控参数、**Hysteria 2** 或试点中的 **AnyTLS**）。请确保 App Store 中的 Shadowrocket 已升级至最新版本（老旧历史残留版本号不支持 Hysteria 2 与新版 VLESS 参数）。若机场仅下发了 Clash YAML 而未提供小火箭格式订阅，可考虑直接转用原生支持 YAML 的 [Stash](/clients/stash/) 或 [Clash Mi](/clients/clash-mi/)，避免把私人订阅喂给陌生的在线转换站（详见 [订阅转换安全隐患](/clash/subconverter-safety/)）。

---

## 七、客户端高频故障 Top 5 排查

### 故障 1：添加订阅时提示「无效的数据」或节点数量为 0

- **典型原因**：错误复制了 Clash YAML 链接或 sing-box JSON 链接，或者机场订阅链接已过期/被替换、网络拦截导致拉取结果是 HTML 报错页。
- **修复步骤**：检查订阅链接参数（如 `?flag=shadowrocket` 或通用 Base64），尝试在 Safari 浏览器直接访问该订阅链接测试是否能返回一长串 Base64 编码字母。详见 [订阅导入失败排查](/help/subscription-failed/)。

### 故障 2：开关打开瞬间连通，但锁屏或打开视频几分钟后 VPN 图标消失断连

- **典型原因**：选用了动辄包含数万条规则的超重型去广告/GeoSite 配置文件，触发了 iOS Network Extension 的 15MB/50MB 内存配额被系统杀进程。
- **修复步骤**：换回本文第五节提供的精简 `.conf` 配置骨架，关闭不必要的 MITM 解密和复杂 JS 重写脚本，仅保留核心分流规则。

### 故障 3：连通节点后国内网银、淘宝和小程序打不开或图片转圈

- **典型原因**：首页「全局路由」误选为了「代理（Proxy）」，或者配置文件中未放行国内常见域名与 `GEOIP,CN,DIRECT`。
- **修复步骤**：将主界面「全局路由」改回「**配置（Config）**」，并确认配置文件 `[Rule]` 段末尾存在 `GEOIP,CN,DIRECT` 且顺序位于 `FINAL,PROXY` 之前。

### 故障 4：提示节点延迟超时（Timeout），同一机场其他设备却正常

- **典型原因**：苹果手机系统时间未自动同步导致 TLS 证书校验失败；或者「设置 -> 延迟测试方法」选择了被节点服务器禁 Ping 的 `ICMP` 模式。
- **修复步骤**：进入 iOS「设置 -> 通用 -> 日期与时间」开启自动设置；将小火箭延迟测试方法改为 `TCP` 或 `HTTP HEAD` 再测速，如果仍然大面积超时可参考 [节点超时诊断指南](/help/node-timeout/)。

### 故障 5：在支持 Shadowrocket 的机场使用流媒体（如 ChatGPT/Netflix）依然提示地区不支持

- **典型原因**：虽然开启了代理，但未关闭 IPv6 或系统原生 DNS 泄漏了真实位置，或者选中的节点本身不具备解锁目标流媒体的原生 IP 能力。
- **修复步骤**：在 `.conf` 文件 `[General]` 下明确设置 `ipv6 = false` 与 `prefer-ipv6 = false`，将 `dns-fallback-system` 设为 `false`，并切换至机场标明解锁 AI/流媒体的中继或落地节点。详见 [DNS 泄露排查](/help/dns-leak-hijack/)。

---

## 八、同平台客户端横向对比

| 对比维度 | Shadowrocket（小火箭） | [Stash](/clients/stash/) | [Quantumult X](/clients/quantumult-x/) | [Karing](/clients/karing/) | [Clash Mi](/clients/clash-mi/) |
|---|---|---|---|---|---|
| 购买与授权 | App Store 一次性买断 | App Store 一次性买断（支持多 Apple 端） | App Store 一次性买断 | 免费开源（多平台） | 免费开源（多平台） |
| 原生订阅格式 | 通用节点链接 / Base64 / `.conf` | Clash YAML / Mihomo | 专属规则与重写格式 / Base64 | sing-box JSON / 兼容 Clash 规则 | Clash YAML / Mihomo |
| 规则与重写能力 | 轻量高效、支持基础重写与脚本 | 原生继承 Clash 策略组与 Stash 覆写 | 极强的 JS 脚本、抓包与重写调试 | 集中式路由规则与多订阅整合 | 纯净 Mihomo YAML 配置还原 |
| 内存占用控制 | 极佳（精简配置下非常省电） | 良好（须避免在手机端塞入过重 GeoSite） | 良好（大量脚本时需控管内存） | 优秀（sing-box 内核内存表现紧凑） | 良好（依赖 Mihomo 内存精简配置） |
| 适用人群 | 追求一次购入、兼容通用订阅的绝大多数 iOS 用户 | 桌面使用 Clash/Mihomo 希望手机完全复用配置的用户 | 重度脚本玩家与网络抓包/调试爱好者 | 需要 iOS/Android/桌面五端无缝统一管理用户 | 偏爱开源免费且熟悉 Mihomo 生态的跨端用户 |
