# 搜索引擎验证、提交与数据回收操作手册（`https://clashtiziq.homes`）

> 本文档严格遵守零占位符原则：站点源码和默认构建中**不预埋**任何伪造的验证码 `<meta>` 或虚拟 IndexNow Key。以下环境变量名称与 `docs/.vitepress/config.ts`、`scripts/indexnow.mjs`、`scripts/import-gsc.mjs` 一一对应，请在完成生产域名部署后按顺序操作。

---

## 一、生产上线前置准备（部署前确认）

1. **确认生产索引开关为默认开启**：
   - `docs/.vitepress/config.ts` 与 `scripts/sync-public-files.mjs` 默认采用 `process.env.INDEXABLE !== 'false'`，默认生成 `index, follow` 与 `Allow: /` 的 `robots.txt`。
   - 仅在私有预演/灰度域名构建时临时设置 `INDEXABLE=false`；正式域名构建时**不要**设置 `INDEXABLE=false`。
2. **部署平台选择（双兼容已就绪）**：
   - **Cloudflare Pages（推荐零配置）**：仓库根目录已提供 `.node-version`（`22`）及 `package.json`（`engines.node >= 20`），构建命令 `npm run build`（自动串联 `prebuild:assets` 与 `postbuild` / Pagefind），输出目录 `docs/.vitepress/dist`，`docs/public/_headers` 已配置安全头及 `/og/*`、`/assets/*`、`/sitemap.xml` 缓存策略。
   - **Apache 静态主机**：使用 `deploy/apache-vhost.conf` 与随构建产物同步的 `deploy/.htaccess`（含 HTTPS/规范主机名 301、`DirectorySlash On`、`index.html -> /` 规范重定向、`ErrorDocument 404 /404.html`、Gzip/Brotli 与安全响应头）。

---

## 二、四大搜索引擎站长平台验证与环境变量注入

项目 `docs/.vitepress/config.ts` 已内置零占位符头部注入钩子（仅当对应环境变量存在且非空时输出 `<meta>` 标签）：

| 搜索引擎平台 | 对应环境变量 | 渲染的 `<meta>` 标签 | 官方控制台入口 |
|---|---|---|---|
| **Google Search Console** | `SITE_VERIFY_GOOGLE` | `<meta name="google-site-verification" content="...">` | <https://search.google.com/search-console> |
| **Bing Webmaster Tools** | `SITE_VERIFY_BING` | `<meta name="msvalidate.01" content="...">` | <https://www.bing.com/webmasters> |
| **百度搜索资源平台** | `SITE_VERIFY_BAIDU` | `<meta name="baidu-site-verification" content="...">` | <https://ziyuan.baidu.com/> |
| **神马搜索站长平台** | `SITE_VERIFY_SHENMA` | `<meta name="shenma-site-verification" content="...">` | <https://zhanzhang.sm.cn/> |

### 操作步骤

1. **优先尝试 DNS TXT 验证（如域名在 Cloudflare 管理）**：
   - Google Search Console 添加资源时优先选择 **Domain（网域）** 属性 `clashtiziq.homes`，按提示在 DNS 中添加 `TXT` 记录即可覆盖全协议与子路径，无需重新构建。
   - Bing 支持通过已验证的 Google Search Console 一键导入，也可使用 HTML Meta 标签或 `BingSiteAuth.xml`。
2. **HTML Meta 验证注入方法（若需 HTML 标签验证）**：
   - 在各平台选择“HTML 标签”验证并复制 `content="..."` 中的真实 Token。
   - 在部署平台环境变量（如 Cloudflare Pages → Settings → Environment variables → Production）中写入对应变量名（`SITE_VERIFY_GOOGLE`、`SITE_VERIFY_BING`、`SITE_VERIFY_BAIDU`、`SITE_VERIFY_SHENMA`），或本地构建前导出：
     ```bash
     export SITE_VERIFY_GOOGLE="你的真实GoogleToken"
     export SITE_VERIFY_BING="你的真实BingToken"
     export SITE_VERIFY_BAIDU="你的真实BaiduToken"
     export SITE_VERIFY_SHENMA="你的真实ShenmaToken"
     npm run build
     ```
   - 部署后在浏览器查看 `https://clashtiziq.homes/` 源码确认 `<meta>` 已输出，再回到平台点击“验证”。

---

## 三、Sitemap、Robots、RSS 与 IndexNow 提交清单

完成域名 HTTPS 上线并确认以下 4 个核心端点在公网返回 HTTP `200` 且内容正确后，再进行提交：

- 首页：`https://clashtiziq.homes/`（HTML `<meta name="robots" content="index, follow">`）
- 抓取指令：`https://clashtiziq.homes/robots.txt`（`User-agent: *` / `Allow: /` / `Disallow: /search/` / `Sitemap: https://clashtiziq.homes/sitemap.xml`）
- 站点地图：`https://clashtiziq.homes/sitemap.xml`（当前包含 `145` 个规范 URL 与真实 `lastmod`）
- RSS 订阅源：`https://clashtiziq.homes/rss.xml`

### 各平台提交说明

1. **Google Search Console**：
   - 进入 **索引 → Sitemaps**，提交 `https://clashtiziq.homes/sitemap.xml`。
   - 使用 **网址检查（URL Inspection）** 对首页 `/`、主推品牌 `/brands/guangsuyun/`、核心推荐 `/recommend/`、工具中心 `/tools/` 分别执行一次测试与请求编入索引。
2. **Bing Webmaster Tools & IndexNow**：
   - 在 Bing 站长后台提交 `https://clashtiziq.homes/sitemap.xml`。
   - **配置 IndexNow 主动推送**：
     1. 生成一个 32 位十六进制随机字符串作为 `KEY`（例如 `openssl rand -hex 16`）。
     2. 在 `docs/public/<KEY>.txt` 写入纯文本 `<KEY>` 后重新构建并部署，确保公网可访问 `https://clashtiziq.homes/<KEY>.txt`（返回 HTTP `200` 且正文等于 `<KEY>`）。
     3. 本地先运行预览脚本确认 URL 列表（安全演练，不发请求）：
        ```bash
        npm run indexnow
        ```
     4. 公网确认 `<KEY>.txt` 可访问后，再显式执行实时提交（推送 145 个规范 URL）：
        ```bash
        INDEXNOW_KEY="<你的真实KEY>" node scripts/indexnow.mjs --submit
        ```
3. **百度搜索资源平台**：
   - 若账号开放主动推送额度或普通收录 Sitemap 提交权限，提交 `https://clashtiziq.homes/sitemap.xml`（百度对未配对权限或新站可能存在配额限制，以实际后台权限为准）。
   - 同时关注百度移动落地页体验检测，确保移动端 `320px–414px` 首屏可读性与无弹窗遮挡状态保持一致。
4. **神马搜索站长平台**：
   - 完成域名验证后，在“数据提交 → Sitemap”处提交 `https://clashtiziq.homes/sitemap.xml`（或按平台支持格式提交）。

---

## 四、AI 搜索与 GEO/AEO 检索可见性说明

- 本站面向 Google、Bing、ChatGPT、Perplexity、Gemini、Microsoft Copilot 的优化建立在**静态 HTML 可直接抓取**（无须执行 JS 即可读取完整正文、H1–H3 层级、`730` 节点级/页级 JSON-LD、`142` 个与 DOM 同步的 `FAQPage` 及真实品牌事实表）之上，**不预设亦不承诺**任何 AI 产品的引用排名或推荐位置。
- 上线后请确保 WAF / Cloudflare Bot Fight Mode **不会误拦**主流合规搜索引擎抓取器（如 `Googlebot`、`bingbot`、`OAI-SearchBot`、`PerplexityBot`）。

---

## 五、上线后真实搜索数据回收流程（`import-gsc.mjs`）

严禁在 `data/keywords.json` 中填写虚构搜索量、点击率或排名。待站长平台积累真实数据后（建议上线后第 14 天与第 30 天各执行一次）：

1. 从 Google Search Console 导出 `Queries.csv`（或从 Bing Webmaster Tools 导出查询报表 CSV）。
2. 先执行演练检查匹配情况，再正式导入：
   ```bash
   node scripts/import-gsc.mjs --csv path/to/Queries.csv --source gsc --dry-run
   node scripts/import-gsc.mjs --csv path/to/Queries.csv --source gsc
   ```
3. 随后依据 `reports/content-repair-queue.json` 中的 19 个 B/C 级普通品牌可选扩充候选页，优先针对已经获得真实曝光与长尾查询词的品牌档案补充可核查实测与 FAQ，再执行 `npm run check && npm run build && npm run audit` 重新发布。
