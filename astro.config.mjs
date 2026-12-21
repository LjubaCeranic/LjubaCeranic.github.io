// @ts-check
import { defineConfig } from 'astro/config';
import mdx from '@astrojs/mdx';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';

// For a user site repo named <user>.github.io, keep base '/'.
// For a project repo (e.g. github.com/<user>/portfolio), set base to '/portfolio'.
export default defineConfig({
  site: process.env.SITE_URL ?? 'https://ljubaceranic.github.io',
  base: process.env.BASE_PATH ?? '/',
  trailingSlash: 'ignore',
  integrations: [mdx()],
  markdown: {
    remarkPlugins: [remarkMath],
    rehypePlugins: [rehypeKatex],
    shikiConfig: { theme: 'github-light' },
  },
});
