# Soạn thảo Hợp đồng dịch vụ vận chuyển và kho vận 3PL

> **Nhóm chuyên môn:** Hợp đồng B2B & Hành chính Nghị định 30/2020 | **Kho độc lập:** `vbc-official/ctr-logistics-3pl-warehousing` | **Giấy phép:** MIT

Soạn thảo Hợp đồng dịch vụ Logistics 3PL (vận tải đường bộ/biển, lưu kho, bốc xếp, đóng gói, quản lý tồn kho), quy định chặt chẽ giới hạn trách nhiệm bồi thường hàng hóa mất mát/hư hỏng, điều kiện bảo hiểm và quyền cầm giữ hàng hóa.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Soạn thảo Hợp đồng dịch vụ vận chuyển và kho vận 3PL** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 5 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp thuê đơn vị Logistics (3PL) thực hiện trọn gói vận chuyển, lưu kho, phân loại và giao hàng chặng cuối.
- Công ty vận tải/kho bãi chuẩn hóa hợp đồng cung cấp dịch vụ với chủ hàng B2B.
- Cần xử lý vấn đề giới hạn mức bồi thường khi hàng mất mát, quy trình khiếu nại và rủi ro cháy nổ tại kho.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ctr-logistics-3pl-warehousing` để thực hiện: Soạn thảo Hợp đồng dịch vụ vận chuyển và kho vận 3PL."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Soạn thảo Hợp đồng dịch vụ vận chuyển và kho vận 3PL."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Soạn thảo Hợp đồng dịch vụ vận chuyển và kho vận 3PL."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Thương mại 36/2005/QH11 (Điều 233-240: Dịch vụ Logistics, giới hạn trách nhiệm và quyền cầm giữ hàng hóa).
- Nghị định 163/2017/NĐ-CP quy định về kinh doanh dịch vụ logistics (giới hạn trách nhiệm 500 triệu đồng hoặc theo trọng lượng/SDR).
- Bộ luật Dân sự 2015 (Hợp đồng vận chuyển tài sản, Hợp đồng gửi giữ tài sản).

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
| **Chủ hàng & Đơn vị 3PL** | Thông tin pháp nhân, địa chỉ kho bãi, giấy phép kinh doanh vận tải/PCCC kho. |
| **Đặc tính hàng hóa** | Loại hàng, yêu cầu bảo quản đặc biệt (nhiệt độ kho lạnh, hàng dễ vỡ, hàng nguy hiểm), giá trị hàng hóa. |
| **Phạm vi dịch vụ 3PL** | Vận chuyển tuyến nào, lưu kho (pallet/m2), bốc xếp, dán tem, kiểm kê định kỳ, giao hàng thu hộ COD (nếu có). |
| **Bảng giá & Phụ phí** | Cước vận chuyển, phí lưu kho, phí bốc xếp, phí chờ xe (demurrage), phụ phí nhiên liệu. |
| **Mức bồi thường & Bảo hiểm** | Mức bồi thường hàng mất/hỏng (100% giá trị hóa đơn hay theo giới hạn NĐ 163), trách nhiệm mua bảo hiểm hàng hóa. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Chủ hàng & Đơn vị 3PL": "<Thông tin pháp nhân, địa chỉ kho bãi, giấy phép >",
  "Đặc tính hàng hóa": "<Loại hàng, yêu cầu bảo quản đặc biệt (nhiệt độ k>",
  "Phạm vi dịch vụ 3PL": "<Vận chuyển tuyến nào, lưu kho (pallet/m2), bốc x>",
  "Bảng giá & Phụ phí": "<Cước vận chuyển, phí lưu kho, phí bốc xếp, phí c>",
  "Mức bồi thường & Bảo hiểm": "<Mức bồi thường hàng mất/hỏng (100% giá trị hóa đ>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Xác định phạm vi dịch vụ 3PL và Tiêu chuẩn kho bãi/phương tiện
  - Liệt kê rõ các dịch vụ: nhận hàng, kiểm đếm ngoại quan, nhập kho, quản lý WMS, xuất kho, vận chuyển và đối soát chứng từ POD.
  - Yêu cầu Đơn vị 3PL cam kết kho đạt chuẩn PCCC, chống ẩm mốc, côn trùng và duy trì nhiệt độ (nếu là kho mát/kho lạnh).

### Bước 2: Quy định Thủ tục giao nhận, Kiểm kê và Thời điểm chuyển rủi ro
  - Rủi ro đối với hàng hóa chuyển sang Đơn vị 3PL từ thời điểm ký Biên bản bàn giao/Vận đơn nhập kho đến khi giao thành công cho người nhận (có ký nhận POD).
  - Quy định tần suất kiểm kê tồn kho định kỳ (hàng tháng/quý) và tỷ lệ hao hụt/sai lệch cho phép (Inventory Shrinkage Allowance, thường 0% hoặc tối đa 0.1%-0.2% tùy ngành hàng).

### Bước 3: Thiết lập Mức bồi thường mất mát, hư hỏng và Bảo hiểm hàng hóa
  - Lưu ý quy định NĐ 163/2017/NĐ-CP: Nếu không có thỏa thuận trước về giá trị hàng hóa, mức giới hạn trách nhiệm của nhà cung cấp Logistics tối đa là 500 triệu đồng/yêu cầu bồi thường (hoặc theo trọng lượng).
  - Chủ hàng cần khai báo giá trị hàng hóa trước và thỏa thuận mức bồi thường theo giá trị hóa đơn gốc (giá vốn) hoặc yêu cầu Đơn vị 3PL mua Bảo hiểm trách nhiệm kho bãi/vận tải đầy đủ.

### Bước 4: Quy định Thời hiệu khiếu nại và Xử lý sự cố giao thông/kho bãi
  - Quy định thời hạn Chủ hàng thông báo mất mát/hư hỏng (ngay tại thời điểm nhận hàng nếu thấy bằng mắt thường, hoặc trong 03-07 ngày làm việc nếu hư hỏng bên trong).
  - Quy trình lập Biên bản hiện trường có xác nhận của tài xế/thủ kho, chụp ảnh và giám định độc lập khi tổn thất lớn.

### Bước 5: Cài đặt Quyền cầm giữ hàng hóa (Lien) và Thanh toán cước
  - Theo Điều 239 Luật Thương mại 2005, Đơn vị 3PL có quyền cầm giữ một số lượng hàng hóa nhất định để bảo đảm thanh toán các khoản nợ cước đã đến hạn (sau khi thông báo bằng văn bản).
  - Quy định cơ chế điều chỉnh cước vận tải khi giá dầu biến động vượt ngưỡng (ví dụ +/- 10%).

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Giới hạn trách nhiệm mặc định theo NĐ 163/2017/NĐ-CP (nếu chủ hàng không thông báo trước giá trị): Tối đa 500.000.000 VNĐ cho mỗi yêu cầu bồi thường, hoặc 2 SDR/kg (hoặc 666.67 SDR/kiện) tùy phương thức vận tải.
- Thời hiệu khiếu nại dịch vụ Logistics (Điều 237 LTM 2005): Nếu không nhận được thông báo khiếu nại trong vòng 14 ngày kể từ ngày giao hàng, thương nhân kinh doanh dịch vụ logistics được miễn trách nhiệm (trừ khi có thỏa thuận khác).
- Phí lưu kho (Storage Fee) = Số lượng Pallet/m2 thực tế theo ngày x Đơn giá ngày (hoặc mức thuê cố định tối thiểu hàng tháng).

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Chủ hàng không khai báo giá trị hàng hóa và không sửa điều khoản giới hạn trách nhiệm trong hợp đồng mẫu của 3PL, khi cháy kho hoặc mất container chỉ được bồi thường tối đa 500 triệu hoặc tính theo số kg.
- [!] Quên quy định trách nhiệm mua bảo hiểm cháy nổ kho và bảo hiểm hàng hóa vận chuyển.
- [!] Không kiểm tra điều kiện PCCC của kho thuê, dẫn đến hàng hóa bị mất trắng khi xảy ra hỏa hoạn và bảo hiểm từ chối bồi thường.

### Checklist đầu ra bắt buộc
- [ ] Hợp đồng dịch vụ vận chuyển và kho vận 3PL chuẩn Luật Thương mại 2005 & NĐ 163/2017.
- [ ] Phụ lục Bảng giá cước, phụ phí, KPI giao hàng (OTIF) và quy trình kiểm kê tồn kho.
- [ ] Điều khoản khai báo giá trị hàng hóa, bảo hiểm và mức bồi thường tổn thất rõ ràng.
- [ ] Quy trình xử lý sự cố, lập biên bản hiện trường và thời hạn khiếu nại.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ctr-logistics-3pl-warehousing.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ctr-logistics-3pl-warehousing` (Windows) hoặc `~/.gemini/config/plugins/ctr-logistics-3pl-warehousing` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ctr-logistics-3pl-warehousing/` vào `.agents/skills/ctr-logistics-3pl-warehousing` hoặc `.claude/skills/ctr-logistics-3pl-warehousing`.

### Cấu trúc tệp trong Repository
```text
ctr-logistics-3pl-warehousing/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ctr-logistics-3pl-warehousing/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
