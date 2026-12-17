#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';

const ROOT = process.cwd();
const PUBLIC_DIR = path.join(ROOT, 'docs', 'public');
const SITE_URL = 'https://clashtiziq.homes';
const IS_INDEXABLE = process.env.INDEXABLE !== 'false';

fs.mkdirSync(PUBLIC_DIR, { recursive: true });

// 1. robots.txt (production indexable by default unless INDEXABLE=false)
const robotsTxt = IS_INDEXABLE
  ? `User-agent: *\nAllow: /\nDisallow: /search/\n\nSitemap: ${SITE_URL}/sitemap.xml\n`
  : `User-agent: *\nDisallow: /\n`;

fs.writeFileSync(path.join(PUBLIC_DIR, 'robots.txt'), robotsTxt, 'utf8');

// 2. Cloudflare Pages _headers (NEVER X-Robots-Tag: noindex in production)
const headersTxt = `/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: SAMEORIGIN
  Permissions-Policy: camera=(), microphone=(), geolocation=()

/robots.txt
  Cache-Control: public, max-age=300, must-revalidate
  Content-Type: text/plain; charset=utf-8

/sitemap.xml
  Cache-Control: public, max-age=0, must-revalidate
  Content-Type: application/xml; charset=utf-8

/rss.xml
  Cache-Control: public, max-age=0, must-revalidate
  Content-Type: application/xml; charset=utf-8

/assets/*
  Cache-Control: public, max-age=31536000, immutable

/brand/*
  Cache-Control: public, max-age=2592000

/og/*
  Cache-Control: public, max-age=2592000

/evidence/*
  Cache-Control: public, max-age=2592000

/pagefind/*
  Cache-Control: public, max-age=3600
`;

fs.writeFileSync(path.join(PUBLIC_DIR, '_headers'), headersTxt, 'utf8');

console.log(`[sync-public-files] indexable=${IS_INDEXABLE} -> wrote robots.txt and _headers`);
