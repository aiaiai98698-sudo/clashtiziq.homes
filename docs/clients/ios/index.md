---
title: "iOS / iPadOS 代理客户端指南：Shadowrocket、Stash 与 Quantumult X 对比"
h1: "iOS / iPadOS 代理客户端指南：Shadowrocket、Stash 与 Quantumult X 对比"
breadcrumbTitle: "iOS/iPadOS 客户端"
description: "iOS / iPadOS 平台已核对收录 11 款代理客户端：Shadowrocket、Stash、Quantumult X、Surge 5、SFI、Streisand、Potatso、OneClick、Hiddify、Karing 与 Clash Mi。深度解析非国区 App Store 合规获取、Network Extension 15MB/50MB 内存红线防 OOM 闪退与 Apple TV tvOS 17+ 原生配置。"
category: "分平台客户端指南"
evidenceBadge: "收录 11 款 iOS/iPadOS 客户端"
sourceNote: "通用机场代理客户端知识库 V2.0 + 34 家机场兼容台账"
schemaType: "CollectionPage"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "iPhone 和 iPad 新手第一次买代理客户端，Shadowrocket、Stash 和 Quantumult X 该怎么选？"
    a: "如果预算有限且机场主要提供通用节点链接或 Base64 订阅，Shadowrocket（小火箭）买断门槛低、上手最快；如果你的机场主力提供标准 Clash YAML 订阅并习惯电脑端 Clash Verge Rev 的策略组体验，选择原生高度兼容 Clash YAML 与覆写规则的 Stash 最省心；如果你需要深度 HTTP/HTTPS 重写、去广告脚本与抓包调试，则可选择 Quantumult X 或定位更高阶的 Surge 5。"
  - q: "在中国大陆区 App Store 搜不到 Shadowrocket 或 Stash，可以用网上免费分享的共享 Apple ID 下载吗？"
    a: "强烈不建议且存在极高锁机风险。若将来源不明的共享 Apple ID 登录到系统设置顶部的 iCloud 主账户并被开启查找功能，对方可能远程锁定设备并实施勒索；即便仅登录商店也可能遇到账号风控停用或无法后续升级的麻烦。最稳妥的合规方式是注册属于自己名下、绑定个人手机号与邮箱的独立非国区（如美区、港区或日区）Apple ID，并通过正规渠道礼品卡购入软件。"
  - q: "为什么买完 Shadowrocket 或 Stash 之后打开依然不能直接上网？"
    a: "在 App Store 购买的软件仅仅是本地代理客户端工具本身，不包含任何境外服务器节点或流量套餐。无论软件是一次性买断还是免费开源，安装后都必须导入合法可用的服务器配置或第三方机场订阅链接，软件消费与网络服务订阅属于完全独立的两笔开支。"
  - q: "iOS 代理客户端为什么经常用着用着就自动断流，或者一开启大体积规则集就闪退？"
    a: "这是触发了苹果系统对 Network Extension（NEPacketTunnelProvider）施加的严格内存上限红线。早期系统版本对该网络扩展进程设置了约 15MB 的内存天花板（iOS 16 及以上版本通常放宽至约 50MB），一旦加载动辄数万行的明文文本规则集、高并发连接或大量 MITM 解密规则，系统内核会直接以 OOM 机制强杀隧道进程导致无声断流。"
  - q: "除了付费买断软件，iOS 上有没有免费开源的代理客户端可以选择？"
    a: "有的。在本站核验收录的 11 款 iOS/iPadOS 客户端中，Karing、Clash Mi、Hiddify 以及官方 SFI（sing-box）均为开源项目；部分开源应用在部分海外地区 App Store 提供免费上架或 TestFlight 公开测试，具体上架地区、商店名称与可下载状态须直接以对应官方仓库或文档实时页面为准。"
  - q: "Potatso 现在的收费模式和协议支持还是早年只能跑 Shadowsocks 的免费版本吗？"
    a: "不是。根据本站最新核验的 App Store 商店资料，当前版本的 Potatso 商店说明已明确标注兼容 Mihomo（Clash）体系，并列出了月订阅、年订阅或一次性购买等不同付费档位，早年仅支持旧版 Shadowsocks 的描述只能视为历史背景，使用前务必以商店实时说明为准。"
  - q: "Apple TV（tvOS 17 及以上）现在可以不买软路由直接安装代理客户端吗？"
    a: "可以。从 tvOS 17 开始苹果首次在电视系统开放了原生 VPN 接口，支持将代理客户端直接部署到 Apple TV 上运行。目前 Stash 等支持跨 Apple 设备同步的客户端（具体设备支持范围以 App Store 商店标注为准）以及 sing-box 体系的 SFT 均支持在 tvOS 17+ 环境下接管电视整机流量，适合不方便改造家庭主路由器的用户。"
  - q: "Surge 5 标价高昂且分为不同版本，购买 iOS 版之后能在 Mac 上免费通用吗？"
    a: "不能默认通用。根据官方授权说明与本站档案核验，Surge iOS（Surge 5，通过 App Store 内购授权）与 Surge Mac（通过开发者官网独立分发与授权）属于不同平台与授权体系，是否包含多端捆绑或家庭授权必须严格核对官方实时购买条款。"
  - q: "在非国区 App Store 下载 OneClick 或 Streisand 时需要注意什么？"
    a: "必须严格核对 App Store 产品 ID 与开发者身份。以 OneClick 为例，商店内同名工具极多，本站核验对应的官方页面产品 ID 为 id1545555197；Streisand 对应产品 ID 为 id6450534064。搜索下载时切勿仅凭名字相似盲目点击排名靠前的广告仿冒软件。"
  - q: "Stash、Karing 与 Clash Mi 都声称支持 Clash 配置，它们在 iOS 上的兼容度完全一致吗？"
    a: "并不完全一致。Stash 深度围绕 Clash YAML 策略组、覆写与 iOS Network Extension 内存优化自研适配；Clash Mi 直接内置 Mihomo 核心以贴近桌面端 YAML 行为；Karing 则基于 sing-box 内核提供对 Clash 规则的兼容转换层，遇到复杂 JavaScript 覆写脚本或特定 Mihomo 扩展字段时仍需分别核实解析结果。"
relatedLinks:
  - label: "返回 28 款客户端全景知识库"
    href: "/clients/"
  - label: "Clash 订阅导入新手完整教程"
    href: "/clash/subscription-guide/"
  - label: "兼容 Clash 订阅的机场汇总"
    href: "/clash/compatible-airports/"
  - label: "TUN 模式与 DNS 原理百科"
    href: "/wiki/tun-and-dns/"
  - label: "流媒体解锁与 Apple TV 场景指南"
    href: "/scenes/streaming/"
  - label: "光速云多端配置教程"
    href: "/brands/guangsuyun/tutorial/"
---

# iOS / iPadOS 代理客户端指南：Shadowrocket、Stash 与 Quantumult X 对比

## 一、Answer-First 平台选型结论

相比桌面端与 Android 的完全开放分发，苹果生态（iOS、iPadOS 与 tvOS）围绕 **App Store 区域策略**、**沙盒隔离** 以及 **Network Extension**（NEPacketTunnelProvider）内存红线 构建了截然不同的运行环境。本站已为 **iOS/iPadOS** 平台核对并建档 **11 款** 代理客户端：Shadowrocket、Stash、Quantumult X、Surge 5、SFI（sing-box）、Streisand、Potatso、OneClick、Hiddify、Karing 与 Clash Mi。

为了避免买错软件或因用错方式导致苹果账号封禁与设备锁定，选型与部署前先记住三条黄金准则：

1. **先查机场兼容，再决定买哪款客户端**：苹果端商业软件大多需要在非国区 App Store 付费购入。在付款之前，务必确认你购买的机场是否提供第三方标准订阅（可参阅 [兼容 Clash 订阅的机场汇总](/clash/compatible-airports/) 与 [光速云评测档案](/brands/guangsuyun/)）。若机场仅支持自研专属客户端，购买 Shadowrocket 或 Stash 后同样无法导入节点。
2. **四大主流梯队精准对应不同人群**：新手首选通用性最高、性价比突出的 [Shadowrocket（小火箭）](/clients/shadowrocket/)；桌面端习惯 Clash YAML 与策略组覆写的进阶用户首选 [Stash](/clients/stash/) 或开源免费系的 [Clash Mi](/clients/clash-mi/)；需要 HTTP 重写、去广告脚本与抓包调试的用户考察 [Quantumult X](/clients/quantumult-x/) 或专业级的 [Surge 5](/clients/surge-ios/)；追求开源免费与跨五平台 `sing-box` 统一管理的玩家则可直接考察 [Karing](/clients/karing/)、[Hiddify](/clients/hiddify/) 与官方 [SFI](/clients/sing-box-ios/)。
3. **死守 Apple ID 安全红线**：绝对不要在手机系统设置的顶部 iCloud 账户位置登录网上搜来的「免费共享美区账号」，否则极易被恶意远程锁定设备；获取海外应用一律采用个人独立注册的非国区 Apple ID，且仅在 App Store 媒体与购买项目入口登录切换。

---

## 二、iOS / iPadOS 11 款已收录客户端全景对比表

下表依据本站 `data/clients.json` 档案逐一核验，涵盖每款软件的底层架构、支持订阅格式、授权付费模式与官方商店/项目核验入口（App Store 实时价格、适用设备含 Apple TV 标注及协议清单均以点击后的商店或官方文档实时页面为准）：

| 客户端名称 | 站内档案 | 底层核心或引擎 | 支持订阅格式 | 授权与分发模式 | 核心能力与核验提醒 | 官方商店或项目入口 |
|---|---|---|---|---|---|---|
| Shadowrocket（小火箭） | [Shadowrocket 档案](/clients/shadowrocket/) | 详见官方发行说明 | 通用节点链接 / Base64 / 专属配置 | App Store 付费买断（以商店实价为准） | 上手门槛最低、协议兼容广，软件本身不含任何节点或机场服务 | [App Store 官方页](https://apps.apple.com/us/app/shadowrocket/id932747118) |
| Stash | [Stash 档案](/clients/stash/) | 详见官方发行说明 | Clash YAML / Mihomo | App Store 付费软件（以商店实时标价为准） | 深度契合 Clash 风格规则、策略组与覆写；Apple TV 等支持以商店为准 | [App Store 官方页](https://apps.apple.com/us/app/stash-rule-based-proxy/id1596063349) |
| Quantumult X（圈 X） | [Quantumult X 档案](/clients/quantumult-x/) | Quantumult | 通用节点链接 / Base64 / 专属配置 | App Store 付费买断（以商店实价为准） | 擅长高级分流规则、请求重写、JavaScript 脚本与自定义 DNS | [App Store 官方页](https://apps.apple.com/us/app/quantumult-x/id1443988620) |
| Surge 5（Surge iOS） | [Surge 5 档案](/clients/surge-ios/) | Surge | 通用节点链接 / Base64 / 专属配置 | App Store 分发含应用内购买授权 | 移动端专业网络诊断、规则与抓包；iOS 授权与 Mac 版须分别核对 | [App Store 官方页](https://apps.apple.com/us/app/surge-5/id1442620678) |
| SFI（sing-box） | [SFI 档案](/clients/sing-box-ios/) | sing-box | sing-box JSON | 开源项目（按官方 Apple 文档核对入口） | 官方 SFI/SFM/SFT 苹果矩阵，商店名称与渠道随版本变动需从官方文档复核 | [Apple 官方分发文档](https://sing-box.sagernet.org/clients/apple/) |
| Streisand | [Streisand 档案](/clients/streisand/) | 详见官方发行说明 | 通用节点链接 / Base64 / 专属配置 | App Store 分发（以商店说明为准） | 支持 VLESS、VMess、Trojan 与 Hysteria（具体版本差异须逐项核对） | [App Store 官方页](https://apps.apple.com/us/app/streisand/id6450534064) |
| Potatso | [Potatso 档案](/clients/potatso/) | Mihomo | Clash YAML / Mihomo / 通用节点链接 | App Store 分发（月订阅、年订阅或一次性购买） | 当前商店说明兼容 Mihomo，区别于早期仅支持 Shadowsocks 的历史版 | [App Store 官方页](https://apps.apple.com/us/app/potatso/id1239860606) |
| OneClick | [OneClick 档案](/clients/oneclick/) | 详见官方发行说明 | 通用节点链接 / Base64 / 专属配置 | App Store 分发（以商店说明为准） | 轻量客户端，务必按产品 ID `id1545555197` 辨别开发者身份防同名仿冒 | [App Store 官方页](https://apps.apple.com/us/app/oneclick-safe-easy-fast/id1545555197) |
| Hiddify（Hiddify App） | [Hiddify 档案](/clients/hiddify/) | sing-box / Xray | sing-box JSON | 开源免费项目（以官方仓库与商店为准） | 跨 Windows/Android/iOS/macOS/Linux 五端统一界面与自动节点探测 | [GitHub 官方仓库](https://github.com/hiddify/hiddify-app) |
| Karing | [Karing 档案](/clients/karing/) | sing-box | Clash YAML / Mihomo / sing-box JSON | 开源免费项目（以官方仓库与商店为准） | 五平台覆盖，支持多订阅合并以及 Clash/sing-box 混合规则配置 | [GitHub 官方仓库](https://github.com/KaringX/karing) |
| Clash Mi | [Clash Mi 档案](/clients/clash-mi/) | Mihomo | Clash YAML / Mihomo | 开源免费项目（以官方仓库与商店为准） | 五平台覆盖，原生 Mihomo 核心，与同作者系 Karing 属独立软件实体 | [GitHub 官方仓库](https://github.com/KaringX/clashmi) |

---

## 三、非国区 App Store 合规获取边界与账号安全红线

由于中国大陆地区 App Store 应用商店无法上架各类规则代理工具，想要合法、安全地安装 Shadowrocket、Stash、Quantumult X、Surge 5 等正版软件，必须使用海外（如美国、香港、台湾、日本或新加坡）Apple ID。在这个环节里，**账户安全性比软件本身更重要**。

### 3.1 为什么绝对禁止使用「网络公开共享账号」

许多电商平台或教程博客会提供所谓的「免费共享美区 Apple ID」，引导用户直接复制账号密码登录下载小火箭。这种做法隐藏着两重致命风险：

1. **误登系统 iCloud 导致远程锁机**（激活锁勒索）：一旦你顺手在「设置」最顶端的 Apple ID（即 iCloud 主账户）登录了别人控制的共享账号，对方就能通过「查找（Find My）」功能立刻把你的 iPhone 或 iPad 标记为「丢失模式」并远程抹除锁死，索要高额解锁费，即使带着购买发票找苹果官方售后解锁也耗时数周且面临资料清空风险。
2. **订阅凭据与购买记录失控**：共享账号随时可能因为高频异地登录触发苹果安全风控锁定，导致你已安装的软件无法在系统大版本升级或换新机时重新下载更新。

### 3.2 合规注册与安全切换的标准操作步骤

- **使用个人独立非国区账号**：直接在苹果官网创建属于你自己的全新海外邮箱与个人海外 Apple ID（例如选择美国免税州如俄勒冈、特拉华、蒙大拿或阿拉斯加的规范公开地址，绑定本人常用的双因素认证手机号），或将个人空闲副号按苹果官方地区变更流程合规切换至目标区域，确保账号恢复权与双重认证完全掌握在自己手中。
- **通过官方正规礼品卡完成购买**：美国区 App Store 买断软件无需绑定海外实体信用卡，可通过电商自营或正规海外数字礼品卡平台购买对应面额的 Apple Gift Card 兑换余额，整个账单与发票归属清晰透明。
- **只切换商店，绝不退出主 iCloud**：打开手机「App Store」客户端 → 点击右上角个人头像 → 滑动到底部点击「退出登录」→ 输入你的个人非国区 Apple ID 登录下载。在整个过程中，系统「设置」顶端的个人国区 iCloud 主账号（负责照片、通讯录、备忘录同步与设备防盗）**保持全程不动**。下载安装完毕后，再在 App Store 里切回自己原本的账号即可正常使用（仅在需要大版本更新软件时短暂切回购买账号点击更新）。

### 3.3 识别买断制、应用内购买与订阅制：避免被「免费下载」误导

非国区 App Store 上的代理客户端定价机制差异很大，切忌看到「免费获取（Get）」就直接装给主力机而不看收费说明：

1. **纯一次性买断型**（Shadowrocket、Stash、Quantumult X）：在商店点击购买并扣款一次后即可解锁对应端的核心功能，后续在同一购买账号下重装或换新 iPhone 均支持免费恢复下载。其中 Stash 的商店页也列明了面向多苹果设备的适配范围，实际是否包含同一账号下的 iPad 与 Apple TV 共用授权以商店实时说明为准。
2. **免费下载 + 应用内购买授权型**（Surge 5）：Surge iOS 在商店显示为免费下载，安装后可免费体验基础测试能力，但真正开启完整规则代理、模块脚本、网络诊断与长期托管配置需要通过应用内购买（IAP）解锁专业授权。且正如前文所述，Surge iOS 授权与官网独立分发的 [Surge Mac](/clients/surge-mac/) 授权各自独立核算，切勿误以为买了一端就能全平台自动激活。
3. **多档位混合收费型**（Potatso）：根据商店实时说明，Potatso 列出了月订阅、年订阅以及一次性购买等多种付费路径。如果仅仅打算短期试用而选择连续订阅档位，下载启用后务必进入苹果系统「设置 → 姓名 → 订阅」核实是否存在自动续费条目，及时取消不需要的周期扣款。
4. **开源免费与渠道核验型**（Karing、Clash Mi、Hiddify、SFI）：开源客户端通常不收取软件买断费用，但它们在部分地区商店的可用状态、测试版 TestFlight 满员情况或商店展示名称可能随时变化。若在某个海外区搜不到开源应用，首先回到该项目的官方 GitHub Releases 或官网苹果分发页核对当前最新商店链接，切勿在搜索列表里随便下载图标相似的付费山寨替代品。

---

## 四、四大核心付费/商业方案深度对比：Shadowrocket vs Stash vs Quantumult X vs Surge 5

在非国区付费客户端中，这四款软件占据了绝大多数深度用户与机场生态的推荐位。它们并不是简单的「谁更强」关系，而是分别瞄准了不同的配置习惯与专业需求：

| 评估维度 | Shadowrocket（小火箭） | Stash | Quantumult X（圈 X） | Surge 5（Surge iOS） |
|---|---|---|---|---|
| **核心受众定位** | 入门新手与多机场轻度用户 | Clash YAML 重度依赖者 | 喜欢折腾规则、去广告与重写脚本的进阶玩家 | 资深网络工程师、开发者与移动抓包排障专家 |
| **Clash 订阅原生兼容度** | 中等（依赖机场兼容转换或解析模块，复杂 YAML 策略组还原度有限） | **极高**（原生按 Clash 规则、策略组、Rule-Providers 与覆写逻辑设计） | 低到中等（必须经过专属配置转换，原生不直接运行 Clash YAML） | 低到中等（使用 Surge 专属 `.conf` 配置文件，需转换或机场专门下发） |
| **通用节点链接与扫码导入** | **极强**（复制链接或扫二维码即用，最适合自建与 Base64 节点） | 较弱（偏向完整 Clash YAML 配置文件模式） | 需先导入服务器订阅或配置节点片段再挂接分流 | 偏向完整托管配置文件（Managed Config）模式 |
| **请求重写**（Rewrite）与脚本 | 基础重写与模块支持 | 支持覆写（Override）与部分脚本能力 | **极强**（拥有中文社区最丰富的去广告、解锁与重写生态） | **极强**（工程级 HTTP/HTTPS 抓包、MitM 解密与 JS 脚本引擎） |
| **硬件内存控制表现** | **极轻**（低规则下内存占控优异，老旧 iPhone 极稳） | 中等（需注意裁剪大型 Clash Rule-Providers 防 OOM） | 优秀（开启海量重写脚本与 MitM 时需控制负载） | 优秀（引擎高度优化，但全量抓包日志会消耗额外内存） |
| **iCloud 同步与 Apple TV 支持** | 支持 iCloud 同步；按商店页面核实多端适配 | 支持多端配置同步；商店描述提及 Apple TV 支持（以商店为准） | 支持 iCloud 同步与多设备配置管理 | 支持 iCloud 同步配置；注意与 Surge Mac 授权互相独立 |

### 4.1 怎么快速拍板买哪一款

- **如果这是你第一次买 iOS 代理软件**：且机场同时提供通用订阅或小火箭一键导入按钮，选 **Shadowrocket** 绝不会出错，哪怕未来换到自己搭建单节点也能继续用一辈子。
- **如果电脑上用 Clash Verge Rev / OpenClash**：希望手机上沿用同一套 `proxy-providers` 故障转移、自动测速策略组与 Clash 覆写配置，直接选 **Stash**（如果不想付费，可优先试用开源的 **Clash Mi** 或 **Karing**）。
- **如果是 App 调试与精简净化爱好者**：经常需要为特定应用做域名屏蔽、HTTP 响应体修改、Cookie 自动化脚本，选 **Quantumult X**。
- **如果已经深度依赖网络抓包、Ponte 内网穿透或对连接稳定性有极致要求**：选 **Surge 5**，但购买前务必看清其应用内购买的功能模块授权周期与 Mac 版独立收费规则。

---

## 五、免费开源与轻量替代梯队：Karing、Clash Mi、Hiddify、SFI、Streisand、Potatso、OneClick

除了上述四大付费主力外，其余 7 款收录客户端各有清晰的应用边界：

1. **开源跨平台三剑客**（Karing、Clash Mi、Hiddify）：
   - [Karing](/clients/karing/)（基于 sing-box）和 [Clash Mi](/clients/clash-mi/)（基于 Mihomo）覆盖五大操作系统，特别适合想在 Windows/macOS/Android/iOS 之间保持接近操作逻辑、又不愿购买高价商业客户端的开发者。Karing 支持同时接入 Clash YAML 与 `sing-box JSON` 订阅；Clash Mi 则专注于纯正 Mihomo 配置。
   - [Hiddify](/clients/hiddify/) 基于 sing-box 与 Xray 核心，界面极其简洁，适合对策略组毫无概念、只希望导入配置一键连接的用户，但自动选优节点不一定符合高风控 AI 服务的固定 IP 需求。
2. **官方原生派**（SFI / sing-box）：
   - [SFI（sing-box for iOS）](/clients/sing-box-ios/) 属于 sing-box 官方维护的 Apple 平台家族（iOS 端称 SFI、macOS 端称 SFM、Apple TV 端称 SFT）。由于苹果商店政策审核原因，该应用在不同时期的 App Store 名称与可用分发入口可能动态调整，获取前务必直接前往 [sing-box Apple 官方文档](https://sing-box.sagernet.org/clients/apple/) 核对最新安装通道，绝对不要在商店里凭印象安装来历不明的同名克隆应用。
3. **商店轻量与补充梯队**（Streisand、Potatso、OneClick）：
   - [Streisand](/clients/streisand/) 在 App Store 定位为支持多协议的现代节点客户端，支持 VLESS、VMess、Trojan 及 Hysteria 系列协议（具体是否包含 Hysteria 2 等新传输参数须按商店当期更新日志确认）。
   - [Potatso](/clients/potatso/) 已从早年单一的 Shadowsocks 客户端转型为支持 Mihomo（Clash）兼容的订阅工具，当前 App Store 提供了月度订阅、年度订阅与一次性买断等选项，使用前请注意核对收费弹窗避免误触连续扣费。
   - [OneClick](/clients/oneclick/) 主打轻量化节点连接（Shadowsocks、Trojan、VMess 等），鉴于商店同名 App 极多，下载时必须精准核对产品编号 `id1545555197` 与官方开发者信息。

### 5.1 各大 iOS 客户端导入机场订阅的差异与常见报错

在 iPhone 上导入订阅失败，80% 是把一种软件的专用链接格式误贴进了另一种客户端，或者在开启旧代理的状态下嵌套拉取订阅导致超时：

1. **Shadowrocket 导入标准姿势**：最稳妥的流程是先打开系统关闭正在运行的其他 VPN，复制机场提供的通用订阅 URL，进入 Shadowrocket 首页点击右上角「+」→ 类型选择「Subscribe」→ 将链接粘贴进 URL 栏并填写备注，同时在「设置 → 订阅」开启「打开时更新」或「自动后台更新」。导入后切记在首页「全局路由（Global Routing）」中将其改为 **配置**（Config），切勿长期留在「代理（Proxy）」以免国内 App 全部绕远路。若看到提示「未找到可用节点」或返回 HTML 登录页文本，通常是当前网络环境拦截了机场原始订阅域名，需使用机场提供的备用更新域名。
2. **Stash 与 Clash Mi 导入标准姿势**：这两款工具直接读取完整的 Clash YAML 文件。进入「配置 / 配置文件」页点击「从 URL 下载」，粘贴机场提供的 Clash 专属订阅地址，随后在主界面切换到「规则（Rule）」模式。如果机场下发的 YAML 缺少某些自定义直连规则，Stash 支持通过独立的覆写（Override）模块在本地动态追加规则，避免每次机场更新订阅后手工修改丢失。
3. **Quantumult X 导入双轨概念拆解**：新手用圈 X 最常卡壳的地方在于「节点订阅」和「配置文件」是分开管理的。仅仅导入了「服务器（Server）订阅」只会看到节点列表但没有分流规则，必须同时导入配套的分流（Filter）与重写（Rewrite）或使用机场提供的完整圈 X 配置文件，并在底部开关处同时打开「分流」与「重写」指示灯才能正常工作。
4. **Karing、Hiddify 与 SFI 导入注意点**：Karing 支持在「配置 → 添加配置链接」中直接识别 Clash YAML 与 `sing-box JSON` 两种订阅；而官方 SFI 与部分版本的 Hiddify 则更偏重结构化 `sing-box JSON` 格式，把纯节点列表直接粘贴到不具备自动转换功能的客户端版本里会立刻触发 JSON 解析错误。遇到格式报错时，请对照 [客户端格式错误排错指南](/help/client-format-error/) 与 [订阅更新失败排错](/help/subscription-failed/) 逐项核实。

---

## 六、iOS Network Extension 15MB / 50MB 内存红线与防 OOM 闪退实战

几乎所有 iPhone 和 iPad 重度玩家都遇过这种诡异现象：手机状态栏明明显示着 VPN 图标，突然网页全部加载不出、Telegram 卡死，切回代理客户端一看，**隧道刚刚默默重启了一次，甚至提示**「内存不足导致网络扩展异常终止」。

这并非客户端本身有 Bug，而是苹果 iOS 操作系统底层强加的一道硬件级铁律。

### 6.1 什么是 Network Extension 的 15MB / 50MB 内存限制

在 iOS 沙盒架构下，Shadowrocket、Stash、Quantumult X、Karing 或 SFI 的主界面（App 主进程）并不能直接拦截系统流量；真正负责在内核层建立 `utun` 虚拟网卡、加解密数据包和匹配分流规则的，是一个独立运行在后台的 **Network Extension 扩展进程**（`NEPacketTunnelProvider`）。

为了防止后台代理扩展耗尽前台游戏或摄影应用的内存，苹果对这个后台网络扩展进程施加了极度严苛的物理内存上限（Memory Limit）：
- 在早期 iOS 14 / iOS 15 及部分低内存机型上，该硬上限曾低至惊人的 **15 MB**；
- 在 iOS 16 及更高版本系统上，苹果将其放宽到了大约 **50 MB** 级别，但在系统内存高度吃紧（例如你打开大型 3D 游戏或连拍 RAW 照片）时，Jetsam 内存杀手依然会毫不留情地优先回收超出配额的网络扩展进程。

一旦扩展进程瞬时分配的内存超过阈值，就会触发 **OOM**（Out Of Memory）强杀。现象就是网络突然中断 2 到 5 秒，然后系统重新拉起扩展、重新发起 DNS 探测与 TLS 握手，如果正在下载文件或视频会议就会直接断线。

### 6.2 导致扩展内存瞬间爆表的五大元凶

1. **同时挂载多份超大型明文文本规则集**：很多用户把几十万行的 `DOMAIN-SUFFIX`、`IP-CIDR`、`AdBlock` 广告过滤列表和去重不彻底的第三方 Ruleset 全部塞进配置文件。每次隧道启动或刷新订阅时，引擎必须在有限的几十 MB 空间里把所有字符串解析构建成内存前缀树（Trie Tree），瞬时峰值内存极易冲破 50 MB。
2. **开启全量 HTTP 抓包与无差别 MITM 解密**：在 Quantumult X、Stash 或 Surge 中对大量高并发域名开启 MITM 证书中间人解密，或者长期开启全量请求体（Body）记录，每个并发连接的缓冲区都会迅速吞噬可用内存。
3. **滥用 `DOMAIN-KEYWORD` 与正则匹配规则**：成百上千条正则表达式（`URL-REGEX`）和关键字规则在并发请求下不仅消耗 CPU，还会引发正则回溯内存膨胀。
4. **Hysteria 2 / QUIC 大并发突发连接与大缓冲区**：在下载大文件或刷高清短视频瀑布流时，如果节点没有按国内直连分流，海量 UDP/TCP 会话同时涌入加密核心缓冲池，也会把内存顶爆。
5. **在单一配置内塞入数百个无用节点并开启高频自动全测速**：虽然节点本身占内存不多，但如果每次切换网络都并发对几百个节点发起 TLS 健康检查，瞬时握手状态表和套接字缓存同样可观。

### 6.3 将拓展内存稳定压在安全线以内的五步优化清单

| 优化动作 | 具体实操建议 | 预期收益 |
|---|---|---|
| **1. 改用二进制编译规则集**（MRS / SRS） | 在 Mihomo（Clash Mi / Stash）或 sing-box（Karing / SFI）中优先使用二进制 `.mrs` 或 `.srs` 规则集替代动辄数万行的纯文本 `.yaml` / `.list` 规则 | 内存占用可下降 **60% 至 80%**，且隧道冷启动速度从数秒缩短至毫秒级 |
| **2. 精简去广告与冗余规则库** | 移动端去广告规则控制在 1 万条核心域名以内，切勿直接套用动辄 20 万条的 PC 端全量 Hosts 或通用 AdGuard 列表；善用 `GEOSITE` 按需按类引入 | 彻底杜绝配置重载瞬间 OOM 崩溃 |
| **3. 仅对必需域名启用 MITM 与 Rewrite** | 平常非调试状态下关闭全局抓包（Capture/Log Level 调为 `warning`），MITM `hostname` 列表只保留确实需要用到重写脚本的少数域名，避免使用 `*` 通配 | 大幅降低突发并发与证书握手的内存峰值 |
| **4. 限制最大并发与清理无效测试** | 将高频测速间隔适当拉长（或改为手动触发），避免连接刚切换 Wi-Fi / 5G 时同时并发百余个测试探测 | 防止切网瞬间断流与扩展重启 |
| **5. 卸载重装或清理历史日志缓存** | 定期清理客户端本地统计数据库与陈旧日志文件，释放应用沙盒配额 | 维持长期后台驻留稳定性 |

---

## 七、Apple TV（tvOS 17+）原生代理配置与大屏流媒体实务

在 tvOS 17 发布之前，Apple TV 根本没有开放系统级 VPN 接口，想在大屏电视上观看海外 4K HDR 流媒体只有两种办法：要么在局域网架设 [OpenWrt 软路由](/clients/openwrt/) 充当旁路由网关，要么在手机或 Mac 上手动开启局域网代理并让电视修改 Wi-Fi HTTP 代理（无法接管部分强制走原生 UDP 或直连 IP 的应用）。

**tvOS 17 彻底改变了游戏规则**：苹果正式为 tvOS 引入了 `NetworkExtension` VPN 框架，从此 Apple TV 可以像 iPhone 一样直接安装原生代理客户端，独立完成全机分流与加密传输，彻底摆脱对电脑或复杂旁路由的依赖。

### 7.1 当前支持 Apple TV（tvOS 17+）的主流方案梳理

- **Stash**（tvOS 版本以商店页面标注为准）：Stash 较早推出了专门针对 Apple TV 遥控器优化的大屏原生界面，支持通过同一 Apple ID 的 **iCloud 同步** 手机端配置文件，或者在电视屏幕上显示局域网配对网页，用手机浏览器扫码或直接推送 Clash YAML 订阅到电视端。对已有 Clash 订阅的家庭用户来说几乎零门槛。
- **sing-box 官方客户端家族**（SFT，sing-box for tvOS）：在 sing-box 的官方 Apple 文档（[Apple 官方客户端页面](https://sing-box.sagernet.org/clients/apple/)）中明确列出了针对 tvOS 的原生构建（SFT），与手机端 SFI、桌面端 SFM 共享同一套 `sing-box JSON` 配置文件格式。
- **Quantumult X / Surge / Shadowrocket 等应用**：部分商业客户端也陆续跟进或在其商店多平台清单中提及对 Apple TV（tvOS 17+）的支持与配置同步能力，具体当期是否包含独立 tvOS App 以及是否需要额外内购授权，**购买前务必在对应的 App Store 页面展开**「兼容性（Compatibility）」一栏确认是否明确列出 Apple TV。

### 7.2 Apple TV 部署避坑与选型权衡：原生客户端 vs 软路由旁路

1. **大屏输入订阅链接的正确姿势**：绝不要拿着电视遥控器在屏幕软键盘上逐个字符输入上百位的机场订阅 URL。正确做法是：在手机 iPhone 与 Apple TV 登录同一个非国区 Apple ID 开启 iCloud 同步后直接从手机同步配置；或利用客户端内置的「局域网网页后台 / 手机扫码推流」功能，用手机粘贴订阅链接一键发送给同 Wi-Fi 下的电视。
2. **Apple TV 客户端与旁路由**（OpenWrt）选哪一个：
   - 如果全家只有一台 Apple TV 需要看海外剧集，平时也不想买新硬件折腾路由器刷机、配置旁路由网关和排查 IPv6 泄露，直接在 Apple TV 安装原生代理 App 是**性价比最高、维护最省心**的方案；
   - 如果家里除了 Apple TV 还有 PlayStation 5、Nintendo Switch、Xbox 游戏主机以及多台智能家居设备需要统一低延迟联机加速，或者希望电视端完全不占用本地内存扩展配额，则依然建议在家庭核心网络侧部署 [OpenWrt 软路由](/clients/openwrt/)。关于多终端流媒体的完整布局策略，可进一步阅读 [家庭多设备共享策略](/scenes/multi-device-family/) 与 [流媒体解锁场景指南](/scenes/streaming/)。

---

## 八、iPadOS 分屏办公与「按 Wi-Fi 自动切换」省心技巧

对于每天带着 iPhone 和 iPad 往返家、公司与咖啡馆的用户来说，最完美的体验是：**回到家连上已经部署了 OpenWrt 软路由的家庭 Wi-Fi 时，手机代理自动关闭直连内网；一旦出门断开家庭 Wi-Fi 切入 5G 蜂窝网络或公共 Wi-Fi 时，手机代理自动无感拉起。**

在 Shadowrocket、Stash、Quantumult X 与 Surge 5 中，这都可以通过系统的 **按需连接**（Connect On Demand） 规则实现：

1. 进入客户端的按需规则设置（通常在设置 → 按需连接 / 场景规则中），确保「在蜂窝网络下开启代理」保持启用。
2. 在「Wi-Fi 排除列表（SSID 白名单）」中精确填入你家已经部署好透明代理软路由的 Wi-Fi 名称（注意区分 2.4G 与 5G 若使用了不同 SSID 须一并填入）。
3. 返回 iOS「设置」→「通用」→「VPN 与设备管理」→「VPN」，确认对应客户端右侧已勾选启用「按需连接」开关。此后无需再每天手动点开小火箭或 Stash，系统将在后台无感完成居家与外出的流量无缝接管。

### 8.1 iCloud 专用代理（Private Relay）、双卡与企业 VPN 共存排查

在 iOS 17/18/19 环境下，有三个系统级网络机制极易与第三方代理客户端发生暗中冲突：

1. **iCloud 专用代理**（iCloud Private Relay）冲突：如果你订阅了 iCloud+ 并在外区或特定网络环境下意外触发了苹果的「专用代理」，Safari 浏览器与部分系统请求会尝试通过苹果官方的双跳 QUIC 隧道出网，从而绕过你本机代理客户端的分流规则与固定落地 IP（导致 ChatGPT 或流媒体突然弹出异地风控或连接彻底超时）。一旦部署了第三方代理客户端，建议进入系统「设置 → 姓名 → iCloud → 专用代理」将其关闭，或在当前无线网络详情中关闭「限制 IP 地址跟踪」。
2. **VPN 通道独占性与企业办公 VPN 冲突**：iOS 同一时刻在系统层面上只能激活一条标准个人 VPN（Personal VPN / Packet Tunnel）配置。如果手机同时安装了多款代理客户端（例如既装了小火箭又装了 Stash 或 Karing），或者公司部署了 Cisco AnyConnect / 企业零信任 VPN，切忌在系统「设置 → VPN」里频繁同时触发它们的按需连接规则，否则两条隧道反复互相抢夺默认路由表，表现为状态栏 VPN 图标不停闪烁且全机断网。正确做法是在不用的客户端内关闭「按需连接」，仅保留主力软件作为唯一激活隧道。
3. **Wi-Fi 私有无线局域网地址与软路由 ACL 碰撞**：iOS 默认为每个 Wi-Fi 开启「私有无线局域网地址（随机 MAC）」。如果家里使用的是 [OpenWrt 软路由](/clients/openwrt/) 按 MAC 地址控制是否走旁路直连或分配静态内网 IP，升级系统或重置网络后苹果设备可能会自动轮换 MAC 地址导致软路由访问控制失效。对自家的安全 Wi-Fi，建议在对应 Wi-Fi 详情页把「私有无线局域网地址」改为「固定」或「关闭」，确保家庭内网分流识别稳定不变。

> [!TIP]
> 在 iPhone/iPad 上遇到「代理已开启却打不开网页」「国内 App 卡死」或「切换 Wi-Fi 后无网络」时，请按三步快检：第一，检查系统「设置 → VPN」确认没有同时残留企业 VPN 或第二款代理软件配置冲突；第二，在客户端内将模式从全局（Global）切回 **规则**（Rule） 并关闭过时且体积庞大的去广告规则库以防触发 50MB 内存上限；第三，前往 [DNS 泄露与劫持排错指南](/help/dns-leak-hijack/) 核实当前 DNS 上游是否响应正常。

---

## 九、下一步配置与延伸阅读

完成 iOS / iPadOS 客户端安装并理顺非国区账号安全边界后，可顺着以下专题继续完善你的多端网络配置：

- 想系统学习 Clash YAML 订阅导入、策略组挑选与防泄露分流写法，请前往 [Clash 订阅导入新手教程](/clash/subscription-guide/) 与 [Clash 分流规则配置详解](/clash/routing-rules/)。
- 打算顺便把家里的 MacBook 或 Windows 台式机一并配齐，可对照查看 [macOS 客户端指南](/clients/macos/)（涵盖 Surge Mac 与 SFM）以及 [Windows 客户端指南](/clients/windows/)。
- 如果担心机场商家不支持导出第三方苹果订阅链接，请先核查 [兼容 Clash 订阅机场汇总](/clash/compatible-airports/)，再决定订阅哪家套餐。
