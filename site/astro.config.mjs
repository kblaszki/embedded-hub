import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import { repoAssetsPlugin } from './repo-assets.mjs';

const repoRoot = new URL('..', import.meta.url);

export default defineConfig({
  trailingSlash: 'always',
  integrations: [
    starlight({
      title: 'Embedded Hub',
      defaultLocale: 'en',
      locales: {
        en: { label: 'English', lang: 'en' },
        pl: { label: 'Polski', lang: 'pl' },
      },
      lastUpdated: false,
      customCss: ['./src/styles/custom.css'],
      components: {
        Footer: './src/components/Footer.astro',
      },
      sidebar: [
        { label: 'Home', translations: { pl: 'Start' }, link: '/' },
        { label: 'Inventory', translations: { pl: 'Części' }, link: '/inventory/' },
        {
          label: 'Components',
          translations: { pl: 'Komponenty' },
          collapsed: true,
          items: [{ autogenerate: { directory: 'components' } }],
        },
        {
          label: 'Kit 01 — Uno',
          collapsed: true,
          items: [{ autogenerate: { directory: 'kits/kit-01' } }],
        },
        {
          label: 'Kit 03 — 4WD',
          collapsed: true,
          items: [{ autogenerate: { directory: 'kits/kit-03' } }],
        },
        {
          label: 'Projects',
          translations: { pl: 'Projekty' },
          collapsed: true,
          items: [{ autogenerate: { directory: 'projects', collapsed: true } }],
        },
      ],
    }),
  ],
  vite: {
    plugins: [repoAssetsPlugin(repoRoot.pathname)],
  },
});
