---
title: "常用 AI 办公与编程开发工具目录（官方入口、账号与代理路由条件）"
h1: "AI 办公与编程开发工具档案：31 款工具官方入口、计费边界与网络路由"
breadcrumbTitle: "AI 办公工具"
description: "完整收录 data/aiTools.json 核验的 31 款 AI 办公、对话、编程开发、学术研究与本地自动化工具，详解官方入口、订阅与 API 余额分离、地区合规核对及 Mihomo TUN 分流策略。"
category: "实用资源"
evidenceBadge: "收录 31 款关联 AI 工具"
sourceNote: "data/aiTools.json (31 款) + 光速云 2026-08 实测路由规范"
schemaType: "CollectionPage"
datePublished: "2026-12-17"
dateModified: "2026-12-17"
faq:
  - q: "买了机场订阅后，是不是所有海外 AI 工具都能直接免门槛使用？"
    a: "不是。机场仅解决网络层连通性与出口地区匹配；各 AI 平台的开放国家与地区清单、手机号或支付卡验证、组织租户策略以及免费额度与 API 计费均由官方独立管控。不可将代理节点可达等同于账号合规通过。"
  - q: "为什么已经付费开通了 ChatGPT 或 Claude 网页版订阅，在终端里运行 OpenAI Codex 或 Claude Code 还是提示余额不足或认证分开？"
    a: "绝大多数 AI 厂商将消费级网页端订阅权益与开发者 API Key 按量计费账户完全隔离。网页版月度会员不自动等同于无限开发者 API 余额；使用 OpenAI Codex、Claude Code 或 Google AI Studio 时，必须对照官方文档单独确认登录认证方式与 API 扣费口径。"
  - q: "为什么浏览器能够正常打开 Claude 和 ChatGPT，但终端里的 Claude Code、Codex 或 Cursor 子进程却报超时？"
    a: "因为常规系统代理仅向浏览器广播 HTTP 或 SOCKS 端口，无法自动接管命令行 CLI、Node.js 运行时、Go/Rust 语言服务器与 IDE 后台子进程。最稳妥的解决方案是在 Clash Verge Rev 或 FlClash 中安装系统服务并启用 TUN 虚拟网卡模式。"
  - q: "使用 Google Gemini 与 Google AI Studio 时，为什么用日本或美国节点有时仍会遇到地区报错？"
    a: "根据本站归档的光速云 2026-08-19 实测证据（EV-020 至 EV-022），同为 US-KOMI-NET-AS401243 广播段，新加坡 01 至 10 节点在当次 Gemini 检测中全绿通过，而日本与美国部分机房段则被拦截，且网页版、App、Workspace 与 API 的地区和账户政策各自独立。建议将 Gemini 系列入口单独分流至实测通过的新加坡策略组。"
  - q: "DeepSeek、Kimi、千问、豆包与腾讯元宝这五款中文大模型，需要配置走海外代理节点吗？"
    a: "不需要，反而建议在 Mihomo 规则中明确设置为 DIRECT 直连。直连访问不仅能显著降低国内文本对话延迟，还能避免把宝贵的机场月度流量耗费在本地可直连的中文办公任务上，同时也能防止某些中文服务的登录风控误判异常异地 IP。"
  - q: "教程里常看到的 Windsurf 和 NotebookLM，在本目录里为什么写作 Devin Desktop 和 Gemini Notebook？"
    a: "因为两款产品已陆续发生品牌与入口调整：原 Windsurf 已更名为 Devin Desktop（由 Cognition 提供，官方入口 devin.ai/desktop），原 NotebookLM 已调整并保留别名为 Gemini Notebook（Google Workspace 产品线）。阅读早期社区教程时务必核对版本演进，切勿把桌面端产品额度与云端代理混淆。"
  - q: "为什么开源或免费下载的千问（Qwen）与 DeepSeek 模型权重，和网页版免费服务不能套用同一套授权条款？"
    a: "开源权重（Open Weights）遵循仓库各自声明的模型许可证，约束的是你下载权重到本地或私有服务器推理时的分发与商用边界；而网页版对话服务、云端控制台及商业 API 接口则受各自在线服务条款、每日免费额度及数据隐私协议管辖，两者属于完全不同的法律与计费体系。"
  - q: "在团队办公场景中使用 Microsoft Copilot、Notion AI 与 DeepL，最容易忽视哪类权限与安全问题？"
    a: "首先是组织与租户权限边界，例如 Microsoft Copilot 分为消费版、Microsoft 365 Copilot 与 GitHub Copilot，能否读取企业工作区邮件与文件取决于工作账户许可与租户隔离策略；其次是数据防泄露红线，未经公司授权的商业合同与源码不得直接粘贴进未经企业合规签约的公共网页端或翻译插件。"
  - q: "本地运行的 Ollama 与 LM Studio 搭配 OpenRouter、Dify、n8n 时，网络代理与安全绑定需要注意什么？"
    a: "本地推理引擎虽可在断网下运行已下载模型，但拉取模型权重或接入 OpenRouter 等云端路由时仍依赖代理连通，且务必确保 Ollama 与 LM Studio 的本地 API 服务仅绑定 127.0.0.1 回环地址，防止未授权暴露到局域网或公网；使用 Dify 与 n8n 编排工作流时，同样严禁明文暴露 API Key 或开启无人审核的自动对外发布。"
relatedLinks:
  - label: "ChatGPT / Claude / Gemini 网络条件指南"
    href: "/scenes/chatgpt-claude-gemini/"
  - label: "AI 办公与编程开发机场选型"
    href: "/scenes/ai-office/"
  - label: "免费 AI 入口与本地离线推理指南"
    href: "/resources/free-ai-entry/"
  - label: "返回实用资源中心"
    href: "/resources/"
  - label: "Clash 分流规则配置详解"
    href: "/clash/routing-rules/"
  - label: "TUN 模式与 Fake-IP DNS 原理"
    href: "/wiki/tun-and-dns/"
  - label: "Clash Verge Rev 官方档案"
    href: "/clients/clash-verge-rev/"
  - label: "光速云 2026-08 实测截图取证"
    href: "/brands/guangsuyun/speedtest/"
---

# AI 办公与编程开发工具档案：31 款工具官方入口、计费边界与网络路由

## 一、Answer-First 核心原则：看清「入口直链、账单边界、地区政策与代理模式」四个维度

对于跨境办公人员、软件工程师与科研检索者而言，选对 AI 工具只是第一步，真正决定工作流能否长期稳定运转的，是能否在第一时间厘清四个彼此独立的条件：

1. **官方入口真伪**：AI 领域是搜索引擎竞价广告与高仿钓鱼站的重灾区。本目录收录的 **31 款工具**（严格同步自站点档案 `data/aiTools.json`）全部绑定唯一核验的官方网站或权威文档地址，不收录任何第三方套壳镜像站或未经授权的账号合租平台。
2. **订阅权益与 API 余额分离**：买通了网页月付会员，绝不自动等于拥有命令行代理（如 **OpenAI Codex**、**Claude Code**）或开发控制台（如 **Google AI Studio**）的免费 API 调用额度；开放权重许可证也不等于云端免费对话无限制。
3. **节点可达与账号合规分离**：机场线路只负责把加密网络包送达指定国家或地区机房，**不承担也不具备绕过平台官方地区清单、手机号验证、组织租户审核与支付卡风控的能力**。
4. **浏览器代理与 TUN 接管分离**：网页对话框只需常规分流规则即可打开，而桌面编码 IDE、终端 CLI、本地自动化编排工具（如 **Cursor**、**Claude Code**、**Dify**、**n8n**）必须配合客户端 **TUN 虚拟网卡** 与精准回环豁免规则才能避免子进程裸连或虚假 IP 冲突。

---

## 二、31 款关联 AI 工具完整核查总表（按五大工作流分类索引）

下表完整收录 `data/aiTools.json` 中的全部 **31 款 AI 工具**，保留准确的分类、提供方标注、官方入口及核心已知限制与核对要点，方便先按名称与职能快速检索，再查看后文五大分类的逐项深度工程拆解。

| 序号 | 工具名称 | 分类 | 提供方 | 官方入口 | 已知限制与核对要点 |
|---:|---|---|---|---|---|
| 1 | **ChatGPT** | 对话助手 | OpenAI | [官方入口 ↗](https://chatgpt.com/) | 订阅权益不等于 API 余额；地区、年龄、账号、组织策略均可能限制功能 |
| 2 | **Claude** | 对话助手 | Anthropic | [官方入口 ↗](https://claude.ai/) | 支持地区及产品权限应查看官方政策；长文输出不等于事实可靠 |
| 3 | **Gemini** | 对话助手 | Google | [官方入口 ↗](https://gemini.google.com/) | 网页、App、Workspace 及 API 的地区和账户条件不同 |
| 4 | **Grok** | 对话助手 | xAI（品牌与主体变化待核验） | [官方入口 ↗](https://grok.com/) | 社交平台信息并不一定可靠；主体名称、功能与价格需核对 |
| 5 | **DeepSeek** | 对话助手 | 深度求索 | [官方入口 ↗](https://chat.deepseek.com/) | 网页额度、API 计费与开放模型许可证不能混为一谈 |
| 6 | **Kimi** | 对话助手 | 月之暗面 | [官方入口 ↗](https://www.kimi.com/) | 实际文件容量及模型权限按产品页面确认；不上传未经许可的公司资料 |
| 7 | **千问（Qwen）** | 对话助手 | 阿里巴巴 | [官方入口 ↗](https://www.qianwen.com/) | 不要把开放权重模型许可直接套用于网页版服务 |
| 8 | **豆包** | 对话助手 | 字节跳动 | [官方入口 ↗](https://www.doubao.com/) | 网页、手机、企业及 API 的模型能力和使用权限可能不同 |
| 9 | **腾讯元宝** | 对话助手 | 腾讯 | [官方入口 ↗](https://yuanbao.tencent.com/) | 不能假定所有腾讯服务数据均可被助手读取 |
| 10 | **OpenAI Codex** | 编程开发 | OpenAI | [官方入口 ↗](https://github.com/openai/codex) | ChatGPT 额度和 API Key 计费分开；禁止默认部署或提交生产代码 |
| 11 | **Google Antigravity** | 编程开发 | Google | [官方入口 ↗](https://antigravity.google/) | 具体模型、额度和执行权限随账户及版本变化；不可凭旧截图断言 |
| 12 | **Claude Code** | 编程开发 | Anthropic | [官方入口 ↗](https://code.claude.com/docs/en/overview) | CLI 登录、API Key、权限批准及费用不能与 Claude 网页默认等同 |
| 13 | **Cursor** | 编程开发 | Cursor / Anysphere（主体待核验） | [官方入口 ↗](https://cursor.com/) | 模型费用及套餐权益须查最新价格；不保证第三方模型全部包含 |
| 14 | **GitHub Copilot** | 编程开发 | GitHub | [官方入口 ↗](https://github.com/features/copilot) | 组织许可和编辑器版本可能限制功能；生成代码需审查 |
| 15 | **Devin Desktop（原Windsurf）** | 编程开发 | Cognition | [官方入口 ↗](https://devin.ai/desktop) | 不要将桌面产品和云端 Devin 代理的额度、授权混同 |
| 16 | **Google AI Studio** | 编程开发 | Google | [官方入口 ↗](https://aistudio.google.com/) | 免费试验额度与生产 API 价格不同；地区、数据使用条款必须核对 |
| 17 | **Perplexity** | 搜索研究 | Perplexity | [官方入口 ↗](https://www.perplexity.ai/) | 存在引文错误及过时来源，不能把引用数量作为正确率 |
| 18 | **Gemini Notebook（原NotebookLM）** | 搜索研究 | Google | [官方入口 ↗](https://workspace.google.com/products/gemini-notebook/) | 来源覆盖、账户权限、文件上限及音频功能按当前文档确认 |
| 19 | **Elicit** | 搜索研究 | Elicit | [官方入口 ↗](https://elicit.com/) | 检索范围及提取可能遗漏，不替代完整系统综述 |
| 20 | **Consensus** | 搜索研究 | Consensus | [官方入口 ↗](https://consensus.app/) | 研究间存在异质性，不能把简化结论当作科学共识 |
| 21 | **Microsoft Copilot** | 办公翻译 | Microsoft | [官方入口 ↗](https://copilot.microsoft.com/) | 工作账户、许可和租户权限决定办公数据访问范围 |
| 22 | **Notion AI** | 办公翻译 | Notion | [官方入口 ↗](https://www.notion.com/) | 成员权限、工作区数据和外部连接器须单独管理 |
| 23 | **Gamma** | 办公翻译 | Gamma | [官方入口 ↗](https://gamma.app/) | 网页演示与 PPTX 可编辑性可能不同；不虚构统计数据 |
| 24 | **DeepL** | 办公翻译 | DeepL | [官方入口 ↗](https://www.deepl.com/) | 敏感文档须核对数据处理及订阅条款；译文需人工复核 |
| 25 | **Grammarly** | 办公翻译 | Grammarly（品牌主体待核验） | [官方入口 ↗](https://www.grammarly.com/) | 插件权限、数据处理及收费权益以当前条款为准 |
| 26 | **Ollama** | 本地与自动化 | Ollama | [官方入口 ↗](https://ollama.com/) | 本地运行不等于所有扩展及请求均离线；模型许可及硬件需核对 |
| 27 | **LM Studio** | 本地与自动化 | LM Studio | [官方入口 ↗](https://lmstudio.ai/) | 支持平台、架构及模型格式取决于版本；本地 API 不应未经授权暴露 |
| 28 | **Hugging Face** | 本地与自动化 | Hugging Face | [官方入口 ↗](https://huggingface.co/) | 平台上有第三方上传内容，不代表全部经过官方安全审核 |
| 29 | **OpenRouter** | 本地与自动化 | OpenRouter | [官方入口 ↗](https://openrouter.ai/) | 模型提供商、数据路由及政策变化需单独确认；不公开 API 密钥 |
| 30 | **Dify** | 本地与自动化 | Dify | [官方入口 ↗](https://dify.ai/) | 自托管与云端服务条款不同；模型费用和数据访问不能忽略 |
| 31 | **n8n** | 本地与自动化 | n8n | [官方入口 ↗](https://n8n.io/) | 自托管许可证与云端计费不同；不得自动发布未经审核文章或暴露凭据 |

---

## 三、通用对话助手（9 款）：海外低风控隔离 vs 国内直连双轨分工

通用对话平台构成了绝大多数用户的第一入口，但它们在网络架构、账号政策与授权体系上恰好横跨「海外合规强风控」与「国内直连零代理消耗」两大阵营。

### 3.1 海外对话平台（ChatGPT、Claude、Gemini、Grok）的地区与风控边界

1. **ChatGPT**（OpenAI）与 **Claude**（Anthropic）：这两款平台对出口 IP 所属国家与历史风控评分高度敏感。首先，中国香港并不在两家官网常规网页端服务支持区之内——结合本站归档的 [光速云 2026-08-19 实测取证](/brands/guangsuyun/speedtest/)，香港节点在 Shadowsocks 批次下针对 OpenAI 普遍仅显示 `仅APP(HK)`，而在网页端直接受阻。其次，千万不要将 ChatGPT 或 Claude 放入 `url-test` 短周期自动切换或 `load-balance` 负载均衡策略组，因为会话中途在美、日、新之间跳变 IP 极易触发安全盾拦截甚至封号。正确策略是锁定日本 `LOW(9)` 或美国 `LOW(1)` 的单选固定节点。同时牢记：**网页订阅会员并不包含开发者 API 余额**，年龄、组织管理员策略与支付方式合规均独立于网络线路生效。
2. **Gemini（Google）**：Google 生态对入口分层极其细致——网页对话入口（`gemini.google.com`）、移动端 App、Google Workspace 集成企业能力以及开发者 API 分别遵循不同的国家、年龄与账户资质条件。在实测数据中，Google 对 IP 子网的地理校验尤为挑剔（例如 `EV-020` 至 `EV-022` 中同批日本与美国机房节点在 Gemini 探测中失败，唯有新加坡 `US-KOMI-NET-AS401243` 与马来西亚节点稳定放行）。因此建议为 Gemini 设立独立的地区策略组定向新加坡可用节点，切忌与日本/美国 ChatGPT 分组混用默认自动选路。
3. **Grok（xAI）**：访问独立官方入口 `grok.com` 时，需把它与 X 社交平台内部集成入口、会员权限等级以及品牌主体变动分开核实。由于社交媒体流本身充斥大量未核验转述与时效过期信息，Grok 检索到的社交动态绝不能直接当作客观证据，具体功能配额与主体条款应以官方当前实时页面公告为准。

### 3.2 国内对话平台（DeepSeek、Kimi、千问、豆包、腾讯元宝）的直连与授权边界

1. **DeepSeek（深度求索）**：兼具网页对话、编程推理与开发者 API，同时在开源社区发布了开放权重模型。在使用中必须分清三层边界：网页免费额度受限于官网实时并发调控；开发者平台按 Token 实际用量计费；而本地或私有云部署开放权重时，则需核对模型仓库本身的开源许可证，三者不能相互混用。
2. **Kimi（月之暗面）**：在长文档阅读、会议纪要梳理及中文多资料整理上具备显著直连效率优势。实务中需要注意两件事：单次支持的文件容量、格式及可用模型权限应以产品当前页面说明为准；同时严禁在未获公司信息安全授权的前提下，将包含客户隐私、合同底稿或涉密财务数据的文件直接上传至通用云端网页窗口。
3. **千问（Qwen，阿里巴巴）**：用户经常将「Qwen 开源模型家族的许可证」「网页版中文对话入口」「国际站入口」与「阿里云端模型开发平台」混为一谈。把开放权重模型的开源许可条款直接套用于网页端免费服务是典型的认知错误；四条入口的隐私政策、调用限流与商用边界各自独立。
4. **豆包（字节跳动）与腾讯元宝（腾讯）**：豆包适合中文日常创作与多模态交互，但网页、手机客户端、企业版与底层开发者 API 平台的能力和计费完全不同；腾讯元宝适合作为腾讯生态公开信息与中文问答入口研究，但切勿错误假定它可以无条件自动读取你微信、企业微信或腾讯文档里的全部受限私密数据，任何跨应用数据读写均受各自严格的授权范围限制。

在路由配置上，上述五款国内模型应全部在代理软件中配置 `DIRECT` 直连规则，详见 [Clash 分流规则配置详解](/clash/routing-rules/)。

---

## 四、编程开发与 AI IDE（7 款）：TUN 模式刚需与开发权限隔离

如果说对话助手只需要浏览器分流，那么 **OpenAI Codex、Google Antigravity、Claude Code、Cursor、GitHub Copilot、Devin Desktop（原Windsurf）与 Google AI Studio** 这 7 款编程开发工具，则直接考验代理客户端的内核接管深度与工程安全习惯。

### 4.1 为什么编程工具必须开启 TUN 模式并剥离香港出口

1. **终端 CLI 与后台子进程无法靠系统代理覆盖**：无论 **Claude Code** 还是 **OpenAI Codex**，其本质都是在终端里运行的高并发网络客户端；而 **Cursor**、**Devin Desktop（原Windsurf）** 与 **GitHub Copilot** 在打开代码仓库时，后台会拉起独立的语言服务器（LSP）、Git 同步子进程、索引切片上传任务以及本地 MCP 服务器。操作系统「系统代理」仅仅是写入了一组 HTTP/SOCKS 端口提示，大量 Node.js、Python、Go 与 Rust 运行时根本不会主动读取它，导致请求直接走本地宽带裸连境外接口并瞬间失败。解决之道是在 [Clash Verge Rev](/clients/clash-verge-rev/) 等现代客户端启用 **TUN 虚拟网卡模式**，在网络层统一接管所有进程流量。
2. **禁止与香港代码拉取节点混流**：不少开发者习惯把「拉取 GitHub」和「调用 AI 编程助手」放在同一条低延迟香港线路上。结果 GitHub 秒拉，但 Claude Code 与 Codex 瞬间报地区限制或触发高频人机盾。正确做法是通过域名规则把 `github.com` 留给高带宽港/新节点，而把 AI 推理域定向锁定至日本 `LOW(9)` 或美国 `LOW(1)` 固定策略组。

### 4.2 七款开发工具的独立边界与版本/授权陷阱

- **OpenAI Codex**（`github.com/openai/codex`）：重点核对终端工作流授权与执行模式。必须牢记 **ChatGPT 网页端订阅额度与 OpenAI API Key 计费相互独立**（若文档提供特定账号登录绑定亦须严格按官方实时文档核实）；此外，绝对禁止配置为免确认自动提交或自动部署到生产环境，所有补丁必须经人工 Review 与测试验证。
- **Claude Code**（`code.claude.com/docs/en/overview`）：面向代码仓库的终端及编辑器代理。使用前必须分清 CLI 登录方式、API Key 计费口径、每次本地 Shell 命令与文件写入的权限批准机制，不能把它默认等同于 Claude 网页版的免费或固定月费对话额度。
- **Google Antigravity**（`antigravity.google`）：覆盖桌面应用、CLI 及 IDE 扩展形态的代理式开发体系。由于模型支持列表、配额机制与工具执行权限会随账户类型及客户端版本演进，研究或排错时不可依赖过时截图下结论，应以当前官方说明与本地版本实际菜单为准。
- **Cursor**（`cursor.com`）：集代码编辑、项目上下文检索与代理协作为一体。消费者须定期核查官网最新定价页的快速请求额度、慢速队列规则与第三方模型计费政策，官方套餐并不保证自动无上限包含所有外部第三方新上线模型。
- **GitHub Copilot**（`github.com/features/copilot`）：与 GitHub 生态深度绑定，但个人版权限、企业组织策略许可（如管理员禁用特定代理或代码建议策略）以及本地 IDE 插件版本都会直接限制实际可用功能；所有自动生成代码同样存在逻辑缺陷或安全漏洞风险，不可跳过人工审查。
- **Devin Desktop（原Windsurf）**（`devin.ai/desktop`）：原 Windsurf 已由 Cognition 调整并更名为 Devin Desktop。搜索历史技术博客或插件配置教程时，务必标记版本与更名节点，并且绝不能把桌面版编辑器与云端独立运行的 Devin 代理的账户额度、授权体系混为一谈。
- **Google AI Studio**（`aistudio.google.com`）：定位为 Gemini API 的开发原型与提示词实验控制台。核心红线在于严格区分「免费试验层」与「绑定结算账户后的生产级 API 计费」——两者不仅费率不同，在部分地区对输入输出数据是否用于产品改进或人工审阅的数据使用条款也存在根本差异，导入真实业务数据前必须核对最新条款。

---

## 五、搜索研究与学术文献工具（4 款）：联网检索、引文核验与幻觉防御

在跨境资料研究与学术文献初筛环节，**Perplexity、Gemini Notebook（原NotebookLM）、Elicit 与 Consensus** 能够大幅压缩信息搜集时间，但它们共同存在一个致命风险：**「看起来有出处」不等于「结论真实可靠」**。

1. **Perplexity**（`perplexity.ai`）：主打实时联网检索与内联引用标注。日常使用中需通过合规支持的海外节点保障稳定搜索流，但必须保持清醒的编辑验证习惯——Perplexity 仍可能抓取到过时网页、营销软文或发生引文错位（把甲网页的数字安到乙来源头上），绝不能仅因为页面底下挂了十几个链接就直接采信回答，关键数字与法规条文必须点开原始出处核实。
2. **Gemini Notebook（原NotebookLM）**（`workspace.google.com/products/gemini-notebook/`）：核心价值在于将模型回答严格锚定在用户自主上传的 PDF、文档与网页来源中，原 NotebookLM 名称作为历史别名保留。使用前需对照当前文档核实三项约束：个人 Google 账号与 Google Workspace 企业账户的权限区别、单个笔记本允许导入的来源数量与字数上限，以及特定语种下音频概览等功能的地区与版本可用性。
3. **Elicit**（`elicit.com`）与 **Consensus**（`consensus.app`）：两款工具均聚焦学术论文检索与研究证据汇总。Elicit 擅长基于研究问题自动检索文献并抽取样本、方法、结论字段，但受限于底层开放索引覆盖范围与大模型字段提取误差，可能遗漏关键非开放获取论文或抽错统计数值，只能作探索性初筛，绝不替代严谨的学术系统综述（Systematic Review）；Consensus 能够按学术文献倾向展示对比结果，但不同医学、社科或工程实验之间存在强烈的样本与变量异质性，切勿将页面生成的简化摘要直接当作科学定论。

---

## 六、办公协作与多语言翻译工具（5 款）：组织租户权限与企业数据红线

在跨国团队文档处理、演示文稿制作与英文润色场景中，**Microsoft Copilot、Notion AI、Gamma、DeepL 与 Grammarly** 是最高频的五款工具。它们与代理网络和组织安全的交集主要体现在「权限域隔离」与「插件/桌面端数据处理条款」上：

- **Microsoft Copilot**（`copilot.microsoft.com`）：普通用户最容易混淆微软的三条独立产品线——面向个人的免费网页消费版 Copilot、依托企业 M365 许可才能联动 Word/Excel/Teams/Outlook 的 **Microsoft 365 Copilot**，以及面向代码仓库的 **GitHub Copilot**。能否检索公司内部文件完全取决于工作账户归属、授权许可等级与企业 IT 租户权限设置，与是否挂了海外代理节点毫无关系。
- **Notion AI**（`notion.com`）：作为深度嵌入 Notion 知识库的智能层，使用中需重点核查工作区成员权限边界（如访客、受限成员与管理员的不同可见域）以及外部第三方连接器（如 Slack、Google Drive 同步索引）的数据访问授权，避免误将未脱敏资料暴露给错误的工作区角色。
- **Gamma**（`gamma.app`）：用于快速生成网页演示卡片与汇报文稿。在工程与商务交付中需注意两点限制：第一，网页端互动演示效果与导出为 `.pptx` 文件后在本地 PowerPoint 中的版式兼容性与可编辑性往往存在差异，正式汇报前须提前导出复检排版；第二，绝不可保留或引用 AI 为填充版面而自动生成的虚假统计数据与伪造案例指标。
- **DeepL**（`deepl.com`）与 **Grammarly**（`grammarly.com`）：两者均深度涉及高频文本上传与浏览器/系统级扩展集成。使用 DeepL 翻译涉及商业机密、代码注释或未公开合同时，必须先核对免费版与付费专业版在服务端文本留存与模型训练上的条款差异，且专业术语仍须人工二次校对；使用 Grammarly 桌面端或浏览器插件时，其工作机制需要读取当前编辑框文本上下文，因此在安装前应检查插件权限范围、企业安全合规要求以及当前账户的收费权益边界。

---

## 七、本地推理、模型社区与自动化编排（6 款）：离线误区、代理配置与自托管安全

随着端侧算力提升与工作流引擎普及，越来越多开发者选择把 **Ollama、LM Studio、Hugging Face、OpenRouter、Dify 与 n8n** 组合起来构建半离线或混合式 AI 基础设施。但这个象限恰恰藏着最多「以为本地就绝对安全、以为自托管就完全免费」的误解。

1. **Ollama**（`ollama.com`）与 **LM Studio**（`lmstudio.ai`）：两者均主打在个人电脑本地加载开源大模型权重进行推理。但工程上必须看清三道边界：
   - **并非全流程绝对离线**：在执行 `ollama pull` 或在 LM Studio 内检索下载模型文件、检查软件更新或连接外部插件扩展时，依然高度依赖稳定的互联网连接，若在终端拉取海外模型镜像遇到限速或断流，仍需通过系统级 TUN 或环境变量接入稳定代理；
   - **模型许可证与商业使用条款各自独立**：软件可以零成本安装，但模型权重自带 Apache 2.0、MIT、Llama 社区许可或禁止商业用途条款（LM Studio 本身的商业组织使用条款也需按官网实时核验）；
   - **本地 API 端口切勿裸露公网**：无论是 Ollama 的本地服务端口还是 LM Studio 的 Local Server，开启兼容 OpenAI 接口供其他本地脚本调用时，**务必保持监听地址绑定在 `127.0.0.1`**，绝不能为了图省事绑定 `0.0.0.0` 并映射到公网或开放局域网，防止算力被匿名扫描盗刷。关于显存估算与本地部署详尽指南，可继续阅读 [免费 AI 入口与本地离线推理指南](/resources/free-ai-entry/)。
2. **Hugging Face**（`huggingface.co`）：作为全球开源模型与数据集的核心仓库，必须牢记**平台存在大量第三方个人与机构自由上传的内容，不代表所有模型文件与托管脚本都经过官方安全代码审计**。拉取权重时优先核对官方组织认证标识、优先采用防任意代码执行的 `.safetensors` 安全格式而非传统易被植入恶意载荷的 Pickle 格式，并警惕运行带有 `trust_remote_code=True` 标志的未审计自定义加载脚本。
3. **OpenRouter**（`openrouter.ai`）：提供统一接口路由多家商业与开源大模型，是对比测试不同模型质量与费率的利器。接入时必须单独核对每个底层上游提供商的数据路由区域、隐私留存承诺与实时价格波动（切勿混淆免费路由限流模型与按量付费路由），并在客户端工具（如 Dify、n8n 或 IDE 插件）中妥善隔离存储 API Key，严防写入公开 Git 仓库。
4. **Dify**（`dify.ai`）与 **n8n**（`n8n.io`）：两者分别是 LLM 应用编排与通用工作流自动化领域的代表。部署前首要分清「开源自托管版（Self-hosted）」与「官方云端 SaaS 版（Cloud）」在许可协议、按量计费与功能模块上的差异——自托管本身依然需要消耗你自己接入的大模型 API 额度或本地服务器算力，且必须对知识库连接器做好权限最小化管控；使用 n8n 串联博客、邮件或社媒工作流时，**严禁配置无人审核自动对外发布文章的流水线，也不得在导出的工作流模板中残存明文认证凭据**。

---

## 八、31 款 AI 工具实战分流规则与代理匹配速查

把上述 31 款工具放进真实网络环境运行，最省心的配置方式是在 Mihomo（Clash Meta）核心里按照「直连省流」「固定低风控」「新加坡隔离」「高带宽开发」四条通道拆分，避免一条链路同时扛下所有冲突需求：

| 流量归属分组 | 涵盖的工具与关联域名 | 推荐代理策略与地区选择 | 客户端接管模式与关键注意事项 |
|---|---|---|---|
| **国内直连分组（`DIRECT`）** | DeepSeek、Kimi、千问、豆包、腾讯元宝及国内镜像源 | 不经过代理，直接本地宽带直连 | 节省代理月度流量，确保中文办公低延迟，避免国内账号异地风控 |
| **美/日低风控固定分组** | ChatGPT、Claude、OpenAI Codex、Claude Code、Cursor、Grok | 固定 `select` 单选 **日本 `LOW(9)`** 或 **美国 `LOW(1)`** | 严禁开 `load-balance`；编码终端必须启用 **TUN 模式**；避开香港出口 |
| **新加坡隔离分组** | Gemini、Gemini Notebook、Google AI Studio | 定向锁定 **新加坡** 实测解锁节点（如 `AS401243`） | 依据 `EV-020` 至 `EV-022` 实测，与美/日分组分离可避免 Gemini 地区拦截 |
| **高速通用开发分组** | GitHub Copilot、Hugging Face、Perplexity、Elicit、Consensus、Notion AI、Gamma、DeepL、Grammarly、OpenRouter | 视所属组织与速度优选 **日本 / 新加坡 / 香港（非 OpenAI/Claude/Gemini 域）** | 大体重权重下载前先核对机场套餐余量与节点倍率（优选 `×1` 倍率节点） |
| **本地回环豁免分组** | Ollama、LM Studio、自托管 Dify / n8n 本地服务 | 写入 `fake-ip-filter` 与 `IP-CIDR,127.0.0.0/8,DIRECT` | 防止虚假 IP 池劫持本地回环通信；确保外部监听端口未对公网裸露 |

如需查看可复制粘贴的完整 Mihomo YAML 规则写法及 `fake-ip-filter` 内网豁免清单，请继续阅读 [AI 办公与编程开发机场选型实战](/scenes/ai-office/) 与 [ChatGPT / Claude / Gemini 网络条件排查](/scenes/chatgpt-claude-gemini/)；若你更关心零预算试用入口或本机离线部署显存计算，可直达 [免费 AI 使用入口与本地离线模型推理工具指南](/resources/free-ai-entry/)。

---

## 九、AI 工具高频网络与账户故障排查速查表

在使用上述 31 款 AI 工具时，绝大多数报错并不是工具本身宕机，而是网络代理模式、DNS 缓存、会话跨国跳变或账单口令误混所致。对照下表可在两分钟内完成自检定位：

| 高频报错或异常现象 | 底层真实诱因定位 | 对应立即可执行的修复动作 |
|---|---|---|
| **网页提示当前国家或地区不可用** | 出口节点落在香港或不受支持的国家区域，或浏览器缓存残留了先前香港 IP 写入的地区会话标记 | 将对应 AI 域名固定分流至日本、美国或新加坡支持区域；清理目标站点 Cookie 与 LocalStorage 后开启无痕窗口重新登录 |
| **浏览器正常但终端 CLI 直接超时报错** | 仅开启了 HTTP 系统代理，终端中的 `Claude Code`、`OpenAI Codex` 或后台语言服务器未读取系统代理环境变量 | 在客户端内安装服务模式并开启 **TUN 虚拟网卡模式**；或临时在当前终端会话导入代理环境变量并在使用完后撤回 |
| **Cloudflare 人机盾无限循环或强退账号** | 会话期间开启了负载均衡或短周期测速组，引发 IP 在多个国家和不同 ASN 之间频繁切换；或当前出口共享人数过多风控值过高 | 改用单一国家 `select` 手动固定节点，优先筛选实测低风险段（如美国 `LOW(1)` 或日本 `LOW(9)`），切忌几分钟内连续乱切多个地区 |
| **购买了网页端会员但 CLI 或接口报额度不足** | 混淆了网页消费级订阅权益与开发者平台 API 按量计费账户，两者账单系统完全相互独立 | 登录对应服务商开发者控制台核查 API Key 独立余额与消费限额，按官方最新文档确认该 CLI 工具所需的计费认证方式 |
| **Gemini 网页打不开而同节点的 ChatGPT 正常** | Google Gemini 对特定机房 IP 广播段的地理与信誉校验策略独立于 OpenAI，且网页、App 与 Workspace 政策不同 | 在 Mihomo 中将 `gemini.google.com` 等域名拆入独立规则组，并参照实测记录定向指派至稳定放行的新加坡节点 |
| **本地运行 Ollama 或连接 Docker MCP 异常** | `fake-ip-filter` 遗漏了回环地址与内网开发域名，导致本机组件相互访问时拿到虚假 IP 地址并被送入远程隧道 | 在 DNS 配置中完整放行 `localhost`、`127.0.0.1`、`*.local` 与 `host.docker.internal`，同时将内网 CIDR 网段置顶直连 |

当你按上表排除全部本地和规则原因后，如果仍然遇到极慢响应或间歇性断流，建议直接转向 [免费网络测速、延迟与 DNS 诊断工具](/resources/network-diagnostics/) 测量出口实时抖动与丢包率，并参照 [机场能连通但下载慢五步排查法](/help/slow-speed-diagnosis/) 定位线路或节点瓶颈。
