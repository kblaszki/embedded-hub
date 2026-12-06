import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { parse } from 'yaml';

const SITE_ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const REPO_ROOT = path.resolve(SITE_ROOT, '..');

const LOCALES = ['en', 'pl'] as const;
type Locale = (typeof LOCALES)[number];

const CATEGORY_ORDER = ['boards', 'passives', 'modules', 'sensors', 'actuators', 'displays', 'tools'];

const COPY = {
  en: {
    homeTitle: 'Embedded Hub',
    homeTagline: 'Parts you own, kit lessons, and your own firmware projects — in English and Polish.',
    inventory: 'Inventory',
    components: 'Components',
    projects: 'Projects',
    overview: 'Overview',
    all: 'All',
    search: 'Filter by name, id, or note',
    qty: 'Qty',
    voltage: 'Voltage',
    interface: 'Interface',
    status: 'Status',
    kits: 'Kits',
    lessons: 'Lessons',
    none: 'None yet',
    notes: 'Notes',
    partIntro: 'Facts come from inventory/parts.yaml. Lesson pages stay in the lessons/ folders.',
    tracksTitle: 'Learning tracks',
    tracksBody: 'Component lessons are the main path. Kit 01 and Kit 03 are vendor build recipes. Kit 01 is written in English; the Polish site shows that English text until it is translated.',
    projectsTitle: 'Your projects',
    projectsBody: 'Firmware under projects/. Write-ups are in English; the Polish pages fall back to that text.',
    relatedLessons: 'Lessons that teach this part',
    usedIn: 'Projects using this part',
    openTrack: 'Open the track',
    statusLabel: { owned: 'Owned', planned: 'Planned', wishlist: 'Wishlist' } as Record<string, string>,
    category: {
      boards: 'Boards',
      passives: 'Passives',
      modules: 'Modules',
      sensors: 'Sensors',
      actuators: 'Actuators',
      displays: 'Displays',
      tools: 'Tools',
    } as Record<string, string>,
  },
  pl: {
    homeTitle: 'Embedded Hub',
    homeTagline: 'Twoje części, lekcje zestawów i własne projekty — po polsku i po angielsku.',
    inventory: 'Części',
    components: 'Komponenty',
    projects: 'Projekty',
    overview: 'Przegląd',
    all: 'Wszystkie',
    search: 'Filtruj po nazwie, id albo notatce',
    qty: 'Ilość',
    voltage: 'Napięcie',
    interface: 'Interfejs',
    status: 'Status',
    kits: 'Zestawy',
    lessons: 'Lekcje',
    none: 'Jeszcze brak',
    notes: 'Notatki',
    partIntro: 'Dane biorą się z inventory/parts.yaml. Lekcje zostają w katalogu lessons/.',
    tracksTitle: 'Ścieżki nauki',
    tracksBody: 'Lekcje komponentów są główną ścieżką. Kit 01 i Kit 03 to przepisy z zestawów. Kit 01 jest po angielsku — polska strona pokazuje ten tekst, dopóki nie powstanie tłumaczenie.',
    projectsTitle: 'Własne projekty',
    projectsBody: 'Firmware jest w projects/. Opisy są po angielsku; polskie strony pokazują ten tekst z adnotacją.',
    relatedLessons: 'Lekcje o tej części',
    usedIn: 'Projekty z tą częścią',
    openTrack: 'Otwórz ścieżkę',
    statusLabel: { owned: 'Posiadane', planned: 'Planowane', wishlist: 'Lista życzeń' } as Record<string, string>,
    category: {
      boards: 'Płytki',
      passives: 'Elementy bierne',
      modules: 'Moduły',
      sensors: 'Czujniki',
      actuators: 'Elementy wykonawcze',
      displays: 'Wyświetlacze',
      tools: 'Narzędzia',
    } as Record<string, string>,
  },
};

const DOC_LABELS: Record<string, string> = {
  overview: 'Overview',
  hardware: 'Hardware',
  wiring: 'Wiring',
  troubleshooting: 'Troubleshooting',
  changelog: 'Changelog',
};

type Part = {
  id: string;
  name: string;
  qty?: number;
  status?: string;
  interface?: string;
  voltage?: string;
  kits?: string[];
  used_in?: string[];
  notes?: string;
  about?: Partial<Record<Locale, string>> | string;
  category: string;
};

type SourcePage = {
  abs?: string;
  noteAbs?: string;
  locale: Locale;
  id: string;
  order: number;
  sidebarLabel?: string;
  hidden?: boolean;
  template?: 'doc' | 'splash';
  hero?: { title: string; tagline: string; actions: { text: string; link: string; variant?: 'primary' | 'secondary' }[] };
  description?: string;
  body: string;
};

const PART_NOTE_MARKER = '%%PART_NOTE%%';

type Mention = { slug: string; titles: Partial<Record<Locale, string>> };

export function hubDocsLoader() {
  return {
    name: 'embedded-hub-docs',
    load: async (context: {
      store: { clear: () => void; set: (entry: Record<string, unknown>) => void };
      parseData: (args: { id: string; data: Record<string, unknown> }) => Promise<Record<string, unknown>>;
      renderMarkdown: (content: string) => Promise<unknown>;
      generateDigest: (content: string) => string;
      watcher?: { add: (p: string) => void };
    }) => {
      const { store, parseData, renderMarkdown, generateDigest, watcher } = context;
      store.clear();
      for (const dir of ['lessons', 'projects', 'inventory']) {
        const abs = path.join(REPO_ROOT, dir);
        if (watcher && fs.existsSync(abs)) watcher.add(abs);
      }

      const inventory = loadInventory();
      const pages = collectPages(inventory);
      const pageMap = buildPageMap(pages);

      for (const page of pages) {
        if (page.abs) {
          const raw = fs.readFileSync(page.abs, 'utf8');
          const title = headingTitle(raw) || path.basename(page.abs, '.md');
          page.body = rewriteBody(stripTitle(raw), page.abs, page.locale, pageMap);
          if (!page.sidebarLabel) page.sidebarLabel = sidebarLabelFor(title, page.abs, page.locale);
          if (!page.description) page.description = title;
          (page as SourcePage & { title?: string }).title = title;
        }
        if (page.noteAbs) {
          const raw = fs.readFileSync(page.noteAbs, 'utf8');
          const rewritten = rewriteBody(stripTitle(raw), page.noteAbs, page.locale, pageMap).trim();
          if (!page.body.includes(PART_NOTE_MARKER)) throw new Error(`Missing part note marker on ${page.id}`);
          page.body = page.body.replace(PART_NOTE_MARKER, rewritten);
        }
      }

      assertRewrites(pages);

      for (const page of pages) {
        const title = (page as SourcePage & { title?: string }).title || 'Embedded Hub';
        const data = await parseData({
          id: page.id,
          data: {
            title,
            description: page.description || title,
            template: page.template || 'doc',
            ...(page.hero ? { hero: page.hero } : {}),
            sidebar: {
              label: page.sidebarLabel || title,
              order: page.order,
              hidden: Boolean(page.hidden),
            },
          },
        });
        const body = `${page.body.trim()}\n`;
        const rendered = await renderMarkdown(body);
        store.set({
          id: page.id,
          data,
          body,
          filePath: `src/content/docs/${page.id}.md`,
          digest: generateDigest(body),
          rendered,
        });
      }
    },
  };
}

function collectPages(inventory: { parts: Part[]; kitNames: Map<string, string> }): SourcePage[] {
  const pages: SourcePage[] = [];

  for (const locale of LOCALES) {
    pages.push(homePage(locale));
    pages.push(tracksPage(locale));
    pages.push(projectsIndex(locale));
    pages.push(inventoryIndex(locale, inventory));
    for (const part of inventory.parts) pages.push(partPage(locale, part, inventory));
  }

  addLessonDir(pages, 'lessons/components/en', 'en', 'components', new Set());
  addLessonDir(pages, 'lessons/components/pl', 'pl', 'components', new Set());
  addLessonDir(pages, 'lessons/kit-01-uno', 'en', 'kits/kit-01', new Set());
  addLessonDir(pages, 'lessons/kit-03-4wd/en', 'en', 'kits/kit-03', new Set());
  addLessonDir(pages, 'lessons/kit-03-4wd/pl', 'pl', 'kits/kit-03', new Set());

  const wokwi = path.join(REPO_ROOT, 'WOKWI.md');
  if (fs.existsSync(wokwi)) {
    pages.push({
      abs: wokwi,
      locale: 'en',
      id: 'en/wokwi/index',
      hidden: true,
      sidebarLabel: 'Wokwi',
      order: 0,
      body: '',
    });
  }

  const projectsDir = path.join(REPO_ROOT, 'projects');
  for (const name of fs.readdirSync(projectsDir).sort()) {
    if (!/^\d\d-/.test(name)) continue;
    const dir = path.join(projectsDir, name);
    if (!fs.statSync(dir).isDirectory()) continue;
    const readme = path.join(dir, 'README.md');
    if (fs.existsSync(readme)) {
      pages.push({
        abs: readme,
        locale: 'en',
        id: `en/projects/${name}/index`,
        order: Number(name.slice(0, 2)),
        body: '',
      });
    }
    const docs = path.join(dir, 'docs');
    if (!fs.existsSync(docs)) continue;
    for (const file of fs.readdirSync(docs)) {
      if (!file.endsWith('.md')) continue;
      const stem = file.slice(0, -3);
      pages.push({
        abs: path.join(docs, file),
        locale: 'en',
        id: `en/projects/${name}/${stem}`,
        order: stem === 'overview' ? 1 : stem === 'hardware' ? 2 : stem === 'wiring' ? 3 : 10,
        sidebarLabel: DOC_LABELS[stem] || stem,
        body: '',
      });
    }
  }

  return pages;
}

function addLessonDir(pages: SourcePage[], rel: string, locale: Locale, slugPrefix: string, skip: Set<string>) {
  const dir = path.join(REPO_ROOT, rel);
  for (const file of fs.readdirSync(dir)) {
    if (!file.endsWith('.md') || skip.has(file)) continue;
    const isTemplate = file === 'LESSON_TEMPLATE.md';
    const stem = isTemplate ? 'lesson-template' : file.slice(0, -3);
    const isIndex = file === 'README.md';
    const num = Number(stem.slice(0, 2));
    pages.push({
      abs: path.join(dir, file),
      locale,
      id: `${locale}/${slugPrefix}/${isIndex ? 'index' : stem}`,
      order: isIndex ? 0 : isTemplate ? 99 : Number.isFinite(num) ? num : 50,
      hidden: isTemplate,
      sidebarLabel: isIndex ? COPY[locale].overview : isTemplate ? (locale === 'pl' ? 'Szablon' : 'Template') : undefined,
      body: '',
    });
  }
}

function homePage(locale: Locale): SourcePage {
  const t = COPY[locale];
  const p = `/${locale}`;
  return {
    locale,
    id: `${locale}/index`,
    order: 0,
    sidebarLabel: locale === 'pl' ? 'Start' : 'Home',
    template: 'splash',
    description: t.homeTagline,
    hero: {
      title: t.homeTitle,
      tagline: t.homeTagline,
      actions: [
        { text: t.inventory, link: `${p}/inventory/`, variant: 'primary' },
        { text: t.components, link: `${p}/components/`, variant: 'secondary' },
        { text: t.projects, link: `${p}/projects/`, variant: 'secondary' },
      ],
    },
    body: [
      `## ${t.inventory}`,
      '',
      locale === 'pl'
        ? 'Katalog części, które masz (albo planujesz), pogrupowany tak jak w `parts.yaml`: płytki, elementy bierne, moduły, czujniki, napędy, wyświetlacze i narzędzia. Każda karta prowadzi do opisu, zdjęcia i powiązanych lekcji.'
        : 'A catalog of parts you own or plan to buy, grouped the same way as `parts.yaml`: boards, passives, modules, sensors, actuators, displays, and tools. Each card opens a photo, the notes, and the lessons that teach that part.',
      '',
      `[${t.inventory}](${p}/inventory/)`,
      '',
      `## ${t.tracksTitle}`,
      '',
      t.tracksBody,
      '',
      `- [${t.components}](${p}/components/)`,
      `- [Kit 01 — Uno](${p}/kits/kit-01/)`,
      `- [Kit 03 — 4WD](${p}/kits/kit-03/)`,
      '',
      `## ${t.projectsTitle}`,
      '',
      t.projectsBody,
      '',
      `[${t.projects}](${p}/projects/)`,
      '',
    ].join('\n'),
    title: t.homeTitle,
  } as SourcePage;
}

function tracksPage(locale: Locale): SourcePage {
  const t = COPY[locale];
  const p = `/${locale}`;
  return {
    locale,
    id: `${locale}/kits/index`,
    order: 0,
    sidebarLabel: t.overview,
    hidden: true,
    description: t.tracksBody,
    title: t.tracksTitle,
    body: [
      t.tracksBody,
      '',
      `| ${locale === 'pl' ? 'Ścieżka' : 'Track'} | |`,
      '| --- | --- |',
      `| ${t.components} | [${t.openTrack}](${p}/components/) |`,
      `| Kit 01 — Uno | [${t.openTrack}](${p}/kits/kit-01/) |`,
      `| Kit 03 — 4WD | [${t.openTrack}](${p}/kits/kit-03/) |`,
      '',
    ].join('\n'),
  } as SourcePage;
}

function projectsIndex(locale: Locale): SourcePage {
  const t = COPY[locale];
  const dir = path.join(REPO_ROOT, 'projects');
  const rows = fs
    .readdirSync(dir)
    .filter((name) => /^\d\d-/.test(name) && fs.existsSync(path.join(dir, name, 'README.md')))
    .sort()
    .map((name) => {
      const title = headingTitle(fs.readFileSync(path.join(dir, name, 'README.md'), 'utf8')) || name;
      return `| ${name.slice(0, 2)} | [${escapeMd(title)}](/${locale}/projects/${name}/) |`;
    });
  return {
    locale,
    id: `${locale}/projects/index`,
    order: 0,
    sidebarLabel: t.overview,
    description: t.projectsBody,
    title: t.projectsTitle,
    body: [t.projectsBody, '', `| # | ${locale === 'pl' ? 'Projekt' : 'Project'} |`, '| --- | --- |', ...rows, ''].join('\n'),
  } as SourcePage;
}

function inventoryIndex(locale: Locale, inventory: { parts: Part[]; kitNames: Map<string, string> }): SourcePage {
  const t = COPY[locale];
  const counts = new Map<string, number>();
  for (const part of inventory.parts) counts.set(part.category, (counts.get(part.category) || 0) + 1);
  const chips = [`<button type="button" data-chip="all" aria-pressed="true">${esc(t.all)}</button>`];
  const sections: string[] = [];
  for (const category of orderedCategories(inventory.parts)) {
    const label = t.category[category] || category;
    chips.push(`<button type="button" data-chip="${esc(category)}" aria-pressed="false">${esc(label)}</button>`);
    const cards = inventory.parts
      .filter((part) => part.category === category)
      .map((part) => partCard(locale, part, inventory.kitNames))
      .join('\n');
    sections.push(
      `<section class="part-section" data-section="${esc(category)}"><h2>${esc(label)} <span class="part-count">${counts.get(category) || 0}</span></h2><div class="part-grid">${cards}</div></section>`,
    );
  }
  const body = [
    t.partIntro,
    '',
    `<div class="catalog" data-catalog>`,
    `<div class="catalog-toolbar"><input type="search" data-catalog-q placeholder="${esc(t.search)}" aria-label="${esc(t.search)}" /><div class="catalog-chips">${chips.join('')}</div></div>`,
    sections.join('\n'),
    `</div>`,
    '',
  ].join('\n');
  return {
    locale,
    id: `${locale}/inventory/index`,
    order: 0,
    sidebarLabel: t.inventory,
    description: t.partIntro,
    title: t.inventory,
    body,
  } as SourcePage;
}

function partCard(locale: Locale, part: Part, kitNames: Map<string, string>): string {
  const href = `/${locale}/inventory/${part.id}/`;
  const photo = photoUrl(part.id);
  const img = photo
    ? `<img src="${esc(photo)}" alt="" />`
    : `<div class="part-photo-missing" aria-hidden="true"></div>`;
  const about = part.about;
  const aboutText = typeof about === 'string' ? about : `${about?.en || ''} ${about?.pl || ''}`;
  const hay = [part.id, part.name, part.notes, aboutText, noteHay(part.id), part.interface, part.voltage, ...(part.kits || []).map((id) => kitNames.get(id) || id)]
    .filter(Boolean)
    .join(' ')
    .replace(/\s+/g, ' ')
    .toLowerCase();
  return `<a class="part-card" href="${esc(href)}" data-part="${esc(hay)}">${img}<strong>${esc(part.name)}</strong></a>`;
}

function partPage(locale: Locale, part: Part, inventory: { parts: Part[]; kitNames: Map<string, string>; mentions: Map<string, Mention[]> }): SourcePage {
  const t = COPY[locale];
  const photo = photoUrl(part.id);
  const lessons = inventory.mentions.get(part.id) || [];
  const lessonLinks = lessons.length
    ? lessons
        .map((item) => `- [${escapeMd(item.titles[locale] || item.titles.en || item.slug)}](/${locale}/${item.slug}/)`)
        .join('\n')
    : t.none;
  const projects = (part.used_in || []).filter((name) => fs.existsSync(path.join(REPO_ROOT, 'projects', name, 'README.md')));
  const projectLinks = projects.length
    ? projects.map((name) => `- [${escapeMd(name)}](/${locale}/projects/${name}/)`).join('\n')
    : t.none;
  const kitLinks = (part.kits || []).map((id) => inventory.kitNames.get(id) || id).join(', ') || t.none;
  const noteAbs = partNoteFile(part.id, locale);
  const about = noteAbs ? '' : aboutFor(part, locale);
  const lines = [
    photo ? `![${part.name}](${photo})` : '',
    '',
    `| | |`,
    '| --- | --- |',
    `| ${t.status} | ${statusText(locale, part.status)} |`,
    `| ${t.qty} | ${part.qty ?? '—'} |`,
    `| ${t.voltage} | ${part.voltage || '—'} |`,
    `| ${t.interface} | ${part.interface || '—'} |`,
    `| ${t.kits} | ${escapeMd(kitLinks)} |`,
    '',
    (noteAbs || about) && part.notes ? `${part.notes}\n` : '',
    noteAbs ? `${PART_NOTE_MARKER}\n` : about ? `## ${t.notes}\n\n${about}\n` : part.notes ? `## ${t.notes}\n\n${part.notes}\n` : '',
    `## ${t.relatedLessons}`,
    '',
    lessonLinks,
    '',
    `## ${t.usedIn}`,
    '',
    projectLinks,
    '',
  ];
  const fallback = part.notes || part.name;
  return {
    locale,
    id: `${locale}/inventory/${part.id}`,
    order: 100,
    hidden: true,
    sidebarLabel: part.name,
    noteAbs: noteAbs || undefined,
    description: noteAbs ? firstNoteLine(fs.readFileSync(noteAbs, 'utf8'), fallback) : (about || fallback).split('\n')[0],
    title: part.name,
    body: lines.filter((line) => line !== undefined).join('\n'),
  } as SourcePage;
}

function loadInventory(): { parts: Part[]; kitNames: Map<string, string>; mentions: Map<string, Mention[]> } {
  const doc = parse(fs.readFileSync(path.join(REPO_ROOT, 'inventory/parts.yaml'), 'utf8')) as Record<string, unknown>;
  const kitNames = new Map<string, string>();
  for (const kit of (doc.kits as { id: string; name: string }[]) || []) kitNames.set(kit.id, kit.name);

  const parts: Part[] = [];
  for (const [key, value] of Object.entries(doc)) {
    if (key === 'meta' || key === 'kits' || !Array.isArray(value)) continue;
    for (const item of value) {
      if (!item || typeof item !== 'object' || !('id' in item)) continue;
      const row = item as Part;
      parts.push({ ...row, category: key, interface: row.interface ? String(row.interface) : undefined });
    }
  }
  const ids = new Set(parts.map((part) => part.id));
  if (ids.size !== parts.length) throw new Error('Duplicate part id in inventory/parts.yaml');

  const mentions = new Map<string, Mention[]>();
  const byKey = new Map<string, Mention>();
  const addMention = (partId: string, slug: string, title: string, locale: Locale) => {
    const key = `${partId}:${slug}`;
    const existing = byKey.get(key);
    if (existing) {
      existing.titles[locale] = title;
      return;
    }
    const item: Mention = { slug, titles: { [locale]: title } };
    byKey.set(key, item);
    const list = mentions.get(partId) || [];
    list.push(item);
    mentions.set(partId, list);
  };

  scanLessons(ids, addMention);
  for (const list of mentions.values()) list.sort((a, b) => a.slug.localeCompare(b.slug));
  return { parts, kitNames, mentions };
}

function scanLessons(ids: Set<string>, add: (partId: string, slug: string, title: string, locale: Locale) => void) {
  const jobs: { dir: string; slugPrefix: string; locale: Locale }[] = [
    { dir: 'lessons/components/en', slugPrefix: 'components', locale: 'en' },
    { dir: 'lessons/components/pl', slugPrefix: 'components', locale: 'pl' },
    { dir: 'lessons/kit-01-uno', slugPrefix: 'kits/kit-01', locale: 'en' },
    { dir: 'lessons/kit-03-4wd/en', slugPrefix: 'kits/kit-03', locale: 'en' },
    { dir: 'lessons/kit-03-4wd/pl', slugPrefix: 'kits/kit-03', locale: 'pl' },
  ];
  for (const job of jobs) {
    const dir = path.join(REPO_ROOT, job.dir);
    const componentTrack = job.dir.includes('lessons/components');
    for (const file of fs.readdirSync(dir)) {
      if (!file.endsWith('.md') || file === 'README.md' || file === 'LESSON_TEMPLATE.md') continue;
      const abs = path.join(dir, file);
      const raw = fs.readFileSync(abs, 'utf8');
      const found = componentTrack ? partsFocusIds(raw, ids) : sectionIds(raw, ids);
      if (!found.length) continue;
      const slug = `${job.slugPrefix}/${file.slice(0, -3)}`;
      const title = headingTitle(raw) || file;
      for (const id of found) add(id, slug, title, job.locale);
    }
  }
}

function partsFocusIds(markdown: string, ids: Set<string>): string[] {
  const line = markdown.split('\n').find((row) => row.includes('**Parts focus**'));
  return line ? backtickIds(line, ids) : [];
}

function sectionIds(markdown: string, ids: Set<string>): string[] {
  const lines = markdown.split('\n');
  let capture = false;
  const chunk: string[] = [];
  for (const line of lines) {
    if (line.startsWith('## ')) {
      if (capture) break;
      const title = line.slice(3).trim().toLowerCase();
      capture = ['parts', 'części', 'materials', 'materiały'].some((name) => title.startsWith(name));
      continue;
    }
    if (capture) chunk.push(line);
  }
  return backtickIds(chunk.join('\n'), ids);
}

function backtickIds(text: string, ids: Set<string>): string[] {
  const found = new Set<string>();
  for (const match of text.matchAll(/`([a-z0-9][a-z0-9-]*)`/g)) {
    if (ids.has(match[1])) found.add(match[1]);
  }
  return [...found];
}

function buildPageMap(pages: SourcePage[]): Map<string, string> {
  const map = new Map<string, string>();
  for (const page of pages) {
    if (!page.abs) continue;
    const href = pathnameFromId(page.id);
    map.set(path.normalize(page.abs), href);
    if (path.basename(page.abs) === 'README.md') map.set(path.normalize(path.dirname(page.abs)), href);
  }
  return map;
}

function rewriteBody(body: string, file: string, locale: Locale, pageMap: Map<string, string>): string {
  let fence = false;
  return body
    .split('\n')
    .map((line) => {
      if (/^\s*(```|~~~)/.test(line)) {
        fence = !fence;
        return line;
      }
      if (fence) return line;
      const withMd = line.replace(/(!?\[[^\]]*\])\(([^)]+)\)/g, (full, label: string, dest: string) => {
        const trimmed = dest.trim();
        const split = trimmed.match(/^(\S+)(\s+["'].*)$/);
        const url = split ? split[1] : trimmed;
        const suffix = split ? split[2] : '';
        if (url.startsWith('<')) return full;
        return `${label}(${rewriteUrl(url, file, locale, pageMap)}${suffix})`;
      });
      return withMd.replace(/\b(src|href)=("|')([^"']+)\2/g, (_full, attr: string, quote: string, url: string) => {
        return `${attr}=${quote}${rewriteUrl(url, file, locale, pageMap)}${quote}`;
      });
    })
    .join('\n');
}

function rewriteUrl(url: string, file: string, locale: Locale, pageMap: Map<string, string>): string {
  if (!url || url.startsWith('#') || /^(https?:|mailto:|\/)/.test(url)) return url;
  const hashAt = url.indexOf('#');
  const hash = hashAt >= 0 ? url.slice(hashAt) : '';
  const rawPath = hashAt >= 0 ? url.slice(0, hashAt) : url;
  let abs = resolveLinkTarget(file, rawPath);
  if (!insideRepo(abs)) return url;
  if (fs.existsSync(abs) && fs.statSync(abs).isDirectory()) {
    const readme = path.join(abs, 'README.md');
    if (fs.existsSync(readme)) abs = readme;
  } else if (!abs.endsWith('.md') && fs.existsSync(`${abs}.md`)) {
    abs = `${abs}.md`;
  }
  if (!insideRepo(abs)) return url;
  const posixRel = path.relative(REPO_ROOT, abs).split(path.sep).join('/');
  if (posixRel === 'inventory/parts.yaml') return `/${locale}/inventory/${hash}`;
  if (IMAGE_EXT.test(abs) && fs.existsSync(abs)) return `/repo/${posixRel}${hash}`;
  const href = pageMap.get(path.normalize(abs));
  if (href) return `${preferLocale(href, locale)}${hash}`;
  if (fs.existsSync(abs) && fs.statSync(abs).isFile()) return `/repo/${posixRel}${hash}`;
  return url;
}

function resolveLinkTarget(file: string, rawPath: string): string {
  const decoded = safeDecode(rawPath);
  const candidates = [path.resolve(path.dirname(file), decoded)];
  const projectDir = projectFolder(file);
  if (projectDir && projectDir !== path.dirname(file)) candidates.push(path.resolve(projectDir, decoded));
  const slash = decoded.replace(/\\/g, '/');
  for (const rootName of ['lessons/', 'projects/', 'inventory/']) {
    const at = slash.lastIndexOf(rootName);
    if (at >= 0) candidates.push(path.join(REPO_ROOT, slash.slice(at)));
  }
  if (slash.endsWith('WOKWI.md')) candidates.push(path.join(REPO_ROOT, 'WOKWI.md'));
  for (const candidate of candidates) {
    const abs = path.normalize(candidate);
    if (!insideRepo(abs)) continue;
    if (linkTargetExists(abs)) return abs;
    const numbered = uniqueNumberedMarkdown(abs);
    if (numbered) return numbered;
  }
  return path.normalize(candidates[0]);
}

function uniqueNumberedMarkdown(abs: string): string | null {
  if (!abs.endsWith('.md')) return null;
  const base = path.basename(abs, '.md');
  const num = base.match(/^(\d\d)-/);
  const dir = path.dirname(abs);
  if (!num || !/^\d\d-[a-z0-9-]+$/.test(base) || !fs.existsSync(dir)) return null;
  const matches = fs.readdirSync(dir).filter((name) => name.startsWith(`${num[1]}-`) && name.endsWith('.md'));
  return matches.length === 1 ? path.join(dir, matches[0]) : null;
}

function linkTargetExists(abs: string): boolean {
  return fs.existsSync(abs) || (!abs.endsWith('.md') && fs.existsSync(`${abs}.md`));
}

function insideRepo(abs: string): boolean {
  const rel = path.relative(REPO_ROOT, abs);
  return rel === '' || (!rel.startsWith('..') && !path.isAbsolute(rel));
}

function projectFolder(file: string): string | null {
  const rel = path.relative(path.join(REPO_ROOT, 'projects'), file);
  if (rel.startsWith('..') || path.isAbsolute(rel)) return null;
  const name = rel.split(path.sep)[0];
  return name ? path.join(REPO_ROOT, 'projects', name) : null;
}

function preferLocale(href: string, locale: Locale): string {
  if (locale === 'en' || href.startsWith(`/${locale}/`)) return href;
  return href.replace(/^\/en\//, `/${locale}/`);
}

function safeDecode(value: string): string {
  try {
    return decodeURIComponent(value);
  } catch {
    return value;
  }
}

const IMAGE_EXT = /\.(png|jpe?g|gif|svg|webp|avif)$/i;

function pathnameFromId(id: string): string {
  let slug = id;
  if (slug.endsWith('/index')) slug = slug.slice(0, -'/index'.length);
  return `/${slug}/`;
}

function headingTitle(raw: string): string | null {
  const match = raw.match(/^#\s+(.+)$/m);
  return match ? match[1].trim() : null;
}

function stripTitle(raw: string): string {
  return raw.replace(/^#\s+.+\n+/, '');
}

function sidebarLabelFor(title: string, file: string, locale: Locale): string {
  const base = path.basename(file);
  if (base === 'README.md') return COPY[locale].overview;
  const stem = base.replace(/\.md$/, '');
  if (DOC_LABELS[stem]) return DOC_LABELS[stem];
  const num = stem.match(/^(\d+)/);
  const pieces = title.split(/\s+[—–-]\s+/);
  const rest = pieces.length > 1 ? pieces.slice(1).join(' — ') : title;
  return num ? `${num[1]} · ${rest}` : rest;
}

function photoUrl(id: string): string | null {
  for (const ext of ['.jpg', '.jpeg', '.png', '.webp', '.svg']) {
    const rel = `inventory/images/${id}${ext}`;
    if (fs.existsSync(path.join(REPO_ROOT, rel))) return `/repo/${rel}`;
  }
  return null;
}

function orderedCategories(parts: Part[]): string[] {
  const present = new Set(parts.map((part) => part.category));
  const known = CATEGORY_ORDER.filter((key) => present.has(key));
  const extra = [...present].filter((key) => !CATEGORY_ORDER.includes(key)).sort();
  return [...known, ...extra];
}

function notePath(id: string, locale: Locale): string {
  return path.join(REPO_ROOT, 'inventory/notes', locale, `${id}.md`);
}

function partNoteFile(id: string, locale: Locale): string | null {
  const own = notePath(id, locale);
  if (fs.existsSync(own)) return own;
  const other = notePath(id, locale === 'pl' ? 'en' : 'pl');
  return fs.existsSync(other) ? other : null;
}

function noteHay(id: string): string {
  return LOCALES.map((locale) => {
    const file = notePath(id, locale);
    return fs.existsSync(file) ? fs.readFileSync(file, 'utf8') : '';
  })
    .filter(Boolean)
    .join(' ');
}

function firstNoteLine(raw: string, fallback: string): string {
  const line = stripTitle(raw)
    .split('\n')
    .map((row) => row.trim())
    .find((row) => row && !row.startsWith('#') && !row.startsWith('|') && !row.startsWith('```'));
  return (line || fallback).replace(/^[-*]\s+/, '');
}

function aboutFor(part: Part, locale: Locale): string {
  const about = part.about;
  if (!about) return '';
  if (typeof about === 'string') return about.trim();
  return (about[locale] || about.en || '').trim();
}

function statusText(locale: Locale, status?: string): string {
  if (!status) return '—';
  return COPY[locale].statusLabel[status] || status;
}

function esc(value: unknown): string {
  return String(value ?? '').replace(/[&<>"']/g, (char) => {
    return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[char] || char;
  });
}

function escapeMd(value: string): string {
  return value.replace(/\|/g, '\\|');
}

function assertRewrites(pages: SourcePage[]) {
  const component = pages.find((page) => page.id === 'en/components/01-breadboard-led-resistor');
  const kit = pages.find((page) => page.id === 'en/kits/kit-01/01-blinking-led');
  if (!component?.body.includes('/repo/lessons/components/images/wiring/01-breadboard-led-resistor.svg')) {
    throw new Error('Component lesson image was not rewritten to /repo/');
  }
  if (!kit?.body.includes('/repo/lessons/kit-01-uno/images/wiring/01-blinking-led.jpg')) {
    throw new Error('Kit 01 lesson image was not rewritten to /repo/');
  }
  const overview = pages.find((page) => page.id === 'en/projects/02-rgb-led/overview');
  if (!overview?.body.includes('/en/kits/kit-01/03-rgb-led/')) {
    throw new Error('Project overview did not link to the Kit 01 lesson');
  }
  const catalog = pages.find((page) => page.id === 'pl/inventory/index');
  const sonarCard = catalog?.body.match(/<a class="part-card" href="\/pl\/inventory\/ultrasonic-hcsr04\/"[^>]*>[\s\S]*?<\/a>/);
  if (!sonarCard || sonarCard[0].includes('\n') || !sonarCard[0].includes('/repo/inventory/images/ultrasonic-hcsr04.jpg')) {
    throw new Error('Inventory card for HC-SR04 must stay a photo and a name');
  }
  if (catalog?.body.includes('<h2 id="podstawowe-informacje">')) {
    throw new Error('HC-SR04 note leaked into the inventory list');
  }
  const sonar = pages.find((page) => page.id === 'pl/inventory/ultrasonic-hcsr04');
  if (!sonar?.body.includes('cm = us / 58.2') || !sonar.body.includes('/pl/components/24-ultrasonic-hcsr04-and-pulse/')) {
    throw new Error('HC-SR04 note was not loaded from inventory/notes');
  }
  for (const figure of ['pinout', 'timing', 'wiring']) {
    const src = `/repo/inventory/notes/images/ultrasonic-hcsr04-${figure}.svg`;
    if (!sonar.body.includes(src)) throw new Error(`HC-SR04 note is missing ${src}`);
  }
  if (sonar.body.includes(PART_NOTE_MARKER)) throw new Error('HC-SR04 note marker was left in the page');
  const sonarEn = pages.find((page) => page.id === 'en/inventory/ultrasonic-hcsr04');
  if (!sonarEn?.body.includes('/en/components/24-ultrasonic-hcsr04-and-pulse/')) {
    throw new Error('English HC-SR04 note is missing the lesson link');
  }
  const blink = pages.find((page) => page.id === 'en/projects/00-blink');
  if (blink?.body.includes('WOKWI.md') && !blink.body.includes('/en/wokwi/')) {
    throw new Error('WOKWI.md link was not rewritten to the site page');
  }
}
