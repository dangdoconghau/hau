# Nhật ký cập nhật – TB Đào tạo

Ghi lại các thay đổi của phần mềm bằng lời dễ hiểu. Bản mới nhất ở trên cùng. Danh sách đầy đủ, có cả các bản cũ, xem trong phần mềm ở **Cài đặt → Phiên bản**.

Trang web: https://hau.dangconghauu.workers.dev

---


## Bản 35 – 19/12/2026

**Kỳ sát hạch**
- **Kết quả cuối theo người.** Mỗi người (theo từng hạng) có một kết quả cuối: Đạt nếu đã đạt ở bất kỳ kỳ nào; Rớt nếu đã đi thi mà chưa đạt; Vắng nếu chỉ toàn vắng; Chờ nếu chưa có kết quả.
- **Cộng dồn phần đạt, bỏ Mô phỏng.** Đạt đủ Lý thuyết, Hình, Đường qua các kỳ thì tính Đạt sát hạch. Mỗi phần đã đạt chỉ được giữ **1 năm**. Các hạng A chỉ cần Lý thuyết + Hình. Kỳ quy định cũ đạt Lý thuyết, Hình, Đường mà rớt Mô phỏng cũng tính Đạt (khung tìm thí sinh ghi rõ kết quả gốc). Ai đã Đạt thì giữ nguyên Đạt.
- **Bước học viên** tự chuyển sang đạt sát hạch khi đạt nhờ cộng dồn. Học viên có bước do người dùng đặt tay thì giữ nguyên. Không bao giờ tự hạ bước.
- **Số liệu tổng quan đếm theo người**: thẻ Thống kê (Tổng quan theo hạng), 4 ô số liệu đầu trang (đổi theo năm đang chọn) và ô tỉ lệ sát hạch ở trang Tổng quan. Một người thi nhiều kỳ chỉ đếm một lần. Bảng của từng kỳ vẫn đếm như cũ.
- Đỗ hạng này rồi thi hạng khác được tính riêng từng hạng, không cộng dồn chéo hạng.
- **Xuất Excel và XML tổng hợp** (nút trong thẻ Thống kê sát hạch, theo năm đang chọn): danh sách mỗi người một dòng (số kỳ đã thi, ngày đạt từng phần, kết quả cuối, kỳ đạt) và bảng thống kê theo hạng.

**Quản lý dữ liệu: sao lưu từng phần**
- Mỗi phần (Khoá & học viên, Lịch học, DAT, Cabin, LT online, Kỳ sát hạch, Mẫu biểu, Bản sao BC1, Giáo viên & xe) có nút **Sao lưu** và **Khôi phục** riêng.
- Khôi phục chỉ ghi đè đúng phần đó. Trước khi ghi đè, phần mềm tự tải về bản sao lưu của phần hiện tại. Sau khi khôi phục có nút **Hoàn tác khôi phục** (còn tới khi tải lại trang).
- Với LT online, Cabin, DAT: hộp xác nhận báo số học viên không có trong file. Mặc định chỉ ghi đè học viên có trong file, giữ số liệu của học viên khác.
- File sai phần, file hỏng hoặc thiếu thông tin bắt buộc bị từ chối, không làm hỏng dữ liệu.

**Việc cần làm:** Ctrl+F5 trên mọi máy; máy chủ nội bộ thì chép đè `index.html`. Lần mở đầu tiên, một số học viên đạt nhờ cộng dồn (hoặc chỉ rớt Mô phỏng ở kỳ cũ) sẽ tự chuyển sang bước đạt sát hạch.

## Bản 34.9 – 19/12/2026

Sửa nốt các chỗ nhỏ tìm thấy ở vòng kiểm thử 5:
- Câu chữ ở chân menu và trang DAT dễ hiểu hơn ("dữ liệu dùng chung…").
- Thống kê kỳ sát hạch không còn chữ "Kỳ Kỳ" lặp lại.
- Hạng B số tự động hiện "B.01" cả ở dòng thông tin khoá và cột GPLX.
- Trang DAT: khi bật kiểm tra xe mà có phiên chưa được tính giờ vì xe chưa khai báo, trang hiện dòng nhắc kèm đường vào **Xe & hạn tập lái**.
- Nút **Bước tiếp** của khoá: nếu bước hiện tại còn việc chưa đánh dấu xong thì hiện danh sách việc còn thiếu và hỏi lại trước khi chuyển.
- Hộp gán khoá khi nạp file DAT có nút **"Không gán khoá, để sau"**. Dữ liệu vẫn được nạp, gán khoá sau ở tab Tổng hợp.
- Ô đỏ **"Cần kiểm tra lại"** ở góc trên: sau khi xem lại dữ liệu, bấm vào ô đó để tắt cảnh báo.
- Dùng trên máy (không có máy chủ): đang có hộp hỏi ghi đè giữa 2 tab thì phần mềm hỏi lại trước khi đóng trang.
- Kiểm tra kết nối máy chủ lúc mở trang không bị treo khi máy chủ trả lời dở dang.
- Việc cần làm: Ctrl+F5 trên mọi máy. Máy chủ nội bộ thì chép đè `index.html`.

## Bản 34.8 – 17/12/2026

- Trang Tổng quan: khoá đã quá ngày bế giảng giờ ghi "đã quá bế giảng N ngày", không còn số ngày âm (ví dụ "còn -254 ngày").
- Tab trình duyệt có biểu tượng chữ "TB". Trước đây trình duyệt tải lại cả trang (khoảng 261 KB) chỉ để tìm biểu tượng.
- Việc cần làm: bấm Ctrl+F5 trên mọi máy. Máy chủ nội bộ thì chép đè file `index.html`.

## Bản 34.7 – 17/12/2026

- Sửa lỗi ô nhập ngày: trước đây gõ tới phần năm thì bị ngắt (ô tự nhảy thành năm 0002 và trang vẽ lại). Nay cứ gõ đủ 4 số năm, phần mềm mới áp dụng bộ lọc. Áp dụng cho mọi ô ngày: khoảng thời gian phiên học và ngày cuối chạy DAT, cùng các bộ lọc ngày khác.

**Bạn cần làm:** tải lại trang (Ctrl+F5).

---

## Bản 34.1 → 34.6 – 16–17/12/2026 (đội kiểm thử liên tục, 4 vòng)

**Giao diện Cài đặt gọn gàng (34.1)**
- Trang Cài đặt, Cài đặt giao diện và Quản lý dữ liệu chia thành các mục thu/mở. Mỗi mục có một dòng tóm tắt. Có nút "Mở tất cả / Thu tất cả". Mỗi máy nhớ riêng mục nào đang mở.
- Menu trái có nhóm "Cài đặt & dữ liệu" xổ ra/thu vào.

**Sửa lỗi do đội kiểm thử tìm ra**
- Không còn ghép nhầm 2 người sinh đôi (trùng tên, trùng ngày sinh, không có mã) ở Cabin và Kỳ sát hạch. Dòng không chắc thì để bạn tự chọn người.
- Ô tìm kiếm: người khớp đúng dấu, đúng từ trong tên lên đầu, ví dụ gõ "tran" thì Trần đứng trước Trang. Không mất người nào so với trước. Người khớp địa chỉ xếp cuối.
- Hạng B số tự động hiện thống nhất là **B.01**, cả trên màn hình, file Excel xuất ra và mẫu biểu in. Dữ liệu bên trong không đổi.
- Trên điện thoại, nút trong bảng to hơn và nút Xoá cách xa nút Sửa.
- Ô lọc Cabin ghi "Máy 1 · N dòng (M đạt)".
- Nạp DAT nhiều file thì có tóm tắt từng file, và luôn hỏi gán khoá cho mã khoá mới.
- Giờ cabin hoặc km DAT vô lý thì gắn nhãn "Số liệu lạ". Km âm không được cộng.
- Nạp nhầm file vào Kỳ sát hạch thì có cảnh báo đỏ, phải xác nhận thêm mới lưu được.
- Mã học viên trong DS ĐẠT/CHƯA ĐẠT ghi có dấu "-" như hệ thống đào tạo.
- Khôi phục file sao lưu bị hỏng hoặc thiếu phần nào thì không còn báo lỗi. Phần file không có thì giữ nguyên dữ liệu đang có, và hộp hỏi ghi rõ phần nào được giữ.
- Chữ số trên các ô số ở trang DAT dễ đọc hơn ở chế độ sáng.

**Kết nối máy chủ an toàn hơn**
- Máy chủ chậm hoặc tắt lúc mở trang: phần mềm hiện màn "Không kết nối được máy chủ dữ liệu" kèm nút **Thử lại**. Trước đây phần mềm lặng lẽ chuyển sang lưu riêng trên máy, làm dữ liệu bị tách.
- Mất mạng lúc đang làm thì hiện **"Chưa lưu được"**, phần mềm tự thử lưu lại sau mỗi 10 giây. Đóng trang lúc đó thì có cảnh báo.
- Nếu trong lúc mất mạng máy khác đã sửa dữ liệu, thay đổi của máy này có thể không lưu được. Khi đó phần mềm hiện đỏ **"Cần kiểm tra lại"**, không bao giờ báo "Đã lưu" sai.
- Lưu trên máy mà mở 2 tab: tab kia vừa lưu thì tab này hỏi "Tải lại" hay "Ghi đè", không ghi đè im lặng.
- Máy chủ nội bộ: bản sao lưu theo ngày được cập nhật trong ngày, nên luôn có dữ liệu mới nhất.

**Giới hạn đã biết**
- Mất mạng lâu trong lúc máy khác cũng sửa thì thay đổi làm lúc mất mạng có thể phải làm lại. Phần mềm sẽ báo đỏ.
- Hai người sửa 2 học viên của **cùng một khoá** đúng cùng lúc có thể ghi đè nhau.

**Bạn cần làm:**
- Tải lại trang (Ctrl+F5) trên mọi máy.
- Nếu dùng máy chủ nội bộ: chép đè `index.html` và `may-chu-noi-bo\server.py`, rồi mở lại máy chủ.

---

## Bản 34 – 16/12/2026

**Dữ liệu lưu trong phần mềm theo học viên, không theo file Excel**
- Nạp file Excel (DAT, Cabin, LT online, Kỳ sát hạch) xong thì dữ liệu nằm trong phần mềm. File trên máy tính xoá đi cũng không sao.
- DAT không còn xoá theo file. Cài đặt DAT chỉ còn "Lịch sử nạp file" để xem.
- **Nạp lại file DAT là gộp vào:**
  - phiên mới thì thêm;
  - không xoá phiên nào;
  - phiên đã có mà khác số liệu thì **phần mềm hỏi trước**, mặc định giữ dữ liệu đang có.

**Xoá dữ liệu ở từng chức năng (DAT, Cabin, LT online, Kỳ sát hạch)**
- Xoá được theo 4 mức: từng người, những người đã tích chọn, theo khoá, toàn bộ.
- Hộp xác nhận ghi rõ số lượng, khoá, và ảnh hưởng tới phiếu thí sinh, thống kê, bước quy trình.
- Ô tick **"Xoá luôn kết quả đã duyệt trên phiếu"** mặc định không tick, nên phiếu vẫn giữ kết quả đã duyệt.
- Kỳ sát hạch có thêm ô tick "Cập nhật bước học viên theo kết quả còn lại".

**Trang mới "Quản lý dữ liệu"** (menu Hệ thống)
- Mỗi chức năng đang lưu bao nhiêu khoá, học viên, dòng, dung lượng.
- Xoá theo khoá hoặc xoá toàn bộ ngay tại đó, có nhắc Sao lưu trước.
- Trên điện thoại hiện dạng thẻ.

**Bạn cần làm:**
- Tải lại trang (Ctrl+F5) trên **mọi máy**. Cách lưu phiên DAT có thay đổi nhỏ, máy chạy bản cũ có thể ghi lệch.
- Trước khi xoá nhiều, nên bấm **Sao lưu dữ liệu**.

---

## Bản 33.1 – 14/12/2026

- **Bảng Tổng hợp DAT có đủ các cột như công cụ V6**, gồm Ngày sinh, CCCD, Giáo viên · Xe, Tên giáo viên, Mã giáo viên, Mã phiên, Biển số, Nguồn, Tổng giờ/KM, Giờ số sàn, Phiên quá hạn, Phiên trùng giờ, Phiên trùng giờ xe, Thời gian bắt đầu/kết thúc…
- **Cột "Giáo viên · Xe"** ghi mỗi cặp một dòng, ví dụ "Đinh Thế Tôn 51A1234 SS".
- **Nút "Cột hiển thị":**
  - ẩn/hiện cột và đổi thứ tự cột, lưu riêng từng máy và từng nguồn;
  - mở lần đầu hiện bộ cột gọn;
  - xuất Excel theo đúng các cột đang hiện.
- Mục Lý thuyết trực tuyến và Cabin không còn hàng 4 ô số ở đầu trang.

**Bạn cần làm:** tải lại trang (Ctrl+F5).

---

## Bản 33 – 14/12/2026

**Duyệt DAT gộp Công cụ kiểm tra DAT V6** (kết quả tính khớp V6 trên file thật)
- Nạp thêm file **DAT tổng hợp** (Danh sách phiên học), ngoài Bình Anh và Tổng cục.
- Kiểm tra **trùng giờ xe** giữa 2 học viên.
- **Tự nhận xe số tự động hay số sàn** theo biển số. Biển số viết khác kiểu vẫn khớp.
- Giờ đêm mặc định **18:00–05:00**.
- File thiếu cột hạng hoặc khoá thì tự đoán, có ghi chữ "tự đoán".
- Người có phiên trùng giờ, trùng giờ xe hoặc xe quá hạn xếp **Lỗi**:
  - không vào "Duyệt tất cả";
  - vẫn duyệt tay được, có cảnh báo trước khi duyệt.
- Có thêm trang **Giáo viên**, trang **Đối sánh** (Bình Anh ↔ Tổng cục, DAT tổng hợp ↔ Tổng cục) và bảng **Thống kê theo hạng**.
- Có thêm bộ lọc theo khoảng thời gian, theo giáo viên, ngày cuối và loại lỗi.
- Cài đặt DAT có thêm nạp file mã giáo viên, file khoá → hạng và file quy đổi khoá.

**Menu bên trái:** dưới "Báo cáo thí sinh" có nút xổ ra 3 mục con: Lý thuyết trực tuyến, Cabin, DAT.

**Lưu ý:** cách tính nay khớp V6 hơn, nên một số người đã duyệt DAT có thể hiện "Có dữ liệu mới". Khi đó bạn xem lại rồi duyệt lại. Dữ liệu đã duyệt không bị mất.

**Bạn cần làm:** tải lại trang (Ctrl+F5) trên mọi máy.

---

## Bản 32 – 10/12/2026

Đợt kiểm thử tổng quát: 4 tester đóng vai người dùng chạy thử mọi chức năng với file thật, cộng 1 người soát code. Không phát hiện lỗi mất dữ liệu hay ghép nhầm người. Đã sửa các lỗi sau.

**Duyệt DAT, LT online, Cabin**
- Vừa duyệt xong không còn báo nhầm "Có dữ liệu mới". Nhập lại file không đổi số liệu cũng không còn báo cả khoá có số liệu mới.
- "Duyệt tất cả" chỉ duyệt đúng những người đang hiện theo bộ lọc và ô tìm kiếm.
- Xoá dòng cabin, hoặc đổi học viên của một dòng cabin, thì phiếu thí sinh của người đó về "Chưa duyệt".
- Xoá số liệu LT chi tiết thì phiếu quay về cách tính % cũ.
- Học viên có 2 dòng cabin thì dòng thừa hiện "Trùng học viên", không duyệt nhầm.

**Kỳ sát hạch**
- Tỉ lệ đạt ở trang Tổng quan nay không tính người vắng, khớp với trang Kỳ sát hạch.
- Nhập kết quả vào kỳ mới bắt buộc có ngày sát hạch.
- Năm chưa có kết quả thì bảng thống kê ghi rõ "Chưa có kết quả".

**Học viên, Báo cáo 1, mẫu biểu**
- Chuyển bước hàng loạt bỏ qua người đã chọn nhưng đang bị ẩn bởi ô tìm kiếm hoặc bộ lọc, và có báo trước.
- Nhập Báo cáo 1 báo "Cần xác nhận" khi trùng tên và ngày sinh với nhiều người. File Excel có ngày sinh hoặc CCCD sai thì có cảnh báo.
- Tải mẫu biểu bị hỏng thì báo lỗi bằng tiếng Việt. Mẫu Word có vòng lặp thiếu thẻ đóng thì báo ngay khi tải lên.

**Giao diện**
- Chữ màu xanh, vàng, đỏ ở chế độ sáng (giao diện Mặc định, 1–4) đậm hơn, dễ đọc hơn.
- Số bước ở trang Quy trình dễ đọc hơn.
- Nút chính của giao diện Tối giản bản tối dễ đọc hơn.
- Trên điện thoại, tên trang ở thanh trên hiện đủ.

**Tốc độ và mã nguồn**
- Trang Duyệt Cabin và danh sách học viên vẽ nhanh hơn khi có nhiều người.
- Đã xoá phần mã thừa còn sót từ các tính năng cũ và gộp các đoạn lặp.

**Máy chủ nội bộ**
- Bản sao lưu đang ghi dở mà mất điện không còn bị coi là đã xong.
- Nếu dùng máy chủ nội bộ, chép đè cả `may-chu-noi-bo\server.py` rồi mở lại máy chủ.

**Bạn cần làm:** tải lại trang (Ctrl+F5) trên mọi máy.

---

## Bản 31 – 09/12/2026

**Duyệt LT online và Duyệt Cabin giống Duyệt DAT**
- Nhập file LT online hoặc file cabin bây giờ chỉ để xem và kiểm tra. Phiếu thí sinh chưa đổi cho đến khi bạn bấm **Duyệt**. Trước đó phiếu ghi **Chưa duyệt**.
- Có cột **Phiếu thí sinh** cho từng người: Chưa duyệt / Đã duyệt / Có số liệu mới (nhập file mới sau lần duyệt trước).
- Có 3 cách duyệt:
  - nút **Duyệt** ở từng dòng;
  - **Duyệt đã chọn** (Cabin);
  - **Duyệt tất cả**, gồm cả người chưa đạt (phiếu ghi Chưa đạt).
- 3 phần duyệt DAT, LT online, Cabin **độc lập**: duyệt phần nào chỉ ghi phần đó.
- Trên phiếu thí sinh có link **Bỏ duyệt** nếu duyệt nhầm.
- Số liệu LT online và cabin đã nhập trước bản này **giữ nguyên trên phiếu** (coi như đã duyệt).

**Giao diện:** đánh lại số thứ tự 1–8 sau khi bỏ giao diện Hoàng hôn. Máy nào đang dùng giao diện nào thì vẫn giữ nguyên giao diện đó.

**Máy chủ nội bộ:** tự sao lưu mỗi ngày (giữ 30 bản) và mỗi tuần (giữ 26 bản ≈ 6 tháng), ngoài bản sao lưu mỗi lần mở máy chủ. Nếu đang dùng máy chủ nội bộ: chép đè cả `index.html` và `may-chu-noi-bo\server.py`, rồi tắt và mở lại máy chủ.

**Bạn cần làm:** tải lại trang (Ctrl+F5) trên mọi máy.

---

## Bản 30 – 09/12/2026

**Kỳ sát hạch – bảng thống kê mới**
- Trang Kỳ sát hạch có thêm thẻ **Thống kê sát hạch**, gồm 2 cách xem:
  - **Tổng quan theo hạng:** gom tất cả các kỳ theo hạng (B số sàn, B.01 số tự động, C1, C…). Mỗi hạng có số thí sinh, đạt, rớt, vắng, chưa có kết quả, tỉ lệ đậu / rớt / vắng, thanh màu và số người rớt từng phần (Lý thuyết / Mô phỏng / Hình / Đường).
  - **Chi tiết từng kỳ:** mỗi kỳ là một dòng, mỗi hạng một cột (số đạt / số đã thi, tỉ lệ đậu, số vắng), có dòng tổng cộng.
- Lọc được theo năm.
- Trang của từng kỳ có thêm bảng **Thống kê theo hạng** của riêng kỳ đó.
- Cách tính: tỉ lệ đậu và rớt tính trên số người đã thi (không tính vắng); tỉ lệ vắng tính trên số người có kết quả. Hạng lấy theo cột Hạng GPLX trong file kết quả.

**Duyệt Cabin – sửa lỗi thời gian**
- Ô thời gian trong file Excel lưu kèm ngày tháng trước đây hiện thành số dài (VD 46326.68…). Nay hiện đúng dạng giờ:phút:giây, trên màn hình lẫn khi xuất file theo mẫu.
- Dữ liệu cabin đã nhập từ trước tự hiện đúng, không cần nhập lại.

**Giao diện**
- Đã bỏ giao diện 3 Hoàng hôn. Máy nào đang dùng giao diện này sẽ tự về Mặc định. Các giao diện khác giữ nguyên số thứ tự.

**Bạn cần làm:** tải lại trang (Ctrl+F5) trên mọi máy sau khi đẩy lên web.

---

## v29 – 09/12/2026: Học viên liên kết qua BC1, DAT, Cabin, LT online

**Thay đổi:**
- **Mã đăng ký chỉ khác dấu "-" nay là cùng một học viên** (ví dụ `79047-20260928000013` trong BC1 và `79047-20260928-000013` trong file DAT / Cabin / LT). Trước đây vì khác dấu "-" nên phần mềm không nhận ra.
- **Chọn khoá Báo cáo 1 khi nhập** file Duyệt DAT, Duyệt Cabin, LT online: bắt buộc chọn khoá; ô chọn hiện số học viên khớp của từng khoá. Phần mềm ghép học viên trong khoá đó theo mã đăng ký, CCCD, họ tên + ngày sinh (trùng tên, sinh đôi thì cho chọn tay, có hiện địa chỉ). Nếu không ai khớp thì cảnh báo **"có thể gán sai khoá"**.
- **Duyệt DAT – "Duyệt tất cả":** chỉ bấm được khi **mọi học viên của khoá** đều "Hoàn thành DAT"; bấm thì giờ và km DAT được đưa sang phiếu thí sinh. Còn người chưa xong thì nút ghi "Còn N học viên chưa Hoàn thành DAT".
- **Duyệt Cabin theo từng khoá:** có ô chọn khoá, **Chọn tất cả**, **Xoá đã chọn**, **Xoá toàn bộ cabin của khoá** (đều hỏi lại trước khi xoá). Đọc được cả sheet "Chưa đủ điều kiện" không có dòng tiêu đề. Nhập lại vào khoá khác thì phần mềm báo và hỏi lại.
- **LT online:** môn có kiểm tra nay **bắt buộc có ôn luyện** (ít hay nhiều đều được) mới đạt. Học viên đã nhập tay trước đây mà ôn luyện = 0 sẽ chuyển thành chưa đạt.
- Bỏ thẻ "Kiểm tra quy tắc LT online" và các dòng "cần xác nhận" trong Cài đặt.
- BC1 ghi hạng "B.01" nay hiểu đúng là **B số tự động**.
- Trang Duyệt DAT nhanh hơn khi có nhiều học viên.

**Đã thử với dữ liệu thật:** BC1 B011 (44) + B.0114 (65); DAT khớp 32/32, Cabin 44/44 (33 Đạt / 11 Chưa đạt), LT online 65/65 (55 Đạt / 10 Chưa đạt); 32 học viên có cả DAT và Cabin đều chỉ về đúng một hồ sơ.

**Bạn cần làm:** tải lại trang (Ctrl + F5) trên mọi máy. Với file DAT đã nạp từ trước, vào Duyệt DAT bấm **"Gán khoá"** cho từng mã khoá. Khoá đã đổi hạng mà học viên còn hạng cũ: mở Sửa khoá → Lưu.

**Giới hạn:** file DAT, Cabin, LT online không có cột địa chỉ nên không đối chiếu được địa chỉ (chỉ hiện địa chỉ BC1 để bạn nhìn khi chọn tay). File huelms chỉ có tổng giờ nên điều kiện "phải ôn luyện" chỉ xét được khi nhập chi tiết bằng file mẫu hoặc nhập tay.

## v28.2 – 08/12/2026: Đổi hạng khoá thì học viên đổi theo

**Thay đổi:**
- Trong Khoá học – Báo cáo 1, khi **Sửa khoá** và đổi hạng (ví dụ B → B số tự động) rồi bấm Lưu, **mọi học viên trong khoá cũng đổi sang hạng mới**. Thông báo ghi số học viên được đổi.
- Khoá nào bạn **đã đổi hạng trước đây** mà học viên còn giữ hạng cũ: mở **Sửa khoá** của khoá đó và bấm **Lưu** một lần là học viên được đổi theo.

**Bạn cần làm:** tải lại trang (Ctrl + F5) trên mỗi máy.

## v28.1 – 08/12/2026: Xuất DS ĐẠT / CHƯA ĐẠT thẳng từ file huelms

**Thay đổi:**
- Khi nhập file huelms mà học viên trong file **chưa có trong phần mềm** (chưa nhập BC1 của khoá), trước đây hộp chỉ báo "Không khớp" và không có gì xảy ra. Nay hộp nhập có nút **"Xuất DS ĐẠT / CHƯA ĐẠT từ file này"**: phần mềm tính kết quả ngay từ file (hệ thống báo Đạt và đủ 70%) rồi xuất 2 file giống mẫu. Bạn chỉ cần gõ mã khoá, ngày, nơi ký.
- Cách này **không lưu gì** vào dữ liệu học viên. Khi đã nhập BC1 của khoá, nhập lại file huelms để lưu kết quả cho từng học viên.

**Bạn cần làm:** tải lại trang (Ctrl + F5) trên mỗi máy.

## v28 – 08/12/2026: Đọc file huelms, bảng môn theo hạng, xuất DS ĐẠT / CHƯA ĐẠT ONL

**Thay đổi:**
- **Nhập thẳng file "danh sách học viên" tải từ huelms** ở tab Báo cáo thí sinh → Lý thuyết trực tuyến → Nhập Excel. Phần mềm tự nhận đây là file huelms, tự biết hạng (ví dụ "B số tự động"), ghép học viên theo mã đăng ký / CCCD / tên + ngày sinh (trùng tên thì cho chọn tay), và báo khoá của đa số học viên trong file.
- **Xét ĐẠT** = hệ thống huelms báo **Đạt** **và** tổng giờ mỗi môn ≥ 70% giờ tối đa. Chỗ nào hai bên lệch (ví dụ hệ thống báo chưa đạt dù đủ 70%) phần mềm đánh dấu ⚠ và có bộ lọc **"Lệch hệ thống"** để bạn xem. File huelms không có giờ giáo trình / kiểm tra nên không xét hai điều kiện đó.
- **Xuất DS ĐẠT / CHƯA ĐẠT ONL** giống mẫu của bạn (A4 ngang, Times New Roman, tiêu đề, chữ ký "NGƯỜI LẬP"). Trước khi xuất có hộp cho sửa mã khoá, từ ngày – đến ngày, nơi ký, ngày ký. File CHƯA ĐẠT có cột Ghi chú ghi môn còn thiếu, ví dụ "Thiếu: PL2 10,9g; PL3 2,8g".
- **Bảng môn theo hạng** trong Cài đặt: **B số sàn** (theo onl.md), **B số tự động** (Đạo đức 14, Cấu tạo 8), **C1** (giống B số sàn); có thể thêm hạng khác. Giờ giáo trình của B số tự động và C1 là số tạm, có ghi "cần xác nhận".
- Kiểm tra quy tắc LT online nay có **24 ca thử** (thêm các ca B số tự động, trạng thái hệ thống trống/lạ, thiếu môn, hai nguồn số liệu); hiện tại 24/24 đúng.

**Bạn cần làm:** tải lại trang (Ctrl + F5) trên **tất cả** các máy. Máy còn chạy bản cũ mà sửa bảng môn có thể làm mất bảng B số tự động / C1 đã sửa.

**Giới hạn:** file huelms không có mã khoá, nên khoá được đoán theo học viên ghép được; học viên chưa nhập BC1 sẽ "không khớp". Giờ giáo trình B số tự động và C1 chờ bạn xác nhận số chính thức.

## v27 – 08/12/2026: Duyệt Lý thuyết trực tuyến theo từng môn

**Thay đổi:**
- **Quy tắc xét ĐẠT** (theo onl.md): với mỗi môn phải **đủ giờ giáo trình**, **đã làm kiểm tra** và **tổng giờ môn ≥ 70% giờ tối đa**. Mô phỏng chỉ cần ôn luyện ≥ 2,8 giờ. Ôn luyện bao nhiêu cũng được. Điểm kiểm tra không xét. So sánh cho lệch 0,01 giờ để tránh sai do làm tròn.
- **Báo cáo thí sinh → tab Lý thuyết trực tuyến:** mỗi học viên có cột KẾT QUẢ, mỗi môn một ô xanh (đạt) / đỏ (chưa đạt) kèm lý do (ví dụ "Giáo trình thiếu 2,5 giờ; chưa làm kiểm tra; tổng 9,2/14"), lọc Đạt / Không đạt / Chưa có chi tiết.
- **Đưa số liệu vào:** nút **Tải file mẫu** (Excel, 1 dòng/học viên, mỗi môn 3 cột Giáo trình / Ôn luyện / Kiểm tra, có thể điền sẵn học viên của khoá) → điền → **Nhập Excel** (có xem trước: ghép được, không khớp, cần xác nhận, nhập nhầm, số giờ vô lý). Hoặc bấm **Sửa** từng học viên để nhập tay, kết quả hiện ngay khi gõ.
- **Xuất Excel kết quả:** 1 dòng/học viên, cột KẾT QUẢ, lý do từng môn; dòng đạt tô xanh, không đạt tô đỏ.
- **Cài đặt → Bảng môn LT online:** sửa được tên môn, giờ tối đa, giờ giáo trình, có kiểm tra, tỷ lệ tối thiểu (70%); thêm/xoá môn; "Đặt lại mặc định". Dùng chung cho mọi người.
- **Cài đặt → Kiểm tra quy tắc LT online:** 14 ca thử (Ngô Hoàng An, Nguyễn Trần Nhật Lam, đúng ngưỡng 70%, thiếu 0,02 giờ, lệch 0,005 giờ, thiếu giáo trình, chưa kiểm tra, Mô phỏng 2,8 / 2,79 / 2,78, ôn luyện 0, thiếu nhiều môn, học viên chỉ có % cũ). Mỗi ca hiện kết quả mong đợi, kết quả phần mềm và Đúng/Sai; hiện tại 14/14 đúng. Có nút tải **file Excel các ca thử** để mở xem, sửa số và nhập thử.
- Học viên **chưa có số liệu chi tiết** vẫn xét theo % cũ (100% = đạt) và ghi "chưa có chi tiết".
- Phiếu thí sinh phần III hiện số môn đạt (ví dụ 6/7 môn) và lý do; mẫu in có thêm thẻ `{lt_ket_qua}`, `{lt_mon_chua_dat}`.

**Bạn cần làm:** tải lại trang (Ctrl + F5) trên **tất cả** các máy. Máy còn chạy bản cũ mà sửa định mức đào tạo có thể làm mất bảng môn LT đã sửa.

**Lưu ý:** thẻ `{lt}` trong mẫu in và cột "LT online" khi xuất danh sách nay ghi chữ ("Đạt" / "Chưa đạt: môn…") với học viên đã có số liệu chi tiết, không còn là %.

**Giới hạn:** chưa có file Excel thật từ hệ thống học trực tuyến (huelms); khi có file, cần bổ sung để nhận đúng tên cột của file đó.

## v26 – 07/12/2026: Kỳ sát hạch theo quy định cũ (trước 01/07/2026) và cột Mô phỏng

**Thay đổi:**
- Mỗi kỳ sát hạch có ô **"Kỳ theo quy định cũ (trước 01/07/2026)"** trong Sửa kỳ và trong hộp nhập file. Khi nhập file cho kỳ mới, ô được tích sẵn nếu file có cột Mô phỏng hoặc ngày kỳ (ngày trên tên file, ví dụ 17-06-2026) trước 01/07/2026. Bạn bỏ tích được.
- **Kỳ theo quy định cũ:** kết quả lấy **nguyên cột "Kết quả sát hạch" trong file**, không tự tính lại. Bảng có thêm **cột Mô phỏng** (điểm và kết quả) nằm giữa Lý thuyết và Hình, có nhãn "Quy định cũ – kết quả theo file". Xuất Excel "Định dạng gốc" đủ 20 cột như file. Phiếu thí sinh và mẫu in (thẻ `{mo_phong}`) cũng có Mô phỏng.
- **Kỳ từ 01/07/2026 (không tích):** tính như trước, không có cột Mô phỏng.
- **Sửa lỗi cũ:** trước đây phần mềm bỏ qua phần Mô phỏng nên với file 17-06-2026 đã tính nhầm 6 người rớt thành Đạt. Giờ 148/148 thí sinh khớp đúng file (86 Đạt, 54 Rớt, 8 Vắng).
- **Dữ liệu đã nhập:** lần đầu mở bản này, các kỳ cũ tự hiện đúng kết quả và cập nhật lại bước học viên; có thông báo số người được sửa. Bước nào bạn đã **tự sửa tay** thì giữ nguyên, thông báo nêu tên những người đó để bạn tự xem.
- Đổi ô "quy định cũ" ở kỳ đã có kết quả thì phần mềm hỏi lại, nêu số người sẽ đổi Đạt/Rớt trước khi làm.

**Bạn cần làm:** tải lại trang (Ctrl + F5) trên **tất cả** các máy và điện thoại ngay sau khi cập nhật, để không còn máy nào chạy bản cũ tính lại kết quả theo cách cũ.

**Giới hạn:** chưa thử với file XML của Sở cho kỳ cũ (chưa có file mẫu).

## v25.7 – 07/12/2026: Danh sách thả xuống mới

**Thay đổi:**
- Các ô chọn (Tất cả bước, Tất cả hạng, chọn khoá, chọn học viên…) khi mở ra giờ là một khung bo tròn theo màu của giao diện đang dùng, thay cho danh sách xám mặc định của máy.
- Mục đang chọn được tô màu nhấn và có dấu ✓; rê chuột lên mục nào thì mục đó sáng lên; mũi tên trên ô xoay ngược khi mở; khung hiện ra mượt.
- Giao diện kính (1 Cực quang, 9 Kính mờ) có khung kính mờ; giao diện Neon có viền phát sáng; giao diện 6–8 tô mục đang chọn bằng màu thứ hai.

**Giới hạn:** cần Chrome, Edge hoặc Cốc Cốc bản mới. Trên trình duyệt cũ và iPhone, danh sách vẫn là kiểu gốc của máy (vẫn nền đặc, chữ rõ như bản 25.6).

**Bạn cần làm:** tải lại trang trên mỗi máy.

## v25.6 – 07/12/2026: Sửa danh sách thả xuống bị mất chữ

**Thay đổi:**
- Ở một số giao diện (nhất là giao diện kính, nền trong suốt), khi bấm mở các ô chọn như "Tất cả bước", "Tất cả hạng", chọn khoá, chọn học viên… thì danh sách hiện ra bị trùng màu nên không thấy chữ.
- Giờ danh sách luôn có nền đặc theo màu giao diện và chữ rõ (đã kiểm tra cả 10 giao diện, sáng và tối). Lựa chọn đang chọn được tô nhẹ màu nhấn.

**Bạn cần làm:** tải lại trang trên mỗi máy.

## v25.5 – 07/12/2026: Nhãn màu dễ đọc hơn

**Thay đổi:**
- Các nhãn màu (bước quy trình như "2. Báo cáo 1 – chờ khai giảng", trạng thái kế hoạch, Đạt/Không đạt, Đã gửi/Chưa gửi, hạng B/C1, Tự động…) trước đây chữ cùng màu với nền nên khó đọc, nhất là ở giao diện tối.
- Giờ chữ trên nhãn được làm sáng hơn ở chế độ tối và đậm hơn ở chế độ sáng, có thêm viền mảnh; chấm tròn vẫn giữ đúng màu để phân biệt từng loại.
- Đã đo ở cả 10 giao diện, sáng và tối: mọi nhãn đạt độ tương phản từ 5:1 trở lên (mức dễ đọc chuẩn là 4,5:1).

**Bạn cần làm:** tải lại trang trên mỗi máy.

## v25.4 – 07/12/2026: Nút thu/mở menu không che logo

**Thay đổi:**
- Khi menu trái thu gọn, nút tròn thu/mở chuyển xuống nằm giữa cột, ngay dưới logo, nên không che logo nữa. Khi mở rộng menu, nút trở lại mép phải, ngang logo.
- Màu nút theo từng giao diện: nền pha màu nhấn, viền màu nhấn; ở các giao diện có menu màu (3 Hoàng hôn, 6, 7, 8) nút có viền trắng cho nổi. Rê chuột vào thì nút tô kín màu.

**Bạn cần làm:** tải lại trang trên mỗi máy.

## v25.3 – 07/12/2026: Căn giữa logo khi menu thu gọn

**Thay đổi:**
- Khi menu trái thu gọn, logo trung tâm trước đây lệch sang trái. Giờ logo nằm giữa cột, thẳng hàng với các biểu tượng bên dưới; nút tròn thu/mở nằm ở mép menu, ngang tâm logo.

**Bạn cần làm:** tải lại trang trên mỗi máy.

## v25.2 – 07/12/2026: Sửa ô biểu tượng bị cắt

**Thay đổi:**
- Khi menu trái thu gọn, ô tô màu của mục đang mở trong nhóm Phòng Đào tạo (Khoá học, Thời khoá biểu…) bị cắt mất một mép nên không còn vuông. Đã sửa: mọi ô giờ vuông đều, cách đều hai bên.

**Bạn cần làm:** tải lại trang trên mỗi máy.

## v25.1 – 07/12/2026: Biểu tượng menu mới

**Thay đổi:**
- Vẽ lại các biểu tượng ở menu trái (Tổng quan, Quy trình, Khoá học, Thời khoá biểu, Báo cáo thí sinh, Kỳ sát hạch, Mẫu biểu in, Cài đặt giao diện, Cài đặt) theo kiểu nét mảnh hiện đại, to hơn trước.
- Khi menu thu gọn: mỗi mục là một ô vuông bo tròn, biểu tượng to hơn nữa; mục đang mở được tô màu nhấn cho dễ nhận ra.

**Bạn cần làm:** tải lại trang trên mỗi máy.

## v25 – 07/12/2026: Giao diện "Kính mờ" và menu trái thu gọn được

**Thay đổi:**
- **Giao diện mới "9. Kính mờ"**: menu trái dạng kính nổi, bo tròn, nhìn xuyên thấy nền màu phía sau. Có bản sáng và tối.
- Với giao diện 9, vào **Cài đặt giao diện** để tự chọn **màu nhấn** và **nền phía sau lớp kính** (6 nền: Xanh biển, Tím hồng, Hoàng hôn cam, Xanh lá bạc hà, Cực quang, Tối đêm). Màu nhấn sáng (vàng, xanh nhạt) thì chữ trên nút tự chuyển sang màu tối cho dễ đọc.
- **Thu gọn menu trái (mọi giao diện, trên máy tính):** bấm nút tròn nhỏ ở góc trên menu, hoặc nhấn **Ctrl + B**, hoặc bật "Thu gọn menu trái" trong Cài đặt giao diện. Menu chỉ còn biểu tượng, phần nội dung rộng hơn; rê chuột vào biểu tượng để xem tên mục. Mỗi máy tự nhớ menu đang thu hay mở.
- Rê chuột trên menu có một vệt sáng trượt mượt theo mục. Tắt "Hiệu ứng chuyển động" thì vệt này cũng tắt.
- Trên điện thoại: menu vẫn mở bằng nút ☰ như cũ.

**Bạn cần làm:** tải lại trang trên mỗi máy.

**Giới hạn:** lớp kính mờ tốn sức máy hơn các giao diện khác; máy yếu thấy chậm thì chọn giao diện khác.

## v24.3 – 07/12/2026: Bỏ "Kiểu phản hồi khi bấm"

**Thay đổi:**
- Bỏ hẳn tuỳ chọn **Kiểu phản hồi khi bấm** (Kính lỏng, Neon, Đàn hồi, Sóng lan, Nổi lên) khỏi trang Cài đặt giao diện.
- Khi bấm, phần mềm trở lại như bản v24: nút chính có gợn sóng nhẹ, tab có vệt trượt sang mục mới.

**Bạn cần làm:** tải lại trang trên mỗi máy.

## v24.2 – 07/12/2026: Trang riêng "Cài đặt giao diện"

**Thay đổi:**
- Có trang mới **Cài đặt giao diện** ở menu trái (mục Hệ thống), gom hết: chọn giao diện, chế độ sáng/tối, màu chủ đạo, cỡ chữ, mật độ, kiểu nút, hiệu ứng chuyển động, kiểu phản hồi khi bấm.
- Trang **Cài đặt** giờ chỉ còn định mức đào tạo, dữ liệu (sao lưu, khôi phục…), mã đơn vị hành chính và phiên bản.
- Nút bảng màu trên thanh trên cùng có thêm nút "Tất cả cài đặt giao diện".
- Bỏ kiểu phản hồi **Đèn rọi**. Còn 5 kiểu: Kính lỏng, Neon, Đàn hồi, Sóng lan, Nổi lên. Máy nào đang dùng Đèn rọi sẽ tự về Mặc định.
- Thanh nhỏ trong mỗi ô kiểu phản hồi có chữ **"Bấm thử"**: chỉ để cảm nhận kiểu đó, bấm vào không thay đổi gì.

**Bạn cần làm:** tải lại trang trên mỗi máy.

## v24.1 – 07/12/2026: Kiểu phản hồi khi bấm

Thêm tuỳ chọn **Cài đặt → Nút bấm & chuyển động → "Kiểu phản hồi khi bấm"**, lấy cảm hứng từ video "6 kiểu phản hồi khi bấm". Mỗi kiểu có ô bấm thử ngay trong Cài đặt:
- **Mặc định:** gợn sóng trên nút chính như trước.
- **1. Kính lỏng:** mảng kính mềm trượt và giãn tới chỗ bấm.
- **2. Neon:** phát sáng ngay chỗ bấm.
- **3. Đàn hồi:** nảy, vui mắt.
- **4. Sóng lan:** 3 vòng sóng lan ra.
- **5. Đèn rọi:** vùng sáng đi theo con chuột trên menu và thanh tab.
- **6. Nổi lên:** mục được bấm nhấc lên, các mục bên cạnh dạt ra.

Áp dụng cho menu trái, tab, nút và thẻ số liệu, với cả 9 giao diện. Lựa chọn lưu riêng trên từng máy; tắt "Hiệu ứng chuyển động" thì không kiểu nào chạy. Đã thử: mọi cú bấm vẫn có tác dụng ngay, đổi tab không chậm hơn, màn hình điện thoại không tràn, gõ tiếng Việt vẫn đúng. Chưa thử trên điện thoại thật.

---

## v24 – 07/12/2026: 3 giao diện mới theo quy tắc màu 60-30-10 và chuyển động khi thao tác

Các giao diện mới lấy cảm hứng từ quy tắc phối màu 60-30-10: 60% là màu nền nhạt, 30% là màu đậm cho tiêu đề và menu, 10% là một màu nổi bật, chỉ dùng cho nút cần bấm.

### 3 giao diện mới
Chọn ở nút bảng màu trên thanh trên cùng, hoặc vào **Cài đặt → Chọn giao diện**.
- **6. Kem & Navy:** nền kem, menu và tiêu đề màu xanh navy, nút màu cam.
- **7. Băng & Đại dương:** nền xanh băng, xanh đại dương đậm, nút màu xanh ngọc.
- **8. Bạc hà & Tím:** nền bạc hà, tím đậm, nút màu vàng xoài.
- Mỗi giao diện đều có bản sáng và bản tối. Khi chọn giao diện, phần mềm giữ nguyên chế độ sáng/tối đang dùng; muốn đổi thì bấm nút mặt trời/mặt trăng. Chữ được chỉnh để đủ rõ trên nền.

### Chuyển động khi thao tác (áp dụng cho mọi giao diện)
- Đổi giao diện thì màu chuyển dần, không bị nhảy.
- Nút hơi co lại và có gợn sóng khi bấm.
- Vệt chọn tab trượt sang tab mới khi bấm.
- Hộp thoại bật mở nhẹ; thông báo trượt vào và trượt ra.
- Khi vào trang, các thẻ số liệu trượt lên lần lượt, con số đếm tăng nhanh.
- Dấu tick bật lên khi đánh dấu.

### Tắt chuyển động
- Vào **Cài đặt → "Hiệu ứng chuyển động"** để tắt toàn bộ. Nên tắt nếu máy chậm.

### Bạn cần làm gì
- Chỉ đổi giao diện, dữ liệu giữ nguyên.
- Muốn thấy bản mới, **tải lại trang** trên mọi máy (kể cả điện thoại).

### Đã kiểm thử và giới hạn còn lại
- Đã thử: 9 giao diện × sáng/tối không lỗi; màn hình điện thoại vừa khít; gõ tiếng Việt trong ô tìm kiếm vẫn đúng; đổi tab nhanh như bản cũ.
- Chưa thử trên điện thoại thật.

---

## Máy chủ nội bộ – 07/12/2026 (không đổi phần mềm, thêm cách chạy mới)

Chạy được **1 máy chủ + nhiều máy con trong mạng nội bộ**, không cần Internet hay Cloudflare. Xem thư mục `may-chu-noi-bo`, hướng dẫn từng bước trong `may-chu-noi-bo\HUONG-DAN.md`.
- Máy chủ chỉ cần Python 3. Bấm đúp `CHAY-MAY-CHU.bat`, đặt mật khẩu chung; máy chủ in ra địa chỉ để các máy con mở trên trình duyệt.
- Dùng chung dữ liệu: ai sửa thì các máy khác thấy sau vài giây. Tự sao lưu mỗi lần mở máy chủ.
- Dữ liệu tách riêng với trang trên Cloudflare; chuyển qua lại bằng Sao lưu / Khôi phục.

---

## v23 – 07/12/2026: Rà soát toàn bộ thao tác, sửa khoảng 45 lỗi

Đội AI rà soát toàn bộ trang web gồm 2 người kiểm thử, 1 người soát code và 1 lập trình viên sửa 4 đợt. Sau mỗi đợt đều soát và thử lại; lần thử cuối đạt 10/10.

> **Quan trọng khi cập nhật:** bản này đổi cách lưu danh sách học viên. Sau khi cập nhật, **mọi người cần tải lại trang trên tất cả các máy**, kể cả tab đang mở trên điện thoại, để không còn máy nào chạy bản cũ.

### Bảo vệ dữ liệu
- **Khôi phục từ file sao lưu:** trước khi ghi đè, phần mềm hiện số khoá, học viên, kỳ sát hạch, cabin có trong file để bạn xác nhận. Phần mềm **tự tải bản sao lưu dữ liệu hiện tại** trước khi ghi đè; nếu không tải được thì hỏi lại.
- **Xoá khoá học:** xoá luôn học viên, lịch DAT và dữ liệu cabin của khoá. **Kết quả sát hạch vẫn giữ** để tra cứu, chỉ bỏ liên kết. Hộp xác nhận ghi rõ số lượng sẽ xoá.
- **Xoá học viên:** hộp xác nhận nêu số buổi học, kết quả thi và cabin liên quan.
- **Nhập lại BC1 bằng Excel** hoặc **nhập lại kết quả sát hạch** không còn nhân đôi học viên hay dòng kết quả. Phần đã ghép tay được giữ nguyên.
- **Số CCCD** đọc từ Excel giữ đúng số 0 ở đầu.
- **Gỡ được ghép nhầm:** chọn "— Chưa ghép —" thì phần mềm không tự ghép lại nữa.
- **Sửa kết quả kỳ thi cũ** không làm học viên đã đỗ kỳ sau bị quay về bước "Thi lại".
- Nút **"Tạo dữ liệu mẫu"** và **"Xoá dữ liệu"** luôn hỏi lại và nói rõ những gì sẽ mất. "Xoá dữ liệu" giữ lại giáo viên, xe và danh sách xe DAT.
- Khi đang sửa mà người khác vừa thay đổi hoặc xoá đúng bản ghi đó, phần mềm báo "Dữ liệu đã thay đổi, mở lại để sửa" thay vì lưu nhầm.

### Kiểm tra khi nhập liệu
- **Ngày tháng:** chặn ngày không có thật hoặc năm sai (ví dụ năm 20277). Chặn ngày bế giảng trước ngày khai giảng. Các mốc kế hoạch đào tạo phải nằm trong khoá học. Kỳ sát hạch bắt buộc có ngày.
- **Thêm học viên:**
  - CCCD phải đủ 12 số (hoặc 9 số CMND cũ).
  - Ngày sinh không được ở tương lai.
  - Các ô số không nhận số âm.
  - **Nếu trùng** mã học viên, CCCD hoặc họ tên + ngày sinh với người đã có, phần mềm hiện hộp hỏi với 2 nút **"Mở hồ sơ cũ"** hoặc **"Vẫn thêm"** (ví dụ khi học viên học lại ở khoá khác).
  - Đổi khoá thì bước quy trình tự theo khoá mới.
- **Lịch DAT:**
  - Bắt buộc có giờ bắt đầu và giờ kết thúc; giờ kết thúc phải sau giờ bắt đầu; km không âm.
  - Đổi giờ sau khi đã xác nhận trùng lịch thì phần mềm cảnh báo lại.
  - Bấm Lưu nhiều lần liên tiếp chỉ tạo 1 buổi.
- **Giáo viên, xe:**
  - Báo khi để trống tên hoặc biển số; chặn trùng biển số.
  - Xoá giáo viên hoặc xe đang có lịch thì báo số buổi bị ảnh hưởng. Buổi học cũ hiện "(đã xoá)" thay vì tự đổi sang người hay xe khác.
- **Báo cáo 1:**
  - Ngày gửi để trống thì báo; ngày gửi bất thường thì hỏi lại.
  - "Đặt lại: Chưa gửi" đưa khoá về bước 1.
  - Nhập BC1 bằng file XML cũng kiểm tra ngày.
- **Cabin:** ô "Tổng thời gian" chỉ nhận dạng 02h11p, 02:00:48 hoặc số phút. Khi nhập file, phần mềm không tự gán vào khoá khác hạng.
- **Hộp hỏi lại:** bấm **Huỷ** (hoặc phím **Esc**) thì quay về form, còn nguyên dữ liệu đã gõ.

### Tìm kiếm và tiện dùng
- Tìm học viên chính xác hơn: gõ "Vũ Tiến" chỉ ra người có cả hai chữ trong họ tên, không ra người ở xã Vũ Thư.
- Ô "Tìm khoá…" có nút ✕ để xoá nhanh. Bộ lọc ở trang Khoá học và trang Quy trình không còn dính vào nhau.
- Ô chọn "Học viên trong hệ thống" có ô gõ để lọc nhanh.
- Thêm thí sinh vào kỳ sát hạch: mặc định chỉ hiện học viên của các khoá dự thi; có công tắc "Hiện tất cả khoá".
- Kết quả "Đạt sát hạch" hiện đúng ở phiếu thí sinh và ở ô tìm thí sinh (trước đây có chỗ hiện nhầm "Chưa thi").
- Để tab mở qua đêm, sáng hôm sau phần mềm tự nhận ngày mới.

### Điện thoại
- Mọi hộp thoại vừa màn hình điện thoại, nút Lưu luôn thấy và bấm được.
- Trang Cài đặt không còn bị tràn ngang.
- Bảng lọc theo cột không tự đóng khi bàn phím điện thoại bật lên.

### Lưu dữ liệu chung (đám mây)
- Khi mất mạng hoặc lưu không được, góc trên hiện **"Chưa lưu được"** (màu đỏ). Có mạng lại thì lần lưu sau tự ghi tiếp.
- Danh sách học viên của mỗi khoá được lưu thành nhiều phần nhỏ, nên khoá đông người (trên 100) vẫn lưu được an toàn.
- Các trang chạy nhanh hơn khi có nhiều học viên.

### Giới hạn còn lại và việc để sau
- Nếu 2 người sửa 2 học viên **cùng một khoá vào đúng cùng một lúc**, sửa đổi của người lưu trước có thể bị mất. Khắc phục hẳn cần đổi cách lưu sang từng học viên riêng (việc lớn, làm đợt sau nếu cần).
- Còn vài điểm nhỏ:
  - Form nhập BC1 bằng XML chưa chặn ngày bế giảng trước khai giảng.
  - Chữ xanh lá hơi nhạt ở giao diện sáng.
  - Tiêu đề trang trên điện thoại bị cắt bớt khi hiện trạng thái lưu.
- Chưa thử trên Cloudflare thật và điện thoại thật; đã thử bằng máy chủ giả lập trên máy.

---

## v22 – 06/12/2026: Ghép học viên thống nhất, sửa lỗi gõ tiếng Việt
- Mọi mục (BC1, DAT, Cabin, Kỳ sát hạch) ghép học viên theo cùng một quy tắc: **mã học viên → CCCD → họ tên + ngày sinh**.
  - Không ghép khi mã, CCCD hoặc ngày sinh mâu thuẫn, để tránh nhầm anh em sinh đôi hay người trùng tên.
  - Trùng nhiều người thì đưa vào **"Cần xác nhận"** để chọn tay.
- Sửa lỗi gõ tiếng Việt trên điện thoại trong các ô tìm kiếm (ví dụ "Tống" bị thành "TôgTôn").

## v21 – 05/12/2026: 5 giao diện
- Thêm 5 giao diện: Cực quang, Đại dương, Hoàng hôn, Neon, Tối giản.
  - Mỗi giao diện có màu sắc và hiệu ứng chuyển động riêng, có cả bản tối và bản sáng.
  - Chọn ở nút bảng màu trên thanh trên cùng hoặc trong Cài đặt. Chỉ đổi giao diện, dữ liệu giữ nguyên.

## v20.1 – 05/12/2026
- Duyệt Cabin: thay bộ lọc "1 máy đạt – máy kia chưa" bằng 2 nút **Máy 1** và **Máy 2**.

## v20 – 05/12/2026: Duyệt Cabin
- **Nhập file:** nhập file báo cáo cabin của 2 máy; đạt ở một máy là đạt.
- **Nhập lại:** nhập file mới thì lọc trùng và cập nhật người chưa đạt, giữ nguyên người đã đạt.
- **Chỉnh sửa:** sửa tay từng học viên; ẩn, hiện và đổi vị trí cột.
- **Xuất file:** xuất đúng mẫu báo cáo chuẩn, gồm 2 danh sách Đủ / Chưa đủ điều kiện.
- **Phiếu thí sinh:** kết quả dùng cho phần III. Tiến độ đào tạo.
