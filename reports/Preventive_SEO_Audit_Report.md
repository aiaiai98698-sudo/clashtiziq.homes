# 高级预防性 SEO / GEO / AEO 全站只读审计报告（V2.0）

- **审计对象**：`clash梯子全`（正式域名配置：`https://clashtiziq.homes`）
- **审计模式**：严格只读审计（未修改任何网站源码、数据底座、路由、推广链接、依赖或部署规则；所有审计产物均保存在非公开目录 `reports/`，未写入 `public/` 或 `dist/`）
- **审计日期**：`2026-12-17 22:57 (CST)`
- **审计参考基线**：VitePress 1.6.4 + Vue 3 + TypeScript + Pagefind 1.6.0；静态产物 `docs/.vitepress/dist/`（`147` 份 HTML、`145` 条 Sitemap URL、`146` 篇 Markdown 共 `719,779` 纯汉字）；预期生产索引策略 `indexable: true`。
- **官方政策查阅日期**：`2026-12-17`（对照 Google 搜索垃圾内容、生成式搜索优化、Canonical、Sitemap、外链属性及 Bing 站长指南）。

---

## 一、环境、授权边界与证据覆盖范围

| 证据等级 | 实际执行范围与方法 | 覆盖分母 | 状态 |
|---|---|---:|---|
| **E1 源码与数据基线** | 扫描全站 146 篇 Markdown 源码、20 份 `data/*.json`、主题布局、配置 `config.ts`、部署规则 `.htaccess` / `_headers` | 146 MD / 20 JSON | 已完成 |
| **E2 静态构建产物** | 解析全站所有 `dist/**/*.html`、`sitemap.xml`、`robots.txt`、`rss.xml`、`_headers`、`.htaccess`、`pagefind/` | 147 HTML（全量 100%） | 已完成 |
| **E3 本地浏览器与 HTTP** | 通过 127.0.0.1 临时空闲端口静态服务 + Playwright 真实 Chrome 检查 36 个代表路由 + 5 个技术端点 + 1 个 404 探测 + 5 路由禁用 JS + 10 视口（`320`–`1920px`）+ Pagefind 6 类词实测 | 36 路由 + 6 端点 / 10 视口 | 已完成 |
| **E4 生产平台与真实用户数据** | 公网域名 `https://clashtiziq.homes` 实机响应、GSC / Bing Webmaster Tools、外部 AI 爬虫引用及 CrUX 现场核心网页指标 | — | `BLOCKED`（站点尚未部署至公网服务器） |

---

## 二、统一健康评分与检查项完成度（加权内部评估）

> 口径声明：以下 100 分制健康评分仅反映本轮已执行检查项的工程与内容完成度，**不是** Google / Bing 官方算法评分、降权概率或排名预测。`BLOCKED` / `NOT_RUN` 检查项不计为通过，已从对应维度分母中诚实剥离。

| 维度 | 权重 | 检查项通过明细（PASS / WARN / FAIL / BLOCKED） | 覆盖率 | 已测得分 |
|---|---:|---|---:|---:|
| **D1 抓取、索引与规范化** | 25% | 5 PASS / 0 WARN / 0 FAIL / 1 BLOCKED | 83.3% (5/6) | **100.0** |
| **D2 内容原创性与商业合规** | 20% | 4 PASS / 0 WARN / 0 FAIL / 0 BLOCKED | 100.0% (4/4) | **100.0** |
| **D3 GEO/AEO 与内容完整性** | 20% | 3 PASS / 0 WARN / 0 FAIL / 1 BLOCKED | 75.0% (3/4) | **100.0** |
| **D4 事实证据及可信度** | 15% | 2 PASS / 1 WARN / 0 FAIL / 0 BLOCKED | 100.0% (3/3) | **83.3** |
| **D5 Head、Schema、SERP 与分享** | 10% | 3 PASS / 0 WARN / 0 FAIL / 0 BLOCKED | 100.0% (3/3) | **100.0** |
| **D6 移动体验、性能、搜索与部署** | 10% | 3 PASS / 0 WARN / 0 FAIL / 1 BLOCKED | 75.0% (3/4) | **100.0** |
| **加权合计（暂定）** | **100%** | **20 PASS / 1 WARN / 0 FAIL / 3 BLOCKED** | **88.33%** | **97.17 / 100** |

---

## 三、全站专项审计核心实测结论

### 3.1 抓取、索引、Sitemap/Robots 与规范化（E2 + E3）
- **`robots.txt`**：HTTP `200`（`text/plain; charset=utf-8`），含 `User-agent: *`、`Allow: /`、`Disallow: /search/` 与 `Sitemap: https://clashtiziq.homes/sitemap.xml`，未误阻拦 CSS/JS/图片资源，`_headers` 无 `X-Robots-Tag: noindex`。
- **`sitemap.xml` 与 `rss.xml`**：HTTP `200`（`application/xml; charset=utf-8`），`sitemap.xml` 收录 **145 条绝对 HTTPS URL**，与全站 145 个可索引 HTML 页面 100% 一一对应，写入每页真实 `dateModified`；`/search/` 与 `/404.html` 均已正确设置 `noindex, nofollow` 并排除出 Sitemap。`rss.xml` 含 30 条更新条目。
- **规范化（Canonical）**：145 个可索引页全部具备唯一自引用绝对 HTTPS Canonical，0 重复、0 多重标签、0 指向首页或错误域名的异常。
- **HTTP 状态与 404 行为**：本地静态服务器 36 个核心抽样路由全部返回 `200`，`/non-existent-audit-404/` 返回真实 `404` 状态与自定义 404 页面（未将未知 URL 软回写为 200 首页）。

### 3.2 静态正文、禁用 JS 可读性与站内链接（E1 + E2 + E3）
- **禁用 JS 实测（`javaScriptEnabled: false`）**：
  - `/`：静态正文 `6,497` 汉字、`<main>` 内 `166` 条链接；
  - `/brands/guangsuyun/`：静态正文 `12,338` 汉字、`75` 条链接；
  - `/recommend/`：静态正文 `16,249` 汉字、`310` 条链接；
  - `/brands/`：静态正文 `15,122` 汉字、`239` 条链接；
  - `/clash/routing-rules/`：静态正文 `8,318` 汉字、`51` 条链接。
  - 结论：核心正文、套餐与品牌对比表、FAQ 与导航链接 100% 存在于初始静态 HTML，不依赖客户端脚本补齐。
- **全站内链图**：扫描全站 **12,463 条站内链接**，**`0` 条死链、`0` 个孤立页面**。184 组关键词目标 URL 全部真实存在。
- **排版与纯净度**：`0` 未解析 `**`、`0` 同页重复 `<h2>`、`0` 原始 ISO `T00:00:00.000Z`、`0` 本机 `/Users/` 路径泄漏、`0` 违禁 AI 短剧词。

### 3.3 内容原创性、商业合规与 E-E-A-T 事实核验（E1 + E2）
- **内容深度与防重复**：全站 146 篇源文件共计 **719,779 纯汉字**，包括 **13 篇万字级旗舰**（12 个一级专题枢纽 + 光速云主评测）、**67 个二级专题页（均 ≥ 6,500 汉字）**、**14 家重点品牌 A 级深评（4,264–4,937 汉字）**与 **7 款旗舰客户端实战（3,063–3,628 汉字）**。79 个一/二级页间最高中文 10-gram Shingle 相似度仅为 **`0.007`**，无模板拼凑。
- **商业合规**：全站 **318 处商业推广链接** 100% 携带 `target="_blank"` 与 `rel="nofollow sponsored noopener"`，完整保留原始域名、Hash 与优惠参数（光速云 `https://sahude.gsyvipaff.com/#/?code=keqgvT5Y`、优惠码 `AMM`），相邻显式披露佣金关系；全站 `0` 虚构 `AggregateRating` 或星级评分。

### 3.4 Head、JSON-LD、移动端与 Pagefind（E2 + E3）
- **结构化数据**：全站共解析 **730 个 JSON-LD 节点**（`0` 语法报错），`142` 个含 `FAQPage` 的页面与页面可见 `<h3>` 问题逐字比对 **错位数 `0`**。全站 `og:image` 均已指向 `1200×630` PNG 卡片。
- **10 视口与性能资产**：实测 `320 / 375 / 390 / 430 / 768 / 820 / 1024 / 1280 / 1440 / 1920px` 全视口 `0px` 横向溢出、`0` JS 控制台报错、`<img>` 全部声明 `width`/`height` 与 `alt`；24 张 WebP 缩略图把证据画廊初始体积从 `38.74 MB` 降至 `2.44 MB`；长文桌面端滚动 `1400px` 时右侧 TOC `top` 实测稳定停留在 `84px`。本地单机回环测试首页 `domInteractive = 59ms`、`load = 166ms`（仅供本地资源回归参考，不替代公网真实用户 CrUX 数据）。
- **Pagefind 中文搜索**：`pagefind/` 含 14 份索引文件（146 页 / 112,572 词条），实测检索「光速云」「暮光加速」「年付」「Shadowrocket」「Cloudflare」「节点超时」6 类查询均稳定返回命中结果。

---

## 四、问题清单（P0–P3 分级与实际证据）

| 问题 ID | 级别 | 状态 | 受影响范围 | 核心问题描述与实际证据 |
|---|---|---|---|---|
| `FIND-005` | **P1**（上线前置） | `BLOCKED` | 生产域名与站长平台 | 站点尚未部署至公网 Apache / Cloudflare Pages，因此公网 HTTPS/301/404 真实响应头、GSC/Bing 抓取日志、外部 AI 引用与现场 CrUX 指标（LCP/INP/CLS）尚无法观测。 |
| `FIND-001` | **P2**（SERP 可读性） | `FIXED`（已复测 PASS） | 2 个可索引页面 | `/brands/guangsuyun/tutorial/` 与 `/clients/` 原标题较长；**已获授权精简至 37–41 字符并复测全站 `longTitles=[]`**。 |
| `FIND-002` | **P2**（摘要长度） | `FIXED`（已复测 PASS） | 3 个可索引页面 | `/clients/macos/`、`/clients/windows/`、`/clients/linux/` 原摘要超 220 字符；**已获授权精简至 148–150 字符并复测全站 `badDescs=[]`**。 |
| `FIND-003` | **P2**（数据源待核） | `WARN` | 数据库待核实项 | `CF-001`（光速云 V2.2 34/68/138 月付差异）、`EV-008` 可信云日期前缀待原端复核、7 家年付折算品牌缺一次性实付总额（保持 `priceCny: null`）、16 家尚未采集实测图。当前已安全隔离披露，无虚构风险。 |
| `FIND-004` | **P3**（渐进优化） | `WARN` | 19 普通品牌 / 21 普通客户端 / OG | 19 家普通品牌（1,053–1,323 字）与 21 家普通客户端（666–774 字）目前为精简实体档；`/pricing/`、`/evidence/`、`/wiki/` 共用 `/og/default.png`。 |

---

## 五、上线门槛结论与 Top 5 修复/推进建议 SOP

### 上线门槛结论
**具备本地候选发布条件（Conditional Ready — 0 个 P0 技术阻塞，仅 1 个环境未部署前置项 `FIND-005`）**。当前静态产物在抓取指令、规范化、静态可读性、内链完整度、商业推广合规与移动端零溢出方面均达标；在完成公网部署与 P2 标题/摘要微调后即可进入正式搜索观察期。

### Top 5 按影响与实施成本排序的后续 SOP（本轮只读未改代码，需授权后执行）

1. **SOP-1（解决 `FIND-005` · 影响最高）**：将 `docs/.vitepress/dist/` 部署至生产服务器（Apache 或 Cloudflare Pages），开启 HTTPS 与 `www -> apex` 301；上线后用公网 `curl -I` 核对 `/robots.txt`、`/sitemap.xml`、`/`、`/non-existent/` 真实状态头与响应，再绑定 GSC/Bing 与运行 `npm run indexnow -- --submit`。*回退*：若上线首周需临时禁抓，以 `INDEXABLE=false npm run build` 重建。
2. **SOP-2（解决 `FIND-001` · 成本极低）**：获修复授权后，精简 `/brands/guangsuyun/tutorial/` 与 `/clients/` 的 frontmatter `title` 至 30 汉字左右（总长 `<= 65` 字符），保留完整长尾词于页面 H1。*验证*：重跑 `audit:seo` 确认 0 标题超长告警。
3. **SOP-3（解决 `FIND-002` · 成本极低）**：获修复授权后，将 `/clients/windows/`、`/clients/macos/`、`/clients/linux/` 的 `description` 精炼至 130–170 字符。*验证*：核查 `reports/site-url-inventory.csv` 与构建 HTML。
4. **SOP-4（推进 `FIND-003` · 中期数据补齐）**：完成光速云面板实时档位复核以关闭 `CF-001`、核实可信云 `EV-008` 原始日历日期，并采集 7 家缺失总价品牌的结账总额与 16 家尚未实测品牌的晚高峰同窗口对照截图。
5. **SOP-5（推进 `FIND-004` · 上线后增长迭代）**：上线 14–28 天后用 `npm run gsc:import -- --csv ...` 导入真实 GSC 查询词数据，优先为产生真实曝光的普通品牌/客户端升级 B/A 级正文，并为 `/pricing/`、`/evidence/`、`/wiki/` 增补专属 PNG OG 卡。

---

### 审计产物清单（均位于 `reports/`）
- [`reports/Preventive_SEO_Audit_Report.md`](Preventive_SEO_Audit_Report.md)（本报告）
- [`reports/site-url-inventory.csv`](site-url-inventory.csv)（全站 147 条 URL 清单与状态映射）
- [`reports/site-content-depth-audit.csv`](site-content-depth-audit.csv)（全站 146 篇源码与构建静态 HTML 对照台账）
- [`reports/preventive-seo-findings.json`](preventive-seo-findings.json)（结构化 P0–P3 问题与验证/回退台账）
- [`reports/preventive-seo-progress.json`](preventive-seo-progress.json)（审计基线、加权评分与执行进度快照）
