/* TB Đào tạo – máy chủ dữ liệu chung (Cloudflare Pages Functions + D1)
   Đường dẫn:
     GET  /api/ping              -> kiểm tra máy chủ (không cần mật khẩu)
     GET  /api/sync?since=<ver>  -> các bản ghi thay đổi sau phiên bản <ver>
     POST /api/write {ops:[{k,v}]} -> ghi / xoá (v = null) nhiều bản ghi
   Cần: binding D1 tên DB, biến bí mật APP_PASS (mật khẩu chung). */
const J = (o, s = 200) => new Response(JSON.stringify(o), {
  status: s,
  headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', ...CORS },
});
const CORS = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Methods': 'GET,POST,OPTIONS',
  'Access-Control-Allow-Headers': 'Content-Type,X-App-Pass',
};
const PAGE = 120;
const KEY_RE = /^[A-Za-z0-9_]{1,40}\/[^\s]{1,200}$/;

async function ensureSchema(db) {
  await db.batch([
    db.prepare('CREATE TABLE IF NOT EXISTS docs (k TEXT PRIMARY KEY, v TEXT, d INTEGER NOT NULL DEFAULT 0, ver INTEGER NOT NULL)'),
    db.prepare('CREATE INDEX IF NOT EXISTS docs_ver ON docs(ver)'),
    db.prepare('CREATE TABLE IF NOT EXISTS meta (id INTEGER PRIMARY KEY CHECK (id = 1), ver INTEGER NOT NULL)'),
    db.prepare('INSERT OR IGNORE INTO meta (id, ver) VALUES (1, 0)'),
  ]);
}

function same(a, b) {
  const x = new TextEncoder().encode(a || ''), y = new TextEncoder().encode(b || '');
  let r = x.length ^ y.length;
  for (let i = 0; i < Math.max(x.length, y.length); i++) r |= (x[i] || 0) ^ (y[i] || 0);
  return r === 0;
}

export async function onRequest({ request, env, params }) {
  const path = [].concat(params.path || []).join('/');
  if (request.method === 'OPTIONS') return new Response(null, { status: 204, headers: CORS });
  if (path === 'ping') return J({ ok: true, app: 'tb-dao-tao', ready: !!(env.DB && env.APP_PASS) });
  if (!env.DB) return J({ error: 'Chưa gắn cơ sở dữ liệu D1 (binding DB)' }, 500);
  if (!env.APP_PASS) return J({ error: 'Chưa đặt mật khẩu APP_PASS' }, 500);
  if (!same(request.headers.get('X-App-Pass'), env.APP_PASS)) return J({ error: 'Sai mật khẩu' }, 401);
  const db = env.DB;
  try {
    if (path === 'sync' && request.method === 'GET') {
      const u = new URL(request.url).searchParams;
      const since = Math.max(0, parseInt(u.get('since') || '0', 10) || 0);
      const paged = u.has('after'), after = u.get('after') || '';
      let meta;
      try { meta = await db.prepare('SELECT ver FROM meta WHERE id = 1').first(); }
      catch (e) { await ensureSchema(db); meta = { ver: 0 }; }
      const ver = (meta && meta.ver) || 0;
      if (since >= ver) return J({ ver, docs: [] });
      /* chia trang theo khoá để mỗi lần gọi ít dữ liệu, không vượt giới hạn CPU / bộ nhớ của Worker */
      const where = since === 0 ? 'd = 0' : 'ver > ?1';
      const sql = paged
        ? `SELECT k, v, d FROM docs WHERE ${where} AND k > ?2 ORDER BY k LIMIT ${PAGE}`
        : `SELECT k, v, d FROM docs WHERE ${where}`;
      let q = db.prepare(sql);
      q = paged ? q.bind(since, after) : (since === 0 ? q : q.bind(since));
      const { results } = await q.all();
      /* v đã là chuỗi JSON trong D1: ghép thẳng, không JSON.parse lại (tiết kiệm CPU) */
      const parts = results.map(r => r.d ? '{"k":' + JSON.stringify(r.k) + ',"d":1}' : '{"k":' + JSON.stringify(r.k) + ',"v":' + r.v + '}');
      const more = paged && results.length === PAGE ? results[results.length - 1].k : '';
      return new Response('{"ver":' + ver + ',"more":' + JSON.stringify(more) + ',"docs":[' + parts.join(',') + ']}', {
        headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', ...CORS },
      });
    }
    if (path === 'write' && request.method === 'POST') {
      let body;
      try { body = await request.json(); } catch (e) { return J({ error: 'Dữ liệu gửi lên không hợp lệ' }, 400); }
      const ops = Array.isArray(body && body.ops) ? body.ops : null;
      if (!ops || !ops.length || ops.length > 500) return J({ error: 'Danh sách ghi không hợp lệ' }, 400);
      for (const o of ops) if (!o || typeof o.k !== 'string' || !KEY_RE.test(o.k)) return J({ error: 'Khoá không hợp lệ: ' + String(o && o.k).slice(0, 60) }, 400);
      await ensureSchema(db);
      const stmts = [db.prepare('UPDATE meta SET ver = ver + 1 WHERE id = 1')];
      for (const o of ops) {
        if (o.v === null || o.v === undefined) {
          stmts.push(db.prepare('INSERT INTO docs (k, v, d, ver) VALUES (?, NULL, 1, (SELECT ver FROM meta WHERE id = 1)) ON CONFLICT(k) DO UPDATE SET v = NULL, d = 1, ver = excluded.ver').bind(o.k));
        } else {
          const s = JSON.stringify(o.v);
          if (s.length > 1900000) return J({ error: 'Bản ghi quá lớn: ' + o.k }, 413);
          stmts.push(db.prepare('INSERT INTO docs (k, v, d, ver) VALUES (?, ?, 0, (SELECT ver FROM meta WHERE id = 1)) ON CONFLICT(k) DO UPDATE SET v = excluded.v, d = 0, ver = excluded.ver').bind(o.k, s));
        }
      }
      await db.batch(stmts);
      const m = await db.prepare('SELECT ver FROM meta WHERE id = 1').first();
      return J({ ok: true, ver: m.ver, n: ops.length });
    }
    return J({ error: 'Không có đường dẫn này' }, 404);
  } catch (e) {
    const msg = String(e && e.message || e);
    return J({ error: msg }, /too big|SQLITE_TOOBIG|exceeded/i.test(msg) ? 413 : 500);
  }
}
