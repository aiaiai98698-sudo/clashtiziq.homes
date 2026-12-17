import { defineConfig, type HeadConfig } from 'vitepress';

const SITE_URL = 'https://clashtiziq.homes';
const SITE_NAME = 'clash梯子全';
const IS_INDEXABLE = process.env.INDEXABLE !== 'false';

function normalizeRoute(relativePath: string): string {
  if (relativePath === 'index.md') return '/';
  return (
    '/' +
    relativePath
      .replace(/index\.md$/, '')
      .replace(/\.md$/, '/')
      .replace(/\/+/g, '/')
  );
}

function formatYmd(val: unknown): string {
  if (!val) return '2026-12-17';
  const s = val instanceof Date ? val.toISOString() : String(val);
  const m = s.match(/\d{4}-\d{2}-\d{2}/);
  return m ? m[0] : '2026-12-17';
}

const verificationHeads: HeadConfig[] = [];
if (process.env.SITE_VERIFY_GOOGLE) {
  verificationHeads.push(['meta', { name: 'google-site-verification', content: process.env.SITE_VERIFY_GOOGLE }]);
}
if (process.env.SITE_VERIFY_BING) {
  verificationHeads.push(['meta', { name: 'msvalidate.01', content: process.env.SITE_VERIFY_BING }]);
}
if (process.env.SITE_VERIFY_BAIDU) {
  verificationHeads.push(['meta', { name: 'baidu-site-verification', content: process.env.SITE_VERIFY_BAIDU }]);
}
if (process.env.SITE_VERIFY_SHENMA) {
  verificationHeads.push(['meta', { name: 'shenma-site-verification', content: process.env.SITE_VERIFY_SHENMA }]);
}

export default defineConfig({
  lang: 'zh-CN',
  title: SITE_NAME,
  titleTemplate: `:title | ${SITE_NAME}`,
  description:
    'clash梯子全（clashtiziq.homes）是中文综合性 Clash 梯子推荐、机场品牌评测、套餐价格对比、代理客户端指南与网络消费决策平台。查品牌、看价格、选客户端、比套餐、懂线路、避风险。',
  cleanUrls: true,
  lastUpdated: false,
  metaChunk: true,
  appearance: false,
  markdown: {
    linkify: false,
    config: (md) => {
      const defaultRender =
        md.renderer.rules.link_open ||
        function (tokens, idx, options, _env, self) {
          return self.renderToken(tokens, idx, options);
        };
      md.renderer.rules.link_open = (tokens, idx, options, env, self) => {
        const href = tokens[idx].attrGet('href') || '';
        if (/^https?:\/\//i.test(href) && !href.startsWith(SITE_URL)) {
          const isAffiliate =
            href.includes('aff.') ||
            href.includes('?code=') ||
            href.includes('register?code=') ||
            href.includes('gsyvipaff.com');
          tokens[idx].attrSet('target', '_blank');
          tokens[idx].attrSet(
            'rel',
            isAffiliate ? 'nofollow sponsored noopener' : 'noopener noreferrer'
          );
        }
        return defaultRender(tokens, idx, options, env, self);
      };
    },
  },
  head: [
    ['meta', { name: 'viewport', content: 'width=device-width, initial-scale=1.0' }],
    ['meta', { name: 'theme-color', content: '#4338CA' }],
    ['link', { rel: 'icon', type: 'image/svg+xml', href: '/brand/favicon.svg' }],
    ['link', { rel: 'alternate', type: 'application/rss+xml', title: `${SITE_NAME} RSS`, href: `${SITE_URL}/rss.xml` }],
    ['meta', { property: 'og:site_name', content: SITE_NAME }],
    ['meta', { property: 'og:locale', content: 'zh_CN' }],
    ['meta', { name: 'twitter:card', content: 'summary_large_image' }],
    ...verificationHeads,
  ],
  transformHead({ pageData }) {
    const fm = pageData.frontmatter || {};
    const route = normalizeRoute(pageData.relativePath);
    const canonical = `${SITE_URL}${route}`;
    const isNoindex = !IS_INDEXABLE || fm.noindex === true || route === '/search/' || route === '/404/';
    const robots = isNoindex ? 'noindex, nofollow' : 'index, follow';

    const title = fm.title || pageData.title || SITE_NAME;
    const desc =
      fm.description ||
      pageData.description ||
      'clash梯子全 — 查品牌、看价格、选客户端、比套餐、懂线路、避风险。';
    const datePublished = formatYmd(fm.datePublished || '2026-12-17');
    const dateModified = formatYmd(fm.dateModified || '2026-12-17');
    const schemaType = fm.schemaType || (route === '/' ? 'WebPage' : 'Article');

    const ogFile = route.startsWith('/brands/guangsuyun')
      ? '/og/guangsuyun.png'
      : route.startsWith('/recommend')
        ? '/og/recommend.png'
        : route.startsWith('/clash') || route.startsWith('/clients')
          ? '/og/clash.png'
          : route.startsWith('/tools')
            ? '/og/tools.png'
            : '/og/default.png';

    const heads: HeadConfig[] = [
      ['meta', { name: 'robots', content: robots }],
      ['link', { rel: 'canonical', href: canonical }],
      ['meta', { property: 'og:title', content: route === '/' ? `${title}` : `${title} | ${SITE_NAME}` }],
      ['meta', { property: 'og:description', content: desc }],
      ['meta', { property: 'og:url', content: canonical }],
      ['meta', { property: 'og:type', content: schemaType === 'Article' || schemaType === 'TechArticle' ? 'article' : 'website' }],
      ['meta', { property: 'og:image', content: `${SITE_URL}${ogFile}` }],
      ['meta', { property: 'og:image:width', content: '1200' }],
      ['meta', { property: 'og:image:height', content: '630' }],
    ];

    // Build BreadcrumbList items
    const segments = route.split('/').filter(Boolean);
    const labelMap: Record<string, string> = {
      recommend: '机场推荐',
      clash: 'Clash 梯子',
      brands: '品牌大全',
      pricing: '套餐价格',
      clients: '客户端',
      scenes: '场景指南',
      wiki: '网络百科',
      help: '故障排查',
      risks: '风险情报',
      evidence: '实测证据',
      tools: '决策工具',
      resources: '实用资源',
      sitemap: '网站地图',
      about: '关于本站',
      changelog: '更新日志',
      search: '全站搜索',
    };

    const breadcrumbItems: Array<Record<string, unknown>> = [
      { '@type': 'ListItem', position: 1, name: '首页', item: `${SITE_URL}/` },
    ];
    let acc = '';
    segments.forEach((seg, idx) => {
      acc += `/${seg}`;
      const isLast = idx === segments.length - 1;
      breadcrumbItems.push({
        '@type': 'ListItem',
        position: idx + 2,
        name: isLast ? fm.breadcrumbTitle || title : labelMap[seg] || seg,
        item: `${SITE_URL}${acc}/`,
      });
    });

    const graph: Array<Record<string, unknown>> = [
      {
        '@type': 'Organization',
        '@id': `${SITE_URL}/#organization`,
        name: SITE_NAME,
        url: SITE_URL,
        logo: {
          '@type': 'ImageObject',
          url: `${SITE_URL}/brand/logo.svg`,
          width: 180,
          height: 40,
        },
        sameAs: ['https://t.me/XXFF555333'],
      },
      {
        '@type': 'WebSite',
        '@id': `${SITE_URL}/#website`,
        url: SITE_URL,
        name: SITE_NAME,
        inLanguage: 'zh-CN',
        publisher: { '@id': `${SITE_URL}/#organization` },
        potentialAction: {
          '@type': 'SearchAction',
          target: `${SITE_URL}/search/?q={search_term_string}`,
          'query-input': 'required name=search_term_string',
        },
      },
      {
        '@type': 'BreadcrumbList',
        '@id': `${canonical}#breadcrumb`,
        itemListElement: breadcrumbItems,
      },
    ];

    const mainNode: Record<string, unknown> = {
      '@type': schemaType,
      '@id': `${canonical}#main`,
      url: canonical,
      name: title,
      headline: fm.h1 || title,
      description: desc,
      inLanguage: 'zh-CN',
      isPartOf: { '@id': `${SITE_URL}/#website` },
      publisher: { '@id': `${SITE_URL}/#organization` },
      author: { '@id': `${SITE_URL}/#organization` },
      datePublished,
      dateModified,
    };

    if (schemaType === 'SoftwareApplication') {
      mainNode.applicationCategory = 'NetworkingApplication';
      if (fm.operatingSystem) mainNode.operatingSystem = fm.operatingSystem;
    } else if (schemaType === 'WebApplication') {
      mainNode.applicationCategory = 'UtilitiesApplication';
      mainNode.operatingSystem = 'Any';
    } else if (schemaType === 'Dataset') {
      mainNode.creator = { '@id': `${SITE_URL}/#organization` };
    }

    graph.push(mainNode);

    // Sync FAQPage verbatim from frontmatter `faq` (same array rendered as visible <h3> + <p>)
    if (Array.isArray(fm.faq) && fm.faq.length > 0 && !isNoindex) {
      graph.push({
        '@type': 'FAQPage',
        '@id': `${canonical}#faq`,
        mainEntity: fm.faq.map((item: { q: string; a: string }) => ({
          '@type': 'Question',
          name: item.q,
          acceptedAnswer: {
            '@type': 'Answer',
            text: item.a,
          },
        })),
      });
    }

    heads.push([
      'script',
      { type: 'application/ld+json' },
      JSON.stringify({ '@context': 'https://schema.org', '@graph': graph }),
    ]);

    return heads;
  },
});
