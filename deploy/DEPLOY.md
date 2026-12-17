# clash梯子全（https://clashtiziq.homes）生产部署说明

## 一、生产构建目录

运行以下命令生成完整静态生产产物（含 `sitemap.xml`、`rss.xml`、`robots.txt`、`_headers`、`.htaccess` 与 `pagefind/` 中文全文索引）：

```bash
npm ci
npm run check
npm run build
npm run audit
npm run test
```

最终静态产物输出目录：`docs/.vitepress/dist/`

> 索引状态说明：默认开启生产收录（`INDEXABLE` 未设为 `false` 时自动输出 `index, follow` 与完整 `sitemap.xml`）。若需临时搭建私密测试站，请使用 `INDEXABLE=false npm run build`。

## 二、Apache 2.4 静态部署步骤

1. 启用必备模块：
   ```bash
   sudo a2enmod rewrite ssl headers deflate expires mime
   ```
2. 将 `docs/.vitepress/dist/` 同步至服务器 `/var/www/clashtiziq.homes/dist/`（`.htaccess` 会在 `postbuild` 阶段自动复制到产物目录）。
3. 复制 `deploy/apache-vhost.conf` 至 `/etc/apache2/sites-available/clashtiziq.homes.conf`，配置 Let's Encrypt HTTPS 证书并启用站点：
   ```bash
   sudo a2ensite clashtiziq.homes.conf
   sudo apache2ctl configtest && sudo systemctl reload apache2
   ```
4. 上线核验项：
   - 访问 `https://clashtiziq.homes/robots.txt` 返回 `200` 且指向 `https://clashtiziq.homes/sitemap.xml`；
   - 访问 `https://clashtiziq.homes/sitemap.xml` 与 `/rss.xml` 返回 `200`；
   - 访问 `https://clashtiziq.homes/pagefind/pagefind.js` 返回 `200`；
   - 访问不存在的随机路径返回真实 `HTTP 404` 及自定义 404 页面（且含 `noindex, nofollow`）。

## 三、Cloudflare Pages 零配置部署

仓库已内置 `.node-version`（`22`）、`package.json` `"engines": { "node": ">=20" }` 以及 `docs/public/_headers`：

- **构建命令**：`npm run build`
- **输出目录**：`docs/.vitepress/dist`
- **可选验证环境变量**（零占位符，未设置不输出）：`SITE_VERIFY_GOOGLE`、`SITE_VERIFY_BING`、`SITE_VERIFY_BAIDU`、`SITE_VERIFY_SHENMA`

## 四、推送大体积图片仓库至 GitHub

由于 `docs/public/evidence/` 包含 24 张高清原始实测截图，建议推送时携带缓冲参数：

```bash
git -c http.postBuffer=524288000 -c http.version=HTTP/1.1 push -u origin main
```
