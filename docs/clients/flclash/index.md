---
title: "FlClash 官方下载入口、仓库迁移核查与跨平台配置深度指南"
h1: "FlClash 客户端详解：跨平台规则管理与Clash配置、平台兼容与常见问题"
breadcrumbTitle: "FlClash"
description: "核对 FlClash 从 chen08209 迁移至 concord-net/FlClash 的官方入口、Android 分应用代理与电池保活、Windows/macOS/Linux 桌面 TUN 设置、跨平台 YAML 覆写片段及机场订阅绑定指南。"
category: "代理客户端档案"
evidenceBadge: "官方入口已核对"
sourceNote: "客户端知识库 V2.0（核查日：2026-12-09）"
schemaType: "SoftwareApplication"
operatingSystem: "Windows, macOS, Android, Linux"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "FlClash 旧版 GitHub 下载链接 chen08209/FlClash 是否需要更新？"
    a: "需要更新核对标准。原仓库 chen08209/FlClash 访问时会跳转至新仓库 https://github.com/concord-net/FlClash 。下载新版本和查看发行签名应以迁移后的 concord-net/FlClash 官方发布页为准，不要把第三方打着旧仓库名义分发的镜像包当成官方版本。"
  - q: "FlClash 官方下载入口在哪里？支持哪些操作系统？"
    a: "官方发布页为 https://github.com/concord-net/FlClash 。软件覆盖 Windows、macOS、Android 与 Linux 四大平台（不含 iOS），安装前应根据设备芯片架构下载对应后缀的安装包并核对仓库签名与校验值。"
  - q: "FlClash 使用的是什么底层代理内核？能解析 VLESS 和 Hysteria 2 吗？"
    a: "FlClash 项目基于 ClashMeta（即 Mihomo）生态构建，使用 Clash YAML 作为配置标准。具体支持的协议集合（包括 VLESS、Trojan、Shadowsocks、Hysteria 2 等）须结合你下载的 FlClash 对应版本的官方发行说明进行核对。"
  - q: "FlClash 在 Android 手机上如何使用分应用代理（让国内软件不走梯子）？"
    a: "在 FlClash Android 客户端的工具或接入设置中打开访问控制（Access Control / 分应用代理），支持白名单和黑名单两种模式。日常推荐黑名单模式，将微信、支付宝、网银、高德地图以及本地运营商应用勾选排除在 VPN 隧道之外。"
  - q: "FlClash 在安卓后台经常被杀掉导致断连怎么办？"
    a: "这是国产定制 Android 系统的后台限制所致。必须在手机系统设置中将 FlClash 的电池策略设为无限制（不优化），开启允许自启动，并在最近任务多窗口界面为 FlClash 加锁锁定后台进程，防止系统休眠时回收 VpnService。"
  - q: "FlClash 能直接导入所有机场套餐的订阅吗？"
    a: "不能保证。需核对三项条件：机场对该套餐开放第三方订阅权限、提供标准 Clash YAML / Mihomo 格式订阅、且节点协议在当前 FlClash 内核版本支持范围之内。仅提供专属客户端登录的机场无法直接在 FlClash 导入。"
  - q: "FlClash 和 Clash Verge Rev 在电脑端有什么本质差异？"
    a: "FlClash 基于 Flutter 构建，核心卖点是 Android 手机与 Windows/macOS/Linux 桌面端 UI 与配置逻辑高度统一，还支持通过 WebDAV 同步配置；Clash Verge Rev 基于 Tauri 构建，专注于桌面端，拥有更成熟的 Service Mode 服务提权机制和 JavaScript 全局扩展脚本生态。"
relatedLinks:
  - label: "返回 28 款代理客户端大全"
    href: "/clients/"
  - label: "Android 客户端生态对比"
    href: "/clients/android/"
  - label: "Windows 客户端配置全览"
    href: "/clients/windows/"
  - label: "Clash 梯子与订阅配置指南"
    href: "/clash/subscription-guide/"
  - label: "兼容 Clash 机场品牌汇总"
    href: "/clash/compatible-airports/"
  - label: "订阅导入失败排查手册"
    href: "/help/subscription-failed/"
  - label: "光速云深度评测（支持 FlClash）"
    href: "/brands/guangsuyun/"
---

# FlClash 客户端详解：跨平台规则管理与Clash配置、平台兼容与常见问题

## 一、Answer-First 核心定位

**FlClash** 是一款基于 Flutter 框架打造、面向 **Windows**、**macOS**、**Android** 与 **Linux** 四大平台的多端统一代理客户端。项目底层基于 **ClashMeta**（Mihomo 生态），主打一套交互逻辑通吃桌面与手机移动端，同时内置规则管理、流量统计与配置覆盖功能。

在版本溯源方面，需特别留意项目的仓库迁移事实：**原仓库 `chen08209/FlClash` 在核查时已跳转至 `concord-net/FlClash`**。老教程中的旧路径仅用于识别历史文章出处，当下获取安装包和核对官方发行说明，均应以迁移后的新仓库为准。

---

## 二、软件核心实体参数档案

| 属性维度 | 核对记录 |
|---|---|
| 客户端名称 / ID | **FlClash**（`flclash`） |
| 支持操作系统 | Windows、macOS、Android、Linux |
| 官方项目 / 发布入口 | [FlClash GitHub 官方发布页](https://github.com/concord-net/FlClash)（原 `chen08209/FlClash` 跳转至此） |
| 内核与技术底座 | 基于 ClashMeta 生态（具体内核版本及特性详见官方发行说明） |
| 订阅格式支持 | Clash YAML / Mihomo |
| 典型协议覆盖 | 依版本与平台商店说明核对（基于 ClashMeta 架构，支持现代主流协议需按版本确认） |
| 获取与授权模式 | 开源免费项目（以官方仓库许可为准） |
| 核心工程特性 | 四端统一 Material 界面、Android 分应用代理、WebDAV 多端配置同步、轻量覆写 |
| 资料核查日期 | 2026-12-09（版本与签名请以官方发布页实时为准） |

---

## 三、官方发布验证与仓库迁移安全核查

### 3.1 辨别仓库跳转与防范钓鱼分发站

当开源项目发生仓库所有权或组织名变更（从 `chen08209/FlClash` 跳转至 [concord-net/FlClash](https://github.com/concord-net/FlClash) ）时，网络上往往会出现一批利用信息差搭建的「中文镜像下载站」或带有诱导推广链接的网盘打包站。

安全获取 FlClash 必须遵守三条铁律：
1. 直接访问 `github.com/concord-net/FlClash/releases`，检查发布标签和最近提交记录，确认文件直接托管在官方 Releases 附件列表。
2. 切勿下载来源不明的「魔改增强版」「去广告版」APK 或压缩包，开源原版自身完全免费且无内置广告。
3. 下载桌面安装程序后，对比官方发布的 SHA-256 哈希值；Android 端安装更新时，若系统提示「签名冲突」，切勿直接覆盖或忽略风险提示，务必核实当前包体是否来自同一合法开发者签名。

### 3.2 各平台安装包命名与架构核对

- **Android 手机/平板**：绝大多数 2018 年后发布的安卓手机应下载 `FlClash-x.x.x-android-arm64-v8a.apk`（体积更小且原生 64 位执行效率最高）；极少数老旧 32 位安卓设备才选 `armeabi-v7a`；如不确定处理器指令集，可选用包含多架构的 `universal`（通用包）或使用官方提供的架构包。
- **Windows**：桌面 PC 下载 `windows-amd64-setup.exe`（安装版）或对应架构压缩包；ARM 笔记本选择 `windows-arm64`。
- **macOS**：Apple Silicon（M 系列芯片）选择 `macos-arm64.dmg`；Intel 芯片选择 `macos-amd64.dmg`。
- **Linux**：按发行版选择 `.deb`、`.rpm` 或压缩归档包，注意内核与桌面托盘库（`libayatana-appindicator3` 等）依赖。

---

## 四、分步安装、权限配置与跨平台调优

FlClash 最大的工程特点是桌面端与 Android 移动端共享一套概念体系，但在操作系统网络接管权限上各有关键动作需要手工配合。

### 4.1 Android 端：VpnService 授权、分应用代理与后台保活

Android 系统不允许普通应用直接接管底层网卡，必须通过系统提供的 `VpnService` API 建立本地虚拟隧道：

1. **首次授权 VPN 连接**：导入订阅后点击主界面的启动圆形按钮，系统会弹出「网络连接请求」，必须点击「确定」授予 VPN 权限（注意：Android 在同一时间只允许一个 VPN 类应用处于活跃状态，开启 FlClash 前需关闭手机内置加密 VPN 或其他同类软件）。
2. **配置分应用代理（Per-App Proxy）**：这是移动端省电与保障国内日常 App 不掉线的关键。进入 FlClash「**工具 -> 访问控制**」（Access Control）：
   - 开启「应用访问控制」开关，并推荐选用「**黑名单模式**」（Exclude / 排除列表）：将国内银行 App（工行、招行、建行等）、支付宝、微信、高德/百度地图、滴滴出行、抖音、美团以及本地系统下载器勾选进黑名单，使其流量完全绕过 FlClash 隧道直连。
   - 若仅使用少数几个海外应用（如只用 ChatGPT、X 或 YouTube），可切换为「**白名单模式**」（Include），只勾选需要加速的 App，实现极低的电量与后台开销。
   - 勾选「**绕过局域网**」与「**允许局域网访问**」（视需要）以及隐藏系统底层不可代理的进程，避免系统更新推送或投屏（DLNA/AirPlay）失效。
3. **国产系统后台防杀与电池策略**：在小米 HyperOS、华为 HarmonyOS、OPPO ColorOS、vivo OriginOS 等系统中，进入「设置 -> 应用管理 -> FlClash -> 耗电管理/省电策略」，修改为「**无限制**」或关闭后台冻结，同时开启「**自启动**」并在后台多任务卡片下拉加锁。

### 4.2 Windows / macOS / Linux 桌面端：系统代理与 TUN 提权

在电脑端安装并启动 FlClash 后，核心开关位于主界面「仪表盘」与「工具」栏：

- **常规办公（系统代理模式）**：直接打开「系统代理」开关即可，FlClash 默认在本地监听混合端口并修改系统网络代理配置，无需管理员权限。
- **全机接管（TUN 虚拟网卡模式）**：在 Windows 下如需接管终端（Git、npm、WSL、Docker）或游戏客户端，进入「工具 -> 网络设置」开启 **TUN 模式**。若提示权限不足，右键 FlClash 快捷方式选择「以管理员身份运行」（或在客户端内配合开启系统提权设置）。在 macOS 上开启 TUN 模式时，需在弹出授权窗口时输入本机开机密码，以创建 `utun` 虚拟网络接口。
- **WebDAV 多端配置同步**：如果你同时在 Windows 电脑和 Android 手机上使用 FlClash，可在「工具 -> 备份与恢复」中绑定支持 WebDAV 的网盘服务（如坚果云等），将本地调整好的覆写规则与偏好设置加密同步至各终端，避免每次重装或换机重新配置。

---

## 五、可直接复制的实战配置资产：跨平台轻量 YAML 覆写片段

针对 FlClash 横跨手机与桌面端的特性，配置的重点在于**保留机场原有策略组的同时，补齐 DNS 防泄露与低开销分流规则**，避免因规则过于庞大导致手机端内存波动和耗电增加。

在 FlClash「**配置**」（Profiles）列表中，点击当前订阅右侧菜单或进入「**脚本/覆写（Override）**」配置区，可参考以下标准 ClashMeta/Mihomo YAML 覆写模板（通过覆写合并基础网络字段与追加高优先级规则）：

```yaml
# FlClash 跨平台兼容覆写配置模板 (基于 ClashMeta / Mihomo)
# 适用场景：Android 移动端低功耗防泄露 + 桌面端 TUN 协同

mixed-port: 7890
allow-lan: false
mode: rule
log-level: warning
ipv6: false
unified-delay: true
tcp-concurrent: true

# 嗅探配置：解决仅传 IP 导致的漏分流问题
sniffer:
  enable: true
  parse-pure-ip: true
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

# 移动端与桌面端通用的精简 DNS 配置
dns:
  enable: true
  ipv6: false
  enhanced-mode: fake-ip
  fake-ip-range: 198.18.0.1/16
  fake-ip-filter:
    - "*.lan"
    - "*.local"
    - "+.ntp.org"
    - "time.*.com"
    - "localhost.ptlogin2.qq.com"
    - "+.stun.playstation.net"
  default-nameserver:
    - 223.5.5.5
    - 119.29.29.29
  nameserver:
    - https://dns.alidns.com/dns-query
    - https://doh.pub/dns-query
  proxy-server-nameserver:
    - https://dns.alidns.com/dns-query
    - https://doh.pub/dns-query
  respect-rules: true
  fallback:
    - https://1.1.1.1/dns-query
    - https://8.8.8.8/dns-query
  fallback-filter:
    geoip: true
    geoip-code: CN

# 轻量化 TUN 配置（Android 与桌面端通用）
tun:
  stack: mixed
  dns-hijack:
    - any:53
  auto-route: true
  auto-detect-interface: true

# 常用前置直连与代理补充规则（与机场主策略组名联动，假设主组名为 PROXY，请按实际订阅调整）
prepend-rules:
  - DOMAIN-SUFFIX,openai.com,PROXY
  - DOMAIN-SUFFIX,chatgpt.com,PROXY
  - DOMAIN-SUFFIX,anthropic.com,PROXY
  - DOMAIN-SUFFIX,claude.ai,PROXY
  - DOMAIN-SUFFIX,gemini.google.com,PROXY
  - DOMAIN-SUFFIX,apple.com,DIRECT
  - DOMAIN-SUFFIX,icloud.com,DIRECT
```

> **使用提示**：不同机场订阅的主手动选择策略组名称可能是 `PROXY`、`节点选择` 或机场品牌中文名，在套用 `prepend-rules` 前，请先在 FlClash 的「代理」（Proxies）页面查看第一个主策略组的准确名称并做对应替换。

---

## 六、机场订阅绑定实操与协议兼容边界

结合本站 [兼容机场矩阵](/clash/compatible-airports/)，在 FlClash 中绑定机场订阅时应区分支持等级与协议细节。

### 6.1 标准导入流程

1. 进入机场后台获取 **Clash YAML / Mihomo** 专属订阅链接。
2. 打开 FlClash，切换至「**配置**」（Profiles）标签页，点击右下角「`+`」号，选择「**URL 导入**」。
3. 粘贴订阅地址并设置自动更新间隔（建议 1440 分钟即每 24 小时同步一次，避免过于频繁请求触发机场 Cloudflare 限流）。
4. 选中导入的配置卡片使其激活，回到「仪表盘」点击启动开关，随后在「代理」页完成测速和节点选择。

### 6.2 机场品牌支持度实核参考（基于 `compatibility.json`）

- **资料明确支持**：[光速云](/brands/guangsuyun/)（明确支持 Clash、Shadowrocket 等第三方客户端订阅，与 FlClash 适配顺畅）、[小明 Cloud](/brands/xiaoming-cloud/)（资料记录支持 Clash 第三方订阅）。
- **部分套餐支持**：**暮光加速**、**快狸**（仅一次性订阅提供 Clash 配置，常规周期套餐需确认专属端限制）、**Roxi**、**SOGO云**、**可信云**，绑定前需在各自控制台核实当前套餐是否开启通用 YAML 下发。
- **待核实品牌**：[星岛梦](/brands/xingdaomeng/)、[微风网络](/brands/breezenet/) 等暂未明确第三方软件清单的机场，建议在控制台生成订阅后先检查拉取到的 YAML 是否包含完整 `proxies` 与 `proxy-groups` 字段，再确认是否满足节点多端在线规则。
- **受限品牌**：**飞猫云**、**隐形人**、**灵猫网络**、**闪跃**、**全球云** 等仅靠自研客户端登录并明确不提供外部订阅链接的商家，无法绑定至 FlClash。

### 6.3 新协议兼容与发行说明核对

虽然 FlClash 基于 ClashMeta 生态，但客户端集成的内核编译时间戳决定了新协议支持边界。如果机场节点采用了较新的 **VLESS**（REALITY/Vision）、**Hysteria 2** 或试验性 **AnyTLS** 协议，当发现部分节点在 FlClash 列表缺失或连接报错 `unknown protocol` 时，应前往 [concord-net/FlClash 发布页](https://github.com/concord-net/FlClash) 核对最新发行说明确认内核版本是否已合入对应解析器。

---

## 七、客户端高频故障 Top 5 排查

### 故障 1：Android 端连接成功但部分银行、外卖软件无法联网或定位漂移

- **典型原因**：未配置分应用代理（访问控制），导致国内风控敏感应用或本地 LBS 服务也进入了境外节点或受 `fake-ip` 影响。
- **修复步骤**：前往「工具 -> 访问控制」，启用黑名单模式，将国内高频应用、银行与地图软件全部勾选排除在代理隧道外，重启 VPN 开关即可恢复。

### 故障 2：从旧教程链接下载后提示订阅导入错误或闪退

- **典型原因**：在搜索时误入了过时镜像或安装了停留在早期旧版本的历史安装包，缺少对新机场下发的 Mihomo 新字段解析能力。
- **修复步骤**：彻底卸载非官方渠道安装包，通过迁移后的官方仓库 `concord-net/FlClash` 重新获取匹配本机 CPU 架构的最新版，重新导入订阅。

### 故障 3：Windows 端开启 TUN 后无网或无法连接公司内网

- **典型原因**：没有以管理员权限启动程序导致虚拟网卡未成功拉起，或本地路由与企业内网网段、其他 VPN 产生冲突。
- **修复步骤**：退出 FlClash 后右键选择「以管理员身份运行」；在配置中检查 `skip-domain` 与局域网 CIDR（如 `10.0.0.0/8`、`172.16.0.0/12`、`192.168.0.0/16`）是否在直连规则内。详见 [TUN 模式异常排查](/help/tun-mode-issues/)。

### 故障 4：Android 锁屏几分钟后断流，必须解锁重新打开 App 才恢复

- **典型原因**：手机系统电池优化与睡眠省电策略强制挂起或杀死了 FlClash 后台服务。
- **修复步骤**：在系统设置中放开「允许后台高耗电」「自启动」与「关联启动」，将 FlClash 设为电池「无限制」，并在多任务视图中锁定应用卡片。

### 故障 5：导入订阅提示超时、格式错误或节点延迟全部显示 `-1` / 超时

- **典型原因**：手机或电脑本地系统时间偏差过大（超过 90 秒会导致 TLS 握手直接失败），或机场订阅域名在当前本地网络环境下遭劫持/阻断。
- **修复步骤**：先打开系统「自动确定日期和时间」校准时钟；其次尝试切换 Wi-Fi 与手机蜂窝网络再次刷新订阅。详见 [订阅导入失败排查](/help/subscription-failed/) 与 [节点超时排查](/help/node-timeout/)。

---

## 八、同平台客户端横向对比

| 对比维度 | FlClash | [Clash Verge Rev](/clients/clash-verge-rev/) | [v2rayNG](/clients/v2rayng/) | [Clash Meta for Android](/clients/clash-meta-for-android/) | [Karing](/clients/karing/) |
|---|---|---|---|---|---|
| 覆盖平台 | Windows / macOS / Android / Linux | Windows / macOS / Linux | 仅 Android | 仅 Android | Windows / macOS / Android / iOS / Linux |
| 核心底座 | ClashMeta 生态 | Mihomo | Xray / V2Ray | Clash Meta | sing-box |
| 跨端一致性 | 极高（Flutter 四端同套 UI 与 WebDAV 同步） | 仅桌面三端，无移动端 | 仅安卓端（需与桌面 v2rayN 分开配置） | 仅安卓端，已长期趋于轻量维护 | 极高（五端全覆盖含 iOS） |
| 配置上手门槛 | 低至中等（兼容机场 Clash YAML，支持简易覆写） | 中等（具备完整桌面服务模式与 JS 脚本体系） | 低（粘贴 Base64 链接即可，缺少 Clash 复杂策略组） | 中等（偏原生 Clash 操作界面，偏向进阶安卓用户） | 中等（支持将 Clash 规则转换为 sing-box 管线） |
| 适用人群 | 希望桌面与安卓手机操作习惯完全一致的用户 | 深度电脑用户与脚本覆写玩家 | 追求安卓极简稳定与 Xray 原生协议用户 | 习惯经典 CMFA 交互的安卓用户 | 需要同时兼顾 iOS 与全平台的用户 |
