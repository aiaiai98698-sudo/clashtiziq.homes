# clash梯子全（`https://clashtiziq.homes`）V6.0 上线前 SEO / GEO / AEO 基础设施验收与交付报告

> 生成日期：`2026-12-17`
> 执行模式：V2.0 只读审计基线复用 + V6.0 上线前基础设施加固与验证（未执行擅自 `git push`、生产部署或线上引擎主动提交）
> 当前综合状态：**本地生产候选全部通过（PASS），线上/平台侧待部署（AWAITING_DEPLOYMENT）**

---

## 【网站】基础定位与唯一主推规范

- **正式域名**：`https://clashtiziq.homes`
- **品牌名称**：`clash梯子全`
- **网站语言**：`zh-CN`（简体中文）
- **技术架构**：VitePress `1.6.4` + Vue 3 + TypeScript + Markdown + Pagefind `1.6.0`（静态输出 `docs/.vitepress/dist/`）
- **唯一主推品牌**：`guangsuyun`（光速云），优惠码 `AMM`，推广链接严格保持 `https://sahude.gsyvipaff.com/#/?code=keqgvT5Y`，`4` 个可售核心套餐按月付、年付、一次性顺序展示；无第二主推品牌，无 AI 短剧/漫剧推广内容。
- **联系方式**：TG `@XXFF555333`

---

## 【URL】全站路由、Clean URL 与多环境矩阵

### 1. 页面与索引分配清单

- 静态 HTML 总数：**`147` 个**（对应 `146` 篇 Markdown 源文件 + VitePress 生成页面）
- 可索引页面总数：**`145` 个**（均带 `<meta name="robots" content="index, follow">` 且全部纳入 `sitemap.xml`）
- 明确 `noindex` 页面：**`2` 个**（`/search/` 站内搜索页、`/404.html` 错误页，均输出 `noindex, nofollow` 且已从 `sitemap.xml` 排除）
- URL 盘点文件：完整路由表见 [reports/site-url-inventory.csv](site-url-inventory.csv) 及本次生成的全量校验 JSON [reports/prelaunch-seo-validation.json](prelaunch-seo-validation.json)。

### 2. 四环境验证矩阵（严格区分本地与线上）

| 环境层级 | 状态 | 实证说明 |
|---|---|---|
| **1. 开发/暂存环境（`INDEXABLE=false`）** | **PASS（已实测）** | 实测 `INDEXABLE=false node scripts/sync-public-files.mjs` 生成 `Disallow: /`；`INDEXABLE=false` 独立构建输出 `<meta name="robots" content="noindex, nofollow">`；验证后已立即清理临时目录并恢复生产默认 `INDEXABLE=true` |
| **2. 本地生产候选环境（`dist/`）** | **PASS（全部通过）** | `tsc`、数据校验、VitePress 构建、`postbuild`、Pagefind、`audit:seo`、`audit:content`、`audit:links`、`audit:prelaunch`、`run-tests`、`browser-qa`、4 种模拟爬虫 UA 校验全部 0 阻塞通过 |
| **3. 线上生产环境（`https://clashtiziq.homes`）** | **BLOCKED（待部署）** | 尚未绑定线上域名、SSL/TLS 证书及 CDN/Apache 服务器，公网真实 HTTPS 响应、Edge/Apache 实际响应头及真实跳转链需部署后验收 |
| **4. 搜索平台侧（Google / Bing / Baidu / 神马）** | **BLOCKED（待验证）** | 尚未写入真实站长验证码（`SITE_VERIFY_*`）与 IndexNow Key，未向真实搜索引擎提交 `sitemap.xml`；禁止虚构收录与展现数值 |

---

## 【SEO Head】页面级元标签、Canonical、OG 与结构化数据

- **Title 与 Description**：V2.0 发现的 `FIND-001`（2 页超长 Title）与 `FIND-002`（3 页超长 Description）已修复并随本次全站重建通过校验；`145` 个可索引页面具备唯一语义化 Title、Description、Canonical 与 `og:image`（5 张 `1200x630` PNG 卡片存于 `docs/public/og/`）。
- **结构化数据（JSON-LD）**：通过 `audit:seo` 全量扫描，`142` 个含 FAQ 的页面实现 `FAQPage` JSON-LD 与可见 DOM 文案 `0` 失配（`faqMismatches=0`）；未虚构任何 `AggregateRating`、虚假评论或库存标记。
- **外部与推广链接合规**：统一由 `docs/.vitepress/config.ts` Markdown 渲染钩子自动处理，`rel="nofollow sponsored noopener"` 覆盖全部推广链接，外部技术文档链接带 `rel="noopener noreferrer"`，推广链接旁保留合规利益披露。

---

## 【Sitemap】XML Sitemap 与 RSS Feed

- **XML Sitemap**（`docs/.vitepress/dist/sitemap.xml`，`20,259` 字节）：包含 `145` 个精确带尾部斜杠的规范 URL（如 `https://clashtiziq.homes/brands/guangsuyun/`），每个 URL 均携带真实文件对应的 `YYYY-MM-DD` 格式 `<lastmod>`，未伪造统一当前时间戳。
- **RSS Feed**（`docs/.vitepress/dist/rss.xml`，`19,834` 字节）：包含规范订阅条目与绝对链接。
- **HTML 网站地图**：站点内置全站导航与内容索引，全部 `145` 个可索引路由均可由内链到达（`orphans=0`）。

---

## 【Robots/抓取】`robots.txt` 与多爬虫模拟同态校验

- **生产版 `docs/public/robots.txt`**（`89` 字节）：
  ```text
  User-agent: *
  Allow: /
  Disallow: /search/

  Sitemap: https://clashtiziq.homes/sitemap.xml
  ```
- **4 爬虫 User-Agent 本地 HTTP 同态校验（仅证明本地静态构建返回一致性，不等同于线上真爬虫访问）**：
  - 测试对象：`Googlebot/2.1`、`bingbot/2.0`、`Baiduspider/2.0`、`Yisouspider/5.0`
  - 测试端点：`9` 类路径（`/`、`/brands/guangsuyun/`、`/recommend/`、`/robots.txt`、`/sitemap.xml`、`/rss.xml`、`/pagefind/pagefind.js`、`/og/default.png`、`/non-existent-404/`），共 `36` 次请求。
  - 结果：`8` 个有效路径全部返回 HTTP `200` 与精确 `Content-Type`，HTML 页面的静态源码均可不依赖 JS 直接解析出 `<h1>`、`rel="canonical"` 与 `<meta name="robots" content="index, follow">`；`/non-existent-404/` 返回 HTTP `404` 及 `noindex, nofollow`。

---

## 【内容】全站内容体量、深度分布与合规守护

- **Markdown 源文件**：`146` 篇，纯中文有效汉字 **`719,779` 字**。
- **核心深度达标情况**：
  - `13` 篇万字级旗舰支柱文章与光速云深度评测（`tenKArticles=13`）。
  - 所有 L1 / L2 专题中心、14 家重点品牌 A 级评测、7 个主流客户端深度教程均达到既有质量门槛，**本次 V6.0 未对任何已达标文章进行冗余重写或凑字修改**。
- **去重与格式零缺陷**：
  - 专题间最大相似度 **`0.007`**（`pricing/heavy/index.md` ↔ `pricing/monthly/index.md`，远低于同质化警戒线）。
  - 全站 `unparsedBold=0`（无未解析 `**`）、`dupH2=0`（无同页重复 `<h2>`）、无绝对本机路径泄露。
- **内容增长队列**（见 [reports/content-repair-queue.json](content-repair-queue.json)）：
  - 强制返工页面：**`0` 页**。
  - 可选扩充队列：**`19` 页**（均为已满足当前事实完整性、暂缺官方深度实测的 B/C 级普通品牌简明档案；待上线回收 GSC/Bing 曝光词后按真实数据渐进扩充）。

---

## 【内链】内部链接图谱与孤立页面审计

- 全站内部链接检测总数：**`12,406` 条**
- 站内死链：**`0`**
- 孤立页面：**`0`**
- 首页 → L1 一级专题 → L2 二级分类 → 品牌/客户端/教程/工具实体形成闭环互链。

---

## 【构建】工程验证、自动化测试、浏览器 QA 与部署配置检查

### 1. 本轮最新命令实测结果（全部 Exit 0）

| 命令 | 验证范围与最新输出 | 结果 |
|---|---|---|
| `npm run check` | TypeScript 类型检查 + `validate-data`：`34 brands, 214 plans, 28 clients, 24 evidences` | **PASS** |
| `npm run build` | `sync-public-files`（`indexable=true`）+ VitePress 构建（8.00s）+ `postbuild`（147 HTML / 145 Sitemap URL）+ Pagefind 1.6.0（`146 pages`, `112,572 words`, `zh-cn`） | **PASS** |
| `npm run audit:seo` | `totalHtml=147`, `indexable=145`, `sitemapUrls=145`, `faqPages=142`, `faqMismatches=0`, `pagefind=OK` | **PASS** |
| `npm run audit:content` | `mdPages=146`, `totalHanzi=719779`, `tenKArticles=13`, `maxHubSimilarity=0.007`, `unparsedBold=0`, `dupH2=0` | **PASS** |
| `npm run audit:links` | `routes=147`, `internalLinksChecked=12406`, `broken=0`, `orphans=0` | **PASS** |
| `npm run audit:prelaunch` | `indexable=true`, `totalHtml=147`, `sitemapUrls=145`, `blockers=0`, `optionalGrowthQueue=19` | **PASS** |
| `npm run test` | 定价换算公式、套餐排序、空值保护与实体完整性单元测试 | **PASS** |
| `npm run test:browser` | Playwright 实测 `10` 个视口（`320px–1920px`）`0px` 横向溢出、Pagefind（`18` 命中）、URL 参数化决策工具、TOC（`33` 项）+ 复制代码（`5` 块）、404 状态、`24` 张 WebP 证据缩略图、`0` JS 报错 | **PASS** |
| `npm run indexnow` | `--dry-run` 预览就绪：`145` 个规范 URL 待提交 | **PASS** |

### 2. 双平台部署基础设施就绪情况

- **Cloudflare Pages**（`docs/public/_headers` + `.node-version` + `package.json`）：
  - Node 22 零配置环境锁定。
  - 本次在 `scripts/sync-public-files.mjs` 为 `/og/*` 补充 `Cache-Control: public, max-age=2592000`；`/sitemap.xml` 与 `/rss.xml` 保持 `max-age=0, must-revalidate`；`/robots.txt` 为 `max-age=300`；`/assets/*` 为 `immutable`；**生产环境永不输出 `X-Robots-Tag: noindex`**。
- **Apache 静态主机**（`deploy/apache-vhost.conf` + `deploy/.htaccess`）：
  - 本次在 `deploy/.htaccess` 补充 `DirectorySlash On` 与 `index.html -> /` 的 `301` 规范目录重定向规则，消除 `/brands/guangsuyun/` 与 `/brands/guangsuyun/index.html` 潜在重复 URL 风险；同时保留 HTTPS/非 `www` 规范化及 `ErrorDocument 404 /404.html`。

---

## 【搜索平台】对接配置与状态摘要

- **配置指南**：详见 [reports/search-platform-setup.md](search-platform-setup.md)
- **钩子核验**：`docs/.vitepress/config.ts` 已就绪 `SITE_VERIFY_GOOGLE`、`SITE_VERIFY_BING`、`SITE_VERIFY_BAIDU`、`SITE_VERIFY_SHENMA` 环境变量注入；当前默认均未设置，源码中 **0 假占位符**。
- **数据回收就绪**：`scripts/import-gsc.mjs` 可将真实的 GSC / Bing CSV 导入 `data/keywords.json`，未导入前指标保持 `null`。

---

## 【发布门槛】放行决策结论

- **本地交付与基础设施门槛**：**PASS（`0` 阻塞项）**。可立即打包上传或连接 Git 至 Cloudflare Pages / Apache 生产主机。
- **V2.0 延续评分基线**：暂定健康分 `97.17 / 100`（加权覆盖率 `88.33%`），剩余开放项仅剩 `FIND-003`（P2：部分二三线品牌实测与条款数据客观缺口，已如实标注待核实）、`FIND-004`（P3：19 页可选 B/C 级扩充队列）、`FIND-005`（P1：`BLOCKED` 线上域名部署与平台验证）。

---

## 【需要用户人工完成】上线与后续操作清单

1. **推送代码并部署生产环境**：使用缓冲推送至 Git 仓库（`git -c http.postBuffer=524288000 -c http.version=HTTP/1.1 push ...`），在 Cloudflare Pages（或 Apache 主机）完成 `https://clashtiziq.homes` 绑定与 HTTPS 启用。
2. **线上实测验收**：访问线上域名核验 `robots.txt`、`sitemap.xml`、`rss.xml`、`/404/` 状态码及各页面响应头，确认无 CDN/WAF 误拦截爬虫或残留 `noindex`。
3. **完成 4 平台站长验证并提交 Sitemap**：按 [reports/search-platform-setup.md](search-platform-setup.md) 在 Google、Bing、百度、神马后台完成域名验证，如使用 HTML Meta 验证则填入 `SITE_VERIFY_*` 环境变量重新构建。
4. **启用 IndexNow 实时推送**：部署 `docs/public/<KEY>.txt` 后执行 `INDEXNOW_KEY=<KEY> node scripts/indexnow.mjs --submit` 提交全部 `145` 个规范 URL。
5. **14 天后回收搜索词并扩充品牌库**：导出真实 GSC/Bing 数据运行 `npm run gsc:import`，对照 `reports/content-repair-queue.json` 渐进补强高曝光品牌页。
