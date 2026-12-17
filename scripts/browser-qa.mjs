#!/usr/bin/env node
/**
 * Multi-viewport real browser QA script using playwright-core + local Chrome/Chromium.
 * Serves docs/.vitepress/dist on an ephemeral TCP port (port: 0) to avoid conflicts.
 */
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { chromium } from 'playwright-core';

const DIST = path.join(process.cwd(), 'docs', '.vitepress', 'dist');
const VIEWPORTS = [
  { width: 320, height: 640 },
  { width: 360, height: 740 },
  { width: 375, height: 812 },
  { width: 390, height: 844 },
  { width: 414, height: 896 },
  { width: 768, height: 1024 },
  { width: 1024, height: 768 },
  { width: 1280, height: 800 },
  { width: 1440, height: 900 },
  { width: 1920, height: 1080 },
];

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'application/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.json': 'application/json; charset=utf-8',
  '.xml': 'application/xml; charset=utf-8',
  '.txt': 'text/plain; charset=utf-8',
  '.wasm': 'application/wasm',
  '.pf_meta': 'application/octet-stream',
  '.pf_fragment': 'application/octet-stream',
  '.pf_index': 'application/octet-stream',
  '.pagefind': 'application/octet-stream',
};

function startStaticServer() {
  return new Promise((resolve) => {
    const server = http.createServer((req, res) => {
      const urlPath = decodeURIComponent((req.url || '/').split('?')[0]);
      let filePath = path.join(DIST, urlPath);
      if (fs.existsSync(filePath) && fs.statSync(filePath).isDirectory()) {
        filePath = path.join(filePath, 'index.html');
      } else if (!fs.existsSync(filePath) && fs.existsSync(filePath + '.html')) {
        filePath = filePath + '.html';
      }
      if (!fs.existsSync(filePath)) {
        const f404 = path.join(DIST, '404.html');
        res.writeHead(404, { 'Content-Type': 'text/html; charset=utf-8' });
        fs.createReadStream(f404).pipe(res);
        return;
      }
      const ext = path.extname(filePath).toLowerCase();
      res.writeHead(200, { 'Content-Type': MIME[ext] || 'application/octet-stream' });
      fs.createReadStream(filePath).pipe(res);
    });
    server.listen(0, '127.0.0.1', () => {
      const addr = server.address();
      resolve({ server, port: addr.port });
    });
  });
}

function findBrowserExecutable() {
  const candidates = [
    process.env.CHROME_PATH,
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/Applications/Chromium.app/Contents/MacOS/Chromium',
    '/usr/bin/chromium',
    '/usr/bin/google-chrome',
  ].filter(Boolean);
  return candidates.find((p) => fs.existsSync(p));
}

const { server, port } = await startStaticServer();
const baseUrl = `http://127.0.0.1:${port}`;
const executablePath = findBrowserExecutable();

const browser = await chromium.launch({
  headless: true,
  ...(executablePath ? { executablePath } : {}),
});

const issues = [];
const routesToTest = ['/', '/brands/guangsuyun/', '/brands/', '/tools/', '/clients/clash-verge-rev/', '/evidence/'];

try {
  const context = await browser.newContext();
  const page = await context.newPage();

  const consoleErrors = [];
  let expecting404 = false;
  page.on('pageerror', (err) => consoleErrors.push(String(err)));
  page.on('console', (msg) => {
    if (msg.type() === 'error') {
      const txt = msg.text();
      if (expecting404 && txt.includes('404')) return;
      consoleErrors.push(txt);
    }
  });

  // 1. Check all 10 viewports on Home & Guangsuyun & Tools for horizontal overflow
  for (const vp of VIEWPORTS) {
    await page.setViewportSize(vp);
    for (const r of ['/', '/brands/guangsuyun/', '/tools/']) {
      await page.goto(`${baseUrl}${r}`, { waitUntil: 'networkidle' });
      const overflow = await page.evaluate(() => {
        return Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth);
      });
      if (overflow > 2) {
        issues.push(`Horizontal overflow ${overflow}px on ${r} at ${vp.width}x${vp.height}`);
      }
    }
  }

  // 2. Functional checks at desktop viewport
  await page.setViewportSize({ width: 1280, height: 800 });

  // Test Pagefind real search on /search/
  await page.goto(`${baseUrl}/search/`, { waitUntil: 'networkidle' });
  await page.fill('input[type="search"]', '光速云');
  await page.waitForTimeout(800);
  const resultCount = await page.locator('.ct-result-card').count();
  if (resultCount < 1) {
    issues.push('Pagefind search for "光速云" returned 0 results');
  }

  // Test interactive tools + URL query sharing on /tools/
  await page.goto(`${baseUrl}/tools/?tool=compare&a=guangsuyun&b=twilight&c=roxi`, { waitUntil: 'networkidle' });
  const cmpText = await page.locator('.ct-tool-panel').textContent();
  if (!cmpText || !cmpText.includes('光速云') || !cmpText.includes('Roxi')) {
    issues.push('URL query share parameters did not populate brand comparison table');
  }
  await page.click('button:has-text("4. 月均流量计算")');
  const calcText = await page.locator('.ct-calc-result__val').textContent();
  if (!calcText || !calcText.includes('GB')) {
    issues.push('Traffic calculator did not render GB output');
  }

  // Test Desktop TOC & Copy Code buttons on long-form technical page
  await page.goto(`${baseUrl}/clash/routing-rules/`, { waitUntil: 'networkidle' });
  const tocCount = await page.locator('.ct-toc-item').count();
  const copyBtnCount = await page.locator('.ct-code-copy').count();
  if (tocCount < 3) {
    issues.push(`Expected >= 3 floating TOC items on /clash/routing-rules/, got ${tocCount}`);
  }
  if (copyBtnCount < 1) {
    issues.push('Expected Copy Code button (.ct-code-copy) on /clash/routing-rules/ code blocks');
  }

  // Test 404 status & rendering
  expecting404 = true;
  const res404 = await page.goto(`${baseUrl}/non-existent-test-url-404/`, { waitUntil: 'domcontentloaded' });
  expecting404 = false;
  if (res404?.status() !== 404) {
    issues.push(`Expected HTTP 404 for unknown route, got ${res404?.status()}`);
  }

  // Check broken images & WebP thumbs on /evidence/
  await page.goto(`${baseUrl}/evidence/`, { waitUntil: 'networkidle' });
  const imgCheck = await page.evaluate(async () => {
    const imgs = [...document.querySelectorAll('img')];
    for (const img of imgs) {
      img.loading = 'eager';
      if (!img.complete) {
        await new Promise((r) => {
          img.onload = r;
          img.onerror = r;
          setTimeout(r, 3000);
        });
      }
    }
    const broken = imgs.filter((i) => i.naturalWidth === 0).map((i) => i.getAttribute('src'));
    const thumbs = imgs.filter((i) => (i.getAttribute('src') || '').includes('/evidence/thumbs/') && (i.getAttribute('src') || '').endsWith('.webp'));
    return { broken, thumbCount: thumbs.length };
  });
  if (imgCheck.broken.length > 0) {
    issues.push(`Broken images on /evidence/: ${imgCheck.broken.join(', ')}`);
  }
  if (imgCheck.thumbCount < 24) {
    issues.push(`Expected 24 WebP thumbnails on /evidence/, got ${imgCheck.thumbCount}`);
  }

  if (consoleErrors.length > 0) {
    issues.push(`JS Console/Page errors: ${consoleErrors.slice(0, 5).join(' | ')}`);
  }

  if (issues.length > 0) {
    console.error('[test:browser] FAILED:\n - ' + issues.join('\n - '));
    process.exitCode = 1;
  } else {
    console.log(
      `[test:browser] PASS — 10 viewports (320px–1920px) zero horizontal overflow, Pagefind search (${resultCount} hits), URL-shared tools, TOC (${tocCount} items) + Copy Code (${copyBtnCount} blocks), 404 status, and 24 WebP evidence thumbnails verified with 0 JS errors.`
    );
  }
} finally {
  await browser.close();
  server.close();
}
