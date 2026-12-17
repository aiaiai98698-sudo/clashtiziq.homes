---
title: "OpenWrt 软路由代理插件指南：OpenClash、PassWall2、Nikki 与 HomeProxy"
h1: "OpenWrt 软路由代理插件指南：OpenClash、PassWall2、Nikki 与 HomeProxy"
breadcrumbTitle: "OpenWrt 客户端"
description: "OpenWrt 与网关平台已核对收录 5 款代理方案：OpenClash、PassWall2、Nikki、HomeProxy 与 v2rayA。深度解析 MT7981 与 x86 N100 硬件选型、firewall4 nftables 与 iptables 演进、Fake-IP 与 Redir-Host 抉择、dnsmasq/SmartDNS 防死循环、旁路由部署及全屋 IPv6 防泄露治理。"
category: "分平台客户端指南"
evidenceBadge: "收录 5 款 OpenWrt 与网关方案"
sourceNote: "通用机场代理客户端知识库 V2.0 + 34 家机场兼容台账"
schemaType: "CollectionPage"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "OpenWrt 软路由新手在 OpenClash、PassWall2、Nikki 和 HomeProxy 之间该怎么选？"
    a: "如果机场提供标准 Clash YAML 订阅且你用的是 OpenWrt 24.10 及以上新固件（支持 firewall4），可优先考察原生轻量适配新架构的 Nikki 或生态成熟的 OpenClash；若你的系统是官方 ImmortalWrt（ARM64 或 AMD64）且机场支持 sing-box 或希望使用官方极简界面，可选 HomeProxy；若习惯把多种机场节点链接（Base64）与自建单节点混用，则优先选择同时支持 Xray 与 sing-box 双核心的 PassWall2。"
  - q: "只有 16MB 闪存（Flash）和 128MB 内存的老式硬路由能直接刷 OpenClash 吗？"
    a: "极度不建议强行部署。OpenClash 与 Mihomo 核心加上完整 GeoIP/GeoSite 规则资产、Ruby 运行时与 LuCI 依赖，安装后往往超过十几 MB 闪存且运行时常驻内存极易突破 100MB，在 128MB 内存路由器上极易触发 OOM 死机断网。现代全屋透明代理建议至少选用 128MB 闪存与 512MB 及以上内存的 MT7981/MT7986 设备或 x86 软路由。"
  - q: "为什么新刷的 OpenWrt 24.10 上装了 Nikki 或 HomeProxy，照着两年前的 iptables 教程配置会报错？"
    a: "OpenWrt 从 22.03 版本起已全面弃用传统的 firewall3（iptables），改用基于 nftables 的 firewall4（fw4）防火墙架构。例如 Nikki 项目 README 明确要求 OpenWrt 不低于 24.10、Linux 内核不低于 5.13 且基于 firewall4；而依赖老旧 iptables-mod-tproxy 与 ipset 的过时教程会在现代固件上直接报错或透明代理失效。"
  - q: "路由器上安装 OpenClash、PassWall2 等插件后，为什么开启了硬件加速（Flow Offloading / HWNAT）反而不能翻墙？"
    a: "软件流加速（Software Flow Offloading）与联发科 HWNAT 等硬件加速机制的工作原理，是在已建立的连接首次握手后直接绕过 Linux 内核 Netfilter 防火墙钩子转发数据包。而透明代理插件恰恰依赖 Netfilter/nftables 的 TProxy 或 Redirect 钩子拦截并分流数据包，一旦开启全量硬件加速，流量被提前旁路就会导致分流失效或无法代理海外目标。"
  - q: "OpenWrt 全屋透明代理中，Fake-IP 模式和 Redir-Host 模式哪个更适合家庭客厅设备？"
    a: "两者各有取舍。Fake-IP 首次建连极快且能彻底根除运营商 DNS 污染，但智能电视部分国内投屏组件、PlayStation/Switch 游戏联机、企业 VPN 以及局域网 DDNS 可能因获得 198.18.0.0/16 假地址而异常，必须维护好 fake-ip-filter 跳过名单；Redir-Host 返回真实 IP 兼容性最高，但要求做好国内/海外加密 DNS 分流并发与协议嗅探，否则首包延迟略高。"
  - q: "为什么在路由器上同时开启 OpenClash、AdGuard Home 和 SmartDNS 后经常全屋断网？"
    a: "绝大多数全屋断网都源于 DNS 解析死循环（DNS Loop）或 53 端口抢占。当 dnsmasq、SmartDNS、AdGuard Home 与代理核心互相把对方设为上游 DNS 时，一条域名查询会在本地几毫秒内循环转发上千次直到耗尽端口资源与 CPU。架构上必须严格保持单向流水线，不能形成闭环。"
  - q: "家庭宽带下发了公网 IPv6 地址，为什么家里手机和电脑打开 Netflix 或 ChatGPT 依然提示地区不符或走本地直连？"
    a: "这就是典型的全屋 IPv6 流量泄露。如果路由器只接管了 IPv4 透明代理却放任设备通过 DHCPv6/RA 拿到的公网 IPv6 地址直连出网，现代操作系统会基于 Happy Eyeballs 机制优先使用 IPv6 访问支持双栈的海外网站，从而绕过代理节点并直接暴露本地宽带真实 IPv6 归属地。"
  - q: "旁路由（单臂网关）部署完成后，为什么有时会出现网页能打开但测速很慢、甚至某些大文件传一半断开的情况？"
    a: "旁路由最经典的故障是非对称路由（Asymmetric Routing）丢包。如果局域网终端默认网关指向旁路由，回程数据包却从主路由直接跳回终端，主路由或旁路由的防火墙状态跟踪（Conntrack）会因看不到完整双向握手而丢弃数据包。通常需要在旁路由 LAN 口按规范开启 IP 动态伪装（Masquerade）或关闭无效 SYN-flood 拦截来修复路径对称性。"
  - q: "PassWall2 和网上教程里的 PassWall（一代）是同一个插件吗？HomeProxy 能随便装进普通 OpenWrt 吗？"
    a: "两者均不能混同。PassWall2 与旧版 PassWall 是独立的项目与包名（luci-app-passwall2），两者内核调度与依赖包不可直接混装；而 HomeProxy 官方明确面向 ImmortalWrt 分支且聚焦 ARM64 与 AMD64 架构，不能想当然地宣传或强行刷入任意原生老旧 OpenWrt 设备。"
  - q: "v2rayA 除了能装在 Linux 上，也能用于路由器或网关环境吗？"
    a: "可以。根据本站档案核验，v2rayA 除覆盖 Linux 桌面、Windows 与 macOS 外，原资料明确将其列为适用于部分路由与网关环境的 Web 管理客户端，支持通过浏览器控制台管理 Xray/V2Ray 核心并启用透明代理，但具体路由器闪存体积、内核模块与固件包适配仍需逐机核实。"
relatedLinks:
  - label: "返回 28 款客户端全景知识库"
    href: "/clients/"
  - label: "Linux 桌面与网关代理指南"
    href: "/clients/linux/"
  - label: "多设备家庭与 Apple TV 共享方案"
    href: "/scenes/multi-device-family/"
  - label: "Clash 分流规则配置详解"
    href: "/clash/routing-rules/"
  - label: "DNS 泄露与劫持排错指南"
    href: "/help/dns-leak-hijack/"
  - label: "兼容 Clash 订阅的机场汇总"
    href: "/clash/compatible-airports/"
---

# OpenWrt 软路由代理插件指南：OpenClash、PassWall2、Nikki 与 HomeProxy

## 一、Answer-First 平台选型结论

把代理客户端从手机和笔记本电脑搬到家庭路由器（OpenWrt / ImmortalWrt）上，核心价值只有一个：**让家里所有联网终端——包括无法安装软件的智能电视、PlayStation/Switch/Xbox 游戏主机、Apple TV、IoT 智能家居以及来访亲友设备——无需任何单机设置，连上 Wi-Fi 即可按规则无感分流。**

但路由器透明代理也是六大平台中排错门槛最高、最容易因为配置不当造成「全屋集体断网」的场景。本站已为 **OpenWrt 与路由网关** 场景核对并建档 **5 款** 代表方案（OpenClash、PassWall2、Nikki、HomeProxy 与兼顾网关的 v2rayA），动手部署前请先锁定以下三条决策基线：

1. **按固件代际与核心生态选插件**：
   - 使用标准 Clash YAML 订阅且刷入了 **OpenWrt 24.10+**（内核 ≥ 5.13、firewall4） 现代固件：优先考察架构更简洁轻快的 [Nikki](/clients/nikki/)；如果使用历史积累丰富的固件或高度依赖复杂的自定义界面按钮与覆写插件，可选生态最庞大的 [OpenClash](/clients/openclash/)。
   - 使用 **ImmortalWrt**（ARM64 / AMD64） 并追求原生 `sing-box` 性能与 LuCI 官方级无缝集成：优先选择 [HomeProxy](/clients/homeproxy/)。
   - 习惯管理多条通用节点链接（VLESS / Trojan / Shadowsocks / Hysteria 2）、自建节点与 Base64 订阅，或需要在 Xray 与 sing-box 双核心间灵活分工：优先选择 [PassWall2](/clients/passwall2/)（注意区分旧版 PassWall）。
   - 若偏好在无 LuCI 的轻量化 Linux 网关/路由主机上使用现代 WebUI 点选管理节点，则可评估 [v2rayA](/clients/v2raya/)。
2. **先算硬件账与防火墙代际账，再刷机装插件**：16MB Flash / 128MB RAM 的百元硬路由跑不动现代规则库与 Mihomo/sing-box 全量并发，极易 OOM 死机；此外，**OpenWrt 22.03/23.05/24.10+ 已全面进入 `firewall4`**（nftables）时代，部署前务必核实软件包的 `fw4` 兼容性与硬件流加速（Flow Offloading / HWNAT）冲突。
3. **先验证机场是否开放标准订阅，并保留一键回滚备份**：在路由器上运行的开源插件只能读取标准订阅 URL（如 Clash YAML、`sing-box JSON` 或 Base64 节点列表）。采购前务必核对机场支持状态（参阅 [兼容 Clash 订阅机场汇总](/clash/compatible-airports/)，如 [光速云](/brands/guangsuyun/) 等明确提供标准第三方订阅的品牌），且每次调整 `/etc/config/network`、`/etc/config/dhcp` 与 `/etc/config/firewall` 前先导出备份，切勿在未留退路的主路由上盲目试错。

---

## 二、OpenWrt 与网关 5 款已收录方案全景对比表

下表严格核对自本站 `data/clients.json` 档案库，完整列出 4 款 OpenWrt 专属插件及同时面向路由/网关场景的 `v2rayA`：

| 插件/客户端名称 | 站内档案 | 适用固件与平台边界 | 底层核心 | 支持订阅格式 | 关键固件与依赖硬门槛 | 官方项目入口 |
|---|---|---|---|---|---|---|
| OpenClash | [OpenClash 档案](/clients/openclash/) | OpenWrt | Mihomo | Clash YAML / Mihomo | 依赖较丰富（Ruby/DNS/防火墙组件），对路由器 Flash 闪存与 RAM 内存开销相对较高 | [GitHub 官方仓库](https://github.com/vernesong/OpenClash) |
| PassWall2（luci-app-passwall2） | [PassWall2 档案](/clients/passwall2/) | OpenWrt | sing-box / Xray | sing-box JSON / 通用节点链接 / Base64 / 专属配置 | 多核心访问控制（ACL），注意与旧版 PassWall 安装包及依赖不可混同 | [GitHub 官方仓库](https://github.com/Openwrt-Passwall/openwrt-passwall2) |
| Nikki（luci-app-nikki） | [Nikki 档案](/clients/nikki/) | OpenWrt | Mihomo | Clash YAML / Mihomo | README 明确要求 **OpenWrt ≥ 24.10**、**Linux 内核 ≥ 5.13** 且采用 **firewall4** | [GitHub 官方仓库](https://github.com/nikkinikki-org/OpenWrt-nikki) |
| HomeProxy | [HomeProxy 档案](/clients/homeproxy/) | OpenWrt / ImmortalWrt 环境（具体固件需核实） | sing-box | sing-box JSON | 项目明确面向 **ImmortalWrt** 且标明 **ARM64 / AMD64**，不能宣传为适配全系设备 | [GitHub 官方仓库](https://github.com/immortalwrt/homeproxy) |
| v2rayA | [v2rayA 档案](/clients/v2raya/) | Linux、部分路由与网关（兼顾 Windows/macOS） | Xray / V2Ray | 通用节点链接 / Base64 / 专属配置 | 自带独立浏览器 WebUI 管理透明代理，非 LuCI 体系，按路由内核与空间适配 | [GitHub 官方仓库](https://github.com/v2rayA/v2rayA) |

---

## 三、路由器硬件与 SoC 选型硬指标：RAM / Flash 与 MT7981 vs x86 N100

很多用户买了一台标称「千兆无线路由器」的百元硬路由，刷入固件装上 OpenClash 后发现要么根本装不进插件、要么千兆宽带跑不到 150Mbps、甚至看两小时 4K 视频路由器就断网重启。原因在于：**透明代理不是简单的硬件 NAT 转发，而是高强度的用户态加密计算与规则检索任务。**

### 3.1 为什么 16MB 闪存与 128MB 内存直接出局

1. **Flash 闪存空间瓶颈**：OpenClash 依赖的 Mihomo 核心二进制文件本身约 15MB–25MB，再加上 `GeoIP`/`GeoSite` 数据库与 `luci-app-openclash`、Ruby 或 `curl` 等依赖库，总占用轻松超过 30MB–50MB。在仅 16MB SPI Flash 的老式硬路由上，不外接 U 盘扩容根本连安装包都塞不进去。
2. **RAM 内存与 OOM 死机**：路由器还要同时承担无线驱动、PPPoE 拨号、DHCP 与连接跟踪表（Conntrack）。在 128MB RAM 设备上，一旦代理核心加载较大规模域名规则树或遇到家庭终端突发数百个并发连接（比如 BT 下载或手机图库同步），内存瞬间见底触发 Linux OOM 杀手，轻则代理进程闪退、重则内核崩溃整机重启。
3. **最低安全硬件门槛建议**：哪怕只跑最精简的 Nikki 或 HomeProxy，也建议确保设备具备 **≥ 128MB 闪存**（NAND/eMMC） 与 **≥ 512MB 内存**；若希望长期开启较大规则集、连接多台终端并预留余量，**1GB 及以上 RAM** 最稳妥。

### 3.2 联发科 MT7981 / MT7986 硬路由 vs x86 软路由（N100）技术对照

| 硬件平台类型 | 典型代表芯片 | CPU 加解密与指令集特征 | 代理吞吐与并发表现 | 功耗、体积与部署定位 |
|---|---|---|---|---|
| **主流 ARM64 Wi-Fi 6 硬路由** | 联发科 MT7981（Filogic 820，双核 A53 1.3GHz）/ MT7986（Filogic 830，四核 A53 2.0GHz） | 具备 ARMv8 加密指令扩展（AES），适合日常千兆宽带下的主流代理协议；MT7981 偏入门双核，大流量 Hysteria 2（UDP/QUIC）或高并发下吃力 | 实测日常数百兆流量通常足够，MT7986 四核在并发与中重度规则下余量更大；但注意开启原生 HWNAT 硬件加速会绕过软件代理钩子 | 机身自带无线射频、功耗极低（约 5W–10W）、单机可作主路由，适合小户型极简桌面 |
| **现代 x86_64 软路由 / 迷你主机** | Intel N100（4 核 Gracemont）/ N5105 / J4125 | 原生支持完整 AES-NI 与 AVX2 指令集，单核整数计算与用户态/内核态数据包拷贝带宽极高 | 轻松跑满 1000Mbps 甚至 2.5Gbps 跨境专线吞吐，同时承载数千条规则匹配、AdGuard Home 与多 Docker 容器毫无压力 | 功耗通常 8W–18W，需搭配独立 AP 提供无线 Wi-Fi，非常适合作千兆/2.5G 主路由或零侵入旁路由 |
| **老旧 MIPS / 32 位 ARM 硬路由** | MT7621 / IPQ40xx 等历史架构 | 缺少现代加密指令集，主频低且内存普遍 128MB–256MB | 代理速率往往卡在几十 Mbps 级别，且极易触发内核高负载卡顿 | **不建议新购**，仅建议关闭代理功能当作纯有线/无线 AP 使用 |

### 3.3 致命冲突警示：硬件加速（Flow Offloading / HWNAT）必须核查

在 OpenWrt 「网络 → 防火墙」页面常见两个加速开关：**软件流分载**（Software Flow Offloading） 与 **硬件流分载**（Hardware Flow Offloading）（部分固件还自带联发科 HWNAT 或高通 NSS 加速）。

这些加速技术的本质是把已经建立的 TCP/UDP 流直接交给底层快速路径（Fast Path）甚至交换机芯片硬件转发，**彻底绕过 Linux 内核 Netfilter / `nftables` 防火墙钩子**。一旦开启硬件加速，数据包不再经过透明代理插件设置的 `TProxy` 或 `Redirect` 拦截链，直接导致海外流量全部走直连失败，或者国内已分流连接异常重置。因此：**部署全屋透明代理的 OpenWrt 节点上，务必关闭全量硬件加速，或仅在明确验证支持与插件规则兼容的特定固件版本下按插件文档配置分流豁免。**

---

## 四、防火墙代际演进：`firewall4`（nftables）vs `firewall3`（iptables）

理解防火墙底层代际差异，能帮你一眼看穿网上绝大多数 OpenWrt 教程为什么「照抄命令就报错」。

| 对比维度 | 历史 `firewall3`（fw3 / `iptables`） | 现代 `firewall4`（fw4 / `nftables`） |
|---|---|---|
| **对应 OpenWrt 版本** | OpenWrt 21.02 及更早版本（以及部分魔改老内核第三方固件） | **OpenWrt 22.03、23.05、24.10 及官方现代主线版本** |
| **规则引擎与集合实现** | 依赖分散的 `iptables`、`ip6tables` 与独立 `ipset` 工具链维护表与黑名单 | 统一使用单一 `nft` 命令与原子化内置集合（`set` / `map`），IPv4/IPv6 同表处理 |
| **规则更新与转发性能** | 规则数上千条时逐条线性刷新较慢，易在重载瞬间丢包 | 支持原子化批量提交表更新，哈希集合检索效率高，内存结构更规整 |
| **与代理插件兼容性** | 依赖 `iptables-mod-tproxy` / `iptables-mod-nat-extra` 等旧插件包；**无法运行新版 Nikki** | **Nikki** 官方 README 明确要求 OpenWrt ≥ 24.10、内核 ≥ 5.13 与 `firewall4`；**HomeProxy** 与新版 **OpenClash** / **PassWall2** 均已原生适配 `nftables` |

**实操避坑准则**：在 SSH 登录路由器后，第一件事就是执行 `cat /etc/openwrt_release` 与 `uname -r` 以及 `which fw4 nft` 确认当前固件究竟是哪一代防火墙。千万不要在跑着 `fw4`（nftables）的 OpenWrt 24.10 上硬装老教程里的 `iptables-mod-tproxy` 依赖包，也不要把必须依赖 `firewall4` 的 Nikki 强行塞进 21.02 老固件里。

### 4.1 OpenWrt 现场快速核验命令集（确认架构、闪存余量与 `fw4` 状态）

在向路由器安装任何 `.ipk` 或 `.apk` 代理插件包之前，建议先通过 SSH 连入路由器终端执行下面五条只读核验指令，确认硬件与系统代际完全符合要求：

```sh
# 1. 核对固件版本分支（OpenWrt vs ImmortalWrt）及 CPU 指令集架构
cat /etc/openwrt_release

# 2. 核对 Linux 内核版本（Nikki 要求 >= 5.13）及当前内存与闪存剩余空间
uname -r && free -h && df -h /overlay

# 3. 确认当前防火墙代际（有 fw4 与 nft 输出代表已处于 firewall4 时代）
which fw4 nft iptables

# 4. 实时查看是否已经生成代理插件挂载的 nftables 表与规则链
nft list tables

# 5. 检查本地 53 端口究竟被 dnsmasq 还是其他 DNS 组件监听
netstat -tulnp | grep ':53 '
```

重点盯住 `df -h /overlay` 这一行：如果可用空间不足 20MB，强行安装 OpenClash 与全套规则集很可能会在解压瞬间把 `/overlay` 分区写满，导致路由器配置无法保存甚至重启后配置丢失。此时应当先扩容挂载或改用体积更精简的插件与外部存储方案。

---

## 五、四款核心插件深度剖析与场景拆解

### 5.1 OpenClash：功能最全的生态巨无霸

[OpenClash](/clients/openclash/) 是目前中文 OpenWrt 社区覆盖面最广、可视化控制项最细的 Mihomo/Clash 客户端插件。它内置了强大的配置覆写引擎（支持开发者选项、自定义域名规则、策略组覆写）、内置 Clash 控制面板联动、以及极其直观的运行日志与连接监控面板。

- **优势**：几乎所有提供 Clash YAML 订阅的机场都能直接导入即用，社区针对游戏主机、流媒体、分流白名单的现成经验极其丰富。
- **短板**：体积与内存开销在四款插件中偏高，配置菜单选项极多，新手一旦乱勾「自定义上游 DNS」「绕过大陆 IP 开关」与「覆写 DNS 设置」极易把防火墙和 `dnsmasq` 链条改乱。

### 5.2 Nikki（luci-app-nikki）：面向现代 OpenWrt 24.10+ 的轻量 Mihomo 新锐

[Nikki](/clients/nikki/) 是专门针对现代 OpenWrt 架构重新打造的 Mihomo 透明代理 LuCI 插件。正如其官方仓库明确标明的：**要求 OpenWrt 不低于 24.10、Linux 内核不低于 5.13 且基于 `firewall4`**（nftables）。

- **优势**：彻底甩掉了兼容老旧 `iptables` 和繁杂脚本的历史包袱，原生结合 `nftables` 实现更干净的 TProxy / TUN 透明代理和分流规则，LuCI 界面清晰克制，维护思路现代，非常适合全新部署了官方 OpenWrt 24.10 的 x86 或 MT798x 路由器。
- **边界**：对老版本固件（如仍在跑 OpenWrt 21.02 或 23.05 的魔改固件）不承诺向下兼容，安装前务必先确认固件版本。

### 5.3 PassWall2（luci-app-passwall2）：Xray 与 sing-box 双引擎访问控制专家

[PassWall2](/clients/passwall2/) 延续了 PassWall 家族对「多协议节点管理」与「局域网终端精细访问控制（ACL）」的强项，底层支持在 **Xray** 与 **sing-box** 核心之间调度运行。

- **优势**：不像 Clash 系插件那样强依赖机场拼好的完整 YAML 策略组，PassWall2 对单节点链接（`vless://`、`trojan://`、`ss://`、`hysteria2://`）与 Base64 订阅极其友好，并且可以非常直观地在 LuCI 里指定「客厅电视强制走日本节点」「某台下载机完全不过代理直连」「某台设备只走某条备用节点」。
- **边界**：安装时切勿与早期一代 `luci-app-passwall` 混装在同一台固件上；遇到新协议（如 Hysteria 2）时请注意在设置中选用对应支持该协议的 sing-box 或新版 Xray 核心。

### 5.4 HomeProxy：ImmortalWrt + sing-box 官方级极简体验

[HomeProxy](/clients/homeproxy/) 是由 ImmortalWrt 团队维护、深度基于 **sing-box** 核心与 `firewall4` 打造的现代透明代理应用。它直接利用 `sing-box` 强大的结构化路由与现代内核 `nftables` 能力，整体代码量非常精简、运行效率极高。

- **重要兼容边界**：根据本站核验档案，HomeProxy 项目明确面向 **ImmortalWrt** 环境且重点支持 **ARM64** 与 **AMD64**（x86_64） 架构，依赖特定的固件内核与组件支持。**不要将其视为适用于所有原生 OpenWrt 老旧机器的通用安装包**，使用非 ImmortalWrt 固件前必须自行核对依赖与编译兼容性。

### 5.5 v2rayA：面向无 LuCI 依赖与轻网关的 WebUI 备选路线

除了上述四款深度绑定 OpenWrt LuCI 网页管理界面的专属插件外，本站档案中的 [v2rayA](/clients/v2raya/) 也明确在资料中覆盖了「Linux 及部分路由与网关」场景。相比 OpenClash 或 PassWall2，v2rayA 最大的特点是**自带独立前后端 Web 控制台**（默认 `2017` 端口），不依赖 OpenWrt LuCI 框架，通过浏览器即可完成订阅拉取、节点延迟测试与透明代理启停。

- **适合谁用**：如果你运行的是通用 x86 软路由发行版、自行精简裁剪过未装 LuCI 的 OpenWrt 网关，或者希望手机电脑跨平台使用一套完全一致的 Web 操作体验，v2rayA 非常顺手。
- **使用边界**：v2rayA 在路由器上运行时同样依赖对应的 Xray/V2Ray 核心二进制包、透明代理内核模块以及充足的存储空间，而且切记不要把 `2017` Web 管理口暴露在广域网 WAN 侧；如果在标准家用 OpenWrt 上已有成熟 LuCI 环境，通常还是 OpenClash、Nikki、PassWall2 与 HomeProxy 与系统原生的 `dnsmasq`/`firewall4` 联动更紧实。

---

## 六、Fake-IP vs Redir-Host 在全屋网关上的工程抉择

在桌面端或手机上选错 DNS 模式最多影响自己一台设备；而在路由器上选错模式，可能让全屋电视投屏失效、NAS 远程连接异常、或游戏机联机变红 NAT。

| 对比维度 | Fake-IP（虚假 IP 映射模式） | Redir-Host（真实 IP 嗅探模式） |
|---|---|---|
| **响应速度与首包延迟** | **极快**，域名查询本地瞬间返回 `198.18.0.0/16` 虚地址，无需等待上游远端解析即发起建连 | 略慢于 Fake-IP，必须等待本地加密上游（DoH/DoT）返回真实 IP 后终端才开始建连 |
| **DNS 污染抵抗能力** | **极强**，海外域名可完全交给落地节点侧远程解析，彻底无视本地 ISP 劫持 | 强，依赖本地并发配置的国内外加密 DNS（DoH/DoQ）分流准确度 |
| **局域网设备与游戏机兼容性** | 容易对强校验真实 IP 的设备产生副作用（如 PS5/Switch NAT 类型异常、部分网银插件、内网 DDNS、企业 VPN） | **极高**，所有局域网终端拿到的都是公网或内网真实 IP，对奇葩终端兼容性最好 |
| **路由器运维维护成本** | 必须维护一份完善的 `fake-ip-filter` 白名单（涵盖 NTP 校时、STUN 联机、国内登录认证域名） | 必须精准调校国内 DNS 与海外 DNS 上游规则，防止国内 CDN 域名被误送到海外 DNS 导致看剧卡顿 |

**家庭网络实用建议**：如果你家里有游戏主机、企业远程办公 VPN、复杂智能家居网关或追求极高兼容性，建议在插件中优先评估 **Redir-Host**（配合内置加密分流 DNS 与协议嗅探），或者在开启 **Fake-IP** 时务必开启内置完善白名单并把局域网常见游戏机、网银及 NTP 服务器地址加入 `fake-ip-filter` 跳过列表。

---

## 七、彻底杜绝 `dnsmasq`、AdGuard Home 与 SmartDNS 的 DNS 死循环

OpenWrt 新手把全家网络搞瘫痪的第一大原因，就是**同时开启了路由器自带的 `dnsmasq`、AdGuard Home、SmartDNS 以及代理核心自带 DNS 模块，却把监听端口和上游指向连成了一个闭环**。

### 7.1 死循环（DNS Loop）是怎么发生的

想象一下这样的错误配置：`dnsmasq` 把上游转发给 `127.0.0.1#5533`（AdGuard Home），AdGuard Home 又把上游指向 `127.0.0.1#6053`（SmartDNS），而 SmartDNS 为了让海外域名走代理又把某条上游指回了 `127.0.0.1#53`（即回到了 `dnsmasq` 本身）。只要路由器收到任何一次 DNS 查询，数据包就会在回环接口上无限转圈直到把端口和内存耗尽。

### 7.2 唯一健康的单向 DNS 流水线架构

无论你用多少层组件，**数据流向必须是一条有去无回的单向直线**（DAG）：

1. **最简稳妥两段式**（强烈推荐 90% 用户采用）：
   - `局域网终端` → `路由器 dnsmasq (53 端口，负责局域网主机名与 DHCP 解析)` → `代理核心内置 DNS 模块（如 Mihomo 的 7874 端口或 sing-box 的本地 DNS 入站，负责国内走阿里/腾讯 DoH、海外走代理远程加密解析）`。
   - 在 `dnsmasq` 中通过插件自动配置 `noresolv=1` 与 `server=127.0.0.1#7874`，**绝对禁止代理核心反过来再去问 `dnsmasq`**（53 端口）解析任何外部域名。代理核心配置里的 `default-nameserver`（用来解析机场节点域名与 DoH 服务器域名本身）必须直接指向纯物理 IP 的高可用国内 DNS（如 `223.5.5.5`、`119.29.29.29`）。
2. **三段式去广告组合**（如叠加 AdGuard Home）：
   - 若确实需要 AdGuard Home 过滤全家广告，最稳的顺序是：`终端 → AdGuard Home（接管 53 端口先过滤广告） → dnsmasq（高位端口如 5353，只管内网域名） / 代理核心 DNS（7874 端口，直接处理内外分流）`；或者保持 `dnsmasq (53) → AdGuard Home (3053) → 代理核心 (7874)`。无论哪种顺序，**处于链路末端的代理核心**（7874）绝对不能再把上游指回 AdGuard Home 或 dnsmasq！
3. **关闭 DNS 重绑定保护的误报**：在 `dnsmasq` 配置中，如果使用了 `Fake-IP`（返回 `198.18.0.0/16` 私有保留地址段）或解析公司内网域名，`dnsmasq` 默认开启的 `rebind_protection`（重绑定保护）可能会直接丢弃内网段解析结果。需要按插件指引为 `198.18.0.0/16` 等特定网段放行白名单，切勿无脑关闭全局重绑定防护暴露内网安全。

---

## 八、主路由 vs 旁路由（Bypass Gateway）拓扑与防断网部署

家里如果已经有运营商光猫或性能很强的硬路由负责全家 Wi-Fi，不想因为折腾软路由影响家人正常看电视，最安全的做法就是采用 **旁路由**（单臂旁路网关） 模式。

### 8.1 两种部署拓扑的核心差异

| 对比项 | 主路由模式（PPPoE 拨号 + 代理全包） | 旁路由模式（单臂旁路网关） |
|---|---|---|
| **网络拓扑位置** | 宽带光猫（改桥接）→ OpenWrt 软路由（拨号+DHCP+代理）→ 无线 AP / 交换机 | 光猫/主路由正常拨号发 Wi-Fi；OpenWrt 仅用一根网线接在主路由 LAN 口上 |
| **家庭抗风险能力** | 软路由一旦折腾挂掉或重启，全屋瞬间彻底断网 | 极高！软路由随时断电拔线，主路由把网关改回自己即可秒级恢复全家上网 |
| **分设备按需代理** | 全屋设备默认全经过软路由，排除设备需在插件里按 IP/MAC 设白名单 | 可自由控制：**主路由下发旁路由为网关则全家走代理**；也可以主路由不动，只在电脑/Apple TV 上手动把网关和 DNS 指向旁路由实现「点名加速」 |

### 8.2 旁路由必调的三项关键参数（防卡顿与防非对称路由丢包）

假设主路由内网 IP 为 `192.168.1.1`，你打算把旁路由设为同网段静态 IP `192.168.1.2`（网段内无冲突）：

1. **旁路由 LAN 口网络参数**：协议选「静态地址」，IPv4 地址填 `192.168.1.2`，子网掩码 `255.255.255.0`，**IPv4 网关填主路由 `192.168.1.1`**，自定义 DNS 先填高可用公共 IP（如 `223.5.5.5`），并在旁路由 LAN 接口下方勾选 **忽略此接口**（关闭旁路由自身的 DHCP 服务器），防止同一个局域网出现两个 DHCP 抢发 IP。
2. **解决非对称路由丢包**（Masquerade 动态伪装）：在旁路由「网络 → 防火墙」对应的 LAN 区域勾选开启 **IP 动态伪装**（Masquerade）（或在部分教程中根据是否由主路由接管而对应处理 NAT 方向），确保经旁路由转发给主路由的出站数据包源地址被统一改写，回程包必定原路返回旁路由完成完整状态跟踪，避免网页加载一半卡死。同时在防火墙常规设置里核查关闭无效的 `SYN-flood` 防御误杀，并将入站、出站、转发均保持在合理放行状态。
3. **DHCP 网关指向与一键应急退路**：在主路由的 DHCP 服务器设置中，将默认下发的「默认网关」与「首选 DNS 服务器」均改为旁路由 IP `192.168.1.2`，让终端重新获取 IP 即可生效。如果哪天需要外出或旁路由硬件维护，只需在手机或电脑上临时把手动网关与 DNS 改回 `192.168.1.1` 即可立刻绕过旁路由。

### 8.3 旁路由平滑上线与防全屋断网的三步验证法

在家用网络上部署任何网关插件，最忌讳「还没用单台电脑测试通过，就直接改主路由 DHCP 让全家手机断网」。推荐按以下三步灰度验证上线：

1. **第一步：主路由先不动，单台电脑手动指向旁路由验证**：保持主路由原有的 DHCP 网关（`192.168.1.1`）完全不变，仅在自己的一台笔记本电脑或手机上把当前 Wi-Fi 的 IP 改为手动静态配置，将「路由器/网关」与「DNS」填为旁路由 `192.168.1.2`。
2. **第二步：三项基准连通性压测**：在这台测试机上依次验证三件事——打开国内视频网站测速是否跑满物理宽带且无卡顿、打开海外常用页面与 AI 服务验证节点延迟与流媒体地区是否符合预期、测试局域网内访问 NAS 或打印机内网 IP 是否依然秒连不受干扰。如果此时出现国内外同时卡死，立刻回旁路由关闭插件服务并排查前文第七节的 `dnsmasq` 闭环与第六节的硬件加速冲突。
3. **第三步：确认无误后再切主路由或仅对客厅终端指定网关**：压测连续稳定运行半小时以上不丢包，再决定是修改主路由 DHCP 面向全屋下发旁路由网关，还是继续保持主路由 DHCP 不动、仅针对 Apple TV、游戏主机和工作电脑单独填写旁路由地址。这样做既能享受全屋无感分流，又能把家里其他成员日常上网的稳定性风险降到最低。

---

## 九、全屋 IPv6 流量防泄露（IPv6 Leak）四种治理策略

如今三大运营商宽带普遍下发了原生公网 IPv6 前缀，而这往往成为 OpenWrt 软路由透明代理最大的「隐蔽漏洞」。

### 9.1 为什么开启了代理，电脑和手机还是走了国内直连

当你的电脑或手机同时持有公网 IPv6 与内网 IPv4 地址时，如果 OpenWrt 代理插件只配置了 IPv4 的 `TProxy`/`Redirect` 拦截，却放任设备向海外双栈域名（例如 Google、YouTube、Netflix、OpenAI）发起 `AAAA` 查询并拿到海外 IPv6 地址，操作系统网络栈会依据 **Happy Eyeballs**（RFC 8305） 协议优先通过本地原生 IPv6 出口直连出去。结果轻则被运营商阻断网页打不开，重则直接把你真实的家庭宽带 IPv6 位置暴露给流媒体与 AI 风控系统！

### 9.2 四种全屋 IPv6 治理方案按场景对照

| 治理模式 | 实现原理与操作方法 | 优点 | 缺点与适用前提 |
|---|---|---|---|
| **方案一：彻底关闭 LAN 侧 IPv6 分配**（最稳最省心） | 在路由器 LAN 接口关闭 DHCPv6 服务与路由通告（RA 设为禁用），并屏蔽或丢弃终端 `AAAA` 解析结果 | **100% 根除 IPv6 泄露**，防火墙规则极其简单，所有设备强制走统一 IPv4 透明代理规则 | 失去局域网终端获取公网 IPv6 远程直连 NAS 的便利（若用 Tailscale/WireGuard 等穿透则无影响） |
| **方案二：保留国内直连 IPv6，过滤海外代理域名的 AAAA 记录** | 允许终端拿公网 IPv6 访问国内服务，但在代理核心的 DNS 模块配置策略：仅针对命中海外分流规则的域名屏蔽 `AAAA` 解析（只返 IPv4 `A` 记录） | 兼顾国内 PT/测速的原生 IPv6 需求，同时把海外流媒体与 AI 流量稳稳锁死在 IPv4 代理隧道内 | 需要准确配置核心的 DNS `ipv6: false` 策略或按规则屏蔽 `AAAA`，部分强制硬编码 IPv6 字面量的应用仍需防火墙拦截 |
| **方案三：全栈双栈 IPv6 透明代理**（TProxy6 / TUN 双栈） | 路由器开启 IPv6 NAT66 或配置前缀分发，并在 OpenClash / Nikki / PassWall2 / HomeProxy 中完整启用 IPv6 `nftables` `TProxy` 接管，同时确认机场节点支持出站 IPv6 | 真正完整的双栈代理体验，IPv6 检测站满分通过 | 防火墙规则、IPv6 前缀动态变动处理（PD 变化）与核心配置复杂度极高，且大量机场落地节点并不提供原生干净的 IPv6 出口 |
| **方案四：按设备白名单隔离 IPv6** | 主路由分配 IPv6 给特定需要公网直连的 NAS 端口，而给日常看剧办公用的无线 AP 网段禁用 IPv6 广播 | 精准隔离高风险终端与服务器 | 需要路由器支持多 VLAN 或独立接口划分 |

**实用结论**：对于绝大多数家庭路由用户而言，如果你没有必须在手机上用公网 IPv6 直连家里设备的刚需，**方案一**（在日常代理子网关闭 LAN IPv6 RA/DHCPv6 下发并核验 DNS 不泄密）或**方案二**（屏蔽代理域名的 AAAA 记录）是稳定性最高、排错成本最低的选择。配置完毕后，务必在电脑和手机上按 [DNS 泄露与劫持排错指南](/help/dns-leak-hijack/) 跑一遍双栈泄露检测。

### 9.3 游戏主机联机（PS5 / Switch）与内网 NAS 的防误伤豁免技巧

把全屋流量交给 OpenWrt 软路由后，客厅和书房里最容易受「一刀切透明代理」误伤的是两类特殊设备：**游戏主机**与 **家庭 NAS**。只要在插件内做好两项精确隔离，就能彻底避免联机报错或远程失联：

1. **游戏主机 NAT 类型与 UDP 节点要求**：PlayStation 5、Nintendo Switch 与 Xbox 在联机大厅（P2P 对战与语音组队）时极度依赖 **Full Cone**（NAT1 / Type A 或 Type B） 映射能力。如果软路由把游戏主机的全部 UDP 端口都转发进不支持 Full Cone NAT 的普通 TCP 中转节点，联机测试会立刻掉成严格受限 NAT 导致匹配不到队友。解决办法有两条：一是在 OpenClash / PassWall2 / Nikki 的访问控制列表中将游戏主机的固定局域网 IP 分配到**明确支持 UDP Full Cone 转发的专用游戏低延迟节点**（或仅代理游戏商店登录域名而让联机 UDP 直连）；二是在使用 Fake-IP 模式时，务必把 `*.playstation.net`、`*.nintendo.net`、`*.xboxlive.com` 及 STUN 服务器域名加入 `fake-ip-filter` 跳过列表，防止游戏机拿到 `198.18.0.0/16` 虚地址后握手失败。
2. **家庭 NAS 的 DDNS 上报与入站端口转发隔离**：如果你在家里搭建了群晖、威联通或飞牛私有云，并配置了动态域名解析（DDNS）用于外网访问家中存储，**绝不能让 NAS 的 DDNS 更新请求和远程穿透流量走代理出口**。一旦 NAS 向花生壳或 Cloudflare API 查询公网 IP 的请求经过了海外节点，DDNS 记录就会被错误更新成机场节点的海外出口 IP，导致你在外面再也连不上家里的路由器！规范做法是在插件的局域网设备控制（LAN IP Bypass）或域名直连列表里，把 NAS 内网静态 IP 设为**仅国内规则直连或完全绕过代理**，或者在分流规则顶部把所用 DDNS 域名及 `checkip` 探测接口明确锁定为 `DIRECT` 直连策略。

---

## 十、部署前终极检查与跨平台延伸阅读

在点击路由器「保存并应用」启动全屋代理前，请最后核对一遍五项防翻车清单：

1. 已提前从 OpenWrt「系统 → 备份与升级」下载了一份完整的配置备份包到电脑桌面；
2. 已核对当前固件属于 `firewall4`（nftables）还是老旧 `iptables`，插件与固件分支（OpenWrt vs ImmortalWrt）完全匹配；
3. 已关闭与透明代理存在冲突的硬件加速（HWNAT / Flow Offloading）；
4. 已梳理 `dnsmasq`、AdGuard Home 与代理核心的单向 DNS 链条，无回环指向；
5. 已妥善处理全屋 IPv6 策略，防止设备走原生 IPv6 绕过分流规则。

如需进一步完善路由分流语法或配合手机、桌面设备协同工作，可继续参阅以下专题：

- [Clash 分流规则配置详解](/clash/routing-rules/)：深入学习 `MRS` 二进制规则集、策略组防风控锁定与高阶分流模板。
- [多设备家庭与游戏机/电视共享方案](/scenes/multi-device-family/)：针对 PS5、Switch、Apple TV 与家人手机的拓扑分工。
- [iOS / iPadOS 客户端指南](/clients/ios/) 与 [Linux 桌面与网关指南](/clients/linux/)：搭配旁路由实现出门自动切回移动代理、回家无感走软路由的全场景闭环。
