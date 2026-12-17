#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';

const DIST = path.join(process.cwd(), 'docs', '.vitepress', 'dist');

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
  if (rel.endsWith('/index.html')) return '/' + rel.slice(0, -'index.html'.length);
  return '/' + rel.replace(/\.html$/, '/');
}

const htmlFiles = walkHtml(DIST);
const existingRoutes = new Set(htmlFiles.map(htmlFileToRoute));
const inboundCounts = new Map();
for (const r of existingRoutes) inboundCounts.set(r, 0);

const broken = [];
let internalLinksChecked = 0;

for (const file of htmlFiles) {
  const fromRoute = htmlFileToRoute(file);
  const html = fs.readFileSync(file, 'utf8');
  const hrefs = [...html.matchAll(/<a\b[^>]*href="([^"]+)"/gi)].map((m) => m[1]);

  for (const rawHref of hrefs) {
    if (
      rawHref.startsWith('http://') ||
      rawHref.startsWith('https://') ||
      rawHref.startsWith('mailto:') ||
      rawHref.startsWith('#') ||
      rawHref.startsWith('javascript:')
    ) {
      continue;
    }

    const cleanPath = rawHref.split('#')[0].split('?')[0];
    if (!cleanPath) continue;
    if (cleanPath === '/sitemap.xml' || cleanPath === '/rss.xml' || cleanPath === '/robots.txt') {
      const staticFile = path.join(DIST, cleanPath.slice(1));
      if (!fs.existsSync(staticFile)) broken.push(`${fromRoute} -> ${cleanPath} (missing static file)`);
      continue;
    }

    internalLinksChecked++;
    const normalized = cleanPath.endsWith('/') ? cleanPath : `${cleanPath}/`;
    if (!existingRoutes.has(normalized)) {
      broken.push(`${fromRoute} -> ${rawHref} (normalized ${normalized} not found)`);
    } else if (normalized !== fromRoute) {
      inboundCounts.set(normalized, (inboundCounts.get(normalized) || 0) + 1);
    }
  }
}

const orphans = [];
for (const [route, cnt] of inboundCounts.entries()) {
  if (route === '/' || route === '/404.html') continue;
  if (cnt === 0) orphans.push(route);
}

if (broken.length > 0 || orphans.length > 0) {
  console.error(`[audit:links] FAILED — broken=${broken.length}, orphans=${orphans.length}`);
  if (broken.length) console.error('Broken:\n - ' + broken.slice(0, 30).join('\n - '));
  if (orphans.length) console.error('Orphans:\n - ' + orphans.slice(0, 30).join('\n - '));
  process.exit(1);
}

console.log(
  `[audit:links] PASS — routes=${existingRoutes.size}, internalLinksChecked=${internalLinksChecked}, broken=0, orphans=0`
);
