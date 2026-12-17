---
title: "Clash Verge Rev 官方下载入口、服务模式与脚本覆写深度配置指南"
h1: "Clash Verge Rev 客户端详解：Mihomo、Clash YAML、系统代理与TUN、平台兼容与常见问题"
breadcrumbTitle: "Clash Verge Rev"
description: "核对 Clash Verge Rev 官方 GitHub 发布页、Windows/macOS/Linux SHA-256 校验、Service Mode 服务模式与 Wintun 驱动配置、JavaScript 全局扩展脚本覆写模板、机场订阅绑定实操及 Top 5 故障排查。"
category: "代理客户端档案"
evidenceBadge: "官方入口已核对"
sourceNote: "客户端知识库 V2.0（核查日：2026-12-09）"
schemaType: "SoftwareApplication"
operatingSystem: "Windows, macOS, Linux"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "Clash Verge Rev 开启系统代理是否就等于开启 TUN 模式？"
    a: "不是。系统代理仅修改操作系统的 HTTP/SOCKS5 代理环境变量，依赖应用程序主动遵循；TUN 模式则通过 Wintun 或系统虚拟网卡在网络层接管全机数据包，能代理命令行工具、游戏客户端及无视系统代理的桌面软件，两者属于不同层次的接管机制。"
  - q: "Clash Verge Rev 官方下载入口在哪里？如何防止下载到假冒安装包？"
    a: "官方唯一代码仓库与发布页为 https://github.com/clash-verge-rev/clash-verge-rev 。原版 Clash Verge 已停止更新，下载时务必核对 GitHub 组织名 clash-verge-rev，并使用发布会提供的 SHA-256 校验值核对本地文件，切勿从搜索引擎竞价广告或网盘转发包安装所谓汉化版。"
  - q: "Windows 下开启 Clash Verge Rev 的 TUN 模式为什么提示权限不足或无法启用？"
    a: "TUN 模式需要创建并接管 Wintun 虚拟网卡，普通用户权限无法直接挂载内核态网络适配器。必须先在软件设置中安装并启用 Service Mode（服务模式，注册 clash-verge-service 系统后台服务），或者以管理员身份运行客户端后再开启 TUN 开关。"
  - q: "macOS 安装 Clash Verge Rev 后提示已损坏或无法验证开发者怎么办？"
    a: "这是因为开源应用未经过 Apple 公证流程触发了 macOS Gatekeeper 隔离机制。应确认安装的是官方发布的正确芯片架构（Apple Silicon 选 aarch64，Intel 选 x64），将应用拖入应用程序文件夹后在系统设置隐私与安全性中允许仍要打开，或核实文件哈希无误后在终端移除隔离属性。"
  - q: "Clash Verge Rev 能否导入所有机场的订阅套餐？"
    a: "不能保证。订阅能否成功导入并连通取决于三个条件：机场对该套餐开放了第三方订阅接口、下发格式为兼容 Mihomo 的 Clash YAML、以及节点所采用的 VLESS、Trojan、Shadowsocks、Hysteria 2 或 AnyTLS 等协议受到当前所选内核版本支持。仅支持自研客户端的机场无法直接绑定。"
  - q: "Clash Verge Rev 的全局扩展脚本（Script）和普通 YAML 覆写有什么区别？"
    a: "YAML 合并覆写适合静态追加固定字段，容易在与机场原有规则顺序冲突时生效不如预期；JavaScript 全局扩展脚本（Merge Script）在每次切换或更新订阅时动态执行 main(config) 函数，可以按编程逻辑精确向 rules 数组头部插入规则、批量重排策略组并强制注入防泄露 DNS 参数。"
  - q: "Clash Verge Rev 内核设置里的 Mihomo 正式版和 Alpha 版如何选择？"
    a: "日常稳定办公建议保留自带的 Mihomo 正式版内核，避免实验性改动引发断流；当机场节点已经大规模部署较新协议参数（如最新版本的 AnyTLS 特性或新规则集语法）而正式版尚未合入时，再在内核管理页切换至 Mihomo Alpha 并观察日志稳定性。"
relatedLinks:
  - label: "返回 28 款代理客户端大全"
    href: "/clients/"
  - label: "Windows 客户端配置全览"
    href: "/clients/windows/"
  - label: "macOS 客户端配置全览"
    href: "/clients/macos/"
  - label: "Clash 梯子与订阅配置指南"
    href: "/clash/subscription-guide/"
  - label: "Mihomo 内核演进与架构解析"
    href: "/clash/mihomo-core/"
  - label: "TUN 模式异常排查手册"
    href: "/help/tun-mode-issues/"
  - label: "光速云深度评测（支持 Clash 订阅）"
    href: "/brands/guangsuyun/"
---

# Clash Verge Rev 客户端详解：Mihomo、Clash YAML、系统代理与TUN、平台兼容与常见问题

## 一、Answer-First 核心定位

**Clash Verge Rev** 是面向 **Windows**、**macOS** 与 **Linux** 桌面平台的主流开源网络配置与连接管理客户端，基于 Tauri 架构开发并深度集成 **Mihomo**（原 Clash Meta）代理内核。在原版 Clash 与 Clash for Windows 于 2023 年底归档停更后，Clash Verge Rev 成为桌面端承接 **Clash YAML** 规则生态的核心图形外壳。

需要明确的是，软件本身仅提供本地规则调度、端口监听与流量转发能力，**不内置任何境外服务器节点或代理流量**。用户必须配合支持第三方订阅的合法合规网络服务（如提供标准 Mihomo/Clash YAML 订阅的机场或自建节点），才能完成网络加速与分流。

---

## 二、软件核心实体参数档案

| 属性维度 | 核对记录 |
|---|---|
| 客户端名称 / ID | **Clash Verge Rev**（`clash-verge-rev`） |
| 支持操作系统 | Windows、macOS、Linux |
| 官方项目 / 发布入口 | [Clash Verge Rev GitHub 官方仓库](https://github.com/clash-verge-rev/clash-verge-rev) |
| 集成代理内核 | Mihomo（支持正式版与 Alpha 版内核切换） |
| 订阅格式支持 | Clash YAML / Mihomo |
| 典型协议覆盖 | VLESS、Trojan、Shadowsocks、Hysteria 2（新版内核含 AnyTLS 等扩展协议） |
| 获取与授权模式 | 开源免费项目（以官方仓库许可为准） |
| 核心工程特性 | Service Mode 系统服务提权、Wintun 虚拟网卡、全局扩展脚本（JS/YAML） |
| 资料核查日期 | 2026-12-09（具体版本号与校验值以官方 Releases 页面为准） |

---

## 三、官方发布验证与供应链安全核查

由于「Clash」关键字在中文搜索环境中长期存在大量仿冒诱导页面，部署 Clash Verge Rev 的第一步不是急着安装，而是完成来源与签名核验。

### 3.1 识别唯一官方仓库与历史分叉差异

早期的 `zzzgydi/clash-verge` 原版仓库已停止维护，当前持续迭代并适配最新 Mihomo 内核的项目由社区接手维护，唯一官方代码托管地址为 [clash-verge-rev/clash-verge-rev](https://github.com/clash-verge-rev/clash-verge-rev) 。凡是通过搜索引擎推广广告位、第三方下载站、私人网盘链接传播的「Clash Verge 中文官方版」「Clash Verge 绿色加速版」，均属于未核实镜像或高风险二次打包产物，极易被植入剪贴板劫持（篡改数字货币地址）、浏览器 Cookie 窃取器或静默后台代理模块。

### 3.2 按平台与 CPU 架构精准选包

前往官方 `Releases` 页面后，应依据本机操作系统和芯片指令集下载对应安装包：

1. **Windows 平台**：绝大多数台式机与笔记本选择 `Clash.Verge_x.x.x_x64-setup.exe`（或便携版 `.zip`）；搭载骁龙 X 系列芯片的 Windows on ARM 设备需选择 `arm64` 尾缀包；安装前需确认系统已配备 WebView2 运行时（Windows 11 默认内置，Windows 10 建议提前安装微软官方 Evergreen 运行时）。
2. **macOS 平台**：M1/M2/M3/M4 系列芯片的 Apple Silicon 设备务必选择 `aarch64.dmg`；老款 Intel 处理器 Mac 选择 `x64.dmg`。切勿混用架构导致通过 Rosetta 转译运行，否则会引起高并发下性能下降与内存额外占用。
3. **Linux 平台**：Ubuntu/Debian 系桌面用户优先下载 `.deb` 安装包以便配合系统服务管理；Fedora/RHEL 系选择 `.rpm`；跨发行版测试可使用 `.AppImage` 便携包。

### 3.3 下载后执行 SHA-256 哈希校验

完成下载后，将本地文件哈希与 GitHub 发布页中公布的 `.sha256` 文本或校验清单比对，确保传输过程未被劫持替换：

- **Windows（PowerShell）**：执行 `Get-FileHash .\Clash.Verge_x.x.x_x64-setup.exe -Algorithm SHA256`
- **macOS / Linux（终端）**：执行 `shasum -a 256 Clash.Verge_x.x.x_aarch64.dmg` 或 `sha256sum Clash.Verge_x.x.x_amd64.deb`

只有输出结果与官方公布字符完全一致时，才继续执行安装。

---

## 四、分步安装、权限配置与核心架构调优

Clash Verge Rev 之所以在桌面端表现稳定，关键在于它将界面进程与高权限的代理内核进行了分离。正确理解权限模型和流量接管方式，可以解决九成以上的连接异常。

### 4.1 安装 Service Mode（服务模式）与 Wintun 驱动

在 Windows 系统中，标准用户进程无法直接创建虚拟网卡或写入底层路由表。如果直接点击「TUN 模式」开关，往往会弹窗报错或开关自动弹回。规范的初始化流程如下：

1. 安装并启动 Clash Verge Rev 后，进入左侧菜单的「**设置**」（Settings）。
2. 找到「**Clash 设置**」区块中的「**服务模式**」（Service Mode），点击右侧的盾牌图标或「**安装**」（Install）按钮。
3. 在弹出的 UAC（用户账户控制）提权提示中点击「**是**」，客户端会在后台注册名为 `clash-verge-service` 的系统服务，并释放用于 TUN 虚拟网卡通信的 `wintun.dll` 驱动组件。
4. 安装成功后，服务状态指示灯会变为绿色激活状态。此后无论日常是否以管理员身份启动图形界面，底层核心都可以由系统服务安全拉起并稳定接管 TUN 网卡。

### 4.2 macOS 系统权限与网络隔离处理

在 macOS 上安装完成并将图标拖入 `Applications` 目录后，首次双击可能会遇到系统拦截提示。正确的处理方式是进入「**系统设置 -> 隐私与安全性**」，在底部安全性提示处点击「**仍要打开**」；若明确已经核对过官方 SHA-256 哈希但仍被系统拦截无法弹出按钮，可在终端确认路径无误后清除扩展隔离属性再启动。

同样地，macOS 端若要启用 TUN 模式接管终端（`curl`、`git`、`brew`、`docker`）或非浏览器应用流量，也建议在设置中安装并激活 Service Mode 后台守护服务，并按提示授权本地网络访问与虚拟网卡接口创建权限。

### 4.3 系统代理（System Proxy）与 TUN 模式协同策略

新手最容易混淆「**系统代理**」与「**TUN 模式**」的职责边界：

- **系统代理**：Clash Verge Rev 在本机启动混合监听端口（默认 `7897`），并将系统网络设置中的 HTTP/HTTPS 与 SOCKS 代理指向 `127.0.0.1:7897`。Chrome、Edge、Safari 等浏览器和遵循系统环境变量的应用会主动把请求交给代理端口。它的优点是**开销极低、无须提权、几乎不改变底层路由表**；缺点是终端命令行、游戏客户端、桌面 Electron 应用及部分 UWP 软件会绕过系统代理直接直连。
- **TUN 模式**：内核在操作系统中生成一张虚拟以太网卡（如 `Meta` 网卡），并配合默认路由接管几乎所有 TCP 与 UDP 流量。它能确保微信桌面端图片加载、Terminal 终端工具、Python/Node 包管理器以及游戏语音流量全部进入 Mihomo 规则引擎进行分流与 DNS 保护。

在日常工程实践中，若仅需浏览网页与使用支持代理设置的软件，单开「系统代理」即可；当需要全机开发工具出海或使用全局规则保护时，建议安装 Service Mode 后开启「**TUN 模式**」，并保持「系统代理」关闭或开启 `auto-route` 协同（注意检查 `tun` 配置中的 `strict-route` 与内网局域网段绕过规则，避免局域网打印机或 NAS 失联）。

### 4.4 Mihomo 内核版本管理与栈模式选择

进入「**设置 -> Clash 内核**」页面可以看到当前绑定的 Mihomo 版本。Clash Verge Rev 支持在稳定版（Mihomo Release）和预览版（Mihomo Alpha）之间切换：

- **稳定工作环境**：使用官方发行版内置的 Mihomo Release，兼容性经过充分验证。
- **前沿协议支持**：部分机场开始部署极新的协议分支（例如 AnyTLS 最新优化或新版 `sub-rules`），如果日志中出现字段解析错误，可以在内核管理页点击升级或切换到 Mihomo Alpha，完成后点击「重启内核」即可生效。
- **TUN 协议栈（Stack）设置**：推荐选择 `mixed`（TCP 走内核 `system` 栈保证吞吐，UDP 走 `gvisor` 用户态栈保证稳定性），若追求极限本地跑速且无特殊 UDP 兼容问题可测试 `system` 栈。

---

## 五、可直接复制的实战配置资产：全局扩展脚本（JavaScript）

Clash Verge Rev 提供了极其强大的「**全局扩展脚本**」（Merge Script）能力。很多机场下发的默认 Clash YAML 存在两大缺陷：一是 DNS 配置过于简陋导致潜在 DNS 泄露，二是缺乏对 AI 工具（ChatGPT、Claude、Gemini）的独立分流策略组。

在 Clash Verge Rev 左侧进入「**订阅**」（Profiles）页面，右键点击右侧面板或底部找到「**全局扩展脚本**」（Global Extension Script），点击编辑并粘贴下方这段标准 JavaScript 脚本。它会在**不修改机场原始节点列表**的前提下，动态注入低泄露并发 DNS、TLS 嗅探器（Sniffer）、优化的 `mixed` 栈 TUN 参数以及高优先级的 AI 专属分流规则：

```javascript
// Clash Verge Rev 全局扩展脚本 (Mihomo 内核适用)
// 功能：注入防泄露 DNS、开启流量嗅探、优化 TUN 参数并置顶 AI 规则
function main(config) {
  // 1. 强化 DNS 防泄露与直连解析精度
  config.dns = {
    enable: true,
    listen: "0.0.0.0:1053",
    ipv6: false,
    "enhanced-mode": "fake-ip",
    "fake-ip-range": "198.18.0.1/16",
    "fake-ip-filter": [
      "*.lan",
      "*.local",
      "localhost.ptlogin2.qq.com",
      "+.srv.nintendo.net",
      "+.stun.playstation.net",
      "xbox.*.microsoft.com",
      "time.*.com",
      "ntp.*.com"
    ],
    "default-nameserver": ["223.5.5.5", "119.29.29.29"],
    nameserver: [
      "https://dns.alidns.com/dns-query",
      "https://doh.pub/dns-query"
    ],
    "proxy-server-nameserver": [
      "https://dns.alidns.com/dns-query",
      "https://doh.pub/dns-query"
    ],
    "respect-rules": true,
    fallback: [
      "https://1.1.1.1/dns-query",
      "https://8.8.8.8/dns-query"
    ],
    "fallback-filter": {
      geoip: true,
      "geoip-code": "CN",
      ipcidr: ["240.0.0.0/4"]
    }
  };

  // 2. 开启 TLS/QUIC/HTTP 嗅探器，确保强制指定 IP 的应用也能按域名分流
  config.sniffer = {
    enable: true,
    "parse-pure-ip": true,
    "override-destination": true,
    sniff: {
      HTTP: { ports: [80, "8080-8880"], "override-destination": true },
      TLS: { ports: [443, 8443] },
      QUIC: { ports: [443, 8443] }
    },
    "skip-domain": ["Mijia Cloud", "+.push.apple.com"]
  };

  // 3. 优化 TUN 虚拟网卡参数（需提前安装并激活 Service Mode）
  config.tun = Object.assign({}, config.tun || {}, {
    enable: config.tun?.enable ?? false,
    stack: "mixed",
    "dns-hijack": ["any:53", "tcp://any:53"],
    "auto-route": true,
    "auto-redirect": true,
    "auto-detect-interface": true,
    "strict-route": true
  });

  // 4. 查找主策略组名称（通常为第一个 select 组），为其前置 AI 与微软等常用规则
  const groups = Array.isArray(config["proxy-groups"]) ? config["proxy-groups"] : [];
  const mainGroup = groups.find((g) => g.type === "select")?.name || "PROXY";

  const customRules = [
    "DOMAIN-SUFFIX,openai.com," + mainGroup,
    "DOMAIN-SUFFIX,chatgpt.com," + mainGroup,
    "DOMAIN-SUFFIX,oaistatic.com," + mainGroup,
    "DOMAIN-SUFFIX,oaiusercontent.com," + mainGroup,
    "DOMAIN-SUFFIX,anthropic.com," + mainGroup,
    "DOMAIN-SUFFIX,claude.ai," + mainGroup,
    "DOMAIN-SUFFIX,gemini.google.com," + mainGroup,
    "DOMAIN-SUFFIX,generativelanguage.googleapis.com," + mainGroup,
    "DOMAIN-SUFFIX,github.com," + mainGroup,
    "DOMAIN-SUFFIX,githubusercontent.com," + mainGroup
  ];

  config.rules = [...customRules, ...(Array.isArray(config.rules) ? config.rules : [])];
  return config;
}
```

保存后回到「订阅」列表，点击生效配置上的刷新或重新切换配置文件，进入「**日志**」（Logs）面板即可确认新规则与 DNS 配置已成功加载。更多高阶策略组拆分思路可参考 [Clash 分流规则配置指南](/clash/routing-rules/)。

---

## 六、机场订阅绑定实操与协议兼容边界

结合本站 [机场客户端兼容矩阵](/clash/compatible-airports/) 的核查记录，不同机场品牌对 Clash Verge Rev 的支持状态存在显著分层，绑定前务必按以下步骤核对，避免出现订阅导入空白或节点大面积报错。

### 6.1 实操绑定步骤

1. 登录机场用户控制台，寻找标注为 **Clash**、**Mihomo** 或 **一键导入 Clash Verge** 的订阅复制按钮（切勿复制 V2Ray/Base64 纯文本链接直接填入，否则会因为缺少 `proxies:` 结构而提示 YAML 解析失败）。
2. 在 Clash Verge Rev「订阅」页顶部的输入框粘贴完整 URL，点击「**导入**」。若当前处于无网络代理环境且机场订阅域名在本地被阻断，可在导入右侧下拉尝试使用配置好的代理更新或更换网络环境刷新。
3. 导入成功后，点击节点列表右上角的「**延迟测试**」（默认使用 `gstatic` 等测试 URL）确认底层握手连通性。

### 6.2 品牌兼容性核对参考（基于 `compatibility.json`）

- **资料明确支持**：[光速云](/brands/guangsuyun/)（提供自研客户端的同时明确支持 Clash、Shadowrocket 等第三方客户端标准 YAML 订阅导入）、[小明 Cloud](/brands/xiaoming-cloud/)（资料记录支持 Clash 第三方订阅）。
- **部分套餐或条件支持**：**暮光加速**、**快狸**（记录显示 Clash 订阅仅限一次性套餐）、**Roxi**、**SOGO云**、**可信云**，导入前须在后台确认当前所购套餐是否已解锁第三方 Clash YAML 订阅输出。
- **待核实品牌**：[星岛梦](/brands/xingdaomeng/)、[微风网络](/brands/breezenet/) 等尚未公开统一第三方客户端清单的品牌，购买后需先进入面板核实是否有 Clash 专用订阅输出以及允许同时在线的设备数限制。
- **受限或不支持第三方订阅**：**飞猫云**、**隐形人**、**灵猫网络**、**闪跃**、**全球云** 等明确以自研专属客户端登录为主、不提供通用订阅链接的品牌，无法直接导入 Clash Verge Rev 使用。

### 6.3 协议兼容性核查要点

如果导入订阅后在日志中看到 `unsupported proxy type` 或部分节点不显示，通常是机场下发了新版 **VLESS**（含 XTLS-Vision / REALITY）、**Hysteria 2** 或试点 **AnyTLS** 节点，而用户误用了老旧内核版本或第三方旧版转换服务。请确保使用 Clash Verge Rev 官方最新内置的 Mihomo 内核，并尽量直接拉取机场原生的 Mihomo 订阅链接；如需转换，务必阅读 [订阅转换安全边界与风险防范](/clash/subconverter-safety/)，切勿将带私人 Token 的订阅交给陌生的在线转换网站。

---

## 七、客户端高频故障 Top 5 排查

### 故障 1：TUN 模式开启后瞬间自动弹回关闭

- **典型原因**：未安装 Service Mode 系统服务，或者旧版本留下的 `clash-verge-service` 状态异常、Wintun 驱动被安全软件拦截。
- **修复步骤**：前往「设置 -> 服务模式」尝试先卸载（Uninstall）再重新安装（Install）服务；如果处于企业终端或严格杀软环境下，将安装目录下的服务可执行文件及 `wintun.dll` 加入信任区。详尽步骤见 [TUN 模式异常排查](/help/tun-mode-issues/)。

### 故障 2：开启系统代理后网页打不开，但客户端显示流量在走

- **典型原因**：浏览器安装了 SwitchyOmega、ZeroOmega 等代理插件并锁死在其他端口（如残留的 `7890` 端口，而 Clash Verge Rev 默认混合端口为 `7897`），或操作系统代理设置中存在残余异常条目。
- **修复步骤**：关闭第三方浏览器代理插件的覆盖接管，或将其端口统一改写为 Clash Verge Rev 当前配置的混合端口；检查是否同时开启了其他同类客户端或企业 VPN 造成端口抢占。详见 [系统代理冲突解决](/help/system-proxy-conflict/)。

### 故障 3：导入订阅提示 `YAML` 解析错误或 `cannot unmarshal`

- **典型原因**：复制了错误的格式（例如 Base64 节点列表或 sing-box JSON），或者机场下发的 YAML 中包含了非标准缩进与过时字段，亦或订阅链接返回了 HTML 防火墙拦截页。
- **修复步骤**：将订阅地址直接在浏览器或用 `curl` 试探下载，确认返回文本以 `mixed-port:` 或 `proxies:` 开头；若返回空白或 Cloudflare 验证页，参考 [订阅导入失败排查](/help/subscription-failed/) 更换网络或调整 Clash Verge Rev 的订阅拉取 User-Agent（默认一般设为 `clash-verge/v2.x` 或 `mihomo`）。

### 故障 4：连接正常但访问国内网站变慢或提示地区异常

- **典型原因**：未开启 `respect-rules` 或 `dns` 配置被机场覆盖为全部使用境外 DNS 解析国内域名，造成国内网站被解析到境外 CDN 节点，产生跨洋绕行。
- **修复步骤**：启用本文第五节提供的全局扩展脚本，强制指定国内直连域名交由阿里 DoH / 腾讯 DoH 解析，并检查分流规则中 `GEOIP,CN,DIRECT` 与 `MATCH` 兜底顺序。详见 [DNS 泄露与劫持排查](/help/dns-leak-hijack/)。

### 故障 5：开启局域网共享后手机连不上电脑代理，或本地连接端口被占用

- **典型原因**：Windows 防火墙阻拦了入站连接，或者 `7897` 混合端口与 Hyper-V 保留端口、其他本地开发服务产生冲突。
- **修复步骤**：在「设置」中开启「允许局域网连接」（Allow LAN）并在 Windows 防火墙为 `clash-verge-rev` 与 `mihomo` 放行专用网络入站权限；若端口被占用，将混合端口修改为 `17897` 等高位端口后重启核心。

---

## 八、同平台客户端横向对比

| 对比维度 | Clash Verge Rev | [v2rayN](/clients/v2rayn/) | [FlClash](/clients/flclash/) | [Clash Nyanpasu](/clients/clash-nyanpasu/) | [Hiddify](/clients/hiddify/) |
|---|---|---|---|---|---|
| 覆盖平台 | Windows / macOS / Linux | Windows / macOS / Linux | Windows / macOS / Android / Linux | Windows / macOS / Linux | Windows / macOS / Android / iOS / Linux |
| 核心架构 | Mihomo 单一深度集成 | Xray / sing-box / V2Ray 多核心调度 | 基于 ClashMeta (Mihomo) | 多内核切换与桌面配置增强 | sing-box / Xray 混合引擎 |
| 配置风格 | Clash YAML + JS 扩展脚本 | 节点列表 + 路由 JSON | Clash YAML 跨平台一致界面 | Clash YAML + 增强覆写 | 极简通用导入（JSON / 订阅） |
| 桌面端优势 | Service Mode 稳健、JS 脚本生态成熟 | 多核心自由指派、单节点测试高效 | 界面统一、安卓与桌面体验零割裂 | 内核管理自由度极高 | 开箱即用、几乎无需手动微调 |
| 适用人群 | 长期使用机场 Clash 订阅的桌面主力用户 | 自建多协议节点或偏好细粒度核心控制用户 | 兼顾 Android 手机与 PC 多端统一操作用户 | 需要极客级多内核切换与规则实验用户 | 跨五端追求简单快速连接的新手 |
