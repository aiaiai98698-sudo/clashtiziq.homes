---
title: "光速云全平台 Clash/Mihomo 使用教程与分流配置"
h1: "光速云多平台实战配置手册：Windows/macOS、Android、iOS、OpenWrt 接入与 HK/SG/JP/US 节点分流"
breadcrumbTitle: "使用教程"
description: "光速云全平台详细配置指南：覆盖自研客户端与 Clash Verge Rev、FlClash、Shadowrocket、Stash、OpenClash、Nikki 订阅导入、VLESS/AnyTLS 内核校验、TUN 接管、DNS 防泄漏以及可直接复制的 Mihomo HK/SG/JP/US 分流 YAML 规则。"
category: "光速云专题"
evidenceBadge: "实战配置手册"
sourceNote: "客户端知识库 V2.0 + 主推光速云品牌信息 + 2026-08-19 实测矩阵"
schemaType: "TechArticle"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "导入光速云订阅到 Clash 后看不到 VLESS 或 AnyTLS 节点怎么办？"
    a: "首要原因是本地客户端仍在使用已停止维护的旧版 Clash 原版内核，无法解析 VLESS 与 AnyTLS 节点定义。请卸载旧客户端，改用官方最新版 Clash Verge Rev、FlClash、Stash 或 OpenClash，并在内核设置中确认切换为最新版 Mihomo（Clash Meta）核心后再更新订阅。"
  - q: "新手应该选光速云自研客户端还是第三方 Clash Verge Rev / FlClash？"
    a: "完全不想研究分流规则的纯新手，可以先安装光速云官方自研客户端账号登录快速联网；如果需要对 ChatGPT、Gemini、Claude 与国内直连做精细地区分流，或者需要在命令行终端、Cursor、路由器与 Apple TV 上统一接管流量，建议优先使用开源的 Clash Verge Rev 或 FlClash。"
  - q: "Windows 和 macOS 上开启「系统代理」后为什么终端、Git 或 Cursor 还是连不上？"
    a: "系统代理仅通过操作系统代理接口影响遵循系统配置的浏览器与部分桌面软件，很多命令行工具、Git、npm、Docker 或 IDE 插件默认不读取系统代理。解决办法是在 Clash Verge Rev 中按引导安装服务模式并开启 TUN 虚拟网卡模式，或在终端里手动导出 HTTP_PROXY 与 ALL_PROXY 环境变量。"
  - q: "Android 端使用 FlClash 为什么必须从 concord-net 仓库下载，如何防止国产应用被误代理消耗流量？"
    a: "依据本站客户端档案核对，FlClash 原仓库 chen08209/FlClash 已跳转至 concord-net/FlClash，切勿从来源不明的第三方网盘下载同名改包。导入订阅后，应在 FlClash 中保持 Rule 规则模式，并在分应用代理设置里勾选绕过模式，把国内银行、网盘、视频与外卖应用排除在 VPN 隧道之外。"
  - q: "iPhone 与 iPad 应该买 Shadowrocket 还是 Stash 来搭配光速云？"
    a: "两款软件均需使用非中国大陆区 Apple ID 在 App Store 正版购买。如果你习惯轻量级快速切换单节点、偶尔手动启用分流规则，Shadowrocket 门槛更低且支持通用与 Clash 转换；如果你希望完整复用桌面端同一套 Mihomo YAML 策略组、正则筛选节点与覆写脚本，Stash 的配置一致性更高。"
  - q: "OpenWrt 软路由安装 OpenClash 还是 Nikki 更合适，各自有什么固件前提？"
    a: "OpenClash 生态成熟、兼容较多旧版 OpenWrt 固件，只需确认已把内核切换至 Meta（Mihomo）核心并保留充足内存；Nikki（luci-app-nikki）则针对原生 Mihomo 透明代理深度优化，但官方明确要求 OpenWrt 24.10 及以上、Linux 内核不低于 5.13 且基于 firewall4 环境，老旧 23.05 固件不宜强行刷入。"
  - q: "为什么用光速云香港节点能打开普通外网，却打不开 Gemini 或提示 ChatGPT 仅支持特定地区？"
    a: "根据本站 2026-08-19 实测证据，光速云香港节点延迟最低（约 22–32ms），但在解锁矩阵中香港 Gemini 显示失败且 OpenAI 仅标注 HK App 权限；新加坡与马来西亚节点实测全绿解锁 Gemini 与 OpenAI，日本（LOW 9）与美国（LOW 1）低风控节点在 OpenAI 与流媒体上表现稳健。通过本文提供的分流 YAML 即可自动按域名分配地区。"
  - q: "可以把光速云订阅链接粘贴到网上的免费订阅转换网站吗？"
    a: "强烈不建议。光速云订阅链接内嵌你的个人认证凭据（Token），一旦把私有订阅 URL 提交给来历不明的公网在线转换接口，对方服务器日志即可直接截获你的订阅地址并盗刷流量。若确实需要定制策略组，应优先使用 Clash Verge Rev、Stash 或 FlClash 内置的本地覆写功能。"
  - q: "光速云四档套餐均记载不限设备，为什么教程里还是建议用路由器集中管理或避免跨家庭分享？"
    a: "不限设备数针对的是单人多终端同时自用（如手机、笔记本、台式机与平板）。如果把同一订阅分享给多个不同城市、不同宽带 IP 的亲友并发高强度下载，不仅会互相挤占 69GB 或 168GB 套餐额度，还可能触发后台异常审计。家庭内多台设备集中上网时，建议仅在家庭主路由或旁路由部署一次 OpenClash 或 Nikki。"
relatedLinks:
  - label: "返回光速云万字主评测"
    href: "/brands/guangsuyun/"
  - label: "光速云 4 档套餐算账与 AMM 优惠码"
    href: "/brands/guangsuyun/plans/"
  - label: "光速云 6 份实测原图档案"
    href: "/brands/guangsuyun/speedtest/"
  - label: "光速云 AI 与流媒体选区指南"
    href: "/brands/guangsuyun/ai-streaming/"
  - label: "Clash Verge Rev 客户端档案"
    href: "/clients/clash-verge-rev/"
  - label: "订阅导入失败排查手册"
    href: "/help/subscription-failed/"
---

# 光速云多平台实战配置手册：Windows/macOS、Android、iOS、OpenWrt 接入与 HK/SG/JP/US 节点分流

## 一、Answer-First 配置总纲与客户端选型对照

光速云在全库 34 家机场品牌中属于极少数明确同时提供 **官方自研客户端** 与 **Clash / Shadowrocket 第三方标准订阅支持** 的双轨型服务商。对于不同操作系统的用户，跑通光速云并榨干其 **香港×20、台湾×5、日本×10、新加坡×10、美国×10、马来西亚×2** 以及英/法/德/土/泰/巴西节点的全部潜力，核心流程可以压缩为四个动作：**在官方入口注册开通权威套餐 → 获取面板订阅 URL → 安装基于 Mihomo（Clash Meta）或兼容 VLESS/AnyTLS 内核的正版客户端 → 启用 Rule 规则模式并加载 HK/SG/JP/US 定向分流**。

<div class="ct-disclosure">
  推广入口与套餐提示：光速云联盟推广注册入口为 <a href="https://sahude.gsyvipaff.com/#/?code=keqgvT5Y" target="_blank" rel="nofollow sponsored noopener">前往光速云注册页面（含邀请参数）↗</a>，新人优惠码为 <code>AMM</code>（轻量版 ¥99/年 与 147 永久套餐 ¥147/次 资料标明不打折；极速版 ¥25/月 168GB/月 支持周期折扣）。含推广链接，通过链接注册可能为本站带来佣金。首次使用建议先开 1 个月极速版测试本地宽带晚高峰与客户端兼容性。
</div>

### 1.1 五大平台推荐客户端与内核核对表

根据本站 2026-08-11 与 2026-08-19 的 6 份原始实测截图（`EV-006`、`EV-020` 至 `EV-024`），光速云节点池在实测中同时呈现 **Shadowsocks**（62 节点批次）、**VLESS**（70 节点批次）与 **AnyTLS**（部分电信专线节点）三类协议。因此，**任何已停更的 Clash 原版客户端（不支持 VLESS 与 AnyTLS）都会导致节点丢失或连接报错**。下表整理了各平台经过官方仓库校验的推荐客户端：

| 终端平台 | 首选开源/官方客户端 | 底层核心要求 | 光速云订阅兼容方式 | 核心适用优势 |
|---|---|---|---|---|
| Windows / macOS | [Clash Verge Rev](/clients/clash-verge-rev/) | Mihomo（Clash Meta） | 原生支持 Clash YAML 订阅 URL | 界面现代、内置服务模式与 TUN 虚拟网卡、支持本地 JS/YAML 覆写 |
| Android | [FlClash](/clients/flclash/) 或 [CMFA](/clients/clash-meta-for-android/) | ClashMeta / Mihomo | 原生支持 Clash YAML 订阅 URL | 跨平台规则同步、支持分应用绕过国内网银与视频 App |
| iOS / iPadOS | [Shadowrocket](/clients/shadowrocket/) 或 [Stash](/clients/stash/) | 各自原生核心 / Clash 兼容引擎 | Shadowrocket 支持标准转换；Stash 原生吃 Clash YAML | Shadowrocket 轻量省电；Stash 可无损复用桌面端同一套策略组与覆写 |
| OpenWrt 路由器 | [OpenClash](/clients/openclash/) 或 [Nikki](/clients/nikki/) | Mihomo（Meta 内核） | 原生自动拉取 Clash YAML 订阅 | 家庭内网全设备免配置透明代理；Nikki 适配 OpenWrt 24.10+ firewall4 |
| 纯新手免折腾 | 光速云官方自研客户端 | 客户端内置管理 | 面板下载安装包后直接账号密码登录 | 零配置上手，但规则定制、IDE/终端代理与软路由扩展灵活性低于 Clash |

---

## 二、开通账号与订阅安全获取：从零开始的三项前置纪律

在安装任何代理软件之前，先把账号注册与订阅链路的安全边界打牢，能避免日后 90% 的掉单、盗号与流量偷跑事故。

### 2.1 核对四档权威套餐并完成安全注册

1. **按需选定档位**：光速云当前权威资料收录 4 档参考套餐——日用主力首选 **极速版**（¥25/月 · 168GB/月 · 全节点 ×1），百元内轻量办公可选 **轻量版**（¥99/年 · 69GB/月 折合 ¥8.25/月 · 不打折），第二热备可选 **致敬斯诺克147永久套餐**（¥147/次 · 247GB 总流量 · 不打折），企业独享专线则为 **定制版**（¥680/月 · 500GB/月）。详细全周期 TCO 对比可先查 [光速云套餐价格算账专题](/brands/guangsuyun/plans/)。
2. **使用独立邮箱与随机密码**：切勿在机场面板复用微信、支付宝、GitHub 或公司邮箱的密码。建议使用单独的邮箱别名与密码管理器生成的 16 位以上随机密码注册，并记录好官网防失联地址页。
3. **验证优惠码与保存凭证**：若购买支持折扣的套餐，可在结算页面输入新人优惠码 `AMM` 验证实时扣减后的金额，付款后保留平台订单号与支付流水截图。

### 2.2 复制订阅链接与「零公网转换」安全铁律

登录光速云用户仪表盘后，在「一键订阅」或「订阅管理」区域可以看到复制订阅地址按钮。关于订阅 URL，必须严格遵守两条安全习惯：

- **绝不粘贴到陌生的公网在线订阅转换网站**：订阅 URL 后面通常跟随着长串个人鉴权 Token，任何公网第三方转换接口都能在请求日志里直接拿到你的明文节点与流量配额。如果发现导入格式异常，请优先查阅 [订阅转换安全风险说明](/clash/subconverter-safety/)，改用本地客户端内置解析或自托管转换服务。
- **不在公开群聊或 GitHub Issues 贴出完整订阅日志**：排查报错截图或导出配置文件时，务必把订阅 URL、UUID、密码字段打码或替换为占位符。

---

## 三、Windows / macOS 桌面端配置教程（Clash Verge Rev 实战）

[Clash Verge Rev](/clients/clash-verge-rev/) 是目前桌面端生态最完善、与 Mihomo 内核同步最及时的开源图形客户端，官方代码托管在 `https://github.com/clash-verge-rev/clash-verge-rev` 。请务必仅从 GitHub Releases 官方发布页下载安装包，不要轻信搜索引擎广告里的「中文高速下载站」。

### 3.1 客户端安装与 CPU 架构精准匹配

| 操作系统 | 芯片架构与常见机型 | 应下载的安装包后缀特征 | 安装后首次必查项 |
|---|---|---|---|
| Windows 10 / 11 | 主流 Intel / AMD 64 位电脑 | `x64-setup.exe`（推荐安装版）或 `x64_portable.zip` | 若同时装有旧版 Clash for Windows 或 v2rayN，务必彻底退出并关闭其系统代理 |
| Windows ARM64 | 高通骁龙笔记本（Surface 等） | `arm64-setup.exe` | 避免误装 x64 转译版导致虚拟网卡驱动不兼容 |
| macOS（M 系列） | Apple Silicon（M1 / M2 / M3 / M4） | `aarch64.dmg` | 首次打开若提示无法验证开发者，前往「系统设置 → 隐私与安全性」点击仍要打开 |
| macOS（Intel） | 2020 年前旧款 Intel Mac | `x64.dmg` | 确认芯片类型后再下载，避免架构错配无法启动内核 |

### 3.2 导入光速云订阅并校验 Mihomo 内核

1. **检查内核版本**：打开 Clash Verge Rev，进入左侧菜单「**设置**（Settings）→ **Clash 内核**（Clash Core）」，确认当前选中的是 **Mihomo**（Clash Meta）或 Mihomo Alpha，而非陈旧内核。若此前从其他老旧客户端迁移而来，建议点击内核右侧的检查更新按钮确保核心处于较新发行版。
2. **导入订阅 URL**：点击左侧「**订阅**（Profiles）」，将光速云面板复制的订阅 URL 粘贴到顶部输入框，点击右侧「**导入**（Import）」。几秒后下方会出现光速云订阅卡片，同时显示已用流量、总流量配额与到期时间。
3. **激活配置卡片**：**非常重要但新手最容易忘的一步**——导入成功后，必须**左键单击**光速云订阅卡片，使其边框高亮并出现激活标记，才算正式加载该配置；如果仍停留在默认的空模板上，代理列表里将看不到任何节点。
4. **设置自动更新频率**：右键点击光速云订阅卡片，选择「**编辑信息**」，将更新间隔（Update Interval）设为 `720` 分钟（每 12 小时自动拉取一次最新节点列表）或 `1440` 分钟，这样服务商维护节点端口或新增专线时能自动同步。

### 3.3 规则模式（Rule）切换与系统代理 vs TUN 虚拟网卡模式抉择

进入左侧「**代理**（Proxies）」，在顶部栏可以看到三个核心路由模式：**规则**（Rule）、**全局**（Global）与 **直连**（Direct）。**日常使用 99% 的时间都必须停留在规则模式**——如果在全局模式下访问国内百度网盘、B站 4K 或更新 Steam 游戏，所有国内流量都会绕一圈光速云境外节点并白白烧光你的 69GB 或 168GB 月流量。

接下来决定流量如何进入 Clash Verge Rev，桌面端共有两种接管模式，工程差异极大：

| 对比维度 | 系统代理（System Proxy） | 虚拟网卡（TUN Mode） |
|---|---|---|
| 工作原理 | 在系统里监听本地 HTTP/SOCKS 端口（默认常为 `7897`），依赖应用主动读取系统配置 | 创建虚拟网络接口并接管系统三层 IP/UDP 流量与 DNS 请求 |
| 覆盖范围 | Chrome、Edge、Safari 等浏览器及明确配置了代理的应用 | 几乎全部软件，包括命令行终端、Git、curl、Python pip、Docker、Cursor、Claude Code 与游戏客户端 |
| 权限前置条件 | 无需管理员权限即可开关 | Windows 需安装并启用 **服务模式**（Service Mode）；macOS 首次开启需输入开机密码授权安装或以权限模式运行核心 |
| 典型避坑点 | 容易与浏览器代理扩展（如 SwitchyOmega）或残留代理环境变量冲突 | 若与其他商业 VPN 客户端（如公司内网 Cisco / FortiClient）同时开启，会发生路由表打架导致全网断联 |

**实操建议**：如果只是在浏览器查资料、看 YouTube，打开「设置 → **系统代理**」即可，占用资源极低；如果你是程序员需要让终端、`git clone`、Claude Code、Codex CLI、Cursor 或本地 Docker 拉取镜像全程走代理，必须前往「设置 → **服务模式**」完成安装（小地球变绿），再开启 **TUN 模式**。更深入的排错原理可参考 [TUN 与 DNS 原理百科](/wiki/tun-and-dns/) 与 [TUN 模式疑难解答](/help/tun-mode-issues/)。

### 3.4 桌面端快速验证与常见连通排查

开启代理后，按以下三步在 30 秒内确认配置完全正常：

1. 在「代理（Proxies）」页面点击节点组右侧的延迟测试图标（闪电符号），确认香港节点普遍出现 `100–350ms` 的真连接测速数字（注意：Clash 的延迟测试走的是 URL-Test HTTP 握手延迟，与纯 ICMP Ping 不同，属于正常范围）；若全部节点显示 `Timeout`，先检查系统时间是否与网络标准时间同步（TLS/VLESS 握手对本地时钟偏差极为敏感，偏差超过 90 秒即会认证失败）。
2. 访问国内网站（如本地新闻或测速站），前往 Clash Verge Rev 左侧「**连接**（Connections）」页面，搜索该域名并确认命中规则列显示为 `DIRECT`，证明没有误烧海外流量。
3. 访问海外开发文档或流媒体页面，在「连接」页面确认规则命中为 `PROXY` 或对应地区策略组，且下载进度条正常增长。如遇网页半天打不开但测速有延迟，请立即转向 [系统代理冲突排查](/help/system-proxy-conflict/) 与 [DNS 泄漏与劫持处理](/help/dns-leak-hijack/)。

---

## 四、Android 移动端配置教程（FlClash 实战与分应用省流）

在 Android 生态中，早期流行的 Clash for Android 已停止维护，目前兼顾现代 Mihomo/ClashMeta 内核、Material You 界面与跨端规则一致性的优选开源客户端是 [FlClash](/clients/flclash/)（此外也可对照 [Clash Meta for Android](/clients/clash-meta-for-android/) 档案）。

### 4.1 仓库迁移核对与 APK 安装包架构识别

依据本站客户端档案核对，FlClash 原先的个人仓库 `chen08209/FlClash` 已跳转迁移至组织仓库 `https://github.com/concord-net/FlClash` 。**在下载前务必核对发布者与仓库跳转路径，严禁从微信群转发的不明网盘或山寨官网下载改包 APK**。

面对 Releases 页面多个安装包文件，绝大多数近六年上市的 Android 手机（高通骁龙、联发科天玑、麒麟、三星猎户座）均应下载 **`arm64-v8a`** 版本；仅极少数老旧百元机或部分 32 位模拟器才需要 `armeabi-v7a`；如果你实在拿不准设备架构，可下载体积稍大的 `universal` 通用包。

### 4.2 FlClash 订阅导入、核心模式与国产 App 绕过策略

1. **导入订阅配置**：打开 FlClash，进入底部的「**配置**（Profiles）」标签页，点击右下角 `+` 号，选择「**从 URL 导入**（URL）」，粘贴光速云订阅地址并保存。等待配置拉取完成后，确保选中光速云配置项。
2. **确认 Rule 规则模式**：切换到「**代理**（Proxies）」页，确认路由模式处于 **规则**（Rule）状态，切勿点到全局（Global）。点击测速按钮确认香港、新加坡、日本节点延迟正常。
3. **配置「分应用代理」防止国内 App 偷跑与风控**（Android 端最核心的优化动作）：
   - 进入 FlClash 设置中的「**访问控制**（Access Control / 分应用代理）」开关，开启控制并选择 **绕过模式**（Bypass / 仅排除勾选应用，未勾选应用默认按规则走）。
   - 将 **国内手机银行 App、微信、支付宝、抖音、Bilibili 国内版、淘宝、京东、高德/百度地图、网盘下载类软件** 全部勾选加入绕过名单。这样既能保证手机银行不会因检测到 VPN 接口而触发安全拦截，也能彻底杜绝高清短视频和网盘缓存误走代理烧光流量。
4. **开启后台保活与防系统杀进程**：国产定制安卓系统（MIUI/HyperOS、ColorOS、OriginOS、HarmonyOS）默认会在锁屏后冻结后台 VPN 服务。建议长按 FlClash 图标进入「应用信息 → 省电策略」，设为 **无限制**，并在系统最近任务视图中给 FlClash 加上「后台锁定」小锁图标。

---

## 五、iOS / iPadOS 与 Apple 生态配置教程（Shadowrocket 与 Stash 双方案）

由于中国大陆区 App Store 政策限制，iOS、iPadOS 与 tvOS（Apple TV）用户均需使用 **非国区 Apple ID**（如美区、港区、日区或台区账号）登录 App Store 搜索并购买下载正版网络工具。**切勿使用他人公开共享在网页上的免费 Apple ID 直接登录手机设置**（尤其是 iCloud 主账号）——正确做法是仅在「App Store 右上角头像」处切换登录已购账号下载应用，下载完毕后立刻切回自己的国区账号，防止设备被远程锁机。

### 5.1 Shadowrocket（小火箭）快速配置与防坑要点

[Shadowrocket](/clients/shadowrocket/)（App Store 产品 ID `id932747118`）是 iOS 上普及率最高、极度省电的轻量级代理客户端：

1. **导入光速云订阅**：在手机 Safari 浏览器登录光速云面板，点击「一键导入 Shadowrocket」或复制订阅 URL 后，打开 Shadowrocket，点击右上角 `+` 号，类型选择 **Subscribe**，把链接粘贴进 `URL` 栏，备注填写「光速云」后点击右上角「完成」。
2. **开启核心全局设置**（避免订阅更新失败）：进入底部「设置 → **订阅**」，开启「**打开时更新**」与「**自动后台更新**」；同时确认「设置 → 代理 → **全局路由**」设置为 **配置**（Config，相当于 Clash 的规则模式），绝对不要长期停留在「代理（Proxy）」全走模式下。
3. **加载优质中文分流规则配置**：Shadowrocket 自带的默认规则较为基础，如果你希望在 iPhone 上也像 Clash 一样实现「OpenAI 自动走美国/日本、Gemini 自动走新加坡、国内 CDN 直连」，可以在底部「配置（Config）」标签页选择可靠开源社区维护的去广告/分流配置模块，或直接在「规则」中手动为 `openai.com`、`claude.ai`、`gemini.google.com` 新增基于策略组的指向规则。
4. **开启按需连接**（On Demand）：若你希望切回 Wi-Fi 或切换基站后小火箭自动保活重连，可在「设置 → 按需连接」中开启开关，减少锁屏断流后手动点右上角开关的繁琐操作。

### 5.2 Stash（iOS / tvOS Clash 规则党首选）实战路径

如果你在电脑上已经配置好了精美的 Clash Verge Rev 策略组与 YAML 规则，想要在 iPhone、iPad 或 Apple TV 上原封不动继承同样的分流体验，那么原生兼容 Clash 配置语法的 [Stash](/clients/stash/)（App Store 产品 ID `id1596063349`）是更匹配的方案：

1. **直接导入 Clash YAML 订阅**：打开 Stash，在「配置文件」里选择「从 URL 下载」，直接粘贴光速云的 Clash 订阅链接。Stash 会原样还原订阅里的全部地区分组与自动测速组。
2. **一键加载覆写**（Override）：在 Stash 的「覆写」页面中，你可以直接导入下文第六节提供的 **光速云专用 Mihomo 分流 YAML 覆写片段**，从而让 iOS 端自动拥有 `ChatGPT-低风控`、`Gemini-新加坡专线`、`流媒体-港日新` 等独立策略组，无需逐条手写小火箭规则。
3. **Apple TV（tvOS）大屏看 4K 技巧**：Stash 支持 tvOS 原生端且支持通过局域网 iCloud 同步配置文件。在客厅 Apple TV 上登录同账号即可同步光速云订阅与分流策略，配合光速云 HK/JP/US 专线播放 Netflix、Disney+ 与 YouTube 4K，同时把国内爱优腾和 Bilibili 留在直连，彻底解决电视端繁琐配置难题。

---

## 六、OpenWrt 软路由全屋配置教程（OpenClash 与 Nikki 对比）

当你家里拥有智能电视、Apple TV、游戏主机（PS5/Switch）、多台手机和笔记本时，逐台安装客户端既繁琐又容易漏掉更新。在 OpenWrt 主路由或旁路由上部署一次代理插件，即可实现全家设备连接 Wi-Fi 自动分流。

### 6.1 OpenClash vs Nikki 选型前提与固件门槛

本站 [OpenWrt 客户端专题](/clients/openwrt/) 对当前两大主流 Mihomo 系路由插件做了严格版本核对，部署前务必先查清你的路由器底层固件版本：

| 对比维度 | [OpenClash](/clients/openclash/) | [Nikki（luci-app-nikki）](/clients/nikki/) |
|---|---|---|
| 官方仓库来源 | `https://github.com/vernesong/OpenClash` | `https://github.com/nikkinikki-org/OpenWrt-nikki` |
| 固件与内核前提 | 适配面广，兼容 OpenWrt 21.02 / 22.03 / 23.05 / 24.10 及各类第三方衍生固件 | 官方 README 明确要求：**OpenWrt 不低于 24.10、Linux 内核不低于 5.13、防火墙为 firewall4**（nftables），老旧 23.05 固件不宜直接套用 |
| 运行模式与架构 | 支持 Fake-IP 与 Redir-Host；支持一键切换并下载 **Meta（Mihomo）内核** | 原生围绕 Mihomo 透明代理与 nftables/TPROXY/TUN 构建，结构精简、内存占用更可控 |
| 硬件资源底线 | 建议 RAM ≥ 256MB（加载 GeoSite/GeoIP 完整库时建议 ≥ 512MB），可用 Flash ≥ 32MB | 同样建议保留充足可用内存，避免在 64MB/128MB 极低配老路由硬跑全量规则集 |

**硬性提醒**：如果你的路由器目前跑的是 OpenWrt 23.05 或更早基于 `iptables` 的旧固件，请直接选用 **OpenClash**（并切换 Meta 内核），不要强行安装当前版本的 Nikki；只有确认系统在 OpenWrt 24.10+ 且处于 `firewall4` 环境下，才推荐用 Nikki 获得极简高效的原生体验。

### 6.2 OpenClash 接入光速云五步标准流程

1. **确认 Meta 内核已就绪**：进入 LuCI 后台 `服务 → OpenClash → 插件设置 → 版本更新`，确保 **Clash Meta（Mihomo）内核** 已正确下载对应路由器 CPU 架构（如 `linux-amd64` 软路由或 `linux-arm64` 硬路由）的可执行文件。
2. **填入光速云订阅并开启定时更新**：切换到 `配置订阅` 页面，点击添加订阅，将光速云 Clash 订阅地址填入，命名 `guangsuyun`，勾选启用并设置每 12 小时或每天凌晨自动更新。
3. **选择运行模式与规则模式**：在 `插件设置 → 模式设置` 中，选择 **Fake-IP 增强模式**（DNS 解析速度最快、无 DNS 污染）或 **Redir-Host 兼容模式**（若内网有 NAS、Docker 或特殊局域网设备对假 IP 敏感时改用 Redir-Host），同时运行模式保持 **Rule 规则模式**。
4. **放行国内 DNS 与游戏主机**：在 `DNS 设置` 勾选停用本地 DNS 劫持冲突选项、启用大陆域名分流直连；若家里有 PS5/Xbox/Switch 需要特定 NAT 类型，可先利用光速云大多数节点在实测中展现的 **UDP FullCone** 特性配合精细规则分流，同时把不需要代理的监控摄像头、智能音箱和 NAS 设备加入局域网「绕过 IP」列表。
5. **配置「覆写设置」或加载下文定制 YAML**：为了防止每次订阅自动更新把自定义的 AI/流媒体分组冲掉，**绝对不要直接手改下载下来的原始 YAML 文件**，而应把光速云节点保留在订阅里，使用 OpenClash 的「开发者选项 / 覆写设置」或 Nikki 的 Mixin 混入功能，将下方的分流规则以覆盖（Override）方式注入。

---

## 七、可直接复制的光速云 Mihomo（Clash Meta）HK/SG/JP/US 定向分流 YAML 规则

根据本站 **2026-08-19 四份光速云解锁与速度实测截图**（`EV-020`–`EV-024`），光速云全库 **62–70 个全球节点**（资料覆盖香港×20、台湾×5、日本×10、新加坡×10、美国×10、马来西亚×2 及欧洲/南美地区）呈现出极为清晰的功能分工——**没有任何单一地区适合做全局一刀切节点**：

| 业务目标场景 | 2026-08-19 实测表现依据 | 推荐绑定地区策略组 | 务必避开的实测坑位 |
|---|---|---|---|
| **Google Gemini / AI Studio** | `EV-020`–`EV-022` 三网 62 节点实测中，**新加坡与马来西亚节点全绿解锁**；香港、日本、美国、台湾在当次检测显示失败 | **新加坡节点自动组**（fallback 马来西亚） | 切勿走香港、台湾或日本节点访问 Gemini，否则大概率提示地区不受支持 |
| **ChatGPT / Claude / Cursor / Codex** | `EV-023` 与三网测速显示 **美国（IP 风险 LOW 1）、日本（LOW 9）与新加坡** 解锁稳定；香港节点仅标注 `仅APP(HK)` | **日本 / 美国 / 新加坡低风控优选组** | 禁止走香港节点打开 ChatGPT 网页版或调用编程 IDE 接口 |
| **YouTube 4K 与日常高速浏览** | 广东电信/移动走香港 RTT 约 22–32ms，单线程均速极高；`EV-023` 中部分新加坡与台湾 VLESS 节点出现 `送中(CN)` | **香港专线测速组**（或日本/美国） | 遇到 YouTube 评论区 IP 归属或推荐流变异常，立刻避开出现过送中的个别新加坡/台湾节点 |
| **Netflix / Disney+ / 巴哈姆特动画疯** | 70 节点 VLESS 测试显示 Bilibili 港澳台与巴哈姆特动画疯广泛绿标；香港/日本/美国 Netflix 与 Disney+ 覆盖率高；台湾部分节点 Disney+ 当次失败 | **香港 / 日本 / 台湾按平台拆组** | 台湾组适合动画疯与 B 站港澳台，但 Disney+ 建议优先香港或新加坡/日本 |
| **美国 02 等单节点偶发抖动兜底** | `EV-024` 70 节点实测中美国多数节点达 313–370 MB/s，但「美国 02」当次出现 `1.60KB/s` 异常并如实记录 | 开启 `url-test` 健康检查（`tolerance: 50`） | 切勿手动写死单个序号节点（如只连 01 或 02），应使用正则地区组自动剔除故障节点 |

### 7.1 复制即用的 Mihomo（Clash Meta）分流策略组与规则片段

下方是一份专为光速云节点命名习惯设计的 **Mihomo 覆写 YAML 片段**。你可以在 Clash Verge Rev（右键订阅 → 覆写 / 全局扩展配置）、Stash（覆写）或 OpenClash/Nikki 中，通过 `proxy-groups` 与 `rules` 叠加（注意：如果你的客户端需要完整配置，需保留光速云原订阅下发的 `proxies` 节点列表，仅用此片段覆盖或合并分组与规则；若使用 Clash Verge Rev 的「全局扩展脚本 JS」，则看紧随其后的 7.2 节脚本）：

```yaml
# 光速云 HK/SG/JP/US 定向分流 Mihomo 规则片段（基于 2026-08-19 实测矩阵）
# 使用前请保留光速云原订阅中的 proxies 节点列表，勿将私人订阅链接上传至不明第三方转换站

dns:
  enable: true
  ipv6: false
  enhanced-mode: fake-ip
  fake-ip-range: 198.18.0.1/16
  fake-ip-filter:
    - "*.lan"
    - "*.local"
    - "+.stun.*.*"
    - "+.pool.ntp.org"
    - "localhost.ptlogin2.qq.com"
    - "+.weixin.qq.com"
    - "+.msftconnecttest.com"
    - "+.msftncsi.com"
  default-nameserver:
    - 223.5.5.5
    - 119.29.29.29
  nameserver:
    - https://dns.alidns.com/dns-query
    - https://doh.pub/dns-query
  proxy-server-nameserver:
    - https://dns.alidns.com/dns-query

proxy-groups:
  - name: "🚀 默认代理"
    type: select
    proxies:
      - "🇭🇰 香港-自动优选"
      - "🇸🇬 新加坡-自动优选"
      - "🇯🇵 日本-自动优选"
      - "🇺🇸 美国-自动优选"
      - "DIRECT"

  - name: "🤖 Gemini-AI专线"
    type: select
    proxies:
      - "🇸🇬 新加坡-自动优选"
      - "🇲🇾 马来-备用节点"

  - name: "💬 OpenAI-Claude-编程"
    type: select
    proxies:
      - "🇯🇵 日本-自动优选"
      - "🇺🇸 美国-自动优选"
      - "🇸🇬 新加坡-自动优选"

  - name: "📺 YouTube-高速影音"
    type: select
    proxies:
      - "🇭🇰 香港-自动优选"
      - "🇯🇵 日本-自动优选"
      - "🇺🇸 美国-自动优选"

  - name: "🎬 Netflix-Disney"
    type: select
    proxies:
      - "🇭🇰 香港-自动优选"
      - "🇸🇬 新加坡-自动优选"
      - "🇯🇵 日本-自动优选"
      - "🇺🇸 美国-自动优选"

  - name: "🌏 港澳台-动画疯"
    type: select
    proxies:
      - "🇹🇼 台湾-自动优选"
      - "🇭🇰 香港-自动优选"

  - name: "🎵 TikTok-海外业务"
    type: select
    proxies:
      - "🇺🇸 美国-自动优选"
      - "🇸🇬 新加坡-自动优选"
      - "🇯🇵 日本-自动优选"

  - name: "🇭🇰 香港-自动优选"
    type: url-test
    include-all: true
    filter: "(?i)港|HK|Hong\\s?Kong"
    url: "https://www.gstatic.com/generate_204"
    interval: 300
    tolerance: 50

  - name: "🇸🇬 新加坡-自动优选"
    type: url-test
    include-all: true
    filter: "(?i)新|狮城|SG|Singapore"
    url: "https://www.gstatic.com/generate_204"
    interval: 300
    tolerance: 50

  - name: "🇯🇵 日本-自动优选"
    type: url-test
    include-all: true
    filter: "(?i)日|东京|大阪|JP|Japan"
    url: "https://www.gstatic.com/generate_204"
    interval: 300
    tolerance: 50

  - name: "🇺🇸 美国-自动优选"
    type: url-test
    include-all: true
    filter: "(?i)美|洛杉矶|圣何塞|US|United\\s?States"
    url: "https://www.gstatic.com/generate_204"
    interval: 300
    tolerance: 60

  - name: "🇹🇼 台湾-自动优选"
    type: url-test
    include-all: true
    filter: "(?i)台|TW|Taiwan"
    url: "https://www.gstatic.com/generate_204"
    interval: 300
    tolerance: 50

  - name: "🇲🇾 马来-备用节点"
    type: url-test
    include-all: true
    filter: "(?i)马|MY|Malaysia"
    url: "https://www.gstatic.com/generate_204"
    interval: 300
    tolerance: 80

rule-providers:
  cn-domain:
    type: http
    behavior: domain
    format: mrs
    url: "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/cn.mrs"
    path: ./ruleset/cn-domain.mrs
    interval: 86400
  cn-ip:
    type: http
    behavior: ipcidr
    format: mrs
    url: "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geoip/cn.mrs"
    path: ./ruleset/cn-ip.mrs
    interval: 86400
  private-ip:
    type: http
    behavior: ipcidr
    format: mrs
    url: "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geoip/private.mrs"
    path: ./ruleset/private-ip.mrs
    interval: 86400

rules:
  # 1. Gemini & Google AI Studio 强制新加坡组（实测全绿，避开 HK/JP/US/TW 失败节点）
  - DOMAIN-SUFFIX,gemini.google.com,🤖 Gemini-AI专线
  - DOMAIN-SUFFIX,aistudio.google.com,🤖 Gemini-AI专线
  - DOMAIN-SUFFIX,makersuite.google.com,🤖 Gemini-AI专线
  - DOMAIN-SUFFIX,generativelanguage.googleapis.com,🤖 Gemini-AI专线
  - DOMAIN-SUFFIX,bard.google.com,🤖 Gemini-AI专线
  - DOMAIN-SUFFIX,deepmind.com,🤖 Gemini-AI专线

  # 2. OpenAI / ChatGPT / Claude / Cursor 强制日美新低风控组（避开 HK 仅APP限制）
  - DOMAIN-SUFFIX,openai.com,💬 OpenAI-Claude-编程
  - DOMAIN-SUFFIX,chatgpt.com,💬 OpenAI-Claude-编程
  - DOMAIN-SUFFIX,oaistatic.com,💬 OpenAI-Claude-编程
  - DOMAIN-SUFFIX,oaiusercontent.com,💬 OpenAI-Claude-编程
  - DOMAIN-SUFFIX,anthropic.com,💬 OpenAI-Claude-编程
  - DOMAIN-SUFFIX,claude.ai,💬 OpenAI-Claude-编程
  - DOMAIN-SUFFIX,cursor.sh,💬 OpenAI-Claude-编程
  - DOMAIN-SUFFIX,cursor.com,💬 OpenAI-Claude-编程

  # 3. 流媒体分流（避开新加坡/台湾部分节点 YouTube 送中）
  - DOMAIN-SUFFIX,youtube.com,📺 YouTube-高速影音
  - DOMAIN-SUFFIX,googlevideo.com,📺 YouTube-高速影音
  - DOMAIN-SUFFIX,ytimg.com,📺 YouTube-高速影音
  - DOMAIN-SUFFIX,netflix.com,🎬 Netflix-Disney
  - DOMAIN-SUFFIX,nflxvideo.net,🎬 Netflix-Disney
  - DOMAIN-SUFFIX,disneyplus.com,🎬 Netflix-Disney
  - DOMAIN-SUFFIX,dssott.com,🎬 Netflix-Disney
  - DOMAIN-SUFFIX,gamer.com.tw,🌏 港澳台-动画疯
  - DOMAIN-SUFFIX,bahamut.com.tw,🌏 港澳台-动画疯
  - DOMAIN-SUFFIX,tiktokv.com,🎵 TikTok-海外业务
  - DOMAIN-SUFFIX,tiktokcdn.com,🎵 TikTok-海外业务
  - DOMAIN-SUFFIX,tiktok.com,🎵 TikTok-海外业务

  # 4. 局域网与国内大流量直连兜底，防止偷跑 69GB/168GB 配额
  - DOMAIN-SUFFIX,steamserver.net,DIRECT
  - DOMAIN-SUFFIX,steamcontent.com,DIRECT
  - RULE-SET,private-ip,DIRECT,no-resolve
  - RULE-SET,cn-domain,DIRECT
  - RULE-SET,cn-ip,DIRECT
  - MATCH,🚀 默认代理
```

### 7.2 Clash Verge Rev 全局扩展脚本（JS Override）无损注入版

由于光速云下发的原始 Clash 订阅内通常已经自带一组策略组名称，直接整段替换 YAML 的时候，如果只是想「在保留光速云原本所有节点的基础上，自动追加上面这套 AI 与流媒体地区组」，最优雅的办法是在 Clash Verge Rev 的「订阅 → 右键光速云配置 → **编辑扩展脚本**（或全局扩展脚本）」里粘贴下方 JavaScript 函数。每次订阅自动更新后，它都会毫秒级自动重建分组与置顶规则，永远不会被新拉取的订阅覆盖：

```javascript
// Clash Verge Rev 扩展脚本：自动为光速云订阅注入 AI 与流媒体定向策略组
function main(config) {
  const allProxies = (config.proxies || []).map((p) => p.name);
  const pick = (re) => allProxies.filter((name) => re.test(name));

  const hk = pick(/港|HK|Hong\s?Kong/i);
  const sg = pick(/新|狮城|SG|Singapore/i);
  const jp = pick(/日|东京|大阪|JP|Japan/i);
  const us = pick(/美|洛杉矶|圣何塞|US|United\s?States/i);
  const tw = pick(/台|TW|Taiwan/i);
  const my = pick(/马|MY|Malaysia/i);

  const safe = (arr) => (arr.length > 0 ? arr : ["DIRECT"]);
  const autoGroup = (name, list, tol = 50) => ({
    name,
    type: "url-test",
    proxies: safe(list),
    url: "https://www.gstatic.com/generate_204",
    interval: 300,
    tolerance: tol,
  });

  const extraGroups = [
    {
      name: "🤖 Gemini-AI专线",
      type: "select",
      proxies: ["🇸🇬 新加坡-自动优选", "🇲🇾 马来-备用节点"],
    },
    {
      name: "💬 OpenAI-Claude-编程",
      type: "select",
      proxies: ["🇯🇵 日本-自动优选", "🇺🇸 美国-自动优选", "🇸🇬 新加坡-自动优选"],
    },
    {
      name: "📺 YouTube-高速影音",
      type: "select",
      proxies: ["🇭🇰 香港-自动优选", "🇯🇵 日本-自动优选", "🇺🇸 美国-自动优选"],
    },
    autoGroup("🇭🇰 香港-自动优选", hk, 50),
    autoGroup("🇸🇬 新加坡-自动优选", sg, 50),
    autoGroup("🇯🇵 日本-自动优选", jp, 50),
    autoGroup("🇺🇸 美国-自动优选", us, 60),
    autoGroup("🇹🇼 台湾-自动优选", tw, 50),
    autoGroup("🇲🇾 马来-备用节点", my, 80),
  ];

  const prependRules = [
    "DOMAIN-SUFFIX,gemini.google.com,🤖 Gemini-AI专线",
    "DOMAIN-SUFFIX,aistudio.google.com,🤖 Gemini-AI专线",
    "DOMAIN-SUFFIX,generativelanguage.googleapis.com,🤖 Gemini-AI专线",
    "DOMAIN-SUFFIX,openai.com,💬 OpenAI-Claude-编程",
    "DOMAIN-SUFFIX,chatgpt.com,💬 OpenAI-Claude-编程",
    "DOMAIN-SUFFIX,anthropic.com,💬 OpenAI-Claude-编程",
    "DOMAIN-SUFFIX,claude.ai,💬 OpenAI-Claude-编程",
    "DOMAIN-SUFFIX,cursor.com,💬 OpenAI-Claude-编程",
    "DOMAIN-SUFFIX,youtube.com,📺 YouTube-高速影音",
    "DOMAIN-SUFFIX,googlevideo.com,📺 YouTube-高速影音",
    "DOMAIN-SUFFIX,steamcontent.com,DIRECT",
  ];

  config["proxy-groups"] = [...extraGroups, ...(config["proxy-groups"] || [])];
  config.rules = [...prependRules, ...(config.rules || [])];
  return config;
}
```

如果导入外部 `.mrs` 规则集（`MetaCubeX/meta-rules-dat`）时遇到 GitHub Raw 下载超时，只需先在默认代理组里手动选中一个香港或新加坡可用节点，打开规则模式后再点击「更新规则集（Rule Providers）」，即可通过代理顺利拉取一次并缓存到本地。更多分流规则编写细节可延伸阅读 [Clash 分流规则编写指南](/clash/routing-rules/) 与 [Mihomo 内核核心机制](/clash/mihomo-core/)。

---

## 八、高频实战排错清单与省流量优化纪律

即使严格照着步骤配置，真实网络环境仍可能因为系统时间偏差、运营商 QoS、其他软件抢占端口或节点临时切换而出现异常。下表总结了光速云用户在五个平台最常遇到的六类故障及一键修复路径：

| 故障症状描述 | 高概率根因定位 | 对应平台即时修复操作 | 延伸排查指南 |
|---|---|---|---|
| 导入订阅提示「无法连接服务器 / SSL 握手失败」 | 1. 面板订阅地址被重置或复制截断；2. 代理开启状态下又套了一层旧代理；3. 本地防火墙拦截 | 先关闭当前客户端代理开关，在浏览器测试面板能否直连登录并重新复制最新订阅 URL；若仍拉取失败，尝试手机 4G/5G 热点拉取一次配置 | [订阅导入失败排查](/help/subscription-failed/) |
| 订阅导入成功，但节点列表为空或缺少 VLESS 节点 | 使用了已停止维护的 Clash 原版客户端（不支持 VLESS/AnyTLS） | 卸载旧软件，换装本文推荐的最新版 Clash Verge Rev、FlClash、Stash 或在 OpenClash 切换 Meta 内核 | [客户端格式不兼容说明](/help/client-format-error/) |
| 节点能连上外网，但打开 Gemini 报错或 ChatGPT 弹地区限制 | 浏览器缓存了香港出口 IP Cookie，或全局默认选在 HK 组 | 切换到第 7 节的 Rule 分流配置，确保 Gemini 走新加坡组、OpenAI 走日本/美国组，然后清空浏览器站点 Cookie 并重启无痕窗口验证 | [光速云 AI 与流媒体专题](/brands/guangsuyun/ai-streaming/) |
| 晚间 20:00–23:00 某单个序号节点突然卡顿或 0KB/s | 个别节点（如实测记录中偶发异常的德国 01 或美国 02）处于维护或并发峰值 | 不要锁死单个编号节点，切入对应地区的 `url-test` 自动优选组（`tolerance: 50`），或临时从香港切换至新加坡/日本专线 | [节点超时与慢速诊断](/help/slow-speed-diagnosis/) |
| 刚买 69GB 轻量版不到一周，后台流量暴跌 30GB | 开启了全局模式，或 Steam 下载、百度网盘、OneDrive/iCloud 备份走了 TUN 隧道 | 确认客户端模式为 Rule 规则模式；Android 在 FlClash 绕过国内应用；桌面端把 `steamcontent.com`、网盘域名加入 `DIRECT` | [Clash 规则直连防偷跑](/clash/routing-rules/) |
| 打开浏览器提示「代理服务器拒绝连接」或 `ERR_PROXY_CONNECTION_FAILED` | 曾开过系统代理，但后台核心未启动或异常闪退，导致系统代理端口悬空 | 重新启动 Clash Verge Rev 确认状态绿灯，或进入 Windows/macOS 系统网络设置手动关闭 HTTP/SOCKS 代理开关后再重开 | [系统代理冲突清理](/help/system-proxy-conflict/) |

### 8.1 上手完成后的推荐下一步动作

完成以上多平台配置并跑通分流规则后，建议顺手完成以下三项闭环验证，确保未来一年用得省心：

1. **连续 7 天晚高峰观测记录**：如果你目前购买的是极速版月付（¥25），在每天 20:30–22:30 打开 YouTube 4K 统计面板（右键视频选择详细统计信息）观察本地带宽下的连接速度（Connection Speed）和丢包情况，第 7 天结束后再对照 [光速云套餐价格算账页](/brands/guangsuyun/plans/) 决定是否切换为半年付或年付 8 折。
2. **抽查核心实测依据**：如果某个地区节点体验明显异于预期，可随时打开 [光速云 6 份原始实测与解锁档案](/brands/guangsuyun/speedtest/) 对照长沙电信、广西移动、河北联通与珠海联通的原始截图记录，确认属于本地运营商跨网波动还是特定节点的固有属性。
3. **建立双通道热备意识**：如果你是强依赖海外 AI 编程与远程办公的开发者，在主力配置稳定后，建议再阅读 [光速云同类替代与热备方案](/brands/guangsuyun/alternatives/)，评估是否额外配置一条低门槛的异构备用链路作为工作断流保险。
