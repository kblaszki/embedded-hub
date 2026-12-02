# Embedded Hub notes site

Static bilingual site for the parts catalog, kit lessons, and firmware projects. Lesson Markdown stays in `lessons/` and `projects/`; this folder only publishes it.

```bash
cd site
npm install
npm run dev
```

Open http://localhost:4321 — English is `/en/`, Polish is `/pl/`. Kit 01 and the project write-ups are English; the Polish routes show that text with Starlight’s “not translated yet” notice.

`npm run build` writes `site/dist/`. For a GitHub project site, set `base` in `astro.config.mjs` to `/embedded-hub/` before building.
