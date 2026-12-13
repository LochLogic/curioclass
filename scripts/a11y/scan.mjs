import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { chromium } from 'playwright';
import AxeBuilder from '@axe-core/playwright';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const REPO_ROOT = path.resolve(__dirname, '..', '..');

const AXE_TAGS = ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'];

const MIME_TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'application/javascript; charset=utf-8',
  '.mjs': 'application/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.webp': 'image/webp',
  '.gif': 'image/gif',
  '.ico': 'image/x-icon',
  '.woff2': 'font/woff2',
  '.woff': 'font/woff',
  '.ttf': 'font/ttf',
  '.txt': 'text/plain; charset=utf-8',
  '.xml': 'application/xml; charset=utf-8',
  '.webmanifest': 'application/manifest+json; charset=utf-8',
};

function parseArgs(argv) {
  const opts = {
    all: false,
    strict: false,
    dist: process.env.CURIO_DIST ? path.resolve(process.env.CURIO_DIST) : path.join(REPO_ROOT, 'dist'),
    out: path.join(REPO_ROOT, 'build', 'a11y.json'),
    baseUrl: null,
    concurrency: 4,
    limit: null,
    help: false,
  };
  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    if (arg === '--all') {
      opts.all = true;
    } else if (arg === '--strict') {
      opts.strict = true;
    } else if (arg === '--help' || arg === '-h') {
      opts.help = true;
    } else if (arg === '--dist' && argv[i + 1]) {
      opts.dist = path.resolve(argv[++i]);
    } else if (arg === '--out' && argv[i + 1]) {
      opts.out = path.resolve(argv[++i]);
    } else if (arg === '--base-url' && argv[i + 1]) {
      opts.baseUrl = argv[++i].replace(/\/+$/, '');
    } else if (arg === '--concurrency' && argv[i + 1]) {
      const n = Number.parseInt(argv[++i], 10);
      if (Number.isFinite(n) && n > 0) opts.concurrency = n;
    } else if (arg === '--limit' && argv[i + 1]) {
      const n = Number.parseInt(argv[++i], 10);
      if (Number.isFinite(n) && n > 0) opts.limit = n;
    } else {
      console.error(`Unknown option: ${arg}`);
      process.exit(2);
    }
  }
  return opts;
}

function printHelp() {
  console.log(`Usage: node scan.mjs [options]

Scans the built Curio Class site in dist/ with axe-core (WCAG 2.2 AA) in local
Playwright Chromium and writes a JSON report to build/a11y.json.

Options:
  --all                Scan all built HTML pages in dist/ (default: key pages)
  --strict             Exit with code 1 if any violations or errors are found
  --dist <dir>         Built site directory (default: ../../dist or $CURIO_DIST)
  --out <file>         JSON report path (default: ../../build/a11y.json)
  --base-url <url>     Use an already-running local server instead of starting one
  --concurrency <n>    Parallel browser pages to scan at once (default: 4)
  --limit <n>          Maximum number of pages to scan
  -h, --help           Show this help message
`);
}

function globToRegex(pattern) {
  const escaped = pattern
    .replace(/[.+^${}()|[\]\\]/g, '\\$&')
    .replace(/\*/g, '.*')
    .replace(/\?/g, '.');
  return new RegExp(`^${escaped}$`);
}

function loadAssetsIgnore(distDir) {
  const ignorePath = path.join(distDir, '.assetsignore');
  if (!fs.existsSync(ignorePath)) return [];
  return fs
    .readFileSync(ignorePath, 'utf-8')
    .split(/\s+/)
    .filter(Boolean)
    .map(globToRegex);
}

function walkHtmlFiles(distDir) {
  const ignorePatterns = loadAssetsIgnore(distDir);
  const results = [];

  function walk(dir) {
    const entries = fs.readdirSync(dir, { withFileTypes: true });
    entries.sort((a, b) => a.name.localeCompare(b.name));
    for (const entry of entries) {
      const full = path.join(dir, entry.name);
      if (entry.isDirectory()) {
        walk(full);
      } else if (entry.isFile() && entry.name.endsWith('.html')) {
        const stem = entry.name.slice(0, -5);
        const parentName = path.basename(dir);
        // Match scripts/check_site.py: skip standalone tool files (tools/<id>/<id>.html).
        if (parentName === stem) continue;
        const rel = path.relative(distDir, full).split(path.sep).join('/');
        if (ignorePatterns.some((rx) => rx.test(rel))) continue;
        results.push(rel);
      }
    }
  }

  walk(distDir);
  return results;
}

function relHtmlToUrlPath(rel) {
  if (rel === 'index.html') return '/';
  if (rel.endsWith('/index.html')) return '/' + rel.slice(0, -'index.html'.length);
  return '/' + rel;
}

function firstSubdirWithIndex(distDir, subdir, predicate = null) {
  const root = path.join(distDir, subdir);
  if (!fs.existsSync(root)) return null;
  const entries = fs.readdirSync(root, { withFileTypes: true });
  entries.sort((a, b) => a.name.localeCompare(b.name));
  for (const entry of entries) {
    if (!entry.isDirectory()) continue;
    const indexPath = path.join(root, entry.name, 'index.html');
    if (!fs.existsSync(indexPath)) continue;
    if (predicate && !predicate(path.join(root, entry.name), entry.name)) continue;
    return `/${subdir}/${entry.name}/`;
  }
  return null;
}

function resolveKeyPages(distDir) {
  const pages = [];
  const skipped = [];

  function addIfExists(urlPath, fileRel, label) {
    if (fs.existsSync(path.join(distDir, fileRel))) {
      pages.push(urlPath);
      return true;
    }
    skipped.push(`${label} (${urlPath})`);
    return false;
  }

  // 1. Home
  addIfExists('/', 'index.html', 'home');

  // 2. Recess shelf
  addIfExists('/recess/', 'recess/index.html', 'recess');

  // 3. One tool page (prefer beat-lab, otherwise first built tool page)
  if (fs.existsSync(path.join(distDir, 'tools', 'beat-lab', 'index.html'))) {
    pages.push('/tools/beat-lab/');
  } else {
    const fallbackTool =
      firstSubdirWithIndex(distDir, 'tools', (dir, name) => fs.existsSync(path.join(dir, `${name}.html`))) ||
      firstSubdirWithIndex(distDir, 'tools');
    if (fallbackTool) pages.push(fallbackTool);
    else skipped.push('tool page (/tools/<id>/)');
  }

  // 4. One Recess game page (prefer chess, otherwise first Recess game page)
  if (fs.existsSync(path.join(distDir, 'recess', 'chess', 'index.html'))) {
    pages.push('/recess/chess/');
  } else {
    const fallbackGame = firstSubdirWithIndex(distDir, 'recess');
    if (fallbackGame) pages.push(fallbackGame);
    else skipped.push('recess game page (/recess/<id>/)');
  }

  // 5. Find / search
  addIfExists('/search/', 'search/index.html', 'search');

  // 6. 404 page
  addIfExists('/404.html', '404.html', '404');

  // 7. One library page (prefer alice-wonderland, otherwise first book, otherwise /library/)
  if (fs.existsSync(path.join(distDir, 'library', 'alice-wonderland', 'index.html'))) {
    pages.push('/library/alice-wonderland/');
  } else {
    const fallbackBook = firstSubdirWithIndex(distDir, 'library');
    if (fallbackBook) {
      pages.push(fallbackBook);
    } else if (fs.existsSync(path.join(distDir, 'library', 'index.html'))) {
      pages.push('/library/');
    } else {
      skipped.push('library page (build with --library to include)');
    }
  }

  return { pages, skipped };
}

function startLocalServer(distDir) {
  return new Promise((resolve, reject) => {
    const server = http.createServer((req, res) => {
      const rawUrl = (req.url || '/').split('?')[0];
      let decoded;
      try {
        decoded = decodeURIComponent(rawUrl);
      } catch {
        res.writeHead(400, { 'Content-Type': 'text/plain; charset=utf-8' });
        res.end('Bad Request');
        return;
      }

      const relPath = decoded.replace(/^\/+/, '');
      const candidate = path.resolve(distDir, relPath);
      if (!candidate.startsWith(distDir)) {
        res.writeHead(403, { 'Content-Type': 'text/plain; charset=utf-8' });
        res.end('Forbidden');
        return;
      }

      let filePath = null;
      if (fs.existsSync(candidate) && fs.statSync(candidate).isFile()) {
        filePath = candidate;
      } else if (fs.existsSync(candidate) && fs.statSync(candidate).isDirectory()) {
        const indexCandidate = path.join(candidate, 'index.html');
        if (fs.existsSync(indexCandidate) && fs.statSync(indexCandidate).isFile()) {
          filePath = indexCandidate;
        }
      } else if (fs.existsSync(`${candidate}.html`) && fs.statSync(`${candidate}.html`).isFile()) {
        filePath = `${candidate}.html`;
      }

      if (filePath) {
        const ext = path.extname(filePath).toLowerCase();
        res.writeHead(200, { 'Content-Type': MIME_TYPES[ext] || 'application/octet-stream' });
        fs.createReadStream(filePath).pipe(res);
        return;
      }

      const notFound = path.join(distDir, '404.html');
      if (fs.existsSync(notFound)) {
        res.writeHead(404, { 'Content-Type': 'text/html; charset=utf-8' });
        fs.createReadStream(notFound).pipe(res);
        return;
      }

      res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' });
      res.end('Not Found');
    });

    server.on('error', reject);
    server.listen(0, '127.0.0.1', () => {
      const addr = server.address();
      resolve({ server, baseUrl: `http://127.0.0.1:${addr.port}` });
    });
  });
}

function isAllowedLocalUrl(requestUrl, allowedOrigin) {
  if (requestUrl.startsWith('data:') || requestUrl.startsWith('blob:') || requestUrl === 'about:blank') {
    return true;
  }
  try {
    return new URL(requestUrl).origin === allowedOrigin;
  } catch {
    return false;
  }
}

async function scanOnePage(context, baseUrl, pagePath) {
  const page = await context.newPage();
  try {
    const response = await page.goto(`${baseUrl}${pagePath}`, {
      waitUntil: 'domcontentloaded',
      timeout: 30000,
    });
    const status = response ? response.status() : null;
    const results = await new AxeBuilder({ page }).withTags(AXE_TAGS).analyze();
    const violations = results.violations.map((v) => ({
      id: v.id,
      impact: v.impact || 'unknown',
      description: v.description,
      help: v.help,
      helpUrl: v.helpUrl,
      nodes: v.nodes.map((n) => ({
        target: n.target,
        html: n.html,
        failureSummary: n.failureSummary || '',
      })),
    }));
    const violationCount = violations.reduce((sum, v) => sum + v.nodes.length, 0);
    return { path: pagePath, status, error: null, violationCount, violations };
  } catch (err) {
    return {
      path: pagePath,
      status: null,
      error: err instanceof Error ? err.message : String(err),
      violationCount: 0,
      violations: [],
    };
  } finally {
    await page.close();
  }
}

function summarizeRules(pageResults) {
  const byRule = new Map();
  for (const page of pageResults) {
    for (const v of page.violations) {
      let entry = byRule.get(v.id);
      if (!entry) {
        entry = {
          id: v.id,
          impact: v.impact,
          description: v.description,
          help: v.help,
          helpUrl: v.helpUrl,
          nodes: 0,
          pages: 0,
          pageCounts: new Map(),
        };
        byRule.set(v.id, entry);
      }
      const count = v.nodes.length;
      entry.nodes += count;
      entry.pages += 1;
      entry.pageCounts.set(page.path, (entry.pageCounts.get(page.path) || 0) + count);
    }
  }

  return Array.from(byRule.values())
    .map((entry) => {
      const worstPages = Array.from(entry.pageCounts.entries())
        .sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))
        .slice(0, 5)
        .map(([p, count]) => ({ path: p, count }));
      return {
        id: entry.id,
        impact: entry.impact,
        description: entry.description,
        help: entry.help,
        helpUrl: entry.helpUrl,
        nodes: entry.nodes,
        pages: entry.pages,
        worstPages,
      };
    })
    .sort((a, b) => b.nodes - a.nodes || b.pages - a.pages || a.id.localeCompare(b.id));
}

async function main() {
  const opts = parseArgs(process.argv.slice(2));
  if (opts.help) {
    printHelp();
    process.exit(0);
  }

  if (!fs.existsSync(opts.dist) || !fs.statSync(opts.dist).isDirectory()) {
    console.error(`Built site not found at ${opts.dist}. Run python -X utf8 scripts/build_site.py first.`);
    process.exit(2);
  }

  let pagePaths;
  let skippedNotes = [];
  if (opts.all) {
    pagePaths = walkHtmlFiles(opts.dist).map(relHtmlToUrlPath);
  } else {
    const resolved = resolveKeyPages(opts.dist);
    pagePaths = resolved.pages;
    skippedNotes = resolved.skipped;
  }

  if (opts.limit && pagePaths.length > opts.limit) {
    pagePaths = pagePaths.slice(0, opts.limit);
  }

  if (pagePaths.length === 0) {
    console.error('No HTML pages found to scan.');
    process.exit(2);
  }

  let serverHandle = null;
  let baseUrl = opts.baseUrl;
  if (!baseUrl) {
    serverHandle = await startLocalServer(opts.dist);
    baseUrl = serverHandle.baseUrl;
  }
  const allowedOrigin = new URL(baseUrl).origin;

  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext();
  await context.route('**/*', (route) => {
    if (isAllowedLocalUrl(route.request().url(), allowedOrigin)) {
      return route.continue();
    }
    return route.abort('blockedbyclient');
  });

  const results = new Array(pagePaths.length);
  let nextIndex = 0;
  const workerCount = Math.min(opts.concurrency, pagePaths.length);

  async function worker() {
    while (true) {
      const idx = nextIndex++;
      if (idx >= pagePaths.length) return;
      results[idx] = await scanOnePage(context, baseUrl, pagePaths[idx]);
    }
  }

  try {
    await Promise.all(Array.from({ length: workerCount }, () => worker()));
  } finally {
    await context.close();
    await browser.close();
    if (serverHandle) {
      await new Promise((resolve) => serverHandle.server.close(resolve));
    }
  }

  const rules = summarizeRules(results);
  const pagesWithViolations = results.filter((p) => p.violationCount > 0).length;
  const totalViolations = results.reduce((sum, p) => sum + p.violationCount, 0);
  const errors = results.filter((p) => p.error);

  fs.mkdirSync(path.dirname(opts.out), { recursive: true });
  const report = {
    generatedAt: new Date().toISOString(),
    mode: opts.all ? 'all' : 'key',
    tags: AXE_TAGS,
    distDir: opts.dist,
    pagesScanned: results.length,
    pagesWithViolations,
    totalViolations,
    errorCount: errors.length,
    rules,
    pages: results,
  };
  fs.writeFileSync(opts.out, JSON.stringify(report, null, 2) + '\n', 'utf-8');

  if (skippedNotes.length > 0) {
    console.log(`Skipped missing key page(s): ${skippedNotes.join(', ')}`);
  }
  console.log(
    `Scanned ${results.length} page(s) (WCAG 2.2 AA): ${totalViolations} violation(s) across ${pagesWithViolations} page(s), ${rules.length} rule(s), ${errors.length} error(s).`
  );
  if (rules.length === 0) {
    console.log('No WCAG 2.2 AA violations found.');
  } else {
    for (const rule of rules) {
      const worst = rule.worstPages
        .slice(0, 3)
        .map((w) => `${w.path} (${w.count})`)
        .join(', ');
      console.log(
        `${rule.id} [${rule.impact}]: ${rule.nodes} on ${rule.pages} page(s) | worst: ${worst}`
      );
    }
  }
  for (const err of errors) {
    console.log(`ERROR ${err.path}: ${err.error}`);
  }
  console.log(`Report written to ${path.relative(REPO_ROOT, opts.out).split(path.sep).join('/')}`);

  if (opts.strict && (totalViolations > 0 || errors.length > 0)) {
    process.exit(1);
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(2);
});
