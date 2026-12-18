# Soạn thảo Hợp đồng ngoại thương (Sales Contract) chặt chẽ pháp lý

> **Nhóm chuyên môn:** Xuất Nhập Khẩu, Hải quan & Logistics | **Kho độc lập:** `vbc-official/xnk-international-sales-contract` | **Giấy phép:** MIT

Soạn thảo và rà soát Hợp đồng mua bán hàng hóa quốc tế (Sales Contract) đầy đủ các điều khoản cốt lõi theo Công ước Viên CISG 1980 và Luật Thương mại Việt Nam, bảo vệ quyền lợi thanh toán, giao hàng và giải quyết tranh chấp.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Soạn thảo Hợp đồng ngoại thương (Sales Contract) chặt chẽ pháp lý** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Khi ký kết giao dịch xuất khẩu hoặc nhập khẩu mới với đối tác nước ngoài.
- Khi đối tác gửi dự thảo Sales Contract mẫu cần rà soát các điều khoản bất lợi về phạt chậm giao hàng, bảo hành hoặc luật áp dụng.
- Khi cần hợp đồng chuẩn để mở L/C tại ngân hàng, làm thủ tục chuyển tiền quốc tế hoặc khai báo hải quan.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `xnk-international-sales-contract` để thực hiện: Soạn thảo Hợp đồng ngoại thương (Sales Contract) chặt chẽ pháp lý."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Soạn thảo Hợp đồng ngoại thương (Sales Contract) chặt chẽ pháp lý."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Soạn thảo Hợp đồng ngoại thương (Sales Contract) chặt chẽ pháp lý."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Công ước Liên Hợp Quốc về Hợp đồng mua bán hàng hóa quốc tế (CISG 1980) mà Việt Nam là thành viên.
- Luật Thương mại 2005 và Bộ luật Dân sự 2015 của Việt Nam.
- Quy tắc Incoterms 2020 và UCP 600 (nếu thanh toán bằng L/C).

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


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin pháp nhân 2 bên** | Tên đầy đủ, địa chỉ đăng ký, số đăng ký kinh doanh/Tax ID, người đại diện có thẩm quyền ký. |
| **Chi tiết hàng hóa & quy cách** | Tên hàng, mã HS dự kiến, tiêu chuẩn chất lượng, số lượng, dung sai (tolerance), quy cách đóng gói. |
| **Giá cả, tiền tệ & Incoterms** | Đơn giá, tổng trị giá (bằng số và bằng chữ), đồng tiền thanh toán, điều kiện Incoterms 2020. |
| **Thanh toán & giao hàng** | Phương thức thanh toán (T/T, L/C, D/P), tiến độ giao hàng, cảng xếp/dỡ, giao hàng từng phần hay chuyển tải. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin pháp nhân 2 bên": "<Tên đầy đủ, địa chỉ đăng ký, số đăng ký kinh doa>",
  "Chi tiết hàng hóa & quy cách": "<Tên hàng, mã HS dự kiến, tiêu chuẩn chất lượng, >",
  "Giá cả, tiền tệ & Incoterms": "<Đơn giá, tổng trị giá (bằng số và bằng chữ), đồn>",
  "Thanh toán & giao hàng": "<Phương thức thanh toán (T/T, L/C, D/P), tiến độ >"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm tra tư cách chủ thể và thẩm quyền ký kết
  - Xác minh tên công ty, địa chỉ và người ký khớp với Giấy phép kinh doanh hoặc giấy ủy quyền hợp lệ.
  - Đảm bảo thông tin tài khoản ngân hàng thụ hưởng ghi rõ tên chủ tài khoản, số tài khoản, SWIFT Code và địa chỉ ngân hàng.

### Bước 2: Chuẩn hóa điều khoản Hàng hóa, Số lượng và Chất lượng
  - Mô tả hàng hóa rõ ràng, tránh chung chung; quy định dung sai số lượng (+/- %) cho hàng rời hoặc hàng nông sản/nguyên liệu.
  - Gắn tiêu chuẩn kiểm định chất lượng cụ thể (COA, ISO, SGS/Vinacontrol tại cảng xếp hoặc cảng dỡ) và thời hạn khiếu nại chất lượng.

### Bước 3: Thiết lập điều khoản Giá, Giao hàng và Incoterms 2020
  - Quy định đơn giá gắn với điều kiện Incoterms 2020 và địa điểm cụ thể.
  - Nêu rõ thời hạn giao hàng muộn nhất (Latest Shipment Date), cho phép hay không cho phép Partial Shipment và Transshipment.

### Bước 4: Xây dựng điều khoản Thanh toán và Chứng từ
  - Quy định chi tiết tỷ lệ đặt cọc, thời điểm thanh toán phần còn lại (theo ngày B/L hay trước khi giao hàng) và bên chịu phí ngân hàng.
  - Liệt kê chính xác bộ chứng từ bên bán phải cung cấp (Invoice, Packing List, B/L, C/O, CQ, Bảo hiểm...).

### Bước 5: Hoàn thiện điều khoản Bất khả kháng, Phạt vi phạm và Trọng tài
  - Quy định sự kiện Bất khả kháng (Force Majeure) theo chuẩn ICC và thời hạn thông báo (thường 7-14 ngày).
  - Chọn Luật áp dụng và Cơ quan giải quyết tranh chấp khả thi thi hành (ví dụ: Trọng tài VIAC tại Việt Nam hoặc SIAC tại Singapore thay vì tòa án nước ngoài tốn kém).

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Mọi số liệu về Tên hàng, Đơn giá, Tổng tiền, Cảng đi/đến trong Hợp đồng phải khớp 100% với Invoice và L/C sau này.
- Điều khoản giải quyết tranh chấp bằng Trọng tài quốc tế dễ thi hành phán quyết tại hơn 160 nước theo Công ước New York 1958 hơn là bản án Tòa án thông thường.
- Luôn có điều khoản bảo lưu quyền sở hữu (Retention of Title) nếu bán trả chậm hoặc T/T sau giao hàng.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Dùng Proforma Invoice (PI) sơ sài thay cho Sales Contract trong các đơn hàng giá trị lớn, thiếu điều khoản khiếu nại và trọng tài.
- [!] Không quy định rõ thời hạn mở L/C hoặc thời hạn giao hàng tính từ ngày nhận cọc/nhận L/C.
- [!] Chấp nhận điều khoản 'Thanh toán sau khi hàng thông quan hoặc kiểm tra đạt tại kho người mua' khiến bên bán mất hoàn toàn kiểm soát rủi ro.

### Checklist đầu ra bắt buộc
- [ ] Bản dự thảo Sales Contract song ngữ (Anh - Việt) hoặc tiếng Anh chuẩn thương mại quốc tế.
- [ ] Bảng tóm tắt các điều khoản rủi ro cần đàm phán sửa đổi (nếu rà soát hợp đồng từ đối tác).
- [ ] Danh mục chứng từ giao hàng đính kèm hợp đồng.
- [ ] Checklist đối chiếu thông tin ngân hàng và thẩm quyền người ký.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/xnk-international-sales-contract.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\xnk-international-sales-contract` (Windows) hoặc `~/.gemini/config/plugins/xnk-international-sales-contract` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/xnk-international-sales-contract/` vào `.agents/skills/xnk-international-sales-contract` hoặc `.claude/skills/xnk-international-sales-contract`.

### Cấu trúc tệp trong Repository
```text
xnk-international-sales-contract/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/xnk-international-sales-contract/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
