---
title: "系统代理冲突怎么修：解决浏览器扩展与多代理软件打架"
h1: "系统代理冲突怎么修：解决浏览器扩展与多代理软件打架"
breadcrumbTitle: "系统代理冲突怎么修"
description: "详解 Windows 注册表 Internet Settings、macOS scutil --proxy 与 networksetup、SwitchyOmega/ZeroOmega 浏览器扩展覆盖、HTTP_PROXY/HTTPS_PROXY/ALL_PROXY 环境变量残留以及 7890/7897/10808 多客户端端口冲突的 lsof/netstat 精确排查与一键复位方案。"
category: "故障排查手册"
evidenceBadge: "可复现排错 SOP"
sourceNote: "clients.json (28 款) + Windows/macOS/Linux 网络排错实务"
schemaType: "TechArticle"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "为什么关掉 Clash 或 v2rayN 之后，电脑连国内网页也全部打不开了？"
    a: "这是最典型的系统代理残留症状。正常退出客户端时，程序会自动把操作系统的代理开关恢复为关闭；但如果你在任务管理器强杀进程、电脑突然断电、或者同时运行了多款代理软件互相覆盖开关，系统注册表或网络配置字典里依然留着 127.0.0.1:7897 或 127.0.0.1:7890 的指向。浏览器把所有请求发往已经停止监听的本地端口，自然立刻报错无法连接代理服务器。"
  - q: "浏览器已经装了 SwitchyOmega 或 ZeroOmega，还需要开客户端里的系统代理吗？"
    a: "不需要同时让两者互相比拼控制权，更推荐明确主次边界。日常只需开启 Clash Verge Rev、FlClash 或 Clash Party 自带的规则模式与系统代理即可；只有当你希望单独控制浏览器里的特定标签页走不同端口或测试多客户端分流时，才在 SwitchyOmega 或 ZeroOmega 中新建对应情景模式并对齐本地端口，平时使用系统代理模式即可避免双层配置打架。"
  - q: "为什么客户端显示节点延迟绿色，Chrome 却报错 ERR_PROXY_CONNECTION_FAILED？"
    a: "报错 ERR_PROXY_CONNECTION_FAILED 说明浏览器试图连接本地代理端口时被操作系统拒绝了，问题几乎一定出在本地端口错位或内核未启动。常见原因包括：SwitchyOmega 里写死的是旧版 7890 端口，而新版 Clash Verge Rev 默认监听 7897；或者客户端图形界面虽然开着，但底层的 Mihomo 核心因为配置错误或端口被占用而崩溃退出。"
  - q: "为什么浏览器能正常上外网，但命令行终端里的 git、curl、pip 或 npm 却全部超时或报连接本地端口失败？"
    a: "很多桌面软件和命令行工具读取的是环境变量 HTTP_PROXY、HTTPS_PROXY 和 ALL_PROXY，或者 Git 自身的 http.proxy 配置，而不是 Windows/macOS 的图形化系统代理设置。如果终端之前手动写入过指向 7890 或 10808 的环境变量却忘了清理，哪怕你切换到了新客户端或关闭了代理，终端依然会顽固地往旧端口发包导致报错。"
  - q: "Windows 注册表里的 Internet Settings 改完后，为什么系统更新或部分桌面应用还是连不上？"
    a: "Windows 存在两套并行的应用层代理机制：浏览器和常规桌面软件读取 WinINet（对应注册表 Internet Settings），而部分系统后台服务、微软商店及命令行组件读取 WinHTTP。如果之前运行过某些网络工具修改了 WinHTTP 配置，必须通过管理员终端运行 netsh winhttp show proxy 检查并在必要时执行 netsh winhttp reset proxy 才能彻底清零。"
  - q: "macOS 下为什么插上扩展坞网线后，代理突然失效或者 Wi-Fi 关了代理网线还在走代理？"
    a: "因为 macOS 是按网络服务接口（如 Wi-Fi、USB 10/100/1000 LAN、Thunderbolt Bridge）分别保存代理字典的。部分客户端在切换网卡时只修改了默认活跃服务的配置，或者在拔掉扩展坞时未能清理特定有线网卡的代理状态。使用 networksetup -listallnetworkservices 配合 scutil --proxy 可以逐一核查并重置每个物理接口的代理参数。"
  - q: "电脑上同时安装了游戏加速器、公司 VPN 和 Clash 客户端，端口怎么分配才不冲突？"
    a: "首先在同一时刻只保持一款代理工具接管系统代理；其次在每款长期安装的客户端中错开本地监听端口，例如把 Clash Verge Rev 保留在 7897，把 v2rayN 保留在 10808，并关闭闲置软件的开机自启与自动接管系统代理开关。切忌两款软件同时勾选系统代理或同时监听同一个混合端口。"
  - q: "用 lsof 或 netstat 查端口占用时，查不到任何监听进程该怎么继续排查？"
    a: "如果端口没有任何进程监听，说明问题不是别的软件抢占了端口，而是你当前使用的客户端核心进程没有成功启动。请立即查看客户端内置日志，常见诱因包括配置文件语法损坏、外部规则集未就绪、核心可执行文件被杀毒软件误隔离，或者核心权限不足。"
  - q: "开启 TUN 虚拟网卡模式后，为什么还建议关闭系统代理和浏览器扩展接管？"
    a: "TUN 模式工作在网络层，已经能够统一拦截全部进程与浏览器流量并按规则分流。如果同时开着系统代理或 SwitchyOmega 指向本地端口，浏览器流量会被反复拉进用户态端口处理，不仅徒增转发开销，一旦其中一环配置错误或软件异常退出，还会形成局部环路或断网死锁。"
relatedLinks:
  - label: "返回故障排查中心"
    href: "/help/"
  - label: "TUN 模式无法联网排查"
    href: "/help/tun-mode-issues/"
  - label: "DNS 泄露与劫持排查指南"
    href: "/help/dns-leak-hijack/"
  - label: "客户端格式报错与内核排查"
    href: "/help/client-format-error/"
  - label: "Clash TUN 与 Fake-IP 原理解析"
    href: "/wiki/tun-and-dns/"
  - label: "Clash Verge Rev 官方档案"
    href: "/clients/clash-verge-rev/"
  - label: "v2rayN 官方档案"
    href: "/clients/v2rayn/"
  - label: "交互式故障自诊工具"
    href: "/tools/troubleshooter/"
---

# 系统代理冲突怎么修：解决浏览器扩展与多代理软件打架

## 一、Answer-First 快速结论与排错优先级

桌面端使用代理工具时，有一类故障极具欺骗性：节点测速全绿、面板套餐流量充足、手机热点上一切正常，唯独这台电脑的浏览器提示「无法连接到代理服务器」（`ERR_PROXY_CONNECTION_FAILED`），或者更糟——**一退出 Clash、v2rayN 等客户端，不仅海外网站打不开，连国内百度、淘宝和公司网页也全部断网**；亦或是浏览器畅通无阻，终端里的 `git`、`curl`、`pip` 与开发工具却死活报超时或连接被拒。

这类症状的核心根因几乎不在于机场节点本身，而是**本地系统代理层、浏览器扩展层、终端环境变量层与本地监听端口层之间发生了控制权打架或残留未清理**。按照实际排错命中率，你应当严格遵循以下四步优先级快速定位与复位：

1. **先查端口活着没有**（进程层）：用 `lsof`（macOS/Linux）或 `netstat -ano`（Windows）核实 `7897`、`7890`、`10808` 等本地代理端口究竟有没有进程在监听，以及监听它的是不是你当前正在用的客户端。
2. **再清操作系统代理开关**（系统层）：Windows 核查注册表 `Internet Settings` 与 `WinHTTP`；macOS 运行 `scutil --proxy` 与 `networksetup` 检查是否因异常退出残留了失效代理地址。
3. **隔离浏览器扩展与安全中心**（应用层）：在 Chrome 或 Edge 中关闭 `SwitchyOmega`、`ZeroOmega` 或其他 VPN 扩展的接管模式，排查杀毒软件网页防护与公司安全代理客户端的强行覆写。
4. **清除终端与开发工具残留变量**（环境变量层）：排查 Shell 配置文件、系统环境变量以及 `git`、`npm`、`pip` 单独保存的 `HTTP_PROXY`、`HTTPS_PROXY` 和 `ALL_PROXY`。

只要把这四层控制权厘清，绝大多数「退出即断网」「端口抢占报错」「浏览器通终端不通」的疑难杂症都能在五分钟内彻底根除。

---

## 二、为什么会「软件打架」与退出后断网：代理接管全景图

很多用户误以为电脑上只有一个总开关叫「代理」。实际上，一台现代桌面电脑同时存在五套互相对独立、却又会层层覆盖的代理读取机制。任何两层指向了不同的端口，或者其中一层指向了一个已经退出的旧端口，流量就会立刻撞墙。

```text
用户发起网络请求（浏览器 / 命令行 / 桌面应用）
  │
  ├── [层 1：浏览器扩展层] Chrome / Edge 安装了 SwitchyOmega、ZeroOmega 或多款 VPN 扩展
  │     └── 优先级最高：一旦扩展选定固定情景模式，会直接无视系统代理设置
  │
  ├── [层 2：环境变量层] HTTP_PROXY / HTTPS_PROXY / ALL_PROXY / NO_PROXY
  │     └── curl、Python、Node.js、Docker CLI、部分 IDE 优先读取此层
  │
  ├── [层 3：应用独立配置层] git config、npmrc、pip.conf、IDE 内置代理设置
  │     └── 单独记录在软件配置文件中，系统代理关闭后它们依然生效
  │
  ├── [层 4：操作系统代理层]
  │     ├── Windows：WinINet（注册表 Internet Settings）+ WinHTTP（netsh winhttp）
  │     └── macOS：SCDynamicStore 按物理网卡保存的代理字典（scutil --proxy）
  │
  └── [层 5：本地端口监听核心层]
        └── 127.0.0.1:7897 (Clash Verge Rev) / 7890 (旧版 Clash) / 10808 (v2rayN)
            └── 如果此端口无进程监听，或被加速器/旧进程抢占，上层指向此处即全线断网
```

### 2.1 五种最常见冲突场景速查表

在动手敲命令之前，先对照下表把你的现象匹配到具体冲突类型，可以大幅缩短排查路径：

| 现象特征 | 最可能的冲突层级 | 典型诱因举例 | 优先跳转处理章节 |
|---|---|---|---|
| **关闭客户端后国内外网页全断** | 操作系统代理层残留 | 强制杀进程、系统重启未正常关闭客户端，导致注册表或 macOS 代理字典仍保留 `127.0.0.1` | 第三节（Windows）/ 第四节（macOS） |
| **浏览器报 `ERR_PROXY_CONNECTION_FAILED`** | 浏览器扩展层或核心崩溃 | SwitchyOmega 指向 `7890` 但当前客户端用 `7897`，或底层 Mihomo 核心未启动 | 第五节 / 第七节 |
| **开着代理却连不上，日志报端口占用** | 本地端口监听层撞车 | 同时开了 Clash Verge Rev 与旧版软件、游戏加速器或双开内核抢占同一端口 | 第七节 |
| **网页正常，终端 `git` / `curl` 报错** | 环境变量或独立配置层 | Shell 配置文件里写死了过期 `http_proxy`，或 Git 全局配置留有旧端口 | 第六节 |
| **刚关掉扩展，几秒后代理又自动开启** | 守护进程或第三方软件强占 | 某款安全卫士、企业终端安全代理或闲置代理工具的后台保活服务在循环写回注册表 | 第三节 / 第七节 |

---

## 三、Windows 注册表 `Internet Settings` 与 `WinHTTP` 深度排查与清理

在 Windows 10 和 Windows 11 系统中，常规图形化「设置 → 网络和 Internet → 代理」界面背后对应的其实是注册表 `Internet Settings` 项；除此之外，还有一套容易被忽略的 `WinHTTP` 系统服务代理层。当多个客户端反复开关系统代理或电脑异常蓝屏重启后，图形界面有时会失灵甚至出现按钮灰掉、改完自动回弹的情况，这时直接从注册表和命令行入手最干净彻底。

### 3.1 检查与复位注册表 `Internet Settings`

Windows 的当前用户级系统代理（WinINet）完整保存在如下注册表路径中：

`HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Internet Settings`

其中最关键的四个键值及其正常直连状态下的基准值如下：

| 注册表键名 | 类型 | 核心作用 | 无代理直连状态基准值 | 开启代理时的常见形态 |
|---|---|---|---|---|
| `ProxyEnable` | `REG_DWORD` | 系统代理总开关 | `0`（关闭） | `1`（开启） |
| `ProxyServer` | `REG_SZ` | 本地或远程代理服务器地址与端口 | 空字符串或不存在 | `127.0.0.1:7897` 或 `http=127.0.0.1:7897;...` |
| `ProxyOverride` | `REG_SZ` | 绕过代理的本地与局域网地址列表 | 仅保留 `<local>` 或保留客户端绕过列表 | `localhost;127.*;10.*;172.16.*;192.168.*;<local>` |
| `AutoConfigURL` | `REG_SZ` | PAC 自动配置脚本地址 | 不存在或为空 | `http://127.0.0.1:xxxx/pac` |

**PowerShell 一键核查命令**（无需管理员权限，普通 PowerShell 即可运行）：

```powershell
Get-ItemProperty -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings" |
  Select-Object ProxyEnable, ProxyServer, ProxyOverride, AutoConfigURL
```

如果你此时**已经关闭了所有代理客户端**，但命令输出中依然看到 `ProxyEnable : 1`，或者 `AutoConfigURL` 依然填着一个本地 PAC 地址，就已经实锤了代理残留。如果此时你需要立刻恢复本地直连上网，可以在 PowerShell 中执行以下复位命令：

```powershell
$regPath = "HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings"
Set-ItemProperty -Path $regPath -Name ProxyEnable -Value 0
Remove-ItemProperty -Path $regPath -Name ProxyServer -ErrorAction SilentlyContinue
Remove-ItemProperty -Path $regPath -Name AutoConfigURL -ErrorAction SilentlyContinue
```

> **提示**：通过注册表脚本把 `ProxyEnable` 设为 `0` 后，部分正在运行的浏览器或老程序不会立刻收到系统配置刷新广播。最稳妥的生效方式是随后打开一次 Windows 设置里的「网络和 Internet → 代理」页面确认开关已处于「关」，或者在「运行（Win + R）」中输入 `inetcpl.cpl`，打开「连接 → 局域网设置」，确认「为 LAN 使用代理服务器」和「使用自动配置脚本」均未勾选并点击确定，从而主动触发 WinINet 状态刷新。

### 3.2 排查被 `WinHTTP` 锁死的系统组件与局部权限

不少用户遇到过一种诡异情况：浏览器都能正常上外网或已经恢复直连，但 Windows 终端、PowerShell `Invoke-WebRequest`、某些系统服务或微软商店组件依然报代理连接失败。这通常是因为早期某款软件或管理员脚本把代理写进了系统级 `WinHTTP` 表中。

请在**以管理员身份运行的 PowerShell 或 CMD** 中依次执行检查与复位：

```powershell
# 1. 查看当前 WinHTTP 代理状态
netsh winhttp show proxy

# 2. 若输出并非 "直接访问(无代理服务器)"，则执行重置恢复直连
netsh winhttp reset proxy
```

此外，对于 Windows 企业域控环境或安装了某些终端安全管理软件的办公电脑，还要检查 `HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows\CurrentVersion\Internet Settings` 是否存在 `ProxySettingsPerUser = 0`（强制全局机器级代理策略）。如果公司 IT 策略锁定了全局代理配置，普通客户端每次尝试修改当前用户级注册表都会失败或被重置，此时应与企业 IT 沟通合规边界，切勿在办公受控设备上强行篡改安全策略。

### 3.3 UWP 应用与本地回环限制（Loopback）

在 Windows 平台，微软商店（Microsoft Store）、部分 UWP 桌面应用以及少数内置网页容器默认运行在网络隔离沙箱内，即便系统代理开启在 `127.0.0.1:7897`，它们也无法直接访问 `127.0.0.1` 回环地址，表现为浏览器正常而某些微软系或现代商店应用永远无网络。主流桌面客户端如 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/) 与 [v2rayN](/clients/v2rayn/) 通常在设置中内置了「UWP 回环豁免」工具（底层调用 `CheckNetIsolation`），遇到此类应用单独断网时，不必反复折腾系统代理，直接开启对应应用的回环豁免或切换为 TUN 模式即可。

---

## 四、macOS `scutil --proxy` 与 `networksetup` 网卡代理字典修复

与 Windows 单一用户注册表不同，macOS 的网络栈架构将代理配置存储在系统配置守护进程（`configd`）维护的动态字典中，并且**严格按照「网络服务（Network Service）」独立隔离**。这意味着你的 `Wi-Fi`、有线 `USB 10/100/1000 LAN` 扩展坞、雷雳网桥甚至手机 USB 热点共享网卡，各自拥有一套互不干涉的代理开关。

### 4.1 用 `scutil --proxy` 读懂当前全局生效状态

当你在 macOS 上怀疑代理残留、开关失灵或双客户端打架时，打开「终端（Terminal）」运行以下命令查看内核当前正在生效的代理字典：

```bash
scutil --proxy
```

重点观察输出中的以下关键字段：

```text
<dictionary> {
  ExceptionsList : <array> {
    0 : 127.0.0.1
    1 : localhost
    2 : *.local
    ...
  }
  HTTPEnable : 1
  HTTPPort : 7897
  HTTPProxy : 127.0.0.1
  HTTPSEnable : 1
  HTTPSPort : 7897
  HTTPSProxy : 127.0.0.1
  ProxyAutoConfigEnable : 0
  SOCKSEnable : 1
  SOCKSPort : 7897
  SOCKSProxy : 127.0.0.1
}
```

**判读要点**：
1. 如果你已经彻底退出了所有代理软件，却依然看到 `HTTPEnable : 1`、`HTTPSEnable : 1` 或 `SOCKSEnable : 1`，说明客户端未能正常还原网络设置，当前所有遵循系统代理的软件（Safari、Chrome、系统更新）都在把流量送往已关闭的 `127.0.0.1:7897`。
2. 如果你发现 `ProxyAutoConfigEnable : 1` 且挂着一个 `ProxyAutoConfigURLString`，往往是早期使用过的某些老牌客户端、浏览器加速插件或 PAC 工具残留的自动脚本配置，它会与现代 Clash 客户端下发的直连/代理开关产生优先级冲突。
3. 如果你看到 `HTTPPort` 写着 `7890`、`HTTPSEnable` 却写着 `7897`，或者 `SOCKSPort` 指向了 `10808`，说明电脑上至少有两款代理工具先后改写了不同的协议槽位（例如一个只管 HTTP，另一个接管了 SOCKS），必须全部清零后再统一由一个客户端接管。

### 4.2 用 `networksetup` 逐一核查并清理所有物理网卡

在系统图形界面「系统设置 → 网络」里只关闭当前活跃 Wi-Fi 的代理有时并不够，尤其当你频繁插拔显示器 Type-C 扩展坞或公司有线网口时，幽灵代理往往藏在暂未激活的网卡服务里。使用 macOS 原生命令行工具 `networksetup` 可以一次性列出并清洗全部接口：

```bash
# 第一步：列出当前系统全部网络服务名称（注意名称中的空格与大小写）
networksetup -listallnetworkservices
```

假设上一步输出包含 `Wi-Fi` 和 `AX88179A`（常见 USB 千兆网卡），你可以先检查某张网卡目前的 HTTP、HTTPS、SOCKS 与自动代理状态：

```bash
networksetup -getwebproxy "Wi-Fi"
networksetup -getsecurewebproxy "Wi-Fi"
networksetup -getsocksfirewallproxy "Wi-Fi"
networksetup -getautoproxyurl "Wi-Fi"
```

确认需要全部复位直连时，对正在使用或历史接入过的每个网络服务依次执行关闭命令（系统可能会弹出管理员密码授权框，或在命令前加 `sudo` 执行）：

```bash
# 对指定网络服务彻底关闭 Web(HTTP)、安全Web(HTTPS)、SOCKS 与 PAC 自动代理
networksetup -setwebproxystate "Wi-Fi" off
networksetup -setsecurewebproxystate "Wi-Fi" off
networksetup -setsocksfirewallproxystate "Wi-Fi" off
networksetup -setautoproxystate "Wi-Fi" off
```

如果你外接了很多网卡且不想逐一手动输入名称，也可以先查看当前网卡名称列表，再针对每张确认存在残留的接口执行上面四条关闭指令。全部关闭后，再次执行 `scutil --proxy`，应当看到 `HTTPEnable`、`HTTPSEnable`、`SOCKSEnable`、`ProxyAutoConfigEnable` 均变为 `0` 或字段消失，此时打开 Safari 访问国内网站即可立即恢复。

> **macOS 特别提醒**：在 [Clash Verge Rev](/clients/clash-verge-rev/)、[Clash Party](/clients/clash-party/)、[Surge Mac](/clients/surge-mac/) 与 [Clash Mi](/clients/clash-mi/) 等客户端的设置中，通常会有一项「系统代理绕过列表」或「接管所有网络服务」选项。如果你同时在用双网卡（例如 Wi-Fi 连内网、有线接外网，或手机热点切换），建议关闭客户端不必要的开机自动覆写逻辑，并在彻底切换客户端品牌前，先在旧软件里点击取消勾选「系统代理」，再退出旧软件。

---

## 五、Chrome / Edge 浏览器扩展（SwitchyOmega / ZeroOmega）冲突排查

在桌面排错工单中，**浏览器扩展覆盖系统代理**是引发「为什么系统代理关了还断网」「为什么改了客户端端口浏览器还是打不开」的第二大元凶。由于 Chromium 内核（Chrome、Microsoft Edge、Brave 等）把扩展程序注入的网络代理控制权放在了操作系统代理之上，只要扩展处于接管状态，你在操作系统或 Clash 里怎么切换「规则模式」「直连模式」乃至「关闭系统代理」，浏览器统统不予理会。

### 5.1 SwitchyOmega 与 ZeroOmega 的接管逻辑与经典错位

早期社区广泛使用 Proxy SwitchyOmega，而随着 Chrome 逐步强制迁移至 Manifest V3 扩展架构，不少用户改用了维护分支 **ZeroOmega**，或仍同时安装着某些单键 VPN 插件、学术文献加速插件乃至广告拦截/隐私工具扩展。它们之间最常出现三类致命打架场景：

1. **端口代际错位**（`7890` vs `7897` vs `10808`）：早年的原版 Clash for Windows 默认混合端口是 `7890`，许多老教程让用户在 SwitchyOmega 里新建一个名为 `proxy` 的情景模式，协议选 `HTTP` 或 `SOCKS5`，端口写死 `7890`。后来用户听从升级建议换成了 [Clash Verge Rev](/clients/clash-verge-rev/)（默认混合端口常为 `7897`）或 [v2rayN](/clients/v2rayn/)（默认本地监听常用 `10808` / `10809`），但浏览器扩展里依然亮着蓝色的 `proxy` 图标把流量死死往 `7890` 推，结果全浏览器直接报 `ERR_PROXY_CONNECTION_FAILED`。
2. **多扩展争夺代理 API 控制权**：Chrome 与 Edge 的 `chrome.proxy` API 同一时刻只允许一个扩展独占控制权。如果你在浏览器里同时装了 SwitchyOmega、某个免费浏览器 VPN 插件、以及某款电商比价/跨境助手扩展，你会发现在 SwitchyOmega 图标上出现一个**黄色感叹号或无法切换情景模式的锁定提示**，提示「另一个扩展程序正在控制代理设置」。
3. **直连与系统代理情景模式混用**：部分用户以为在 SwitchyOmega 里点 `[直接连接]` 就相当于让 Clash 接管，其实 `[直接连接]` 是强制浏览器完全绕过代理直连互联网；而只有选中 `[系统代理]`（灰色或系统图标），浏览器才会重新听从 Clash Verge Rev 或操作系统自身的代理设置。

### 5.2 四步彻底剥离浏览器层干扰

当你怀疑浏览器自身配置或扩展造成网络异常时，按以下四步在 1 分钟内完成剥离验证：

1. **无痕窗口快速隔离**：在 Chrome 或 Edge 中按下快捷键打开新的**无痕模式 / InPrivate 窗口**（注意默认情况下多数扩展在无痕窗口不启用，若你曾手动勾选「在无痕模式下允许」则先临时取消）。如果在无痕窗口下代理和国内访问立刻恢复正常，100% 实锤是某款浏览器扩展搞鬼。
2. **打开浏览器内置网络状态页检查实际控制者**：在 Chrome 地址栏输入 `chrome://settings/system`（Edge 为 `edge://settings/system` 或 `edge://settings/privacy`），点击「打开计算机的代理设置」。如果页面上方赫然显示「**某扩展程序正在控制此设置**」，立刻前往 `chrome://extensions/`（或 `edge://extensions/`）逐一停用所有涉及代理、VPN、加速或网盘助手的扩展。
3. **正确定位 SwitchyOmega / ZeroOmega 的使用方式**：
   - 如果你**日常只使用一款代理客户端**（如 Clash Verge Rev、FlClash 或 Karing）自带的规则分流，最稳妥的做法是**直接把 SwitchyOmega 切换为 `[系统代理]`，或者干脆停用它**，把分流规则全权交给客户端内核管理，减少一层维护心智与故障点。
   - 如果你因为调试多个本地核心（例如同时跑着 `7897` 的 Mihomo 和 `10808` 的 v2rayN）确实需要 SwitchyOmega / ZeroOmega 做分标签页或分域名切换，请务必打开客户端设置核对实际混合端口，并在扩展情景模式中**逐字对齐协议、服务器 `127.0.0.1` 与真实端口号**。
4. **排查浏览器独立安全 DNS（DoH）与 QUIC 干扰**：在排除了代理端口冲突后，如果部分海外网页依然打不开或分流错误，进入浏览器「隐私和安全 → 安全」页面检查「使用安全 DNS」。浏览器独立启用自定义 DoH 会绕过客户端的本地 DNS 拦截与 Fake-IP 映射，详细排查方法请参阅 [DNS 泄露与劫持排查指南](/help/dns-leak-hijack/)。

---

## 六、终端与系统环境变量残留（`HTTP_PROXY` / `HTTPS_PROXY` / `ALL_PROXY`）定位与清除

对于开发者、科研人员、高校学生以及经常使用终端命令行或 AI 编程工具的用户来说，**环境变量残留**是最隐蔽、最让人怀疑人生的故障源之一。现象往往非常一致：Chrome、Edge、微信全都好好的，可只要在终端里敲 `curl`、`git clone`、`pip install`、`npm install`、`cargo` 或启动 Python 脚本，瞬间报错 `Failed to connect to 127.0.0.1 port 7890`、`Connection refused` 或直接卡死超时。

### 6.1 为什么环境变量会「阴魂不散」？

许多客户端（例如旧版终端辅助工具或部分新版客户端的一键复制终端命令功能）会引导用户在终端里执行类似 `export https_proxy=http://127.0.0.1:7890` 的指令。如果是临时执行，关闭窗口就失效了；但很多人当初直接把这几行写进了 Shell 启动脚本（如 `~/.zshrc`）或 Windows 的永久「系统环境变量」里。

日后一旦你换用了默认端口为 `7897` 的客户端、卸载了旧软件、或者只是暂时关闭了代理想直连拉取国内镜像站（如清华源、阿里云源），这些写死的永久环境变量依然会在后台默默劫持所有遵循标准 POSIX 变量的命令行工具与开发框架。更棘手的是，**大小写变量（`http_proxy` 与 `HTTP_PROXY`）在不同程序中的读取优先级并不完全统一**，且 `ALL_PROXY`（常指向 `socks5://127.0.0.1:...`）如果设成了不支持的协议头（部分旧版 `pip` 或 `requests` 库不认 `socks5h://` 却缺少 `PySocks` 依赖），还会直接抛出脚本崩溃错误。

### 6.2 macOS / Linux 环境变量全面检查与清理

在终端中运行以下命令，立刻查清当前会话中生效的所有代理变量以及它们藏在哪个配置文件里：

```bash
# 1. 打印当前终端会话里所有与 proxy 相关的环境变量（忽略大小写）
env | grep -i proxy

# 2. 如果当前发现残留，临时只在当前窗口清除它们以立即验证直连或新端口
unset http_proxy https_proxy all_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY no_proxy NO_PROXY

# 3. 搜索常见的 Shell 启动配置文件，找出是谁永久写入了代理变量
grep -rnE "http_proxy|https_proxy|all_proxy|HTTP_PROXY|HTTPS_PROXY|ALL_PROXY" \
  ~/.zshrc ~/.zprofile ~/.bash_profile ~/.bashrc ~/.profile 2>/dev/null
```

找到对应的行后，用文本编辑器将其删除或注释掉，然后执行 `source ~/.zshrc`（或重启终端）。

如果你确实经常需要在终端走代理，**不要把写死的 `export` 长期留在启动文件里**，推荐改用按需开关的 Shell 函数，例如只在需要时输入 `proxy_on` 或 `proxy_off`（端口号按你当前客户端实际端口修改，以下以 `7897` 为例）：

```bash
# 建议写入 ~/.zshrc 的按需切换函数（默认不自动开启）
proxy_on() {
  export http_proxy="http://127.0.0.1:7897"
  export https_proxy="http://127.0.0.1:7897"
  export all_proxy="socks5://127.0.0.1:7897"
  export HTTP_PROXY="$http_proxy"
  export HTTPS_PROXY="$https_proxy"
  export ALL_PROXY="$all_proxy"
  export no_proxy="localhost,127.0.0.1,::1,10.0.0.0/8,172.16.0.0/12,192.168.0.0/16"
  export NO_PROXY="$no_proxy"
  echo "Terminal proxy enabled on 127.0.0.1:7897"
}

proxy_off() {
  unset http_proxy https_proxy all_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY no_proxy NO_PROXY
  echo "Terminal proxy disabled"
}
```

### 6.3 Windows 环境变量与常见开发工具独立代理清理

在 Windows PowerShell 中，使用如下命令检查当前进程、当前用户与本机系统级是否永久写入了代理环境变量：

```powershell
# 查看当前生效的环境变量
Get-ChildItem Env: | Where-Object { $_.Name -match "PROXY" }

# 分别查看“当前用户”与“系统级”永久环境变量
[Environment]::GetEnvironmentVariable("HTTP_PROXY", "User")
[Environment]::GetEnvironmentVariable("HTTPS_PROXY", "User")
[Environment]::GetEnvironmentVariable("ALL_PROXY", "User")
[Environment]::GetEnvironmentVariable("HTTP_PROXY", "Machine")
[Environment]::GetEnvironmentVariable("HTTPS_PROXY", "Machine")
```

如果上面返回了废弃端口（比如 `127.0.0.1:7890`），可以直接在 Windows 搜索栏输入「编辑账户的环境变量」或「编辑系统环境变量」，打开图形化界面把对应的 `HTTP_PROXY`、`HTTPS_PROXY`、`ALL_PROXY` 条目删除；或者在 PowerShell 中直接清空用户级变量：

```powershell
[Environment]::SetEnvironmentVariable("HTTP_PROXY", $null, "User")
[Environment]::SetEnvironmentVariable("HTTPS_PROXY", $null, "User")
[Environment]::SetEnvironmentVariable("ALL_PROXY", $null, "User")
```

除了环境变量外，四大高频开发工具还经常**单独保存一份独立配置文件**，即使系统代理和环境变量都清干净了，它们依然会报错连接旧端口，务必同步排查：

| 工具名称 | 检查命令 / 配置文件位置 | 一键清除残留代理命令 |
|---|---|---|
| **Git** | `git config --global --list \| grep -i proxy`（Windows CMD 用 `findstr`） | `git config --global --unset http.proxy` 与 `git config --global --unset https.proxy` |
| **npm / pnpm** | `npm config get proxy` 与 `npm config get https-proxy` | `npm config delete proxy` 与 `npm config delete https-proxy` |
| **Yarn** | `yarn config get proxy` 与 `yarn config get https-proxy` | `yarn config delete proxy` 与 `yarn config delete https-proxy` |
| **Conda / Pip** | 检查 `~/.condarc` 或 `%USERPROFILE%\.condarc` 中的 `proxy_servers` 块 | 删除 `.condarc` 内对应 `proxy_servers` 字段；排查 `pip config list` |

> **工程建议**：一旦你升级到了支持稳定 **L3 TUN 虚拟网卡模式**的现代客户端（如 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/) 或 [Karing](/clients/karing/)），由于 TUN 在网络层直接接管全部终端进程流量并按规则分流，你完全可以彻底清空上述所有终端环境变量与 Git/npm 独立代理配置，从此再也不用担心「忘记关变量导致国内镜像站报错」的问题。

---

## 七、多代理客户端端口撞车（`7890` / `7897` / `10808`）与后台进程查杀

端口冲突（`bind: address already in use`）通常发生在你刚装了一款新客户端、电脑里还留着以前装过的老软件，或者同时运行着网络游戏加速器、本地抓包调试器（Fiddler、Charles、Proxyman）、杀毒软件网页防护模块乃至 Docker 容器转发服务的时候。两款软件如果同时争抢 `7890`、`7897`、`10808` 或 `9090`（Clash RESTful API 控制端口），结果要么是后启动的内核核心直接崩溃退出，要么是你的浏览器把数据包送进了另一个毫无关系的软件里。

### 7.1 主流客户端默认端口分布与生态对照

不同开源客户端生态历史沿革不同，记住它们的常见默认端口分布，在排错查表时能一眼认出占用进程来源（具体数值以你自己在各软件设置页查看的当前配置为准）：

| 客户端名称（站内档案） | 所属生态与底层核心 | 常见默认本地代理端口 / 控制端口 | 官方仓库 / 商店核实入口 | 常见冲突提醒 |
|---|---|---|---|---|
| [Clash Verge Rev](/clients/clash-verge-rev/) | Mihomo | 混合端口常见 `7897`，外部控制常见 `9097` | [GitHub 官方仓库 ↗](https://github.com/clash-verge-rev/clash-verge-rev) | 与老版 Clash 软件同时安装时注意避免同时开启系统代理；若安装过服务模式，退出前确认服务状态 |
| [FlClash](/clients/flclash/) | ClashMeta（Mihomo） | 混合端口常见 `7890` | [GitHub 官方仓库 ↗](https://github.com/concord-net/FlClash) | 注意与旧版 Clash for Windows 或其他继承 `7890` 默认端口的工具撞车 |
| [Clash Party](/clients/clash-party/) | Mihomo | 混合端口常见 `7890`，支持自定义修改 | [GitHub 官方仓库 ↗](https://github.com/mihomo-party-org/clash-party) | 原名 Mihomo Party；升级或切换客户端前先彻底退出旧实例及后台核心进程 |
| [Clash Nyanpasu](/clients/clash-nyanpasu/) | 多内核 | 混合端口常见 `7890`，控制端口 `9090` | [GitHub 官方仓库 ↗](https://github.com/LibNyanpasu/clash-nyanpasu) | 多内核切换时若前一个内核异常僵死未回收端口，需用命令行查杀残留内核进程 |
| [v2rayN](/clients/v2rayn/) | sing-box / Xray / V2Ray | 本地 SOCKS 常见 `10808`，HTTP 常见 `10809` | [GitHub 官方仓库 ↗](https://github.com/2dust/v2rayN) | 若在设置里启用了兼容端口或开启了混用模式，留意勿与 Mihomo 系软件同用 |
| [Hiddify](/clients/hiddify/) | sing-box / Xray | 混合端口常见 `12334`（依版本设置） | [GitHub 官方仓库 ↗](https://github.com/hiddify/hiddify-app) | 自动接管能力强，与其他代理同时运行时极易相互抢占系统代理开关 |
| [Karing](/clients/karing/) | sing-box | 默认监听端口可在内置配置核查（如 `3066`/`3067`） | [GitHub 官方仓库 ↗](https://github.com/KaringX/karing) | 注意与同作者的 [Clash Mi](/clients/clash-mi/) 区分，不要在同一台桌面端同时开机自启 |
| [v2rayA](/clients/v2raya/) | Xray / V2Ray | Web 管理端口 `2017`，本地代理常见 `20170`–`20172` | [GitHub 官方仓库 ↗](https://github.com/v2rayA/v2rayA) | Linux/macOS 往往作为后台守护服务开机自启，易被用户遗忘导致后续端口或透明代理冲突 |

### 7.2 使用 `lsof`、`netstat` 与 `ss` 精准定位并结束占用进程

不要盲目猜测是谁占用了端口，直接让操作系统告诉你真实的进程号（PID）和可执行文件路径。

#### macOS 与 Linux 排查命令

```bash
# 1. 使用 lsof 精确查出正在监听 7890、7897、10808、9090 的进程名与 PID
lsof -nP -iTCP:7890,7897,10808,9090 -sTCP:LISTEN

# 2. 如果怀疑是 UDP 端口（如 1053 DNS 端口或 53 端口）被占用，加上 -iUDP 检查
lsof -nP -iUDP:1053,53

# 3. Linux 下也可使用现代工具 ss 一次性查看所有代理相关监听端口与程序名
sudo ss -tulpn | grep -E "7890|7897|10808|1053|9090|9097|mihomo|clash|xray|sing-box"
```

拿到冲突进程的 `PID` 后，核对进程名（例如发现是一个早就关掉界面的旧 `clash` 或 `mihomo` 僵死后台进程），先查询它的完整路径确认不是系统关键组件：

```bash
# 查看该 PID 对应的完整可执行文件路径
ps -p <PID> -o pid,ppid,user,comm,args

# 确认是多余残留代理进程后，温和终止（先用 SIGTERM，若无响应再用 -9）
kill <PID>
```

#### Windows PowerShell / CMD 排查命令

```powershell
# 1. 在 PowerShell 或 CMD 中同时检索常见代理端口占用的 PID
netstat -ano | findstr ":7890 :7897 :10808 :10809 :9090 :9097"

# 2. 根据输出最后一列的 PID，在 PowerShell 中直接查出进程名与安装路径
Get-Process -Id <替换为查到的PID> | Format-List Id, ProcessName, Path

# 3. 若使用传统 CMD，可用 tasklist 反查进程名
tasklist /FI "PID eq <替换为查到的PID>"
```

**判读与修复动作**：
1. **查出是另一个代理软件或旧版残留核心**：在任务管理器或用 `Stop-Process -Id <PID> -Force` 结束冲突进程，并在「开机启动项」中关闭闲置代理软件的自启，以后只保留一款主力客户端常驻。
2. **查出是网游加速器、抓包工具或企业安全客户端**：由于游戏加速器或抓包软件本身需要稳定监听，**不要强杀它们**，而是在你当前使用的 Clash 客户端里打开「混合端口（Mixed Port）」与「外部控制端口（External Controller）」设置，把默认的 `7897` / `7890` 改成冷门高位空闲端口（例如 `17897`、`27897`），彻底避开撞车区间。
3. **查出来没有任何进程在监听**：这同样极其有价值——说明没有软件抢端口，而是你的代理客户端核心根本没跑起来！请立刻排查客户端错误日志，或结合 [格式与内核不兼容排错手册](/help/client-format-error/) 与 [全节点超时诊断](/help/node-timeout/) 检查配置文件与安全软件拦截。
4. **Windows 特别隐形陷阱：Hyper-V 与 WSL2 保留端口区间**（Excluded Port Ranges）：有时你在 `netstat -ano` 里明明看不到任何进程占用 `7890` 或 `7897`，客户端却依然报错 `listen tcp 127.0.0.1:7897: bind: An attempt was made to access a socket in a way forbidden by its access permissions`（`WSAEACCES`）。这往往是因为 Windows 开启了 Hyper-V、WSL2 或 Docker Desktop 后，系统随机保留了一大片动态 TCP 端口段不让普通程序绑定。使用如下命令即可一眼核实：

```powershell
netsh interface ipv4 show excludedportrange protocol=tcp
```

如果 `7890` 或 `7897` 刚好落在了输出的某个 `Start Port - End Port` 区间里，**无需折腾重启 Hyper-V**，直接在客户端设置里把本地混合端口改成不在这个保留表内的高位端口（例如 `17897` 或 `28900`）即可一秒恢复。

### 7.3 为什么杀毒软件「网页防护」和游戏加速器特别容易跟代理打架？

很多用户在安装国产安全软件的「网盾 / 网页防篡改」功能、或者电脑常驻某些网游加速器、校园网认证客户端后，会发现代理软件的端口明明没冲突，浏览器却依然死活不走代理，或者刚打开几秒系统代理就被悄悄关掉。原因在于：
- **本地透明钩子劫持**（LSP / WFP 驱动）：部分加速器或安全卫士工作在 Windows 传输层过滤平台（WFP），会在网卡底层截获浏览器发起的连接，绕开 `127.0.0.1` 系统代理甚至直接覆盖路由。排错时应彻底退出（而不仅仅是最小化）加速器后台服务并重启代理客户端验证。
- **HTTPS 扫描 / SSL 代理拦截**：部分安全软件默认开启「HTTPS 网页扫描」，它会作为本地中间人向浏览器签发自签名证书并接管出站 TLS 握手，经常导致代理客户端配置与本地证书校验报错 `x509`。排错时建议先在安全软件设置中将你的代理客户端目录（如 Clash Verge Rev 或 Mihomo 核心路径）加入信任白名单，并测试关闭 HTTPS 扫描后是否恢复正常。

---

## 八、故障快速自查与长期防冲突基线清单

在完成上述排查并恢复网络畅通之后，如果依然偶发分流怪异、部分软件走直连或某条线路卡顿，请使用下方的交互式故障排查助手进一步核对症状组合：

<DecisionToolsSuite single-tool="trouble" />

为了避免未来再次陷入「浏览器打架」「退出断网」「端口互抢」的循环，建议将以下五项长期防冲突工程基线固化到日常使用习惯中：

1. **一台设备只保留一个常驻代理入口**：可以在电脑上留存两款客户端作为应急备份（比如主力用 [Clash Verge Rev](/clients/clash-verge-rev/)、备选装一个 [v2rayN](/clients/v2rayn/) 或 [Karing](/clients/karing/)），但务必关闭备用软件的开机自启与自动接管系统代理开关，并将两者的本地端口彻底错开。
2. **明确选择「纯系统代理」或「纯 TUN 模式」，不要同时双开**：日常网页办公为主可开系统代理；需要照顾终端、`git`、Docker 与全软件分流时，优先开启 TUN 模式并顺手关闭系统代理与 SwitchyOmega 的固定端口模式（相关内网与权限配置请参阅 [TUN 模式排错指南](/help/tun-mode-issues/)）。
3. **浏览器尽量保持「遵循系统代理」的干净状态**：若无分标签页切换多端端口的刚需，尽量停用多余的代理类浏览器扩展，避免 Chrome/Edge 扩展升级或后台静默接管引发黑盒故障。
4. **养成规范退出软件的习惯**：关机或重启电脑前，尽量让客户端正常响应退出信号，或者直接通过客户端托盘菜单点「退出」，给客户端留出自动还原注册表 `ProxyEnable = 0` 或 macOS `networksetup` 状态的时间；如已开启 `Fake-IP`，可配合了解 [Clash TUN 与 Fake-IP 原理](/wiki/tun-and-dns/) 避免 DNS 缓存残留。
5. **用 `curl -x` 建立最小验证反射**：以后再遇到网页打不开，不要第一时间重装软件或怀疑机场跑路，先在终端跑一遍 `curl -I -x http://127.0.0.1:7897 -m 10 https://www.gstatic.com/generate_204`（将 `7897` 换为你的实际端口）。只要终端返回 `204`，就说明机场和代理核心完全正常，100% 只需回头清理浏览器扩展或系统代理设置即可解决。
