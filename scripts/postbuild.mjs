#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';

const ROOT = process.cwd();
const DIST = path.join(ROOT, 'docs', '.vitepress', 'dist');
const SITE_URL = 'https://clashtiziq.homes';
const SITE_NAME = 'clash梯子全';
const IS_INDEXABLE = process.env.INDEXABLE !== 'false';

function walkHtml(dir, list = []) {
  for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, ent.name);
    if (ent.isDirectory()) {
      if (ent.name === 'assets' || ent.name === 'pagefind') continue;
      walkHtml(full, list);
    } else if (ent.isFile() && ent.name.endsWith('.html')) {
      list.push(full);
    }
  }
  return list;
}

function htmlFileToRoute(filePath) {
  const rel = path.relative(DIST, filePath).replace(/\\/g, '/');
  if (rel === 'index.html') return '/';
  if (rel === '404.html') return '/404.html';
  if (rel.endsWith('/index.html')) {
    return '/' + rel.slice(0, -'index.html'.length);
  }
  return '/' + rel.replace(/\.html$/, '/');
}

function xmlEscape(s) {
  return String(s)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&apos;');
}

// 1. Ensure 404.html explicitly has noindex, nofollow
const f404 = path.join(DIST, '404.html');
if (fs.existsSync(f404)) {
  let html404 = fs.readFileSync(f404, 'utf8');
  if (/<meta name="robots"[^>]*>/i.test(html404)) {
    html404 = html404.replace(/<meta name="robots"[^>]*>/gi, '<meta name="robots" content="noindex, nofollow">');
  } else {
    html404 = html404.replace('</head>', '  <meta name="robots" content="noindex, nofollow">\n</head>');
  }
  fs.writeFileSync(f404, html404, 'utf8');
}

// 2. Collect all indexable pages with real per-URL lastmod
const htmlFiles = walkHtml(DIST);
const indexableEntries = [];

for (const file of htmlFiles) {
  const route = htmlFileToRoute(file);
  if (route === '/404.html' || route === '/search/') continue;

  const html = fs.readFileSync(file, 'utf8');
  const robotsMatch = html.match(/<meta name="robots" content="([^"]+)"/i);
  const robotsVal = robotsMatch ? robotsMatch[1].toLowerCase() : '';
  if (robotsVal.includes('noindex')) continue;

  const titleMatch = html.match(/<title>([^<]+)<\/title>/i);
  const descMatch = html.match(/<meta name="description" content="([^"]*)"/i);
  const modMatch = html.match(/"dateModified":"(\d{4}-\d{2}-\d{2})"/);
  const lastmod = modMatch ? modMatch[1] : '2026-12-17';

  let priority = '0.7';
  if (route === '/') priority = '1.0';
  else if (route === '/brands/guangsuyun/' || route === '/recommend/' || route === '/clash/' || route === '/brands/') priority = '0.9';
  else if (route.split('/').filter(Boolean).length === 1) priority = '0.8';

  indexableEntries.push({
    route,
    loc: `${SITE_URL}${route}`,
    lastmod,
    priority,
    title: titleMatch ? titleMatch[1] : SITE_NAME,
    description: descMatch ? descMatch[1] : '',
  });
}

indexableEntries.sort((a, b) => a.route.localeCompare(b.route));

// 3. Write sitemap.xml
const sitemapUrls = IS_INDEXABLE
  ? indexableEntries
      .map(
        (u) => `  <url>
    <loc>${xmlEscape(u.loc)}</loc>
    <lastmod>${u.lastmod}</lastmod>
    <priority>${u.priority}</priority>
  </url>`
      )
      .join('\n')
  : '';

const sitemapXml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${sitemapUrls}
</urlset>
`;
fs.writeFileSync(path.join(DIST, 'sitemap.xml'), sitemapXml, 'utf8');

// 4. Write rss.xml (latest 30 editorial articles)
const rssItems = indexableEntries
  .filter((u) => u.route !== '/' && u.route !== '/sitemap/')
  .slice(0, 30)
  .map(
    (u) => `    <item>
      <title>${xmlEscape(u.title)}</title>
      <link>${xmlEscape(u.loc)}</link>
      <guid isPermaLink="true">${xmlEscape(u.loc)}</guid>
      <description>${xmlEscape(u.description)}</description>
      <pubDate>${new Date(`${u.lastmod}T00:00:00Z`).toUTCString()}</pubDate>
    </item>`
  )
  .join('\n');

const rssXml = `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>${xmlEscape(SITE_NAME)}</title>
    <link>${SITE_URL}/</link>
    <atom:link href="${SITE_URL}/rss.xml" rel="self" type="application/rss+xml" />
    <description>${xmlEscape('clash梯子全 — 中文 Clash 梯子推荐、机场品牌评测、套餐对比与代理客户端决策平台')}</description>
    <language>zh-CN</language>
    <lastBuildDate>${new Date().toUTCString()}</lastBuildDate>
${rssItems}
  </channel>
</rss>
`;
fs.writeFileSync(path.join(DIST, 'rss.xml'), rssXml, 'utf8');

// 5. Copy Apache .htaccess into dist if present
const htaccessSrc = path.join(ROOT, 'deploy', '.htaccess');
if (fs.existsSync(htaccessSrc)) {
  fs.copyFileSync(htaccessSrc, path.join(DIST, '.htaccess'));
}

console.log(
  `[postbuild] totalHtml=${htmlFiles.length} indexable=${indexableEntries.length} sitemapUrls=${IS_INDEXABLE ? indexableEntries.length : 0}`
);
