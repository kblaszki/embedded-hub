import fs from 'node:fs';
import path from 'node:path';

const SERVED_EXT = new Set([
  '.png', '.jpg', '.jpeg', '.gif', '.svg', '.webp', '.avif',
  '.md', '.json', '.ino', '.h', '.hpp', '.csv', '.txt', '.yaml', '.yml',
]);
const CONTENT_TYPE = {
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.gif': 'image/gif',
  '.svg': 'image/svg+xml',
  '.webp': 'image/webp',
  '.avif': 'image/avif',
  '.md': 'text/plain; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.ino': 'text/plain; charset=utf-8',
  '.h': 'text/plain; charset=utf-8',
  '.hpp': 'text/plain; charset=utf-8',
  '.csv': 'text/plain; charset=utf-8',
  '.txt': 'text/plain; charset=utf-8',
  '.yaml': 'text/plain; charset=utf-8',
  '.yml': 'text/plain; charset=utf-8',
};
const SKIP_FILE = new Set(['secrets.h', '.env', 'credentials.json']);

/**
 * Serve lesson images and linked repo files at /repo/... in dev, and copy them into dist/repo on build.
 * Lesson Markdown stays in place; the loader rewrites relative URLs to this prefix.
 */
export function repoAssetsPlugin(repoRoot) {
  const root = path.resolve(repoRoot);

  function resolveSafe(urlPath) {
    let rel = decodeURIComponent((urlPath || '/').split('?')[0]);
    if (rel.startsWith('/repo/')) rel = rel.slice('/repo'.length);
    const abs = path.normalize(path.join(root, rel));
    if (abs !== root && !abs.startsWith(root + path.sep)) return null;
    return abs;
  }

  function copyAssets(destRoot) {
    for (const top of ['inventory', 'lessons', 'projects']) {
      const start = path.join(root, top);
      if (!fs.existsSync(start)) continue;
      walk(start, (abs) => {
        if (!servedFile(abs)) return;
        const rel = path.relative(root, abs);
        const dest = path.join(destRoot, rel);
        fs.mkdirSync(path.dirname(dest), { recursive: true });
        fs.copyFileSync(abs, dest);
      });
    }
    const wokwi = path.join(root, 'WOKWI.md');
    if (fs.existsSync(wokwi)) {
      fs.mkdirSync(destRoot, { recursive: true });
      fs.copyFileSync(wokwi, path.join(destRoot, 'WOKWI.md'));
    }
  }

  return {
    name: 'embedded-hub-repo-assets',
    configureServer(server) {
      server.middlewares.use('/repo', (req, res, next) => {
        const abs = resolveSafe(req.url || '/');
        if (!abs || !fs.existsSync(abs) || !fs.statSync(abs).isFile()) return next();
        if (!servedFile(abs)) return next();
        const ext = path.extname(abs).toLowerCase();
        res.setHeader('Content-Type', CONTENT_TYPE[ext] || 'application/octet-stream');
        fs.createReadStream(abs).pipe(res);
      });
    },
    writeBundle(options) {
      if (!options.dir) return;
      copyAssets(path.join(options.dir, 'repo'));
    },
  };
}

function servedFile(abs) {
  const base = path.basename(abs);
  if (SKIP_FILE.has(base) || base.startsWith('.env')) return false;
  return SERVED_EXT.has(path.extname(abs).toLowerCase());
}

function walk(dir, visit) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (entry.name === 'node_modules' || entry.name === 'dist' || entry.name.startsWith('.')) continue;
    const abs = path.join(dir, entry.name);
    if (entry.isDirectory()) walk(abs, visit);
    else visit(abs);
  }
}
