<div align="center">

<img src="docs/public/brand/logo.svg" alt="clash梯子全 Logo" width="236" height="52" />

# clash梯子全 · `clashtiziq.homes`

**查品牌、看价格、选客户端、比套餐、懂线路、避风险**

面向简体中文用户的 Clash 梯子推荐、机场品牌评测、订阅导航与网络消费决策平台

[![Architecture](https://img.shields.io/badge/Stack-VitePress%201.6%20%2B%20Vue%203%20%2B%20TS-4338CA?style=flat-square)](#技术架构与核心特性)
[![Search](https://img.shields.io/badge/Search-Pagefind%20zh--CN%20(112k%20words)-047857?style=flat-square)](#本地开发与全套验收命令)
[![Indexable](https://img.shields.io/badge/Indexable-true%20(Production%20Default)-059669?style=flat-square)](#一键部署与公网索引开启说明)
[![Deploy](https://img.shields.io/badge/Deploy-Cloudflare%20Pages%20%7C%20Apache%202.4-F38020?style=flat-square)](#一键部署与公网索引开启说明)
[![Node](https://img.shields.io/badge/Node.js-%3E%3D20%20(v22%20locked)-334155?style=flat-square)](#环境要求与快速启动)

[核心定位](#核心定位) · [核实规模表](#数据与内容规模经脚本核实) · [工程结构](#工程目录结构) · [本地命令](#本地开发与全套验收命令) · [部署上线](#一键部署与公网索引开启说明) · [SEO/GEO 基线](#搜索引擎验证与上线前验收报告)

</div>

---

## 核心定位

**clash梯子全**（`https://clashtiziq.homes`）采用原创「**全景订阅目录（Panoramic Subscription Atlas）**」简白科技编辑风设计，将零散的机场测评重构为「统一 JSON 数据底座 + Dark Network Observatory 可视化图表 + 11 项纯浏览器消费决策工具 + 静态可抓取知识长文」的消费研究系统。

- **唯一主推品牌**：`光速云`（优惠码 `AMM`，商业编辑展示位与客观实测数据严格物理隔离，所有推广入口均携带 `rel="nofollow sponsored noopener"` 并附带利益披露）
- **公网索引策略**：默认以 `INDEXABLE=true` 构建并输出 `Allow: /` 的 [`robots.txt`](docs/public/robots.txt) 与全量 `sitemap.xml`（仅 `/search/` 与 `404.html` 标记 `noindex, nofollow`）；私有预演环境可通过 `INDEXABLE=false` 一键切换为全站 `Disallow: /`
- **联系与勘误**：TG `@XXFF555333`

---

## 数据与内容规模（经脚本核实）

| 资产维度 | 最新核实规模 | 说明 |
|---|---:|---|
| 静态 HTML 页面 | **147 页** | `145` 个可索引规范页面 + `/search/`（`noindex`）+ `404.html`（`noindex`） |
| 有效中文正文字数 | **719,779 汉字** | 含 `13` 篇万字级旗舰支柱文 + `67` 个 `6,500+` 汉字二级群集 + `14` 家重点品牌 A 级深评 |
| 收录机场品牌实体 | **34 家** | `1` 家唯一主推 + `14` 家重点推荐 + `19` 家全库与历史档案 |
| 核对套餐记录 | **214 档** | 统一维护于 [`data/plans.json`](data/plans.json)，严格按月付 → 季/半年 → 年付 → 一次性排序 |
| 代理客户端档案 | **28 款** | 覆盖 Windows、macOS、Android、iOS/iPadOS、Linux、OpenWrt 六大系统与 Mihomo / sing-box 内核 |
| 原始实测截图证据 | **24 份** | 覆盖 `18` 家品牌（原图归档 + `640px` WebP 缩略图优化至 `2.44 MB`），显式 `width`/`height` 防 CLS |
| 消费决策交互工具 | **11 项** | 多品牌对比、预算计算、单价换算、流量估算、客户端匹配、购前风控与故障诊断，纯本地计算零隐私上传 |
| 全站内链与搜索索引 | **12,406 条 / 146 页** | `audit:links` 实测 `0` 死链、`0` 孤立页面；Pagefind 1.6.0 索引 `112,572` 词条 |
| 结构化数据（JSON-LD） | **142 页 FAQ 同步** | 多 `@type` 实体关联、`0` 虚假星级评分、`FAQPage` 与页面可见 `<h3>` DOM `0` 错位 |

---

## 技术架构与核心特性

1. **单一事实源驱动（Single Source of Truth）**：所有套餐价格、优惠码、客户端兼容矩阵与实测证据统一存储于 `data/*.json` 并受 `schemas/` 严格 TypeScript 类型约束，避免多处维护价格冲突。
2. **Dark Network Observatory 数据可视化**：以统一深色观测面板呈现套餐价格对比、单价散点与 24 份真实测试截图画廊；无实测数据的品牌严禁伪造测速曲线或跑分。
3. **GEO / AEO 答案优先架构**：核心章节采用 Answer-First 直答结构 + 1:1 同步 `FAQPage` JSON-LD + 静态 HTML 完整直出（不依赖客户端 JS 水合即可被 Googlebot / Bingbot / Baiduspider / Yisouspider / AI 搜索解析）。
4. **全平台排版与多视口零溢出**：统一代码块顶栏与 Shiki 高亮配色、平衡中英文标题换行、自适应桌面三栏结构与移动端抽屉/折叠大纲，通过 Playwright `320px–1920px` 全 `10` 视口零横向溢出验收。

---

## 工程目录结构

```text
clashtiziq.homes/
├── .node-version                  # 锁定 Node 22（适配 Cloudflare Pages 零配置构建）
├── package.json                   # engines (node >= 20)、构建与全链路审计脚本
├── components/                    # Vue 3 交互工具、图表观测面板、长榜单、套餐表与证据画廊
├── data/                          # 统一 JSON 数据底座（brands / plans / clients / keywords / evidence）
├── schemas/                       # TypeScript 数据结构与校验约束定义
├── deploy/                        # Apache 2.4 VirtualHost、.htaccess（含 301/DirectorySlash）与部署指南
├── docs/
│   ├── .vitepress/
│   │   ├── config.ts              # Clean URL、外链安全/赞助属性、站点验证环境变量钩子与 JSON-LD
│   │   ├── data/                  # 构建期与运行时类型化数据导出层
│   │   └── theme/                 # 原创简白编辑主题（HomePage / ArticleShell / SiteSidebar / tokens.css）
│   ├── public/                    # SVG 品牌资源、5 张 PNG OG 卡、24 份证据图、robots.txt、_headers
│   ├── brands/                    # 34 家机场档案 + 光速云 6 页深度集群
│   ├── clients/                   # 28 款代理客户端 + 6 平台指南
│   ├── recommend/ pricing/ clash/ scenes/ wiki/ help/ risks/ evidence/ tools/ resources/
├── scripts/
│   ├── sync-public-files.mjs      # 按 INDEXABLE 开关动态生成 robots.txt 与 Cloudflare _headers
│   ├── postbuild.mjs              # 自动写入真实 per-URL lastmod 的 sitemap.xml 与 rss.xml
│   ├── validate-data.mjs          # 套餐、实体关系、联盟参数完整性校验
│   ├── audit-seo.mjs              # 全站 Head、Canonical、JSON-LD 与 FAQ DOM 同步审计
│   ├── audit-content.mjs          # 汉字统计、10-gram 相似度去重、Markdown 语法纯度审计
│   ├── audit-links.mjs            # 全站 12,406 条内链与孤立路由排查
│   ├── audit-prelaunch-seo.mjs    # V6.0 上线前四支柱校验并输出待扩充队列
│   ├── run-tests.mjs              # 价格公式与边界保护单元测试
│   ├── browser-qa.mjs             # Playwright 10 视口与 Pagefind 端到端浏览器验收
│   ├── indexnow.mjs               # IndexNow 批量推送工具（默认 --dry-run）
│   └── import-gsc.mjs             # Google Search Console / Bing 查询词 CSV 安全导入工具
└── reports/                       # 资料审计、V2.0 预防性审计、V6.0 基础设施验收与站长配置指南
```

---

## 环境要求与快速启动

- **Node.js**：`>= 20`（推荐 Node `22`，根目录已提供 `.node-version`）

```bash
# 1. 安装依赖
npm ci || npm install

# 2. 本地开发预览
npm run dev
```

---

## 本地开发与全套验收命令

```bash
npm run check            # TypeScript 类型校验 + JSON 数据底座与实体一致性校验
npm run build            # 同步 robots.txt/_headers -> VitePress 静态构建 -> sitemap/rss -> Pagefind 索引
npm run preview          # 本地静态产物预览（默认 4173 端口）
npm run audit            # 串联执行 audit:seo + audit:content + audit:links + audit:prelaunch
npm run test             # 套餐单价公式、周期排序与空值保护单元测试
npm run test:browser     # Playwright 10 视口（320px–1920px）零溢出、搜索、工具与图片真实浏览器验收
npm run indexnow         # IndexNow 145 个规范 URL 推送演练（--dry-run，不发送外部请求）
npm run gsc:import       # 查看 GSC / Bing 真实查询数据导入用法（无输入时不改动关键词库）
```

> 若需生成**私有预演/灰度测试**构建（全站 `Disallow: /` 与 `noindex, nofollow`），可在独立构建环境中设置 `INDEXABLE=false npm run build`；正式上线构建请勿设置 `INDEXABLE=false`。

---

## 一键部署与公网索引开启说明

### 方案一：Cloudflare Pages（推荐，零配置直接连接本 GitHub 仓库）

仓库已满足 Cloudflare Pages 自动识别与生产索引默认规范：

| 配置项 | 值 |
|---|---|
| **Build command** | `npm run build` |
| **Build output directory** | `docs/.vitepress/dist` |
| **Node.js 版本** | 自动读取 `.node-version`（`22`） |
| **生产环境索引开关** | 默认 `INDEXABLE=true`（已启用 `Allow: /` 与 `index, follow`，`_headers` 不含 `X-Robots-Tag: noindex`） |

#### 站长平台验证环境变量（零占位符按需注入）

在 Cloudflare Pages **Settings → Environment variables → Production** 中按需填入各平台真实验证码后触发重新构建：

- `SITE_VERIFY_GOOGLE` → 输出 `<meta name="google-site-verification" content="...">`
- `SITE_VERIFY_BING` → 输出 `<meta name="msvalidate.01" content="...">`
- `SITE_VERIFY_BAIDU` → 输出 `<meta name="baidu-site-verification" content="...">`
- `SITE_VERIFY_SHENMA` → 输出 `<meta name="shenma-site-verification" content="...">`

### 方案二：Apache 2.4 静态主机

将 `npm run build` 生成的 `docs/.vitepress/dist/` 上传至站点根目录，配合 [`deploy/apache-vhost.conf`](deploy/apache-vhost.conf) 与 [`deploy/.htaccess`](deploy/.htaccess)（已内置 HTTPS / 规范域名 301、`DirectorySlash On`、`index.html -> /` 规范重定向、`ErrorDocument 404 /404.html`、Gzip 与缓存头）。详细步骤见 [`deploy/DEPLOY.md`](deploy/DEPLOY.md)。

---

## 搜索引擎验证与上线前验收报告

- 上线前 V6.0 总报告：[`reports/prelaunch-final-report.md`](reports/prelaunch-final-report.md)
- 站长平台提交与 IndexNow 手册：[`reports/search-platform-setup.md`](reports/search-platform-setup.md)
- 全站 147 路由逐页校验清单：[`reports/prelaunch-seo-validation.json`](reports/prelaunch-seo-validation.json)
- V2.0 预防性全站 SEO/GEO/AEO 审计：[`reports/Preventive_SEO_Audit_Report.md`](reports/Preventive_SEO_Audit_Report.md)

---

## 维护与推送约定

本项目包含大量原始测速截图资产（`docs/public/evidence/`），通过 HTTPS 推送至 GitHub 时建议使用大容量缓冲参数以防止传输中断：

```bash
git -c http.postBuffer=524288000 -c http.version=HTTP/1.1 push -u origin main
```
