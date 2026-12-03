// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// Production URL: Cloudflare Pages project "chiikawa-calendar"
// If a custom domain is attached later, update
// `site` to that domain so canonical/sitemap URLs follow it.
// Wrap Markdown tables in <div class="table-wrap"> at build time, so wide
// tables scroll horizontally on phones instead of overflowing the page
// (the .table-wrap styles live in src/styles/global.css).
function rehypeWrapTables() {
  const wrap = (node) => {
    if (!node || !Array.isArray(node.children)) return;
    node.children = node.children.map((child) => {
      if (child.type === 'element' && child.tagName === 'table') {
        return {
          type: 'element',
          tagName: 'div',
          properties: { className: ['table-wrap'] },
          children: [child],
        };
      }
      wrap(child);
      return child;
    });
  };
  return (tree) => wrap(tree);
}

export default defineConfig({
  site: 'https://chiikawa-calendar.pages.dev',
  trailingSlash: 'always',
  integrations: [sitemap()],
  markdown: { rehypePlugins: [rehypeWrapTables] },
});
