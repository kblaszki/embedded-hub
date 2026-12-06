import fs from 'node:fs';
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import { parse } from 'yaml';
import { repoAssetsPlugin } from './repo-assets.mjs';

const repoRoot = new URL('..', import.meta.url);

const CATEGORY_ORDER = ['boards', 'passives', 'modules', 'sensors', 'actuators', 'displays', 'tools'];
const CATEGORY_LABELS = {
  boards: ['Boards', 'Płytki'],
  passives: ['Passives', 'Elementy bierne'],
  modules: ['Modules', 'Moduły'],
  sensors: ['Sensors', 'Czujniki'],
  actuators: ['Actuators', 'Elementy wykonawcze'],
  displays: ['Displays', 'Wyświetlacze'],
  tools: ['Tools', 'Narzędzia'],
};

function inventorySidebar() {
  const doc = parse(fs.readFileSync(new URL('../inventory/parts.yaml', import.meta.url), 'utf8'));
  const known = new Set([...CATEGORY_ORDER, 'meta', 'kits']);
  const keys = [
    ...CATEGORY_ORDER.filter((key) => Array.isArray(doc[key]) && doc[key].length),
    ...Object.keys(doc)
      .filter((key) => !known.has(key) && Array.isArray(doc[key]) && doc[key].length)
      .sort(),
  ];
  const groups = keys.map((key) => {
    const [en, pl] = CATEGORY_LABELS[key] || [key, key];
    const items = [...doc[key]]
      .sort((a, b) => String(a.name).localeCompare(String(b.name), 'en'))
      .map((part) => ({ label: part.name, link: `/inventory/${part.id}/` }));
    return { label: en, translations: { pl }, collapsed: true, items };
  });
  return {
    label: 'Inventory',
    translations: { pl: 'Części' },
    collapsed: true,
    items: [{ label: 'Overview', translations: { pl: 'Przegląd' }, link: '/inventory/' }, ...groups],
  };
}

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
        inventorySidebar(),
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
