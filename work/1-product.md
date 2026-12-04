# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết (Bước 1)

> Minh dùng thử ngày 04/12/2026, bài **Ngày 1 · AI & LLM Foundation**, phần 02 "Cách LLM sinh văn bản".

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| Đăng nhập, vào Lớp học AI | `02` · `logged_in`, `session_started`, `view_opened` (`man_hinh = classroom`) | `thoi_diem_vn`, `thiet_bi`, `man_hinh` | **Nói được:** người học vào app lúc nào, bằng thiết bị gì, mở màn nào. **Không nói được:** họ ở lại bao lâu. Chỉ có 75 dòng `logged_out` so với 1.850 `logged_in`, nên không tính được độ dài phiên từ file này. |
| Bấm "Chuyển phần tiếp theo" (lỡ bỏ qua phần 01) | `04` · `video_seeked` hoặc `video_opened` của phần mới | `tua_tu_giay`, `tua_den_giay`, `mo_tu_giay` | **Có thể nói sai.** Trên app, phần 01 bị đánh dấu xanh là "đã xong" dù tôi không xem. Trong data có **72/2.001** cặp người × video có `video_ended` nhưng đoạn đã phát phủ **dưới 50%** độ dài video, và **142** lượt tua tới ≥ 95% độ dài. Vì vậy `video_ended` ≠ đã xem hết. |
| Xem video khoảng 5 phút, dừng, xem tiếp | `04` · `video_opened`, `video_segments_flushed` | `cac_doan_da_xem`, `ly_do_ghi`, `so_lan_chuyen_tab`, `toc_do_phat` | **Nói được:** những đoạn giây nào đã phát (phải gộp đoạn trùng). **Không nói được:** người học có nhìn màn hình không. `ly_do_ghi = hidden` (chuyển tab, thu nhỏ) chiếm **18.197/29.373** lần gửi, nhiều gấp đôi `pause`. "Đã phát" ≠ "đã xem". |
| Gặp ô "Dừng lại, tự trả lời" (đếm ngược 4 giây) | **Không có dấu vết** | — | Log không biết người học có dừng để nghĩ hay không. |
| Trả lời câu hỏi bật lên giữa video (chọn C, đúng) | **Không có file nào ghi câu trả lời quiz** | `04.tua_qua_cau_hoi` chỉ ghi khi **tua vượt** câu hỏi (27 dòng) | **Không nói được** người học trả lời đúng hay sai. Đây là dấu vết gần với "hiểu bài" nhất, nhưng bản xuất không có. Chỉ suy gián tiếp qua tin bấm nút "Vì sao mình chọn sai câu này?" (105 tin). |
| Tự gõ câu hỏi cho Snoop | `05` · `kenh = video_question`, `kieu = question` | `ngay_hoc`, `vi_tri_trong_video_giay`, `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `do_tre_ms` | **Nói được:** hỏi gì, ở giây nào của bài, AI trả lời gì, trả lời mất bao lâu. Khi gửi câu hỏi, video tự dừng, nên `04` có thêm một dòng `pause`. **Không nói được:** câu trả lời có giúp người học hiểu không (không có nút đánh giá). |
| Bôi đen một câu trên slide → "Hỏi tutor" | `05` · vẫn là `video_question` / `question` | `cau_hoc_vien_viet` bắt đầu bằng "giải thích giúp mình đoạn này trong bài giảng: …" | **Có thể nói sai.** Tin do nút sinh ra mang **cùng `kenh` và `kieu`** với tin tự gõ. Chỉ tách được bằng mẫu câu: **434** tin bôi đen + **105** tin "chọn sai" = **539/2.213 (24%)** tổng tin. Đếm "số câu hỏi" mà không tách thì phóng đại mức chủ động. Khi thử, tôi bôi đen ở slide mới nhưng câu được điền lại lấy từ slide trước. |
| Naveen hỏi ngược, tôi bấm "Trả lời" | `06` · một dòng lời Naveen hiện ra; `05` · `kenh = video_discussion_reply`, `kieu = reply` | `06.loi_ai_ma`, `05.dang_tra_loi_loi_ai_ma`, `loi_ai_dang_duoc_tra_loi` | **Nói được:** người học trả lời lời AI nào. **Không nói được** với tin trước 23/09: **62/223** tin reply thiếu mã lời AI. Lời bạn học AI hiện lại khi xem lại đoạn đó, nên đếm dòng `06` ≠ số lời khác nhau. |
| Không kịp trả lời Ducky → Snoop tự trả lời thay sau vài giây | `06` · dòng `agent = Trợ giảng Snoop` | `loi_ai_ma` **trống** (7.095/7.095 dòng Snoop) | **Có thể nói sai:** nhiều dòng `06` không có nghĩa là người học tương tác nhiều. Phần lớn là AI tự nói với nhau trong lúc người học chỉ xem. |
| Mở Sổ hiểu bài, viết ý "Temperature", nhờ Snoop nhận xét (được "Hiểu tốt") | `08` · `so_hieu_bai_opened`, `so_hieu_bai_reviewed`; `07` · một dòng ý chính | `08.so_y_da_viet`, `lan_nho_nhan_xet`; `07.hoc_vien_viet`, `snoop_nhan_xet`, `so_lan_nho_nhan_xet` | **Nói được:** đã viết ý nào, nhờ nhận xét mấy lần. **Không nói được:** các bản nháp trước (`07` chỉ giữ bản cuối), và mức "Hiểu tốt" mà app hiện ra không có cột nào. **116** người mở sổ nhưng chỉ **28** người có ý đã viết, nên "mở sổ" ≠ "dùng sổ". Chỉ **19/499** lần mở có `so_hieu_bai_closed`, nên thời gian mở sổ gần như không đo được. |

**Câu hỏi Snoop và câu trả lời** (ảnh chụp): ![](./img/snoop-1.png)

Ảnh Sổ hiểu bài sau khi Snoop nhận xét: ![](./img/so-hieu-bai-1.png)

Câu trả lời đó có giúp bạn hiểu không, vì sao:

> **Giúp được một nửa.** Nửa đầu trả lời đúng và gọn: temperature 0 gần như trùng greedy, kèm mốc giây trong bài (Phần 2 · 00:57–01:18) để nghe lại. Nửa sau trả lời chưa đúng ý câu hỏi: tôi hỏi vì sao **cùng một câu** vẫn có lúc ra câu trả lời khác, Snoop chỉ nhắc lại "do rút thăm", không nói rõ ở temperature 0 thì gần như không còn rút thăm. Hai ý trong câu trả lời vì vậy hơi mâu thuẫn. Bài học cho việc đo: "AI đã trả lời" chưa phải là "người học đã hiểu", và log không có tín hiệu nào cho biết lượt hỏi đáp có "xong việc" hay không.

## Core Action Card (Bước 2)


**Core job của người học:**

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | | | |
| Xem video | | | |
| Trợ giảng AI | | | |
| Sổ hiểu bài | | | |

## Kết luận nhịp (Bước 3)



> Với người học Preclass, core action … thường xảy ra …, vì …. Vì vậy nhịp đo hợp là …, không phải ….

**Quan sát từ data** (đã lọc tài khoản nội bộ, UAT theo CP 2.2; file 02, 04, 05, 08; `work/analysis/dashboard_tables.py`)

1. **Người học đến theo đợt, không rải đều.** Số người có hoạt động mỗi tuần: 89 (14–20/09) → 7–14 các tuần sau → 73 (12–18/10) → 10–13 → 74 (02–08/11) → **402 (09–15/11)** → 203 → 245. Mỗi đỉnh trùng với lúc một lớp bắt đầu khoá học. Giữa hai đợt, app gần như im lặng.
2. **Nội dung ngày học N được xem dồn vào một ngày lịch, theo thứ tự.** Lấy ngày có nhiều lượt mở video nhất cho từng ngày học, trong đợt tháng 11: ngày học 6 → 13/11, 7 → 14/11, 8 → **16/11 (55% lượt mở của ngày 8 rơi vào đúng một ngày)**, 9 → 17/11, 10 → 18/11, 11 → 19/11. Mỗi ngày lịch đi kèm đúng một ngày học. Người học xem bài **ngay trước buổi lớp tương ứng**, không xem trước cả tuần.
3. **Theo lịch học, không theo giờ rảnh.** Phiên mở app (`session_started`) nhiều nhất vào thứ Hai (435) và thứ Ba (364), ít nhất chủ nhật (109). Theo giờ, đỉnh lúc **9h (376 phiên)** và **14h (195)**, giống giờ lên lớp hơn là giờ tự học buổi tối.
4. Khoảng cách giữa hai ngày hoạt động liên tiếp của cùng một người: trung vị **1 ngày**, 75% ≤ 4 ngày, nhưng có người cách tới 45 ngày (học xong đợt rồi bỏ).

Gợi ý cho kết luận nhịp: nhịp tự nhiên đi theo **ngày học của khoá** (mỗi buổi học một lần) trong **đợt học** của lớp. Đo DAU theo ngày lịch sẽ thấy "tụt" vào cuối tuần và giữa các đợt, dù người học không bỏ app. Đo "có học bài của ngày học N trước buổi lớp N" hợp hơn.
