// Curio Class Worker: everything is static assets, except the pictures, which live in the R2 bucket curioclass-media
// (the 20,000-file limit on static assets, docs/ROADMAP.md). The R2 key is the path under dist/, except that Word Wall art,
// served at /topics/<id>/words/art/, keeps its key from before topic pages moved (modules/<id>/words/art/).
// scripts/sync_media.py uploads new pictures before a deploy; build_site.py writes dist/.assetsignore so they skip the asset upload.
const MEDIA = /^\/((?:library\/[^/]+\/art\/[^/]+\.jpg)|(?:topics\/[^/]+\/words\/art\/[^/]+\.webp))$/;
const r2key = p => p.replace(/^topics\//, 'modules/');
// The Front Office documents (scripts/front_office_docs.py) live in the same bucket under their own path, so the
// whole curriculum costs the static-asset limit nothing. The page asks for them with ?v=<build hash>: that exact URL
// never changes, so it caches for a year; without ?v= they cache for five minutes.
const DOCS = /^\/(front-office\/docs\/[a-z0-9-]+\/[a-z0-9-]+\.json)$/;
// The work board (/ops, unlisted) lives in the bucket under ops/: .github/workflows/ops.yml rebuilds it on every push to
// main without waiting for the site build (2026-12-10, Lemay). Never cached. A path R2 lacks falls back to the assets.
const OPS = /^\/(ops\/(?:[a-z0-9-]+\/)*(?:[a-z0-9-]+\.(?:html|json|css|js|svg))?)$/;
const OPS_TYPES = {html: 'text/html; charset=utf-8', json: 'application/json; charset=utf-8', css: 'text/css; charset=utf-8',
  js: 'text/javascript; charset=utf-8', svg: 'image/svg+xml'};

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    let path;
    try { path = decodeURIComponent(url.pathname); } catch { path = url.pathname; }
    if (path === '/api/message') return message(request, env);
    if (path === '/ops/messages.json') return messageCount(request, env);
    if (/^\/ops(?:\/[a-z0-9-]+)*$/.test(path)) return Response.redirect(url.origin + path + '/' + url.search, 301);
    const o = OPS.exec(path);
    if (o && ['GET', 'HEAD'].includes(request.method)) {
      const key = o[1].endsWith('/') ? o[1] + 'index.html' : o[1];
      const obj = await env.MEDIA.get(key);
      if (!obj) return env.ASSETS.fetch(request);
      const headers = new Headers({'content-type': OPS_TYPES[key.split('.').pop()] || 'application/octet-stream',
        'cache-control': 'no-store', 'x-robots-tag': 'noindex, nofollow', etag: obj.httpEtag});
      return new Response(request.method === 'HEAD' ? null : obj.body, { headers });
    }
    const m = MEDIA.exec(path), d = DOCS.exec(path);
    if (!(m || d) || !['GET', 'HEAD'].includes(request.method)) return env.ASSETS.fetch(request);

    const cache = caches.default;
    const versioned = d && /^\?v=[a-f0-9]{6,40}$/.test(url.search);
    const key = new Request(url.origin + url.pathname + (versioned ? url.search : ''), { method: 'GET' });
    let res = await cache.match(key);
    if (!res) {
      const obj = await env.MEDIA.get(m ? r2key(m[1]) : d[1]);
      if (!obj) return env.ASSETS.fetch(request);  // not in R2: the asset 404 page
      const headers = new Headers();
      obj.writeHttpMetadata(headers);
      headers.set('etag', obj.httpEtag);
      headers.set('cache-control', m ? 'public, max-age=604800' : versioned ? 'public, max-age=31536000, immutable' : 'public, max-age=300');
      if (d) headers.set('x-robots-tag', 'noindex, nofollow');
      res = new Response(obj.body, { headers });
      ctx.waitUntil(cache.put(key, res.clone()));
    }
    if (request.headers.get('if-none-match') && request.headers.get('if-none-match') === res.headers.get('etag'))
      return new Response(null, { status: 304, headers: res.headers });
    return request.method === 'HEAD' ? new Response(null, { headers: res.headers }) : res;
  },
};

// Messages from the home page banner. Stored: the message, its kind, who they are (optional), an email (optional) and
// the date. Never the IP address or device details. The rate limit key is used to count and is not stored.
const KINDS = ['broken', 'feedback', 'idea', 'hello'];
const ROLES = ['', 'teacher', 'parent', 'student', 'other'];
const DAILY_CAP = 500;

function reply(status, body) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { 'content-type': 'application/json', 'cache-control': 'no-store' },
  });
}

// How many messages nobody has pulled yet (scripts/messages.py marks them read), for the work board at /ops. The address
// is open to anyone who has it, so it gives the number only: never a message, an email, a kind or a date.
async function messageCount(request, env) {
  if (!['GET', 'HEAD'].includes(request.method)) return reply(405, { ok: false });
  let res;
  try {
    const row = await env.MSG.prepare('SELECT COUNT(*) AS n FROM messages WHERE read = 0').first();
    res = reply(200, { waiting: row.n });
  } catch { res = reply(503, { ok: false }); }
  res.headers.set('x-robots-tag', 'noindex, nofollow');
  return res;
}

async function message(request, env) {
  if (request.method !== 'POST') return reply(405, { ok: false, error: 'Send with POST.' });
  if (new URL(request.url).origin !== request.headers.get('origin')) return reply(403, { ok: false, error: 'Wrong origin.' });
  const who = request.headers.get('cf-connecting-ip') || 'unknown';
  const { success } = await env.MSG_LIMIT.limit({ key: who });
  if (!success) return reply(429, { ok: false, error: 'That is a lot of messages at once. Please wait a minute.' });
  let d;
  try { d = await request.json(); } catch { return reply(400, { ok: false, error: 'That did not arrive in one piece.' }); }
  if (d.website) return reply(200, { ok: true });  // the hidden trap field: only robots fill it in
  const text = String(d.message || '').trim();
  const kind = KINDS.includes(d.kind) ? d.kind : 'feedback';
  const said = String(d.role || '').toLowerCase();
  const role = ROLES.includes(said) ? said : '';
  // A student's email is never taken: the page hides the field, and this drops one that arrives anyway.
  const email = role === 'student' ? '' : String(d.email || '').trim();
  const page = String(d.page || '').slice(0, 200);
  if (text.length < 2) return reply(400, { ok: false, error: 'Write a message first.' });
  if (text.length > 2000) return reply(400, { ok: false, error: 'Please keep it under 2,000 characters.' });
  if (email && (email.length > 200 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)))
    return reply(400, { ok: false, error: 'That email does not look right. You can leave it empty.' });
  const today = new Date().toISOString().slice(0, 10);
  const row = await env.MSG.prepare('SELECT COUNT(*) AS n FROM messages WHERE created >= ?').bind(today).first();
  if (row && row.n >= DAILY_CAP) return reply(503, { ok: false, error: 'The mailbox is full for today. Please try tomorrow.' });
  await env.MSG.prepare('INSERT INTO messages (created, kind, role, message, email, page) VALUES (?, ?, ?, ?, ?, ?)')
    .bind(new Date().toISOString(), kind, role, text, email, page).run();
  return reply(200, { ok: true });
}
