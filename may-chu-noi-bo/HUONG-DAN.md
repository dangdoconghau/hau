# Chạy TB Đào tạo trên máy chủ nội bộ (1 máy chủ + nhiều máy con)

Cách này **không cần Internet và không cần Cloudflare**. Một máy trong mạng nội bộ làm máy chủ, các máy con mở trình duyệt vào địa chỉ của máy chủ. Mọi người dùng chung một dữ liệu, ai sửa thì các máy kia thấy sau vài giây.

> Dữ liệu của máy chủ nội bộ **tách riêng** với trang trên Cloudflare (hau.dangconghauu.workers.dev). Muốn chuyển dữ liệu qua lại thì dùng **Cài đặt → Sao lưu** rồi **Khôi phục** (xem mục 5).

## 1. Chuẩn bị máy chủ (làm một lần)

1. Cài **Python 3** (https://www.python.org/downloads/). Khi cài, **tick vào ô "Add python.exe to PATH"**. Không cần cài thêm gì khác.
2. Chép **cả thư mục `hau`** (gồm file `index.html` và thư mục `may-chu-noi-bo`) sang máy chủ, ví dụ vào `C:\TB-DaoTao`.
3. Mở cổng cho các máy con: bấm **chuột phải** vào `may-chu-noi-bo\MO-CONG-TUONG-LUA.bat` → **Run as administrator**. (Nếu không làm bước này, các máy con thường không vào được dù ping thấy nhau.)
4. *(Chỉ cần nếu mạng nội bộ không có Internet)* Khi máy chủ **đang có Internet**, bấm đúp `TAI-THU-VIEN-DUNG-KHI-KHONG-CO-INTERNET.bat` một lần để tải sẵn thư viện Word/Excel. Chữ trên trang sẽ dùng phông mặc định của máy, không ảnh hưởng chức năng.

## 2. Mở máy chủ

1. Bấm đúp `may-chu-noi-bo\CHAY-MAY-CHU.bat`.
2. Lần đầu, máy hỏi **mật khẩu chung** (ít nhất 6 ký tự). Đây là mật khẩu mọi nhân viên nhập khi mở trang lần đầu trên mỗi máy. Máy lưu mật khẩu trong `du-lieu\mat-khau.txt`, chỉ nằm trên máy chủ. Muốn đổi mật khẩu: chạy `CHAY-MAY-CHU.bat --doi-mat-khau`.
3. Cửa sổ hiện các dòng như:
   ```
   Trên máy chủ này mở:   http://localhost:8080
   Trên các máy con mở:   http://192.168.1.19:8080
   ```
4. **Giữ cửa sổ này mở** trong suốt giờ làm việc. Đóng cửa sổ là tắt máy chủ.

Nên đặt cho máy chủ **địa chỉ IP cố định** (hoặc nhờ người quản lý mạng giữ nguyên IP đó) để địa chỉ các máy con không bị đổi.

## 3. Mở trên các máy con

1. Mở trình duyệt (Chrome, Edge, Cốc Cốc…) và gõ địa chỉ do máy chủ in ra, ví dụ `http://192.168.1.19:8080`.
2. Nhập **mật khẩu chung**, tích "Ghi nhớ trên máy này".
3. Dùng bình thường. Có thể thêm trang vào thanh dấu trang để mở nhanh.

## 4. Dữ liệu và sao lưu

- Dữ liệu nằm trong `may-chu-noi-bo\du-lieu\du-lieu.db` trên máy chủ.
- Dữ liệu được giữ mãi, không tự xoá. Không có giới hạn tổng dung lượng, chỉ phụ thuộc ổ cứng (dữ liệu vài nghìn học viên chỉ vài chục MB).
- **Tự sao lưu** ra `du-lieu\sao-luu\`:
  - mỗi lần mở máy chủ: file `du-lieu-<ngày giờ>.db`, giữ 20 bản gần nhất;
  - mỗi ngày (khi máy chủ đang chạy): file `ngay-<ngày>.db`, giữ 30 ngày;
  - mỗi tuần: file `tuan-<năm>-W<tuần>.db`, giữ 26 tuần (khoảng 6 tháng).
- Bản sao lưu nằm cùng ổ cứng với dữ liệu. Nên chép thư mục `du-lieu` sang ổ khác hoặc USB đều đặn (ví dụ cuối tuần) để phòng hỏng máy.
- **Lấy lại dữ liệu từ bản sao lưu:** tắt máy chủ, đổi tên file `du-lieu.db` cũ (để dự phòng), chép file sao lưu muốn dùng vào `du-lieu\` và đổi tên thành `du-lieu.db`, rồi mở lại máy chủ.
- **Khi cập nhật phần mềm:** chỉ cần chép đè file `index.html` mới (cạnh thư mục `may-chu-noi-bo`). Dữ liệu nằm riêng trong `du-lieu\du-lieu.db` nên vẫn còn nguyên. Các máy con tải lại trang (Ctrl + F5). Khi bản cập nhật có đổi file `server.py` thì chép đè cả `server.py` rồi tắt và mở lại máy chủ. **Không xoá và không chép đè thư mục `du-lieu`.**

## 5. Chuyển dữ liệu từ Cloudflare sang máy chủ nội bộ (hoặc ngược lại)

1. Trên trang đang có dữ liệu: **Cài đặt → Sao lưu dữ liệu** → tải file `.json`.
2. Trên trang đích: **Cài đặt → Khôi phục** → chọn file đó. (Thao tác này **ghi đè** dữ liệu của trang đích.)

## 6. Nếu máy con không vào được

| Hiện tượng | Cách xử lý |
|---|---|
| Trang không mở, báo "không thể truy cập" | Chưa mở cổng: chạy `MO-CONG-TUONG-LUA.bat` với quyền Quản trị trên **máy chủ**. Kiểm tra máy chủ đang mở cửa sổ `CHAY-MAY-CHU.bat`. |
| Gõ sai địa chỉ | Dùng đúng địa chỉ IP do cửa sổ máy chủ in ra (không dùng `localhost` trên máy con). |
| Cổng 8080 bị chiếm | Chạy `CHAY-MAY-CHU.bat --port 8090`, rồi mở cổng 8090: `MO-CONG-TUONG-LUA.bat 8090`. |
| Báo "Không kết nối được máy chủ dữ liệu" | Máy chủ đã tắt hoặc đổi IP. Mở lại máy chủ, xem lại địa chỉ. |
| Báo "Mật khẩu không đúng" | Nhập lại mật khẩu trong `du-lieu\mat-khau.txt` trên máy chủ. |
| Báo "Chưa lưu được" ở góc trên | Mất kết nối tới máy chủ. Không đóng trang: khi máy chủ lên lại, trang tự lưu tiếp. |

## Lưu ý an toàn
- Mật khẩu chung và dữ liệu chỉ đi trong mạng nội bộ, **không mã hoá** (địa chỉ `http`). Chỉ dùng trong mạng tin cậy, không mở cổng này ra Internet.
- Hai người sửa **hai học viên cùng một khoá đúng cùng lúc** có thể ghi đè sửa đổi của nhau (giới hạn đã biết của phần mềm).
