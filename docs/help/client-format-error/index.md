---
title: "客户端提示 YAML / JSON 订阅格式不兼容或节点列表为空怎么办"
h1: "客户端提示 YAML / JSON 订阅格式不兼容或节点列表为空怎么办"
breadcrumbTitle: "客户端订阅格式报错或节点为空"
description: "系统拆解 Clash YAML、Mihomo 扩展字段、sing-box JSON 与 V2Ray Base64 SIP002/URI 四大订阅格式的底层差异，解析旧版 Clash 为何会静默丢弃 VLESS、Hysteria 2 与 AnyTLS 节点或在 short-id、YAML 缩进处报错，并给出基于多格式原生客户端的安全对齐方案，拒绝高危公网转换站。"
category: "故障排查手册"
evidenceBadge: "可复现排错 SOP"
sourceNote: "clients.json (28 款) + protocols.json + 订阅协议规范"
schemaType: "TechArticle"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "为什么同一条机场订阅链接，在手机小火箭上能看到 40 个节点，导入桌面旧版 Clash 后却变成空白或只剩几个？"
    a: "最常见的原因是机场已经把主力节点升级为 VLESS REALITY、Hysteria 2 或 AnyTLS 等现代协议，但你桌面上安装的依然是已归档停更的原版 Clash 内核（如早年 Clash for Windows 或 ClashX）。旧版内核和老版本订阅转换模板无法识别新协议字段，在解析或转换过程中会把不认识的节点整段静默丢弃，或直接报错退出。"
  - q: "客户端报错 YAML parse error 或 mapping values are not allowed in this context，具体指哪类错误？"
    a: "这通常是订阅接口返回的内容根本不是合法的 YAML 配置文件，或者在本地覆写脚本里写坏了缩进。常见情景包括：机场订阅域名被拦截返回了一段 HTML 报错页面或防火墙拦截页、自定义 YAML 覆写误用了 Tab 制表符而非空格缩进、或者节点名称与密码里包含冒号、井号、星号等特殊符号却没有加引号包裹。"
  - q: "看到日志提示 unknown proxy type vless 或 unknown field short-id，应该修改配置文件还是换软件？"
    a: "应当升级或更换客户端与内核，切勿手工删改配置文件去迎合老内核。short-id 与 reality-opts 是 VLESS REALITY 协议的核心鉴权字段，hysteria2 与 anytls 同样只受现代 Mihomo、sing-box 或 Xray 内核支持。迁移至 Clash Verge Rev、FlClash、Clash Party 或 Karing 等活跃开源客户端即可原生识别。"
  - q: "机场面板只提供 V2Ray Base64 通用订阅，可以不通过网页在线订阅转换站直接导入客户端吗？"
    a: "完全可以，而且强烈建议不要把带有个人 token 的明文订阅链接粘贴进陌生第三方公网转换网站。你可以直接选用原生支持解析 Base64 / 通用节点 URI 的跨平台客户端，例如桌面端的 v2rayN、支持 Clash 与 sing-box 双格式且生态兼容极广的 Karing，或者苹果端 Shadowrocket；确需生成 Clash YAML 时，也应在个人电脑本机 127.0.0.1 启动 Docker 容器离线转换。"
  - q: "为什么把 Clash YAML 订阅链接导入 sing-box 官方客户端（SFA / SFI / SFM）或 Hiddify 会提示 JSON 解析错误？"
    a: "因为原生 sing-box 核心只读取结构化的 sing-box JSON 配置文件，而无法像 Mihomo 那样直接吞下带有 proxy-groups 和 rules 的 Clash YAML 文件。部分多格式外壳客户端（如 Karing）内置了规则转换器可以兼容 Clash YAML，但官方的 SFA/SFI/SFM 或早期版本 Hiddify 要求面板明确下发 sing-box JSON 格式或使用支持多格式的客户端。"
  - q: "拉取订阅时出现节点列表为空，除了格式不兼容之外还有哪些高发诱因？"
    a: "第一类是套餐本身已到期或剩余流量归零，部分面板在账户受限时下发的 YAML 会把节点数组清空并只留一条提示信息节点；第二类是机场面板开启了 User-Agent 客户端识别，如果请求头被当作普通浏览器打开，后端可能下发纯 Base64 文本甚至直接返回空白；第三类是本地启用了全局过滤正则（如错误的 exclude-filter），把全部节点名称匹配剔除了。"
  - q: "如何在不污染原订阅的前提下快速验证订阅返回内容到底是 YAML、JSON、Base64 还是 HTML 报错页？"
    a: "可以在本地终端使用带指定 User-Agent 的 curl 命令抓取响应前几行（切勿把带真实 token 的完整链接或响应截图发给他人）：如果开头是 proxies: 或 port:，属于 Clash YAML；如果开头是大括号 { 与 outbounds，属于 sing-box JSON；如果是一整串无空格字母数字和等号，属于 Base64 节点串；如果看到 <!DOCTYPE html>，则是被网页拦截或后端报错了。"
  - q: "同一套配置文件在 Clash Verge Rev 上正常，为什么导入 Stash 或 Quantumult X 后部分字段报错？"
    a: "因为不同客户端的规则与内核语法存在专有扩展边界。Stash 虽然高度兼容 Clash 风格 YAML，但对 Mihomo 最新迭代的部分高级参数、覆写语法或特定实验性协议可能存在版本滞后；而 Quantumult X 采用独立语法结构，不能把未经适配的完整 Clash YAML 原封不动当成配置文件导入。"
  - q: "使用在线订阅转换站到底有什么安全风险，为什么排错手册反复禁止？"
    a: "机场订阅链接本质上相当于免密登录与流量消费凭据。把完整链接提交给不受信任的第三方公网转换服务器，会导致你的节点入口、密码、UUID 与剩余流量暴露在对方访问日志里，极端情况下还可能被恶意转换模板在生成的配置文件中植入流量劫持节点或篡改直连分流规则。"
relatedLinks:
  - label: "返回故障排查中心"
    href: "/help/"
  - label: "订阅导入与更新失败排查"
    href: "/help/subscription-failed/"
  - label: "订阅转换原理与防泄露安全手册"
    href: "/clash/subconverter-safety/"
  - label: "Clash 核心与 Mihomo 演进"
    href: "/clash/mihomo-core/"
  - label: "Clash Verge Rev 官方档案"
    href: "/clients/clash-verge-rev/"
  - label: "Karing 官方档案（双格式兼容）"
    href: "/clients/karing/"
  - label: "v2rayN 官方档案（多核心解析）"
    href: "/clients/v2rayn/"
  - label: "协议技术词典：VLESS / Hysteria 2"
    href: "/wiki/vless/"
---

# 客户端提示 YAML / JSON 订阅格式不兼容或节点列表为空怎么办

## 一、Answer-First 快速结论与排错分诊原则

在机场与代理客户端的日常使用中，最令人困惑的报错莫过于：明明在后台复制了完整的订阅链接，客户端却弹出 `YAML parse error`、`invalid JSON`、`unsupported proxy type` 提示，或者干脆「**导入成功但节点列表空空如也**」。更常见的一种半失效现象是：同一条链接在手机上显示数十个节点，导入桌面客户端后却只剩下零星几个老节点，所有标注为 VLESS、Hysteria 2 或 AnyTLS 的高速节点不翼而飞。

造成格式报错与节点丢失的根本原因，归根结底只有三大技术断层，排错时无需反复重装系统或更换机场，按以下顺序三步即可彻底定位：

1. **客户端与订阅格式错配**（格式不对齐）：把面向 `sing-box` 的 JSON 配置塞给了只读 YAML 的 Clash 客户端，或者把只含纯节点 URI 的 `Base64` 订阅强行喂给要求完整策略组的 YAML 解析器，抑或是后端因 `User-Agent` 识别错误下发了错版内容或 HTML 拦截页面。
2. **老旧内核已停止维护，丢弃或报错于现代协议字段**：仍在使用早已归档的初代 Clash、Clash for Windows、ClashX 或 2026 年 11 月已归档的 [NekoBox for Android](/clients/nekobox-android/)，导致遇到 `vless`、`hysteria2`、`anytls`、`reality-opts` 或 `short-id` 时直接解析崩盘或静默过滤。
3. **YAML 文本格式损坏或本地覆写脚本写错**：YAML 对空格缩进、特殊字符引号和文件编码极其敏感；只要机场节点名里包含未转义的冒号或星号，或者用户自定义的全局覆写（Overwrite）误用 Tab 制表符、把 `exclude-filter` 正则写得过于宽泛，都会立刻导致配置文件报错或节点被全部筛光。

解决上述问题的黄金原则是：**核对客户端与格式一对一匹配关系 → 淘汰停更旧内核升级至现代 Mihomo / sing-box / Xray 活跃版本 → 优先使用多格式原生客户端消除转换环节，严禁把私密订阅链接贴进来源不明的公网在线转换站**。

---

## 二、四大主流订阅格式技术解剖：YAML、Mihomo 扩展、sing-box JSON 与 Base64 URI

想一眼看懂报错信息究竟卡在哪里，必须先分清目前机场后台和客户端生态里通行的四种订阅格式在数据结构上的根本差异。它们绝不是「换个文件后缀」那么简单，而是承载着完全不同层级的配置语义。

| 订阅格式形态 | 底层数据格式 | 包含的信息层级 | 代表生态与原生解析客户端 | 最典型的报错与不兼容现象 |
|---|---|---|---|---|
| **传统 Clash YAML** | YAML 缩进文本 | 包含 `proxies` 节点数组、`proxy-groups` 策略组、`rules` 分流规则与端口设置 | 初代 Clash 及兼容衍生工具 | 不识别 `vless`、`hysteria2`、`anytls` 等现代协议，读取新配置直接丢弃节点或报错 |
| **Mihomo 扩展 YAML** | YAML 缩进文本 | 在 Clash YAML 基础上扩充现代协议字段、`reality-opts`、`tfo`、`smux`、`rule-providers` 与精细 DNS/TUN 参数 | [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)、[Clash Party](/clients/clash-party/)、[Clash Mi](/clients/clash-mi/)、[OpenClash](/clients/openclash/)、[Nikki](/clients/nikki/) | 被旧版原版 Clash 客户端误当成传统 YAML 读取时，因无法识别新协议或扩展键名而报错 |
| **sing-box JSON** | 严格 JSON 对象 | 包含 `log`、`dns`、`inbounds`、`outbounds`、`route` 等全量现代模块化字段，不支持行尾注释与尾部多余逗号 | [Karing](/clients/karing/)、[Hiddify](/clients/hiddify/)、[SFA](/clients/sing-box-android/)、[SFI](/clients/sing-box-ios/)、[SFM](/clients/sing-box-macos/)、[sing-box for Desktop](/clients/sing-box-desktop/)、[HomeProxy](/clients/homeproxy/) | 把 Clash YAML 导入纯 sing-box 客户端报 `unexpected character`；或把 JSON 当 YAML 导入报语法错 |
| **V2Ray Base64 / URI** | Base64 编码的多行纯文本 URI | 解码后为多行 `vless://`、`trojan://`、`ss://`（SIP002）或 `hy2://` 节点连接串，**不包含**策略组与分流规则 | [v2rayN](/clients/v2rayn/)、[v2rayNG](/clients/v2rayng/)、[v2rayA](/clients/v2raya/)、[Shadowrocket](/clients/shadowrocket/)、[PassWall2](/clients/passwall2/) | 将纯 Base64 节点串直接填入只支持完整 Clash YAML 的旧客户端，立即报 `yaml: unmarshal errors` |

### 2.1 用命令行三秒看穿订阅链接到底返回了什么

当你不知道机场给的订阅链接为什么导入失败时，千万不要把带有个人 `token` 的完整链接贴到网页工具里测试。直接在自己电脑的终端执行一条带浏览器或客户端标识的 `curl` 请求，查看返回报文前几行即可立刻定性（注意保护屏幕隐私，切勿将含真实地址与 token 的输出结果直接截图发群）：

```bash
# 1. 模拟 Clash Verge / Mihomo 客户端标识请求订阅前 25 行，同时检查 HTTP 状态码
curl -sS -L -D - -A "clash-verge/v2.0.0" "https://sub.example.com/api/v1/client/subscribe?token=YOUR_TOKEN" | head -n 25

# 2. 如果机场后台要求用通用或 sing-box 标识才能吐出对应格式，可对比切换 User-Agent 测试
curl -sS -L -A "sing-box" "https://sub.example.com/api/v1/client/subscribe?token=YOUR_TOKEN" | head -n 15
```

**返回内容四类快速判读**：
1. **看到 `port:`、`mixed-port:`、`proxies:` 开头**：说明后端正确吐出了 Clash / Mihomo YAML 配置文件。如果导入客户端依然报错或丢节点，问题必然出在本地内核太老、YAML 内部存在非法字符或本地覆写脚本写坏了。
2. **看到 `{` 开头且包含 `"outbounds"`、`"route"`**：说明后端吐出的是 `sing-box JSON` 格式，千万不要硬往 Mihomo/Clash 客户端里塞。
3. **看到一大串没有换行或仅有字母数字、`+`、`/`、`=` 的字符**（例如 `dmxlc3M6Ly8...`）：这是典型的 `Base64` 节点集合订阅。老版纯 Clash 客户端不识别这种格式；请查看机场后台是否有专门的「Clash 一键导入 / 复制 Clash 订阅」按钮，或者改用原生支持 Base64 的 [v2rayN](/clients/v2rayn/)、[v2rayNG](/clients/v2rayng/)、[Karing](/clients/karing/) 或 [Shadowrocket](/clients/shadowrocket/)。
4. **看到 `<!DOCTYPE html>`、`<html>`、`Just a moment...` 或 JSON 报错体 `{"message": "Unauthorized"}`**：**这才是很多用户遇到「YAML 解析报错」的真正元凶！** 订阅接口根本没返回配置文件，而是因为订阅域名被干扰跳转到错误页、触发了 Cloudflare 盾牌拦截、或者你的订阅 Token 已被重置失效，后端吐了一整页 HTML 网页回来，客户端傻傻地拿 HTML 当成 YAML 去解析，当然直接炸出 `YAML parse error`！关于订阅网络拉取层面的故障，请同步对照 [订阅导入与更新失败排查手册](/help/subscription-failed/) 解决。

### 2.2 结构级对照：同一条 VLESS REALITY 节点在三种格式里长什么样

为了让你彻底看清为什么转换器一旧就丢字段、客户端一旧就报错，下面用脱敏占位符展示同一条 VLESS REALITY 节点在三种格式中的底层结构差异：

```text
# 1. V2Ray 通用 URI 形态（Base64 解码后的纯文本行，不含规则与策略组）
vless://<UUID>@example.com:443?encryption=none&flow=xtls-rprx-vision&security=reality&sni=www.example.org&fp=chrome&pbk=<PUBLIC_KEY>&sid=<SHORT_ID>&type=tcp#节点名称

# 2. Mihomo 扩展 YAML 形态（位于 proxies: 数组下，老版原版 Clash 内核完全不认识此结构）
- name: "节点名称"
  type: vless
  server: example.com
  port: 443
  uuid: "<UUID>"
  network: tcp
  tls: true
  udp: true
  flow: xtls-rprx-vision
  servername: www.example.org
  client-fingerprint: chrome
  reality-opts:
    public-key: "<PUBLIC_KEY>"
    short-id: "<SHORT_ID>"

# 3. sing-box JSON 形态（位于 outbounds 数组内，键名全部采用下划线蛇形命名）
{
  "tag": "节点名称",
  "type": "vless",
  "server": "example.com",
  "server_port": 443,
  "uuid": "<UUID>",
  "flow": "xtls-rprx-vision",
  "tls": {
    "enabled": true,
    "server_name": "www.example.org",
    "utls": { "enabled": true, "fingerprint": "chrome" },
    "reality": { "enabled": true, "public_key": "<PUBLIC_KEY>", "short_id": "<SHORT_ID>" }
  }
}
```

从上面的结构一眼就能看明白两个关键事实：第一，在 Mihomo 中键名是 `short-id` 与 `public-key`（短横线），而在 sing-box 中键名是 `short_id` 与 `public_key`（下划线），两者绝不能混用；第二，只要中间任何一环使用老旧转换模板（不认识 `pbk` / `sid` / `reality-opts` / `flow`），转换出来的 YAML 就会丢失整块 `reality-opts` 或整条节点直接被删掉。

---

## 三、为什么老旧 Clash 内核会静默丢弃 VLESS / Hysteria 2 / AnyTLS 节点或报错？

站内协议知识库 `data/protocols.json` 已明确记录了现代代理协议的迭代边界。随着主流机场广泛部署轻量抗探测与高吞吐协议，旧版停更客户端与现代订阅之间的代差已经彻底拉开。

### 3.1 四大现代协议与老版内核的致命断层

1. **VLESS 与 REALITY**（涉及 `short-id` / `reality-opts` / `client-fingerprint`）：依据 `data/protocols.json` 对 [VLESS](/wiki/vless/) 的规范记录，旧版原版 Clash 内核**原生完全不支持 VLESS 协议**。现代机场下发的 Mihomo YAML 中，VLESS 节点往往携带着 `reality-opts` 嵌套块（包含 `public-key` 与 `short-id` 字段）以及 `client-fingerprint: chrome` 等 TLS 指纹参数。老版客户端或者长期未更新的订阅转换后端遇到 `type: vless` 时，要么直接报错 `unsupported proxy type: vless`，要么出于容错设计在导入阶段把所有 VLESS 节点整条静默剔除——最终用户在列表里只看到零星几条备用 Shadowsocks 或 Trojan，甚至整个列表直接变成空白！
2. **Hysteria 2**（基于 UDP/QUIC 的高速协议）：依据 [Hysteria 2](/wiki/hysteria2/) 技术词条，该协议基于 QUIC/UDP 构建，配置中包含 `type: hysteria2`、`up`、`down`、`obfs` 与 `sni` 等专有字段。不仅停更的原版 Clash 完全不认识 `hysteria2`，即便早期部分旧版 Clash Meta 分支或老版本 iOS 客户端（如未升级的早期 Stash / 早期 Shadowrocket 版本）也无法兼容 Hysteria 2 与初代 Hysteria 的协议参数差异，强行导入就会报字段校验异常。
3. **AnyTLS**（新型 TLS 填充传输协议）：依据 `data/protocols.json` 对 AnyTLS 的记录，作为缓解嵌套 TLS 长度指纹的新型协议，只有新版 **Mihomo**（如新版 [Clash Verge Rev](/clients/clash-verge-rev/)、[FlClash](/clients/flclash/)）与新版 **sing-box** 内核才具备解析能力，老旧客户端导入前若未升级内置内核，几乎必然触发 `unknown proxy type` 报错或被过滤丢弃。
4. **Shadowsocks-2022**（AEAD-2022 新加密套件）：传统 Shadowsocks 常用 `aes-128-gcm` 或 `chacha20-ietf-poly1305`，而部分机场上线了安全性与防重放能力更强的 `2022-blake3-aes-128-gcm` 等 SS-2022 算法。如果旧核心不识别这类加密套件名称，同样会在加载节点时直接抛出 `unsupported cipher` 报错并拒载整份配置。

### 3.2 四类「YAML 语法陷阱」导致完整配置解析崩溃

即便你的客户端已经升级到最新 Mihomo 内核，如果配置文件本身触发了 YAML 严格语法规则或编码缺陷，解析器依然会直接拒绝加载并报错。以下是最常见、最容易自己写错或被第三方面板生成错的四类文本缺陷：

| 错误类型 | 典型报错日志提示 | 真实触发原因举例 | 精准排查与修复手段 |
|---|---|---|---|
| **Tab 制表符混入缩进** | `yaml: line XX: found character that cannot start any token` | YAML 标准严禁使用 `Tab` 键缩进，必须全部使用半角空格（通常 2 格或 4 格）；用户手工编辑覆写脚本或从网页复制配置时极易带入 Tab | 用代码编辑器开启「显示空白字符」，把所有 `\t` 替换为 2 个半角空格，并检查层级对齐 |
| **特殊字符未加引号包裹** | `mapping values are not allowed in this context` 或 `invalid alias` | 机场节点名称或密码里包含半角冒号加空格（`: `）、井号（`#`）、星号（`*`）、`@`、`&`、`{` 等 YAML 控制字符却没有用双引号 `"..."` 包住 | 当你把节点当本地 YAML 修改时，为包含特殊符号的 `name:`、`password:`、`uuid:` 字段统一加上双引号 |
| **本地覆写（Overwrite）脚本写坏或误删节点** | 节点列表为空，或提示 `proxy group uses non-existent proxy` | 全局扩展脚本或正则覆写里的 `filter` / `exclude-filter` 逻辑写反（例如把含 `香港\|日本` 的节点全 exclude 了），或者删掉所有节点却忘了同步更新策略组引用 | 在客户端的「订阅/配置覆写」面板暂时关闭所有全局扩展脚本与自定义覆写，重新加载原始订阅测试是否立刻恢复 |
| **UTF-8 BOM 头与非标准换行符** | 文件第一行报解析异常或 `proxy-groups` 无法识别 | Windows 记事本早期保存文件带入 UTF-8 BOM 字节序标记，或旧版面板吐出的字段混用不合法控制字符 | 使用现代代码编辑器以「纯 UTF-8（无 BOM）」与 `LF` 换行格式重新保存配置文件 |

> **典型假象排查**：如果你在日志里看到 `proxy group [节点选择] contains no proxies`，先别急着骂机场没节点，立刻检查你的客户端是否开启了「订阅正则过滤」或「隐藏高倍率/维护节点」的本地覆写模板。一旦机场把节点命名从 `HK 01` 改成了 `香港 01`，而你的旧过滤正则只保留包含 `HK` 的节点，过滤后节点池就会瞬间清零并引发整个配置文件初始化失败！

---

## 四、拒绝高危公网订阅转换站：如何安全实现跨客户端格式对齐

当遇到「机场只发了一种格式，而我手头客户端报错不兼容」时，许多用户的第一反应是打开搜索引擎找一个免费的「在线订阅转换」网站，把自己的机场订阅地址直接贴进去生成新链接。**这是整个代理使用流程中最危险的安全习惯之一**。

正如 [Clash 订阅转换原理与私密链接防泄露安全手册](/clash/subconverter-safety/) 所剖析的：机场订阅 URL 本质上是免密身份凭据（Bearer Token）。将明文订阅提交给陌生第三方公网服务器，不仅可能被后端日志直接截获你的全部节点密码、服务器 IP 与流量额度，恶意转换站还可能在生成的配置文件中悄悄塞入劫持节点或篡改直连规则。

### 4.1 正确做法一：优先换用原生多格式支持的活跃客户端（零转换风险）

根据 `data/clients.json` 核验的 28 款客户端实际支持格式与内核能力，许多现代客户端已经原生打通了多格式边界，**你根本不需要任何在线转换站**，只需选对客户端即可直接导入：

| 你的操作平台 | 推荐安全选型（站内档案） | 底层核心 | 原生支持的订阅格式 | 官方核实入口（严防仿冒站） | 格式对齐与排错亮点 |
|---|---|---|---|---|---|
| **Windows / macOS / Linux** | [Clash Verge Rev](/clients/clash-verge-rev/) | Mihomo | Clash YAML / Mihomo | [GitHub 官方仓库 ↗](https://github.com/clash-verge-rev/clash-verge-rev) | 现代桌面标准答案，原生支持 VLESS REALITY、Hysteria 2 与 AnyTLS，自带便捷内核切换 |
| **Windows / macOS / Linux** | [v2rayN](/clients/v2rayn/) | sing-box / Xray / V2Ray | `sing-box JSON` + 通用节点链接 / Base64 | [GitHub 官方仓库 ↗](https://github.com/2dust/v2rayN) | 当机场只给 Base64 或 URI 节点串、或要精细切换 Xray/sing-box 核心时首选，无需转换直接导入 |
| **Windows / macOS / Android / iOS / Linux** | [Karing](/clients/karing/) | sing-box | `Clash YAML / Mihomo` + `sing-box JSON` | [GitHub 官方仓库 ↗](https://github.com/KaringX/karing) | 基于 sing-box 却同时兼容解析 Clash 与 sing-box 双系订阅规则，五平台全覆盖，极适合跨格式聚合 |
| **Windows / macOS / Android / Linux** | [FlClash](/clients/flclash/) | ClashMeta（Mihomo） | Clash YAML / Mihomo | [GitHub 官方仓库 ↗](https://github.com/concord-net/FlClash) | 界面统一轻量（注意仓库已迁至 `concord-net/FlClash`），原生兼容现代 Mihomo 字段 |
| **Windows / macOS / Linux** | [Clash Party](/clients/clash-party/) | Mihomo | Clash YAML / Mihomo | [GitHub 官方仓库 ↗](https://github.com/mihomo-party-org/clash-party) | 原名 Mihomo Party，内置可视化覆写管理器，减少手工编辑 YAML 缩进出错风险 |
| **Windows / macOS / Linux** | [Clash Nyanpasu](/clients/clash-nyanpasu/) | 多内核 | Clash YAML / Mihomo | [GitHub 官方仓库 ↗](https://github.com/LibNyanpasu/clash-nyanpasu) | 多内核可切换；若遇到某种协议报错，先检查是否错选了未更新的旧核心分支 |
| **全五大平台** | [Hiddify](/clients/hiddify/) | sing-box / Xray | `sing-box JSON` | [GitHub 官方仓库 ↗](https://github.com/hiddify/hiddify-app) | 面向 sing-box 生态的一站式客户端，导入报错时核对机场是否提供对应格式而非混用旧规则 |
| **全五大平台** | [Clash Mi](/clients/clash-mi/) | Mihomo | Clash YAML / Mihomo | [GitHub 官方仓库 ↗](https://github.com/KaringX/clashmi) | 纯 Mihomo 跨平台客户端，与同团队 Karing 形成 Mihomo / sing-box 双引擎互补 |
| **Android** | [v2rayNG](/clients/v2rayng/) | Xray / V2Ray | 通用节点链接 / Base64 / 专属配置 | [GitHub 官方仓库 ↗](https://github.com/2dust/v2rayNG) | 安卓端 Base64 与单条 `vless://` 链接原生主力，切勿与桌面 `v2rayN` 混淆 |
| **Android** | [Clash Meta for Android](/clients/clash-meta-for-android/) | Clash Meta | Clash YAML / Mihomo | [GitHub 官方仓库 ↗](https://github.com/MetaCubeX/ClashMetaForAndroid) | 注意核对包名 `com.github.metacubex.clash.meta`，替代停更旧版 Clash for Android |
| **Android** | [SFA](/clients/sing-box-android/) | sing-box | `sing-box JSON` | [sing-box 官方客户端页 ↗](https://sing-box.sagernet.org/clients/) | 官方原生图形端，严格要求 `sing-box JSON` 结构；若只有 Base64 链接请改用 v2rayNG 或 Karing |
| **iOS / iPadOS** | [Shadowrocket](/clients/shadowrocket/) | 原生核心 | 通用节点链接 / Base64 / 专属配置 | [App Store 官方页面 ↗](https://apps.apple.com/us/app/shadowrocket/id932747118) | 苹果生态多协议多格式兼容王牌，可同时通吃 Base64 与部分常见格式节点导入 |
| **iOS / iPadOS** | [Stash](/clients/stash/) | Clash 兼容实现 | Clash YAML / Mihomo | [App Store 官方页面 ↗](https://apps.apple.com/us/app/stash-rule-based-proxy/id1596063349) | Clash 规则生态苹果主力；若报最新 Mihomo 扩展字段错误，核对 App Store 版本并精简实验性覆写 |
| **iOS / iPadOS** | [Quantumult X](/clients/quantumult-x/) | Quantumult | 专用配置与节点资源 | [App Store 官方页面 ↗](https://apps.apple.com/us/app/quantumult-x/id1443988620) | 配置语法独立，不能直接导入未转换的 Clash YAML；订阅需获取面板专供 QX 的资源入口 |
| **OpenWrt** | [OpenClash](/clients/openclash/) / [Nikki](/clients/nikki/) | Mihomo | Clash YAML / Mihomo | [OpenClash ↗](https://github.com/vernesong/OpenClash) / [Nikki ↗](https://github.com/nikkinikki-org/OpenWrt-nikki) | 路由器核心报错优先核查内核架构与固件版本（Nikki 要求 OpenWrt 24.10 及以上与 firewall4） |
| **OpenWrt** | [PassWall2](/clients/passwall2/) / [HomeProxy](/clients/homeproxy/) | sing-box / Xray | `sing-box JSON` / 节点 URI | [PassWall2 ↗](https://github.com/Openwrt-Passwall/openwrt-passwall2) / [HomeProxy ↗](https://github.com/immortalwrt/homeproxy) | PassWall2 支持通用链接解析，HomeProxy 面向 ImmortalWrt 且仅建议在明确支持的 ARM64/AMD64 环境使用 |

### 4.2 正确做法二：向机场面板显式请求客户端原生格式，或本机 `127.0.0.1` 离线转换

如果机场给的订阅 URL 后面挂着 `?flag=` 或 `?target=` 参数，通常无需外部网站转换：
1. **核对面板导出选项**：登录机场官网后台「我的订阅」，查看是否提供了「一键导入 Clash」「复制 Mihomo 订阅」「复制 sing-box 订阅」或「复制通用 Base64 订阅」的分类菜单。很多面板默认的一键复制链接是通用格式，必须点专门的 Clash 或 sing-box 按钮才能拿到对应模板。
2. **本地 Docker 隔离转换**（零外泄方案）：如果你购买的老牌服务商确实只吐出纯 Base64 节点链接，而你又必须把它整理成带自定义策略组的 Mihomo YAML 给 [OpenClash](/clients/openclash/) 或 [Clash Verge Rev](/clients/clash-verge-rev/) 使用，请参照 [Clash 订阅转换安全手册](/clash/subconverter-safety/)，在自己电脑的 `127.0.0.1` 本地回环端口运行 Docker 版 `subconverter` 或 `Sub-Store` 完成格式对齐，确保任何明文订阅密钥都不离开个人局域网。

### 4.3 移动端与路由器端格式兼容常见误区（iOS / Android / OpenWrt）

很多格式报错并不是订阅本身有问题，而是发生在手机或软路由跨生态混用时：

1. **iOS 生态里的五大常见错配**：
   - 把 Clash YAML 直接当成节点订阅塞进 [Quantumult X](/clients/quantumult-x/) 或 [Surge 5](/clients/surge-ios/)：Quantumult X 使用专属的 INI 段落语法（`[server_remote]`、`[filter_remote]`），Surge 使用独立的 `.conf` 段落语法，两者都不能直接吞下完整的 Clash YAML 文件。如果要导入机场节点，需在面板点击专属格式导出，或在软件内使用资源解析器，切勿直接导入 Clash 链接。
   - 混淆 [SFI](/clients/sing-box-ios/) 与 [Stash](/clients/stash/) / [Shadowrocket](/clients/shadowrocket/)：苹果端官方 sing-box（SFI）及桌面端 [SFM](/clients/sing-box-macos/)、安卓端 [SFA](/clients/sing-box-android/) 只接受标准的 `sing-box JSON`；如果机场面板只发通用 Base64 或 Clash YAML，建议直接换用兼容性更广的 [Karing](/clients/karing/) 或 [Shadowrocket](/clients/shadowrocket/)，而 [Potatso](/clients/potatso/)、[Streisand](/clients/streisand/) 与 [OneClick](/clients/oneclick/) 则需以各自当前 App Store 版本实际支持协议为准，切勿凭早期教程印象混用。
   - [Stash](/clients/stash/) 导入桌面级 Mihomo 订阅偶发部分高级字段告警：Stash 兼容绝大多数 Clash / Mihomo 规则，但桌面 Mihomo 更新节奏极快，部分非常新的试验性参数或复杂 JS 覆写脚本在 Stash 中可能无法识别。遇到此类告警时，先关闭桌面端专用覆写参数，仅保留干净的基础订阅导入验证。
2. **Android 生态的旧版软件隐患与迁移**：
   - 仍在使用停更的旧版 Clash for Android 或已于 2026 年 11 月归档的 [NekoBox for Android](/clients/nekobox-android/)（注意原资料已提醒第三方商店同名假冒应用风险）时，导入新版 VLESS REALITY 或 AnyTLS 订阅极易失败或静默丢失节点。安卓端目前应优先迁移至活跃维护的 [Clash Meta for Android](/clients/clash-meta-for-android/)（认准包名 `com.github.metacubex.clash.meta`）、[FlClash](/clients/flclash/)、[Karing](/clients/karing/)、[Clash Mi](/clients/clash-mi/) 或 [v2rayNG](/clients/v2rayng/)。
3. **OpenWrt 软路由端固件前置条件冲突**：
   - 路由器端报错「订阅加载成功但内核起不来」或「配置字段不兼容」，经常是因为固件和插件选错了阵营。例如 [Nikki](/clients/nikki/) 官方明确要求 OpenWrt `24.10` 及以上、Linux 内核 `5.13` 及以上以及 `firewall4` 环境，若强行装在老旧 OpenWrt `22.03` / `23.05` 固件上必定翻车；[HomeProxy](/clients/homeproxy/) 则明确面向 ImmortalWrt 且针对 ARM64/AMD64，不应当作万能适配任意冷门架构 OpenWrt 路由器的插件；而 [OpenClash](/clients/openclash/) 与 [PassWall2](/clients/passwall2/) 则要严防核心二进制（Mihomo / sing-box / Xray）版本过旧或与路由器 CPU 架构不匹配导致的静默启动失败。

---

## 五、五步实战排错 SOP：从报错弹窗到全节点满血恢复

当你面对眼前的报错界面不知从何下手时，按以下五个标准步骤逐项排查，每一步都有明确的验证动作：

### 第一步：验证订阅接口响应真实内容与账号配额

先排除「后端根本没吐出配置文件」的假故障。登录机场网站用户面板，确认当前套餐仍在有效期内、剩余流量大于零，且没有触发设备数上限封禁。随后用上文第二节的 `curl -sS -L` 命令或直接在客户端打开「更新日志 / 订阅报错详情」查看 HTTP 状态码与响应头。很多用户忽略了订阅响应头里的 `subscription-userinfo` 字段与后端的 `User-Agent` 策略：当账户过期或流量归零时，面板下发的配置里往往只剩下两条写着「套餐已过期」或「剩余流量不足」的提示信息占位节点，甚至直接返回空节点数组；而如果你在更新订阅时客户端伪装或缺失了标准 `User-Agent` 请求头，部分机场后端会无法识别你想要的是 Mihomo YAML 还是 sing-box JSON，进而吐出不匹配的默认纯文本格式导致报错。如果抓包确认拿到的是 HTML 页面、403、429 或 502 错误，停止折腾本地 YAML，直接转入 [订阅导入与更新失败排查指南](/help/subscription-failed/) 处理域名可达性与请求头问题。

### 第二步：核对客户端架构与核心版本是否跟上现代协议

确认你使用的不是已停更归档的旧版本软件（尤其是老旧原版 Clash、Clash for Windows、ClashX、旧版 Clash for Android 或已归档的 NekoBox for Android）。打开客户端的「内核管理 / Core Version」设置页面：
- Mihomo 阵营用户确认内核处于活跃更新版，已完整启用对 `VLESS`、`REALITY`、`Hysteria 2` 与 `AnyTLS` 的支持；
- [v2rayN](/clients/v2rayn/) 用户确认 `Xray-core` 与 `sing-box` 核心均已通过内置工具更新至较新稳定版，并检查当前导入订阅绑定的默认核心是否为支持对应协议的引擎。

### 第三步：暂时剥离所有本地覆写、脚本与正则过滤规则

很多时候机场下发的原生配置完全合格，问题出在用户自己粘贴的「全局扩展脚本（Script）」「全局覆写配置（Merge）」或「旧版规则模板（Profile Override）」上。
- 打开客户端「订阅覆写 / 全局扩展」菜单，将全部自定义脚本、正则 `filter` 和 YAML 合并块**临时全部关闭或禁用**。
- 重新点击一次刷新订阅并切换至该原始配置，观察报错是否立刻消失、原本失踪的节点是否全部显现。如果关闭覆写后恢复正常，即可百分之百确定是自定义脚本里的缩进、字段名或正则逻辑写坏了，只需逐行回退修改。

### 第四步：检查单条节点转换或本地离线语法校验器

如果你是通过手动编辑本地 `.yaml` 或 `.json` 文件导入配置后报错，千万不要肉眼一行行瞎找空格，直接使用系统或语言自带的一行命令离线检查语法错误精确行号（全程离线本机运行，不上传任何第三方网页）：

```bash
# 1. 检查本地 JSON 文件是否合法（macOS / Linux / Git Bash 通用，指向你导出的配置文件路径）
python3 -m json.tool /path/to/config.json > /dev/null

# 2. 若本机装有 PyYAML，离线定位 YAML 精确报错行号与列号
python3 -c "import yaml, sys; yaml.safe_load(open(sys.argv[1], encoding='utf-8'))" /path/to/config.yaml
```

若 `python3` 提示第几行存在语法错误，打开该行检查是否缺失双引号、混用了 Tab 制表符、或是行首缩进多了一个空格。修正后重新导入即可秒过。

### 第五步：利用多格式原生客户端做交叉隔离验证

如果同一条订阅链接在某款客户端上无论怎么调都报错（例如在早期旧版路由插件或特定 iOS 客户端上报兼容错误），最省时的验证方法是用同一台设备或手机上另一款支持多格式的原生客户端（例如桌面端使用 [Karing](/clients/karing/) 或 [v2rayN](/clients/v2rayn/)，iOS 端使用 [Shadowrocket](/clients/shadowrocket/)）直接导入同一条订阅做对照测试：
- 如果对照组客户端能够正常拉取并显示所有 VLESS / Hysteria 2 节点，就证明机场订阅本身健康无误，只是原客户端内核版本落后或该客户端不支持当前格式，应当直接完成客户端迁移或向机场索取对应的专用格式链接。
- 如果连最新版 Mihomo 与 sing-box 双端同时解析失败，则应把脱敏后的报错片段（务必隐藏链接 `token`、服务器域名与真实 IP）提交给机场客服工单核查后端订阅模板生成 Bug。

---

## 六、常见报错代码与客户端提示速查字典

为了让排错更直观，下表汇总了日常出现频率最高、最容易让人不知所措的十条格式与解析报错，按日志提示直接对照修复即可：

| 客户端或内核日志提示关键词 | 根因定位 | 第一时间修复动作 |
|---|---|---|
| `yaml: line X: found character that cannot start any token` | 配置文件中混入了 `Tab` 制表符、非法不可见字符或未转义符号 | 检查本地覆写脚本与手工修改行，替换 Tab 为半角空格，给含特殊字符的值加双引号 |
| `yaml: unmarshal errors: line X: cannot unmarshal !!str into ...` | 类型错配，常见于把纯 Base64 文本流或报错短句当成了 YAML 结构体解析，或某字段应为数组却写了字符串 | 用 `curl` 检查订阅原始返回值；核对列表字段是否按 `- item` 正确写法缩进 |
| `unexpected end of JSON input` / `invalid character '<' looking for beginning of value` | 把空响应或 HTML 网页报错页面（以 `<` 开头）当成了 `sing-box JSON` 解析 | 排查订阅链接是否失效、域名被墙拦截或触发了面板防火墙质询 |
| `unknown proxy type` / `unsupported proxy type: vless` | 客户端底层依然是归档停更的原版 Clash 内核，不支持 VLESS、Hysteria 2 或 AnyTLS | 停用老旧原版客户端，升级迁移至基于 Mihomo 或 sing-box 的现代客户端 |
| `short-id` / `reality-opts` 相关字段报错或被跳过 | 旧核心或旧订阅转换模板不识别 VLESS REALITY 参数，导致校验失败或字段丢弃 | 升级客户端内置内核至最新稳定版，并停用旧版公网订阅转换模板 |
| `proxy group [xxx] contains no proxies` | 节点列表为空，或者策略组引用的节点名称被本地 `filter` 过滤规则全部踢空 | 检查套餐是否到期清零；关闭本地正则过滤与覆写脚本重新拉取原始订阅 |
| `invalid server address` / `parse url error` | 机场面板生成的某条节点地址为空（例如占位提示信息被解析成节点）或链接头尾带了多余空格 | 复制订阅链接时确认前后无换行空格；检查面板节点列表是否有全中文提示行导致异常 |
| `unsupported cipher` / `unknown shadowsocks method` | 核心版本过旧，尚未适配 SS-2022 加密套件或新版本算法名称 | 升级 [Clash Verge Rev](/clients/clash-verge-rev/) / [v2rayN](/clients/v2rayn/) / [Shadowrocket](/clients/shadowrocket/) 至最新版本 |
| `rule-provider ... invalid` / `mrs` 格式加载失败 | 新版 Mihomo 订阅使用了高性能二进制规则集（`.mrs`），而老旧内核或部分兼容软件只认传统 `.yaml`/`.list` | 确认内核升级至支援 `.mrs` 的新版 Mihomo；或检查规则集远程下载网络是否被阻断 |
| `profile already exists` / 导入后仍显示旧节点 | 订阅缓存未刷新，或导入界面把订阅链接当成了本地一次性文件导入而非远程订阅更新 | 确认使用「从 URL 导入 / 远程订阅」而非仅本地导入；手动点击刷新并清理客户端旧配置文件缓存 |

---

## 七、交互辅助诊断与订阅导入安全防坑清单

如果你在核查上述格式问题后，依然伴随节点全超时或本地端口拦截，请直接利用下方的交互式故障诊断工具进一步交叉筛查：

<DecisionToolsSuite single-tool="trouble" />

在结束本手册前，请将以下四项订阅格式与客户端安全守则存入你的常用排错基准：
1. **认准 `data/clients.json` 收录的官方开源或正版商店入口**：永远从 GitHub 官方 Releases 或 Apple App Store 正版页面下载客户端，切勿从搜索引擎广告站下载来路不明的所谓「Clash 汉化修复版」或仿冒分流包。
2. **决不向陌生在线转换站交出明文订阅链接**：宁愿花两分钟下载一款原生多格式客户端（如 [v2rayN](/clients/v2rayn/) 或 [Karing](/clients/karing/)），或在自己电脑 `127.0.0.1` 跑离线 Docker 容器，也绝不把带有 `token` 的私密 URL 粘贴到第三方公网网站。
3. **升级客户端与内核保持同步**：每年协议迭代迅速，一旦看到新上线的节点带有 `VLESS`、`REALITY`、`Hysteria 2` 或 `AnyTLS` 标签而自己客户端报错丢节点，第一时间核对客户端版本而非盲目折腾转换规则。
4. **修改本地覆写前永远保留一份纯净原始备份**：养成在客户端开启覆写脚本前复制备份的习惯，任何报错出现时，一秒切换回纯净原始订阅，就能立刻分清是「机场下发错了」还是「自己改坏了」。
