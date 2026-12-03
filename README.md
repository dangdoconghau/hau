# hau

Kho lưu trữ các công cụ hỗ trợ Phòng Đào tạo (đào tạo lái xe).

## tb-dao-tao/

Mã nguồn trang **TB Đào tạo**: một file HTML duy nhất, mở trực tiếp bằng trình duyệt.

Bản đang chạy: https://claude.ai/artifact/Xx2L1XMycYgsgrLSpjrpSK

Các chức năng chính:
- **Báo cáo thí sinh**: 5 tab (Phiếu thí sinh, Danh sách tổng hợp, Kết quả sát hạch, Tiến độ đào tạo, Thống kê), lọc cột, xuất Excel, các mục điều kiện.
- **Kỳ sát hạch**: nhập Excel 18 cột, tự gộp khi nhập lại, tìm thí sinh và lịch sử thi, xuất Excel 2 định dạng.
- **Khoá học – Kế hoạch đào tạo**: các giai đoạn LT / Sa hình / Đường trường / Kiểm tra tốt nghiệp, gợi ý lịch, tự chuyển bước theo ngày.

### Cách cập nhật bản sao lưu

Mỗi lần trang được sửa, chép file `index.html` mới đè vào `tb-dao-tao/index.html` và commit kèm số phiên bản, ví dụ: `TB Đào tạo: phiên bản 7 – ...`.
Xem lịch sử: `git log -- tb-dao-tao/index.html`.
