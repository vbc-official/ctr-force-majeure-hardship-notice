---
name: ctr-force-majeure-hardship-notice
description: >-
  Kích hoạt khi: Xảy ra thiên tai, bão lũ, dịch bệnh, hỏa hoạn, chiến tranh, phong tỏa cảng biển hoặc lệnh cấm đột ngột của cơ quan nhà nước khiến không thể giao hàng/thi công đúng hạn. Soạn thảo Thông báo chính thức về Sự kiện bất khả kháng (Force Majeure) để xin miễn trách nhiệm/gia hạn tiến độ theo BLDS 2015 & Luật Thương mại 2005, hoặc Yêu cầu đàm phán lại hợp đồng khi hoàn cảnh thay đổi cơ bản (Hardship - Điều 420 BLDS). Đầu ra: Công văn Thông báo Sự kiện bất khả kháng hoặc Yêu cầu đàm phán lại (Điều 420 BLDS) chuẩn NĐ 30/2020.
---

# Soạn Thông báo sự kiện bất khả kháng và yêu cầu đàm phán lại hợp đồng

> **Nhóm chuyên môn:** Hợp đồng B2B & Hành chính Nghị định 30/2020 | **Repository:** `vbc-official/ctr-force-majeure-hardship-notice`

## 1. Khi nào kích hoạt
- Xảy ra thiên tai, bão lũ, dịch bệnh, hỏa hoạn, chiến tranh, phong tỏa cảng biển hoặc lệnh cấm đột ngột của cơ quan nhà nước khiến không thể giao hàng/thi công đúng hạn.
- Chi phí nguyên vật liệu, tỷ giá hoặc chi phí vận tải biến động đột biến do khủng hoảng khách quan làm mất cân bằng nghiêm trọng lợi ích hợp đồng (Hoàn cảnh thay đổi cơ bản - Điều 420 BLDS 2015).
- Cần gửi thông báo kịp thời trong thời hạn hợp đồng quy định để không bị mất quyền miễn trừ trách nhiệm phạt vi phạm.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Bộ luật Dân sự 91/2015/QH13 (Điều 156: Sự kiện bất khả kháng; Điều 351.2: Miễn trách nhiệm dân sự; Điều 420: Thực hiện hợp đồng khi hoàn cảnh thay đổi cơ bản).
- Luật Thương mại 36/2005/QH11 (Điều 294-296: Các trường hợp miễn trách nhiệm và nghĩa vụ thông báo, kéo dài thời hạn thực hiện hợp đồng).
- Nghị định 30/2020/NĐ-CP (thể thức Công văn thông báo gửi đối tác).

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin Hai Bên & Hợp đồng** | Số hợp đồng, nghĩa vụ đang bị ảnh hưởng (giao hàng, thi công, thanh toán). |
| **Loại sự kiện & Mô tả thực tế** | Sự kiện Bất khả kháng (Force Majeure) hay Hoàn cảnh thay đổi cơ bản (Hardship); ngày bắt đầu xảy ra. |
| **Tài liệu chứng minh khách quan** | Văn bản của cơ quan nhà nước, xác nhận của VCCI, thông báo hãng tàu/cảng, chỉ số giá thị trường. |
| **Mức độ tác động trực tiếp** | Giải thích mối quan hệ nhân quả giữa sự kiện và việc không thể thực hiện nghĩa vụ hợp đồng. |
| **Đề xuất giải pháp** | Xin gia hạn tiến độ bao nhiêu ngày, tạm hoãn thực hiện, hay đề xuất đàm phán lại đơn giá/chia sẻ chi phí. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Kiểm tra điều kiện Bất khả kháng (3 yếu tố) hoặc Hardship (5 yếu tố)
  - Đối với Bất khả kháng (Điều 156 BLDS): Phải chứng minh đủ 3 yếu tố: (1) Xảy ra một cách khách quan; (2) Không thể lường trước được; (3) Không thể khắc phục được mặc dù đã áp dụng mọi biện pháp cần thiết.
  - Đối với Hoàn cảnh thay đổi cơ bản (Điều 420 BLDS): Chứng minh hoàn cảnh thay đổi khách quan sau khi ký, không thể lường trước, nếu biết trước đã không ký hoặc ký với nội dung khác hẳn, việc tiếp tục thực hiện gây thiệt hại nghiêm trọng và bên bị ảnh hưởng đã nỗ lực khắc phục.

### Bước 2: Kiểm tra thời hạn thông báo bắt buộc trong Hợp đồng
  - Rà soát điều khoản Bất khả kháng trong Hợp đồng gốc (thường yêu cầu thông báo bằng văn bản trong vòng 03-07 ngày kể từ khi sự kiện xảy ra).
  - Lưu ý Điều 295 Luật Thương mại 2005: Nếu không thông báo kịp thời, bên vi phạm có thể mất quyền miễn trách nhiệm và phải bồi thường thiệt hại do không thông báo.

### Bước 3: Soạn thảo Công văn Thông báo và Chứng minh mối quan hệ nhân quả
  - Trình bày rõ sự kiện xảy ra ngày nào, tác động trực tiếp đến khâu nào của hợp đồng (ví dụ: nhà máy bị ngập lụt, cảng đóng cửa).
  - Liệt kê các biện pháp khắc phục hợp lý mà doanh nghiệp đã nỗ lực thực hiện nhưng vẫn không thể hoàn thành đúng hạn.

### Bước 4: Đưa ra Đề xuất cụ thể (Gia hạn / Tạm ngưng / Đàm phán lại)
  - Với Bất khả kháng: Đề nghị kéo dài thời hạn thực hiện hợp đồng tương ứng thời gian diễn ra sự kiện (theo Điều 296 LTM 2005) và miễn phạt vi phạm.
  - Với Hardship (Điều 420 BLDS): Đề nghị tổ chức cuộc họp đàm phán lại giá/điều kiện thực hiện trong vòng 01 tháng kể từ ngày thông báo.

### Bước 5: Đính kèm chứng cứ và Lưu giữ bằng chứng gửi văn bản
  - Đính kèm xác nhận của cơ quan chức năng (UBND, VCCI, Cảng vụ, Công an PCCC) hoặc công văn chỉ đạo của Nhà nước.
  - Gửi chuyển phát nhanh có báo phát + email chính thức và lưu lại toàn bộ chứng từ chi phí phát sinh do nỗ lực khắc phục.

## 5. Công thức & Quy tắc kiểm soát
- Quy tắc 3 điều kiện của Bất khả kháng (Điều 156.1 BLDS): Khách quan + Không thể lường trước + Không thể khắc phục dù đã áp dụng mọi biện pháp cần thiết.
- Quy tắc Điều 420 BLDS (Hardship): Trong quá trình đàm phán lại (tối đa 01 tháng), các bên vẫn phải tiếp tục thực hiện nghĩa vụ của mình theo hợp đồng, trừ trường hợp có thỏa thuận khác.
- Lưu ý nghĩa vụ trả tiền: Theo thông lệ trọng tài và Tòa án Việt Nam, khó khăn tài chính hoặc thiếu tiền mặt thông thường KHÔNG được coi là sự kiện bất khả kháng.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Gửi thông báo quá muộn sau khi đã trễ hạn giao hàng nhiều tuần, làm mất quyền miễn trừ trách nhiệm theo Điều 295 Luật Thương mại.
- [!] Viện dẫn lý do 'tăng giá nguyên liệu' hoặc 'nhà cung cấp phụ giao chậm' là Bất khả kháng mà không chứng minh được tính không thể khắc phục.
- [!] Không thu thập văn bản xác nhận của cơ quan có thẩm quyền (như VCCI, cơ quan khí tượng, PCCC) làm chứng cứ khách quan.

### Checklist đầu ra bắt buộc
- [ ] Công văn Thông báo Sự kiện bất khả kháng hoặc Yêu cầu đàm phán lại (Điều 420 BLDS) chuẩn NĐ 30/2020.
- [ ] Phần lập luận đáp ứng đủ 3 tiêu chí Bất khả kháng (Điều 156 BLDS) hoặc 5 tiêu chí Hardship (Điều 420 BLDS).
- [ ] Danh mục tài liệu chứng minh khách quan cần đính kèm.
- [ ] Đề xuất lộ trình gia hạn/đàm phán lại và lưu ý tiếp tục thực hiện nghĩa vụ trong thời gian chờ.
