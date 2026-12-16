# -*- coding: utf-8 -*-
"""TB Đào tạo – máy chủ nội bộ (chạy trong mạng LAN, không cần cài thêm gì ngoài Python 3).

Máy chủ làm 2 việc, cùng một địa chỉ:
  1. Phát trang web (index.html) cho các máy con.
  2. Lưu dữ liệu chung: /api/ping, /api/sync, /api/write (giống hệt máy chủ Cloudflare của dự án,
     nên trang web không cần sửa gì – nó tự nhận ra máy chủ này).

Dữ liệu lưu trong file du-lieu/du-lieu.db (SQLite). Tự sao lưu ra du-lieu/sao-luu/: mỗi lần mở máy chủ (giữ 20 bản),
mỗi ngày (giữ 30 bản, chụp lại sau mỗi 3 giờ nếu dữ liệu đổi) và mỗi tuần (giữ 26 bản, chụp lại mỗi ngày)
khi máy chủ đang chạy.
Cách chạy: bấm đúp CHAY-MAY-CHU.bat.  Tuỳ chọn:
  --port 8080          đổi cổng
  --doi-mat-khau       đặt lại mật khẩu chung
  --tai-thu-vien       tải sẵn các thư viện Word/Excel/phông chữ để dùng khi mạng LAN không có Internet
"""
import argparse, hmac, json, os, re, shutil, socket, sqlite3, sys, threading, time, urllib.request
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs, unquote

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'du-lieu')
LIBS = os.path.join(HERE, 'thu-vien')
DB_FILE = os.path.join(DATA, 'du-lieu.db')
PASS_FILE = os.path.join(DATA, 'mat-khau.txt')
PAGE = 120
MAX_DOC = 1900000
MAX_BODY = 40 * 1024 * 1024
KEY_RE = re.compile(r'^[A-Za-z0-9_]{1,40}/[^\s]{1,200}$')
CDN_RE = re.compile(r'https://(?:cdn\.jsdelivr\.net|unpkg\.com|cdnjs\.cloudflare\.com)/[^\s\'"`)]+')


def find_index():
    for p in (os.path.join(HERE, 'index.html'), os.path.join(HERE, '..', 'index.html')):
        if os.path.isfile(p):
            return os.path.abspath(p)
    sys.exit('Không thấy file index.html (phải nằm cạnh thư mục may-chu-noi-bo).')


INDEX = find_index()


def lan_ips():
    ips = set()
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            ips.add(info[4][0])
    except OSError:
        pass
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(('10.255.255.255', 1))
        ips.add(s.getsockname()[0])
        s.close()
    except OSError:
        pass
    return sorted(i for i in ips if not i.startswith('127.') and not i.startswith('169.254.'))


# ---------------- thư viện dùng khi không có Internet ----------------
def lib_path(url):
    return re.sub(r'[^A-Za-z0-9._@-]+', '_', url.split('://', 1)[1])


def download_libs():
    os.makedirs(LIBS, exist_ok=True)
    html = open(INDEX, encoding='utf-8').read()
    urls = sorted(set(CDN_RE.findall(html)))
    ok = 0
    for u in urls:
        dst = os.path.join(LIBS, lib_path(u))
        try:
            req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=60) as r, open(dst, 'wb') as f:
                f.write(r.read())
            print('  đã tải', u)
            ok += 1
        except Exception as e:  # noqa
            print('  LỖI', u, e)
    print(f'Tải được {ok}/{len(urls)} thư viện vào thư mục thu-vien.')
    print('Phông chữ Be Vietnam Pro cần Internet; không có thì trang dùng phông mặc định của máy.')


def page_html():
    html = open(INDEX, encoding='utf-8').read()
    if os.path.isdir(LIBS):
        def sub(m):
            u = m.group(0)
            return '/thu-vien/' + lib_path(u) if os.path.isfile(os.path.join(LIBS, lib_path(u))) else u
        html = CDN_RE.sub(sub, html)
    return html.encode('utf-8')


# ---------------- cơ sở dữ liệu ----------------
LOCK = threading.Lock()
db = None


BK_DIR = os.path.join(DATA, 'sao-luu')
# loại bản sao lưu: tiền tố tên file -> số bản giữ lại
BK_KEEP = {'du-lieu-': 20, 'ngay-': 30, 'tuan-': 26}


def backup(name, prefix):
    """Chép toàn bộ dữ liệu ra du-lieu/sao-luu/<name>.db rồi xoá bớt bản cũ cùng loại."""
    if not (os.path.isfile(DB_FILE) and os.path.getsize(DB_FILE) > 0):
        return
    os.makedirs(BK_DIR, exist_ok=True)
    dst = os.path.join(BK_DIR, name + '.db')
    tmp = dst + '.tmp'  # chép ra file tạm, xong mới đổi tên: bản dở dang không bị coi là đã sao lưu
    if os.path.exists(tmp):
        os.remove(tmp)
    src = sqlite3.connect(DB_FILE)
    out = sqlite3.connect(tmp)
    try:
        src.backup(out)
    finally:
        out.close()
        src.close()
    os.replace(tmp, dst)
    old = sorted(f for f in os.listdir(BK_DIR) if f.startswith(prefix) and f.endswith('.db'))
    for f in old[:-BK_KEEP[prefix]]:
        os.remove(os.path.join(BK_DIR, f))


def say(msg):
    """In ra màn hình; lỗi in (bảng mã cửa sổ lệnh không có tiếng Việt…) không làm dừng luồng sao lưu."""
    try:
        print(msg)
    except Exception:  # noqa
        try:
            print(msg.encode('ascii', 'replace').decode('ascii'))
        except Exception:  # noqa
            pass


DAY_REFRESH = 3 * 3600  # bản của ngày được chụp lại sau mỗi 3 giờ (nếu dữ liệu đã đổi)


def data_ver(path):
    """Số phiên bản dữ liệu (meta.ver) trong một file .db; không đọc được thì None."""
    try:
        con = sqlite3.connect(path)
        try:
            return con.execute('SELECT ver FROM meta WHERE id=1').fetchone()[0]
        finally:
            con.close()
    except Exception:  # noqa
        return None


def auto_backup():
    """Chạy nền: mỗi ngày 1 bản (giữ 30 ngày), mỗi tuần 1 bản (giữ 26 tuần ≈ 6 tháng).
    Bản của ngày được chụp lại (ghi đè) sau mỗi 3 giờ, bản của tuần chụp lại mỗi ngày – chỉ khi dữ liệu
    đã đổi kể từ lần chụp (so meta.ver hiện tại với meta.ver trong file sao lưu)."""
    while True:
        try:
            now = datetime.now()
            y, w, _ = now.isocalendar()
            with LOCK:
                cur = db.execute('SELECT ver FROM meta WHERE id=1').fetchone()[0]
            jobs = [('ngay-' + now.strftime('%Y%m%d'), 'ngay-'), ('tuan-%d-W%02d' % (y, w), 'tuan-')]
            for name, prefix in jobs:
                path = os.path.join(BK_DIR, name + '.db')
                if os.path.isfile(path):
                    mt = os.path.getmtime(path)
                    if prefix == 'ngay-':
                        due = time.time() - mt >= DAY_REFRESH
                    else:
                        due = datetime.fromtimestamp(mt).date() != now.date()
                    if not due or data_ver(path) == cur:
                        continue
                    what = 'làm mới'
                else:
                    what = 'tạo'
                with LOCK:
                    backup(name, prefix)
                say(' Đã tự sao lưu (%s): sao-luu/%s.db' % (what, name))
        except Exception as e:  # noqa
            say(' Lỗi tự sao lưu: %s' % e)
        time.sleep(1800)  # kiểm tra lại sau 30 phút


def open_db():
    global db
    os.makedirs(DATA, exist_ok=True)
    backup('du-lieu-' + datetime.now().strftime('%Y%m%d-%H%M%S'), 'du-lieu-')  # mỗi lần mở máy chủ
    db = sqlite3.connect(DB_FILE, check_same_thread=False, isolation_level=None)
    db.execute('PRAGMA journal_mode=WAL')
    db.execute('PRAGMA synchronous=FULL')
    db.execute('CREATE TABLE IF NOT EXISTS docs (k TEXT PRIMARY KEY, v TEXT, d INTEGER NOT NULL DEFAULT 0, ver INTEGER NOT NULL)')
    db.execute('CREATE INDEX IF NOT EXISTS docs_ver ON docs(ver)')
    db.execute('CREATE TABLE IF NOT EXISTS meta (id INTEGER PRIMARY KEY CHECK (id = 1), ver INTEGER NOT NULL)')
    db.execute('INSERT OR IGNORE INTO meta (id, ver) VALUES (1, 0)')


def get_password(reset):
    os.makedirs(DATA, exist_ok=True)
    if not reset and os.path.isfile(PASS_FILE):
        p = open(PASS_FILE, encoding='utf-8').read().strip()
        if p:
            return p
    print('\nĐặt MẬT KHẨU CHUNG cho trung tâm (nhân viên nhập mật khẩu này khi mở trang lần đầu).')
    while True:
        p = input('Mật khẩu (ít nhất 6 ký tự): ').strip()
        if len(p) >= 6:
            break
        print('Mật khẩu quá ngắn.')
    open(PASS_FILE, 'w', encoding='utf-8').write(p)
    print('Đã lưu mật khẩu trong du-lieu\\mat-khau.txt (chỉ nằm trên máy chủ).\n')
    return p


PASSWORD = ''


class H(BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    server_version = 'TBDaoTao'

    def log_message(self, fmt, *a):
        if '/api/sync' not in (a[0] if a else ''):
            sys.stdout.write('%s  %s  %s\n' % (time.strftime('%H:%M:%S'), self.address_string(), fmt % a))

    def send(self, code, body, ctype='application/json; charset=utf-8', extra=None):
        if isinstance(body, str):
            body = body.encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type,X-App-Pass')
        self.send_header('Access-Control-Allow-Methods', 'GET,POST,OPTIONS')
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def j(self, o, code=200):
        self.send(code, json.dumps(o, ensure_ascii=False))

    def authed(self):
        got = self.headers.get('X-App-Pass') or ''
        if hmac.compare_digest(got.encode('utf-8'), PASSWORD.encode('utf-8')):
            return True
        time.sleep(0.6)
        self.j({'error': 'Sai mật khẩu'}, 401)
        return False

    def do_OPTIONS(self):
        self.send(204, b'')

    def do_GET(self):
        u = urlparse(self.path)
        p = unquote(u.path)
        if p in ('/', '/index.html'):
            return self.send(200, page_html(), 'text/html; charset=utf-8')
        if p.startswith('/thu-vien/'):
            f = os.path.join(LIBS, os.path.basename(p))
            if os.path.isfile(f):
                ct = 'text/css' if f.endswith('.css') else 'application/javascript'
                return self.send(200, open(f, 'rb').read(), ct + '; charset=utf-8', {'Cache-Control': 'max-age=86400'})
            return self.send(404, b'', 'text/plain')
        if p == '/api/ping':
            return self.j({'ok': True, 'app': 'tb-dao-tao', 'ready': True, 'noi_bo': True})
        if p == '/api/sync':
            if not self.authed():
                return
            q = parse_qs(u.query)
            try:
                since = max(0, int(q.get('since', ['0'])[0]))
            except ValueError:
                since = 0
            paged = 'after' in q
            after = q.get('after', [''])[0]
            with LOCK:
                ver = db.execute('SELECT ver FROM meta WHERE id=1').fetchone()[0]
                if since >= ver:
                    return self.j({'ver': ver, 'docs': []})
                where = 'd = 0' if since == 0 else 'ver > ?'
                args = [] if since == 0 else [since]
                if paged:
                    rows = db.execute(f'SELECT k, v, d FROM docs WHERE {where} AND k > ? ORDER BY k LIMIT {PAGE}', args + [after]).fetchall()
                else:
                    rows = db.execute(f'SELECT k, v, d FROM docs WHERE {where}', args).fetchall()
            parts = ['{"k":%s,"d":1}' % json.dumps(k) if d else '{"k":%s,"v":%s}' % (json.dumps(k), v) for k, v, d in rows]
            more = rows[-1][0] if paged and len(rows) == PAGE else ''
            return self.send(200, '{"ver":%d,"more":%s,"docs":[%s]}' % (ver, json.dumps(more), ','.join(parts)))
        self.j({'error': 'Không có đường dẫn này'}, 404)

    def do_POST(self):
        u = urlparse(self.path)
        if u.path != '/api/write':
            return self.j({'error': 'Không có đường dẫn này'}, 404)
        n = int(self.headers.get('Content-Length') or 0)
        if n > MAX_BODY:
            self.rfile.read(min(n, MAX_BODY))
            return self.j({'error': 'Dữ liệu gửi lên quá lớn'}, 413)
        raw = self.rfile.read(n)
        if not self.authed():
            return
        try:
            body = json.loads(raw.decode('utf-8'))
        except Exception:  # noqa
            return self.j({'error': 'Dữ liệu gửi lên không hợp lệ'}, 400)
        ops = body.get('ops') if isinstance(body, dict) else None
        if not isinstance(ops, list) or not ops or len(ops) > 500:
            return self.j({'error': 'Danh sách ghi không hợp lệ'}, 400)
        for o in ops:
            if not isinstance(o, dict) or not isinstance(o.get('k'), str) or not KEY_RE.match(o['k']):
                return self.j({'error': 'Khoá không hợp lệ: ' + str(o.get('k') if isinstance(o, dict) else o)[:60]}, 400)
        enc = []
        for o in ops:
            if o.get('v') is None:
                enc.append((o['k'], None))
            else:
                s = json.dumps(o['v'], ensure_ascii=False, separators=(',', ':'))
                if len(s) > MAX_DOC:
                    return self.j({'error': 'Bản ghi quá lớn: ' + o['k']}, 413)
                enc.append((o['k'], s))
        with LOCK:  # cả lô là một giao dịch: hoặc ghi hết, hoặc không ghi gì
            try:
                db.execute('BEGIN IMMEDIATE')
                db.execute('UPDATE meta SET ver = ver + 1 WHERE id=1')
                ver = db.execute('SELECT ver FROM meta WHERE id=1').fetchone()[0]
                for k, s in enc:
                    if s is None:
                        db.execute('INSERT INTO docs (k,v,d,ver) VALUES (?,NULL,1,?) ON CONFLICT(k) DO UPDATE SET v=NULL,d=1,ver=excluded.ver', (k, ver))
                    else:
                        db.execute('INSERT INTO docs (k,v,d,ver) VALUES (?,?,0,?) ON CONFLICT(k) DO UPDATE SET v=excluded.v,d=0,ver=excluded.ver', (k, s, ver))
                db.execute('COMMIT')
            except Exception as e:  # noqa
                try:
                    db.execute('ROLLBACK')
                except Exception:  # noqa
                    pass
                return self.j({'error': str(e)[:200]}, 500)
        self.j({'ok': True, 'ver': ver, 'n': len(enc)})


def main():
    global PASSWORD
    ap = argparse.ArgumentParser()
    ap.add_argument('--port', type=int, default=8080)
    ap.add_argument('--doi-mat-khau', action='store_true')
    ap.add_argument('--tai-thu-vien', action='store_true')
    a = ap.parse_args()
    if a.tai_thu_vien:
        return download_libs()
    PASSWORD = get_password(a.doi_mat_khau)
    open_db()
    threading.Thread(target=auto_backup, daemon=True).start()
    srv = ThreadingHTTPServer(('0.0.0.0', a.port), H)
    srv.daemon_threads = True
    print('=' * 60)
    print(' TB ĐÀO TẠO – MÁY CHỦ NỘI BỘ ĐANG CHẠY')
    print('=' * 60)
    print(' Trên máy chủ này mở:   http://localhost:%d' % a.port)
    for ip in lan_ips():
        print(' Trên các máy con mở:   http://%s:%d' % (ip, a.port))
    print(' Dữ liệu lưu tại:       ' + DB_FILE)
    print(' Tự sao lưu tại:        ' + BK_DIR + ' (mỗi ngày, mỗi tuần)')
    print(' (Giữ cửa sổ này mở. Đóng cửa sổ = tắt máy chủ.)')
    print('=' * 60)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print('\nĐã tắt máy chủ.')


if __name__ == '__main__':
    main()
