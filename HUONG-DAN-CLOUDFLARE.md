# Hướng dẫn đưa TB Đào tạo lên Cloudflare

Kết quả: trang chạy tại địa chỉ dạng `https://tb-dao-tao.pages.dev`, mọi người trong trung tâm
dùng chung một kho dữ liệu (Cloudflare D1), đăng nhập bằng **một mật khẩu chung**.
Mỗi lần cập nhật `index.html` trên GitHub, Cloudflare tự đưa bản mới lên trong khoảng 1 phút.

Gói miễn phí của Cloudflare là đủ dùng (D1 miễn phí: 5 GB dữ liệu, 5 triệu lượt đọc và 100.000 lượt ghi mỗi ngày).

## Các file trong kho

| File | Tác dụng |
|---|---|
| `index.html` | Trang TB Đào tạo |
| `functions/api/[[path]].js` | Máy chủ dữ liệu (Cloudflare tự chạy, không cần sửa) |
| `worker.js`, `wrangler.jsonc`, `.assetsignore` | Cấu hình khi chạy dạng Worker (Cách A) |
| `schema.sql` | Cấu trúc cơ sở dữ liệu (máy chủ tự tạo, chỉ dùng khi cần tạo tay) |

## Bước 1 – Tạo tài khoản
Vào https://dash.cloudflare.com/sign-up, đăng ký bằng email và xác nhận email.

## Cách A (dễ nhất) – Worker nối với GitHub

Giao diện mới của Cloudflare mặc định tạo **Worker**. Kho đã có sẵn `wrangler.jsonc` và `worker.js` nên chạy được ngay.

1. Menu trái **Workers & Pages → Create → Import a repository** (Continue with GitHub), chọn kho **`dangdoconghau/hau`**.
2. Để nguyên mọi ô (Deploy command `npx wrangler deploy`, Root directory `/`) → **Create and deploy**.
   Lần đưa lên đầu tiên Cloudflare **tự tạo cơ sở dữ liệu D1 `tb-daotao`** và gắn vào Worker, không cần tạo tay.
3. Vào Worker vừa tạo → **Settings → Variables and Secrets → Add**:
   - Type: **Secret**, Variable name: **`APP_PASS`**, Value: mật khẩu chung → **Deploy**.
   - Phải chọn **Secret**, không chọn **Text**. Biến Secret được giữ qua các lần cập nhật từ GitHub.
   - Đặt ở **Settings → Variables and Secrets** (biến khi chạy), **không** đặt ở mục *Build → Variables and secrets* (chỉ dùng lúc build, trang không đọc được).
4. Mở địa chỉ Worker (dạng `https://<tên-worker>.<tên-tài-khoản>.workers.dev`, xem ở **Settings → Domains & Routes**),
   thêm `/api/ping` vào cuối: thấy `"ready":true` là xong. Chuyển sang **Bước 5** bên dưới.

Nếu bản build báo lỗi, vào **Deployments / Builds** của Worker, bấm **Retry build** (lần đầu có thể chạy trước khi kho có file cấu hình).

## Cách B – Pages (giao diện cũ)

## Bước 2 – Tạo cơ sở dữ liệu D1
1. Ở menu trái chọn **Storage & Databases → D1 SQL Database**.
2. Bấm **Create** (Tạo), đặt tên `tb-daotao`, bấm **Create**.

(Không cần chạy lệnh tạo bảng: máy chủ tự tạo ở lần ghi đầu tiên.)

## Bước 3 – Tạo trang Pages nối với GitHub
1. Menu trái chọn **Workers & Pages → Create**.
2. Chọn thẻ **Pages** (nếu chỉ thấy Workers, bấm dòng *“Looking to deploy Pages? Get started”*).
3. Chọn **Import an existing Git repository** (Connect to Git), đăng nhập GitHub và cho phép truy cập kho **`dangdoconghau/hau`**.
4. Chọn kho `hau` → **Begin setup**:
   - **Project name**: `tb-dao-tao` (sẽ thành địa chỉ `tb-dao-tao.pages.dev`)
   - **Production branch**: `main`
   - **Framework preset**: `None`
   - **Build command**: để trống
   - **Build output directory**: `/`
5. Bấm **Save and Deploy**, chờ báo *Success*.

## Bước 4 – Gắn cơ sở dữ liệu và đặt mật khẩu
Vào project `tb-dao-tao` → **Settings**:
1. **Bindings → Add → D1 database**
   - Variable name: **`DB`** (viết hoa, đúng 2 chữ)
   - D1 database: chọn `tb-daotao` → **Save**
2. **Variables and Secrets → Add**
   - Type: **Secret**
   - Variable name: **`APP_PASS`**
   - Value: mật khẩu chung của trung tâm (nên dài từ 10 ký tự, có chữ và số) → **Save**
3. Vào thẻ **Deployments**, ở bản mới nhất bấm **⋯ → Retry deployment** để áp dụng cài đặt.

Kiểm tra: mở `https://tb-dao-tao.pages.dev/api/ping`, thấy `"ready":true` là xong.

## Bước 5 – Chuyển dữ liệu từ trang Claude sang
1. Trên trang Claude: **Cài đặt → Sao lưu** → tải file `SaoLuu_DaoTao_<ngày>.json`.
2. Mở `https://tb-dao-tao.pages.dev`, nhập mật khẩu chung → **Đăng nhập**.
3. **Cài đặt → Khôi phục** → chọn file vừa tải. Góc trên hiện *“Đã lưu lên đám mây”* là xong.

Gửi địa chỉ và mật khẩu cho đồng nghiệp. Ai mở trang cũng thấy cùng dữ liệu, thay đổi của người này
hiện sang máy người kia sau vài giây.

## Cập nhật phiên bản mới
Chỉ cần thay `index.html` trên GitHub (Add file → Upload files, hoặc `git push`).
Cloudflare tự đưa lên, xem tiến trình ở thẻ **Deployments**. Số phiên bản hiện ở góc trên thanh bên.

## Đổi mật khẩu
**Settings → Variables and Secrets → APP_PASS → Edit**, rồi **Retry deployment**.
Mọi người sẽ được hỏi mật khẩu mới ở lần mở trang tiếp theo.

## Lưu ý
- Dữ liệu có CCCD, ngày sinh, địa chỉ học viên: chỉ đưa mật khẩu cho người cần dùng, đổi mật khẩu khi có người nghỉ việc.
- Vẫn nên **Cài đặt → Sao lưu** định kỳ (ví dụ mỗi tuần) và cất file ở máy hoặc ổ mạng của trung tâm.
- Nút **“Dùng tạm trên máy này”** ở màn hình đăng nhập chỉ lưu trong trình duyệt, không vào kho chung.
- Có thể gắn tên miền riêng: project → **Custom domains → Set up a custom domain**.
