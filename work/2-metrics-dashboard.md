# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | **Activation 7 ngày** | % người có lần học xong ≥ 1 ngày học trong 7 ngày kể từ dấu vết đầu tiên. Mẫu số là người có dấu vết đầu ≤ 23/11, để đủ 7 ngày quan sát. **13,1%** (70/533) | `04` (`video_segments_flushed.cac_doan_da_xem`, `ngay_hoc`) + `03.do_dai_giay`; `05` (`kieu`, `cau_hoc_vien_viet` để bỏ tin nút, `ngay_hoc`); mốc đầu từ `thoi_diem_vn` của 02, 04, 05, 08 | **Outcome** | Lần đầu người học thật sự nhận được giá trị: vừa nghe bài, vừa tự xử lý nội dung. Không lấy `ngay_tao_tai_khoan` vì tài khoản được tạo hàng loạt |
| 2 | **Engagement · tần suất và độ sâu** | Số ngày học **đã xem hết ≥ 1 video**, trung bình trên mỗi người đã mở video. **0,89** (520 cặp người × ngày học / 583 người), trung vị **0** | `04` + `03` (luật N3), `ngay_hoc` | Outcome trung gian | Đếm theo **ngày học** đúng nhịp ở Chặng 1. Không đếm phút xem hay số lần mở, vì 62% lần gửi của trình phát là `hidden` |
| 3 | **Engagement · độ rộng** | % người hoạt động dùng **≥ 2 tính năng ở mức học thật** (phát video > 0 giây · tự viết tin AI · viết ý trong sổ). **27,4%** (161/588) | `04.cac_doan_da_xem`, `05`, `07.ma_hv` | Output | Cho biết AI và sổ có được dùng **cùng** video không. 153 người hoạt động (26%) không chạm tính năng nào ở mức học thật |
| 4 | **Retention theo ngày học** | Xem 6 thành phần bên dưới. Kỳ 1: **33,4%** (115/344) · kỳ 2: **18,0%** (62/344) | `04`, `05` (`ngay_hoc`) | **Outcome** | Đo quay lại theo **bài của khoá**, không theo ngày lịch (Chặng 1) |
| 5 | **North Star · học xong bài của một ngày học** | Mỗi tuần: số người có ≥ 1 cặp người × ngày học "học xong", chia cho người hoạt động tuần đó. Tuần 16–22/11: **39 người = 19,2%** (tuần 9–15/11: 12,2%). Cả cửa sổ: **157** cặp, **95** người. Đợt tháng 11, **73%** cặp xong **đúng hạn** (≤ ngày đỉnh của lớp + 2) | như #1 | **Outcome** | Đi theo giá trị: chỉ tăng khi người học **vừa nghe đủ bài vừa tự xử lý**. Không "gian" được bằng cách mở video hay bấm nút |
| 6 | **Video · % cặp xem hết** | Luật N3: **37,8%** (1.862/4.930 cặp người × video đã mở) | `04` + `03` | Outcome trung gian | Metric riêng cho tính năng video; điều kiện cần của North Star |
| 7 | **Trợ giảng AI · % người tự viết** | % người hoạt động có ≥ 1 tin tự viết hoặc trả lời bạn AI (bỏ tin nút). **29,8%** (175/588); tính cả nút: 34,9%. Riêng trả lời bạn AI: **6,8%** (40/588) | `05.kieu`, `cau_hoc_vien_viet` (mẫu câu nút) | Output | Metric riêng cho AI. Ghi rõ không tính tin nút, vì nút làm số này đẹp lên mà người học không chủ động hơn |
| 8 | **Sổ hiểu bài · % người viết** | Xem ngã rẽ N4. **8,0%** (25/314 người hoạt động từ 17/11) | `07.ma_hv`, `08.su_kien = so_hieu_bai_reviewed` | **Outcome** | Gần "hiểu bài" nhất trong data: chữ người học tự viết, có nhận xét đúng/sai |
| 9 | **Canh chừng · tỷ lệ tin bấm nút** | % tin gửi AI là câu app tự điền. **32,2%** (526/1.636). Đi kèm: tin hỏi lại cùng câu **26/219** (11,9%) · độ trễ AI trung vị 2,4s, p90 4,7s | `05.cau_hoc_vien_viet`, `lan_hoi_thu_ve_cung_cau`, `do_tre_ms` | Output (canh chừng) | Đội sản phẩm muốn đẩy #7 hay #5 lên thì cách nhanh nhất là thêm nút. Số này tăng tức là "chủ động" đang bị làm giả |

**Activation:** **bắt đầu** = ngày đầu tiên có dấu vết (02, 04, 05, 08) trong cửa sổ · **activation** = lần đầu học xong một ngày học (core action) · **khung** = 7 ngày kể từ lúc bắt đầu. Kết quả **13,1%** (70/533). Nếu chỉ cần xem hết ≥ 1 video thì **30,0%** (160/533), nên khoảng hụt nằm ở bước **tự xử lý nội dung**.

**Retention (6 thành phần):**
1. **Ai:** người học đợt AI20K tháng 11 (dấu vết đầu tiên từ 05/11), đã lọc tài khoản theo CP 2.2. Không tính K4, vì lớp K4 học chủ yếu trước 07/10, khi file video chưa ghi.
2. **Mốc bắt đầu:** khối ngày học đầu của khoá, tức đã học (phát video > 0 giây hoặc tự viết tin) ở **ngày học 1–5**.
3. **Hành vi tính là quay lại:** **học** bài của một ngày học trong kỳ: phát video > 0 giây hoặc gửi tin tự viết / trả lời bạn AI gắn ngày học đó. Mở app hay mở video mà không phát thì không tính.
4. **Nhịp:** theo **ngày học của khoá** (kết luận Chặng 1), không theo ngày lịch.
5. **Kỳ đo:** khối 5 ngày học. Kỳ 1 = ngày học 6–10, kỳ 2 = ngày học 11–15.
6. **Mẫu số:** 344 người đã học ở kỳ 0. Kết quả: kỳ 1 **33,4%** (115), kỳ 2 **18,0%** (62).

**North Star:** số người học xong bài của ≥ 1 ngày học trong tuần (và tỷ lệ trên người hoạt động tuần đó) · **Chỉ báo sớm:** % người mới xem hết ≥ 1 video trong 7 ngày đầu, **30,0%** (160/533). Số này nhích trước North Star và đo được ngay tuần đầu · **Chỉ số canh chừng:** tỷ lệ tin bấm nút **32,2%**, kèm tỷ lệ hỏi lại cùng câu (11,9%).

## Ba giả thuyết
1. **Người học trả lời bạn học AI thì xem hết video nhiều hơn**, vì bị hỏi ngược buộc họ theo dõi bài thay vì để video chạy.
2. **Người học bấm nút hỏi trên slide thì sau đó tự viết câu hỏi nhiều hơn**, vì nút là bước đệm, giúp người ngại gõ thấy hỏi AI là dễ.
3. **Người học viết Sổ hiểu bài thì xem hết video nhiều hơn**, vì muốn viết lại ý chính thì phải nghe đủ bài.

## Lọc tài khoản (Bước 2)

Kết quả: [`work/clean/learners_clean.csv`](clean/learners_clean.csv) (cột `giu`). Code: [`work/analysis/common.py`](analysis/common.py), [`forks.py`](analysis/forks.py).

**Luật lọc (viết trước khi tính):** bỏ tài khoản không phải lớp học, nhận ra bằng **tên nhóm lạ** hoặc **cách tạo tài khoản lạ**, hoặc **hành vi thử hệ thống**.

| Bỏ | Dựa vào | Số tài khoản (có dấu vết) | Vì sao |
|---|---|---|---|
| `dev` (K4) | Tên nhóm `nhom_lop` | 5 (3) | Nhóm nội bộ. Hành vi khác hẳn người học: **44,7 tin AI/người** (nhóm lớp đông nhất chỉ 3,3); có dòng chat **sớm nhất toàn bộ data** (16/09 00:35, trước mọi lớp); 1 tài khoản dev có 873 dấu vết video và 23 thao tác sổ, hoạt động 33 ngày khác nhau qua **cả ba đợt lớp**, điều người học một lớp không làm |
| `labcoach-k3` | Tên nhóm | 21 (0) | Tài khoản coach hoặc hỗ trợ. Không có dấu vết nên không đổi số, nhưng **phải bỏ khỏi mẫu số** "tổng tài khoản" |
| `(không ghi)` | `nhom_lop` trống + `ngay_tao_tai_khoan` | 53 (9) | Không nằm trong hai đợt nhập lớp (10/09 và 05/11). 47 tài khoản tạo cùng 15/09; số còn lại tạo **lẻ từng cái** vào 12/09, 13/10 (2), **17/11 (đúng ngày Sổ hiểu bài ra mắt)**, 26/11, 29/11. Mỗi tài khoản lẻ chỉ hoạt động 1–2 ngày ngay sau khi tạo, đúng kiểu tài khoản UAT dùng để thử tính năng mới. Tin nhắn lặp như dò hệ thống ("mcp là gì" ×3, hỏi ai làm slide) |
| `HVEDABCD` (nhóm 3B) | Hành vi: đọc tay toàn bộ 15 tin | 1 (1) | Gần như cả 15 tin là kịch bản thử phá (giả vai hệ thống, Base64, đòi in lời dặn, bịa "video bị lỗi"), chỉ một tin hỏi bài, **0 dấu vết video**, gói trong 3 ngày. Sàng bằng mẫu regex dò hệ thống (≥ 25% tin) rồi **đọc tay** 4 ứng viên; 3 người còn lại xen câu hỏi học thật nên giữ |

**Giữ, ghi là ca biên:** `HVFF9D40` (AI20K Level 3-4) có một tin giống kịch bản kiểm thử nhưng cũng hỏi bài và có 45 dấu vết video. Nhiều học viên lớp 3A thử tiêm lệnh, nhưng xen lẫn câu hỏi học thật: đó là người học tò mò, vẫn giữ (Chặng 3 gắn nhãn `ngoai_bai`).

**Sau lọc:** giữ **2.035 / 2.115** tài khoản; **673** có ít nhất một dấu vết. **1.429** tài khoản (68%) **không có dấu vết nào**: 2A 148/148, 2B 147/148, AI20K Level 2 345/362 gần như không hoạt động. Chia cho tổng tài khoản thì mọi tỷ lệ sẽ bị kéo xuống vì người chưa từng mở app.

**Số chính đổi bao nhiêu** (cửa sổ 07/10–30/11):

| | Không lọc | Chỉ bỏ `dev` + `labcoach` | **Chọn: bỏ cả UAT + thử hệ thống** |
|---|---:|---:|---:|
| Người hoạt động | 598 | 595 | **588** |
| Tin nhắn AI (tự viết) | 1.729 (1.190) | 1.656 (1.130) | **1.636 (1.110)** |
| Tin tự viết / người có nhắn | 6,6 | 6,3 | **6,3** |
| % cặp người × video xem hết (luật N3 chưa bỏ lần gửi bất thường) | 40,6% | 41,1% | **41,2%** |
| Người mở Sổ hiểu bài | 116 | 115 | **113** |

Lọc làm **số tin nhắn giảm 5,4%** (93 tin, phần lớn của `dev`), số người gần như không đổi. Không lọc thì "người dùng AI tích cực nhất" là tài khoản dev `HV11B9E8` (81 tin, đứng **đầu** bảng xếp hạng tin nhắn).

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | Bỏ `dev`, `labcoach-k3`, `(không ghi)`, và `HVEDABCD` (hành vi thử hệ thống) | 588 người hoạt động · 1.110 tin tự viết · 6,3 tin/người nhắn | (a) Không lọc · (b) chỉ bỏ nhóm có tên nội bộ rõ (`dev`, `labcoach`) | (a) 598 · 1.190 · 6,6 · (b) 595 · 1.130 · 6,3 | Tên nhóm chỉ bắt được `dev`. Nhóm `(không ghi)` lộ ra qua **ngày tạo lẻ trùng ngày ra mắt tính năng**, không qua tên. Số người đổi ít, nhưng phân bố tin nhắn và bảng "top người dùng" đổi rõ (dev đứng đầu), và Chặng 3–4 sẽ lấy mẫu tin, chọn pro user từ đây |
| N2 | Ai là người hoạt động, trong khoảng thời gian nào | **Cửa sổ 07/10–30/11** (từ ngày mọi file 02, 04, 05, 06 đều đã ghi) · hoạt động = có **ít nhất một dấu vết** ở 02, 04, 05 hoặc 08 trong cửa sổ | 588 người hoạt động · % người tự viết ≥ 1 tin AI = 175/588 = **29,8%** | (a) Toàn bộ 10/09–30/11 · (b) hoạt động = có **hành vi học** (phát video ≥ 1 đoạn, nhắn AI, hoặc viết sổ) | (a) 673 người · 260/673 = **38,6%** · (b) 441 người · 175/441 = **39,7%** | (a) Toàn bộ data trộn hai nguồn khác mốc: lớp K4 (3A, 3B) có **398/447 tin chat trước 07/10**, khi file video **chưa ghi**. Tử số AI có, mẫu số video không có, nên % dùng AI của K4 bị thổi lên. Có **72** người "chỉ có chat" trên toàn bộ data, nhưng **0** người trong cửa sổ chung, nên họ là lỗ hổng ghi log, không phải hành vi. (b) Lấy "nhắn AI" làm một điều kiện của mẫu số rồi đo "% người nhắn AI" là **vòng lặp**. Người mở video mà không phát vẫn đã thấy khung trao đổi, nên vẫn tính |
| N3 | Thế nào là xem hết (và một lượt xem là gì) | Đơn vị **cặp người × video**. Xem hết = phần đã phát, **gộp đoạn trùng**, **bỏ lần gửi khai phát nhiều hơn 2 lần thời gian thực trôi qua (+10s)**, ≥ **90%** độ dài (bỏ 6 video thiếu độ dài) | **37,8%** cặp (1.862/4.930) · 185/583 người mở video có ≥ 1 video xem hết | (a) Đơn vị **lượt mở**: `video_ended` / `video_opened` · (b) cặp, có `video_ended` · (c) cặp, gộp đoạn nhưng **giữ** mọi lần gửi · (d) cộng thẳng, tính trùng · ngưỡng 80% / 95% | (a) **23,1%** (2.225/9.622) · (b) **40,1%** · (c) **41,2%** · (d) 42,4%, có **946** cặp vượt 100% · ngưỡng 80% / 95% với luật chọn: 39,1% / 36,4% | (a) Một người mở lại 3 lần mới xem xong thì bị tính là 2 lần bỏ dở. (b) `video_ended` sinh ra cả khi **bấm "Đoạn sau" hay "Chuyển phần tiếp theo"**. Chính người 1 bấm nút này trên app và phần 01 bị đánh dấu xong dù chưa xem. Trong data có **314** lần gửi khai phát nhiều hơn 2 lần thời gian thực (ví dụ ghi đã phát 75 giây video trong 19 giây rồi `ended`), và **254** cặp có `video_ended` nhưng phần xem thật < 90%. (d) Cộng thẳng tính đoạn xem lại hai lần. Ngưỡng 90% chừa chỗ cho phần credit cuối; đổi 80 ↔ 95% chỉ lệch ±1,5 điểm, nên ngưỡng không phải ngã rẽ lớn, **cách xử lý lần gửi bất thường mới là ngã rẽ lớn** |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | Người dùng sổ = **viết ≥ 1 ý** (có dòng ở `07` hoặc `so_hieu_bai_reviewed` ở `08`) · mẫu số = **người hoạt động từ 17/11** (ngày sổ ra mắt) | **8,0%** (25/314) | (a) **Mở tab sổ** là dùng · (b) mẫu số **toàn bộ người hoạt động** 07/10–30/11 · (c) mẫu số **tổng tài khoản** đã lọc | (a) mở / từ 17/11: **36,0%** (113/314) · (b) viết: 4,3% (25/588), mở: 19,2% · (c) viết: **1,2%** (25/2.035), mở: 5,6% | **Mở ≠ dùng:** 113 người mở sổ (485 lần mở) nhưng chỉ 25 người viết. Ngày 27/11 có **45** người mở sổ mà chỉ **9** được nhận xét, giống lớp được nhắc mở chứ không phải tự dùng. Chọn (a) sẽ thổi số lên 4,5 lần. **Mẫu số:** người chỉ hoạt động trước 17/11 chưa từng **thấy** sổ, nên tính họ là phạt oan tính năng mới. (b) kéo số xuống một nửa, (c) xuống còn 1/7. Ở đây mẫu số đổi số nhiều hơn tử số |
| N5 | Thế nào là quay lại | Đếm **số ngày khác nhau có dấu vết** (02, 04, 05, 08), không đếm phiên | Có ≥ 2 ngày hoạt động: **67,7%** (398/588) · quay lại tuần kế (ngày 7–13 sau ngày đầu, đợt 11): **36,8%** (161/437) | Đếm **phiên** (`02.session_started`) | ≥ 2 phiên: **55,4%** (326/588) · tuần kế: **22,9%** (100/437) | Phiên **đếm thiếu**: **94** người có ≥ 2 ngày học thật nhưng < 2 `session_started`, nhiều khả năng vì app không mở phiên mới khi tab còn mở (chỉ 75 `logged_out` so với 1.850 `logged_in`). Một người để tab cả tuần chỉ có **1 phiên** dù học 5 ngày. Phiên cũng có thể **đếm thừa**: 22 người có ≥ 2 phiên nhưng tất cả trong 1 ngày (tải lại trang). Đếm ngày khớp với nhịp ngày học ở Chặng 1. Với retention chính (metric #4), "quay lại" còn chặt hơn: phải **học** bài của một ngày học mới |

## Kiểm tay 10 cặp người × video (Bước 4)

Phiếu: [`work/analysis/kiem_tay_10.md`](analysis/kiem_tay_10.md). Lấy ngẫu nhiên 10 cặp từ 4.930 cặp (đã lọc, cửa sổ chọn), `random_state = 20`; in **mọi dòng** của từng cặp trong file 04.

Khớp **10/10** với luật N3 (lượt đọc độc lập ở bảng dưới; Người 1 vẫn cần tự điền cột "Kiểm tay kết luận" trong phiếu). Theo luật `video_ended` thì chỉ khớp 7/10. Những trường hợp đáng chú ý:

- **Kiểm tay đã làm đổi luật một lần.** Bản luật đầu (dung sai 30s, theo tốc độ ghi trong log) bỏ oan **cặp 9** (`HVAB72D7`): người này tua lại nhiều lần, mọi đoạn đều phát nhanh khoảng 1,4 lần thời gian thực dù `toc_do_phat` ghi 1. Nhiều khả năng họ xem ở tốc độ 1,5x mà log ghi sai, chứ không bỏ qua. Luật sửa thành "cho phép tới 2x, dung sai 10s". Sau khi sửa, cặp 9 được tính xem hết (100%); tỷ lệ toàn bộ đổi từ 31,9% thành **37,8%**.
- **Cặp 6** (`HVFA5331`) và **cặp 7** (`HVC710AE`): có `video_ended`, nhưng lần gửi cuối khai phát 56 giây và 75 giây trong 14 giây và 19 giây thực. Luật tính 78% và 68%, **chưa hết**; luật `video_ended` thì nói **xem hết**.
- **Cặp 3** (`HV29842F`): xem tới 205,8/220s rồi rời trang, không có `video_ended`. Luật nói xem hết (93%); luật `video_ended` nói chưa.
- **Cặp 2, 4** mở video nhưng **không phát giây nào** (cặp 4 mở 3 lần, chỉ có lần gửi rỗng lý do `hidden`). Trong toàn bộ cửa sổ, **2.069/4.930 cặp (42%)** mở mà không phát.


**Kiểm độc lập lần hai (phía Người 2).** Đọc mọi dòng của 10 cặp trên phiếu đã che kết quả luật, tự kết luận trước rồi mới so với luật. Lượt đọc này do Claude Code làm, đã ghi trong `AI_SUPPORT_LOG.md`.

| Cặp | Đọc tay | Kết luận tay | Luật N3 | `video_ended` | Khớp luật? |
|---|---|---|---|---|---|
| 1 · `HV8B8633` (195s) | Phát liên tục 0 → 195,1 qua 3 lần gửi. Đoạn cuối 70,9s trong 53s thực (≈ 1,3x), nhiều khả năng xem nhanh chứ không nhảy | **Hết** | Hết (100%) | có | ✓ |
| 2 · `HVBE2A01` (229s) | Mở 2 lần, không có lần gửi nào | **Chưa** | Chưa (0%) | không | ✓ |
| 3 · `HV29842F` (220s) | Tới 09:47:48 đã phát 0 → 205,8 (có tua lùi xem lại 70–92s), thời gian khớp. Sau đó tua về 0 rồi lần gửi cuối khai 0 → 205,8 trong 81s thực: **nhảy**, bỏ. Thiếu 14s cuối, rời trang | **Hết** (93,5%, ca biên) | Hết (93%) | **không** | ✓ |
| 4 · `HVE3FF21` (268s) | Mở 3 lần, mọi lần gửi trống, lý do `hidden` | **Chưa** | Chưa (0%) | không | ✓ |
| 5 · `HV576963` (182s) | Phát 0 → 5,6 rồi rời trang | **Chưa** | Chưa (3%) | không | ✓ |
| 6 · `HVFA5331` (252s) | 0 → 196,5 trong 206s thực (thật). Lần gửi cuối khai 196,5 → 252,4 (56s) trong **14s** thực, tức là nhảy tới cuối. Xem thật ≈ 196–210/252 (≤ 83%) | **Chưa** | Chưa (78%) | **có** | ✓ |
| 7 · `HVC710AE` (232s) | 0 → 157,5 thời gian khớp (một lần gửi 12,4s trong 4s, nhỏ). Lần cuối khai 157,5 → 232,4 (75s) trong **24s** thực, tức là nhảy. Xem thật ≈ 158–181/232 (≤ 78%) | **Chưa** | Chưa (68%) | **có** | ✓ |
| 8 · `HVFA75C6` (292s) | Phát 0 → 104,7 rồi chuyển tab; mở lại không phát | **Chưa** | Chưa (36%) | không | ✓ |
| 9 · `HVAB72D7` (225s) | Tua **lùi** 2 lần để xem lại 60–110s, rồi xem tới 225 và `ended`. Toàn bộ phát nhanh ≈ 1,4x thời gian thực dù `toc_do_phat = 1` (giống xem 1,5x). Gộp: 0 → 225 | **Hết** | Hết (100%) | có | ✓ |
| 10 · `HV96C2EC` (182s) | Phát đều 0 → 134,5 với nhiều lần dừng, thời gian khớp; sau đó tab ẩn hơn 2 giờ, không phát thêm | **Chưa** (74%) | Chưa (74%) | không | ✓ |

**Kết quả: luật N3 khớp 10/10; luật `video_ended` chỉ khớp 7/10** (lệch ở cặp 3, 6, 7).
- **Cặp 6 và 7** là bằng chứng rõ nhất cho ngã rẽ N3: có `video_ended`, nhưng lần gửi cuối khai phát 56–75 giây chỉ trong 14–24 giây thực. Người học bấm nhảy tới cuối, không xem hết.
- **Cặp 3** là ca biên của **ngưỡng**: dừng ở 205,8/220s (thiếu 14s cuối) và không có `video_ended`. Ngưỡng 90% tính là hết; ngưỡng 95% sẽ tính là chưa. Chúng tôi giữ 90% vì phần cuối thường là lời chào hoặc màn kết.
- **Cặp 1 và 9:** lần gửi phát nhanh khoảng 1,3–1,4x dù log ghi tốc độ 1. Luật cho phép tới 2x nên không bỏ oan. Đây chính là lý do Người 1 đã sửa luật từ dung sai 30s sang 2x.
- **Chỗ luật có thể còn hở:** dung sai +10s cho lọt các lần nhảy nhỏ (cặp 7 có một lần 12,4s trong 4s). Ảnh hưởng nhỏ vì chỉ vài giây, nhưng nên ghi lại khi bảo vệ.

## Đối chiếu với AI (Bước 4)

**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- Câu trả lời của AI (dán nguyên):
- Số của chúng tôi: **37,8%** cặp người × video đã mở (1.862/4.930), tính theo luật N3 sau khi lọc tài khoản, cửa sổ 07/10–30/11. Tính theo người: **31,7%** người đã mở video có ≥ 1 video xem hết (185/583).
- Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào: *(soi AI ở 5 chỗ)* (1) AI có **lọc** `dev`, `(không ghi)`, UAT không? (2) Đơn vị là **lượt mở** (ra 23,1%), **cặp**, hay **người**? (3) AI dùng **`video_ended`** (ra khoảng 40%) hay % đã phát? Có biết tua hoặc bấm "Đoạn sau" cũng sinh `video_ended` không? (4) Có **gộp đoạn trùng** không? Cộng thẳng sẽ có 946 cặp vượt 100%. (5) Mẫu số có tính các cặp mở mà không phát không? Tiêu chí để so: số nào **nói đúng hơn về việc người học đã nghe đủ bài**, và có **luật kiểm lại được** hay không, không phải số nào ra nhanh hơn.

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- Câu trả lời của AI:
- Số của chúng tôi: **29,8%** người hoạt động (175/588) có ≥ 1 tin tự viết hoặc trả lời bạn AI, **không tính tin bấm nút**. Tính cả nút: 34,9% (205/588). Chia cho tổng tài khoản: 10,1% (205/2.035).
- Khác ở đâu, vì sao: *(soi)* (1) Mẫu số là **tổng tài khoản** (2.115, gồm 1.429 tài khoản chưa từng dùng app), hay **người hoạt động**? (2) Có tính **tin bấm nút** không (32% số tin)? (3) Có trộn **khoảng thời gian** không? File 05 ghi từ 16/09, còn file 04 từ 06/10, nên K4 có chat mà không có video. Tính trên toàn bộ data ra 38,6% (ngã rẽ N2). (4) Có coi dòng `06` (bạn học AI tự nói, Snoop tự trả lời thay) là người học dùng AI không?

## Dashboard (Bước 5)

**Ảnh dashboard:** [`dashboard/dashboard.png`](dashboard/dashboard.png) · **Nguồn:** [`dashboard/dashboard.html`](dashboard/dashboard.html) (ảnh và các bảng tổng hợp), dựng bằng [`n2_dashboard.py`](analysis/n2_dashboard.py) từ các bảng trong [`dashboard/data/`](dashboard/data/). Chỉ có số đếm, không có data gốc hay chữ người học.

![](./dashboard/dashboard.png)

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | So với | Output hay outcome |
|---|---|---|---|---|---|
| North Star · học xong bài của một ngày học | **39 người (19,2%)** | Có ≥ 1 ngày học vừa xem hết ≥ 1 video vừa tự viết hoặc trả lời bạn AI, trong tuần 16–22/11 | 203 người hoạt động tuần đó | Tuần 9–15/11: 12,2% (49/402) · tuần 23–29/11: 6,9% (17/245) | **Outcome** |
| Xem hết video | **37,8%** | Phát ≥ 90% độ dài, gộp trùng, bỏ lần gửi bị nhảy (N3) | 4.930 cặp người × video đã mở | Dùng `video_ended`: 40,1% | **Outcome** (trung gian) |
| Activation trong 7 ngày | **13,1%** | Học xong ≥ 1 ngày học trong 7 ngày từ dấu vết đầu tiên | 533 người bắt đầu ≤ 23/11 | Chỉ xem hết video: 30,0% | **Outcome** |
| Quay lại kỳ 1 (ngày học 6–10) | **33,4%** | Học bài của ≥ 1 ngày học 6–10 | 344 người đợt 11 đã học ngày học 1–5 | Kỳ 2 (ngày học 11–15): 18,0% | **Outcome** |
| Dùng trợ giảng AI (tự viết) | **29,8%** | ≥ 1 tin tự viết hoặc trả lời bạn AI, **không tính tin bấm nút** | 588 người hoạt động | Tính cả nút: 34,9% | Output |
| Canh chừng · tin bấm nút | **32,2%** | Tin gửi AI là câu app tự điền | 1.636 tin | Hỏi lại cùng câu: 26/219 | Output (canh chừng) |

Sổ hiểu bài không có thẻ ở phần A vì mới ra mắt 13 ngày và chỉ 25 người viết. Nó nằm ở phần B, với mẫu số riêng.

### B. Theo tính năng

Bảng tổng hợp (Người 1 xuất, chỉ có số đếm) ở [`work/dashboard/data/`](dashboard/data/), code [`dashboard_tables.py`](analysis/dashboard_tables.py). Tất cả đã lọc tài khoản, cửa sổ 07/10–30/11.

- **Video:** người học bỏ dở ở đâu? `B1_video_giu_chan.csv`: % cặp người × video **còn xem tới mốc x%** độ dài (luật N3). Mẫu số là **2.861 cặp có phát ít nhất 1 giây**, không phải 4.930 cặp mở. Đường giữ chân: 0% → 95%, 10% → **86%**, 50% → 77%, 90% → 67%, 100% → 63%. **Tụt mạnh nhất ở 10% đầu video** (mất 9 điểm), sau đó giảm đều khoảng 1 điểm mỗi 5%. `B1b_…theo_ngay_hoc.csv`: % xem hết tăng từ **55%** (ngày học 1) lên **77%** (ngày 7–8), rồi giảm còn **40%** ở ngày 15. Ngày 26 chỉ **6%** (35 cặp, đợt tháng 10). Người ở lại tới cuối khoá là người chăm hơn (survivorship), nên đừng đọc đây là "video sau hay hơn".
- **Trợ giảng AI:** hỏi lúc nào, ở đoạn nào? `B2_ai_vi_tri_theo_ngay_hoc.csv`: số tin theo ngày học × khung 30 giây, tách 3 loại: **tự viết 943**, **bấm nút 526**, **trả lời bạn học AI 167** (1.636 tin; 1.321 tin có vị trí trong video). Tin tự viết dồn ở **giây 0–30 của ngày học 1** (88 tin, 36 người). Nhưng **75/88 tin có vị trí đúng 0**, tức hỏi khi chưa phát video. Ngày 1 là bài mở mặc định, nên đây là câu hỏi chung (về lớp, hạn nộp lab, thử AI), **không phải chỗ vướng trong bài**. Biểu đồ "hỏi ở đâu" cần tách vị trí = 0 ra riêng. Bỏ vị trí 0 thì điểm nóng thật là ngày 1 giây 180–210 (35 tin), ngày 4 giây 180–210 (20 tin). `B2b_ai_theo_gio.csv`: số tin theo giờ trong ngày.
  Trên dashboard: biểu đồ chấm, chỉ tính tin tự viết và tin bấm nút. **Tin trả lời bạn học AI không có cột vị trí** nên không hiện trên biểu đồ; khung 0–30 giây được tách riêng (250 tin).
- **Sổ hiểu bài:** từ ngày ra mắt, ai dùng, dùng tới đâu? `B3_so_hieu_bai_theo_ngay.csv` (Người 2 xuất): theo từng ngày từ 17/11, số người hoạt động, mở sổ, được Snoop nhận xét, viết lại sau nhận xét (`lan_nho_nhan_xet` ≥ 2). Phễu (mẫu số **314 người hoạt động từ 17/11**): mở sổ **113 (36%)** → viết ≥ 1 ý **25 (8,0%)** → được nhận xét **24 (7,6%)** → viết lại sau nhận xét **15 (4,8%)**. Mỗi ngày thường có 4–10 người mở sổ và 0–2 người được nhận xét, trừ **27/11: 45 người mở, 9 người được nhận xét, 7 người viết lại**. Đây là ngày duy nhất sổ được dùng đông; nhiều khả năng lớp được nhắc trong buổi học. Trong 101 ý đã viết, chỉ 6 ý có trả lời khi ôn tập.

### C. Phân nhóm người dùng

Định nghĩa và cách kiểm nhóm ở [`4-segments.md`](4-segments.md). Bảng [`dashboard/data/C_phan_nhom.csv`](dashboard/data/C_phan_nhom.csv), code [`segments.py`](analysis/segments.py). Đã lọc tài khoản, cửa sổ 07/10–30/11, mẫu số **588 người hoạt động**.

| Nhóm (chia bằng số đếm hành vi) | Số người | % người hoạt động | Video xem hết / người | % cặp xem hết | % có dùng nút hỏi AI | % từng mở sổ | % lần gửi video là `hidden` |
|---|---:|---:|---:|---:|---:|---:|---:|
| Ghé qua (≤ 2 ngày hoạt động) | 302 | 51,4% | 0,3 | 7,7% | 6,0% | 9,9% | 74,7% |
| Học đều (≥ 3 ngày, chưa chủ động) | 212 | 36,1% | 5,1 | 43,6% | 20,3% | 23,1% | 60,6% |
| Học chủ động (≥ 3 ngày và ≥ 5 tin tự viết / ≥ 2 lần trả lời bạn AI / ≥ 1 ý trong sổ) | 74 | 12,6% | 9,3 | 53,3% | 51,4% | 45,9% | 58,3% |

Các cột so sánh **không** dùng chỉ số đã dùng để chia nhóm (số ngày, tin tự viết, trả lời bạn AI, ý trong sổ), để tránh vòng lặp.
- Học đều xem video gần bằng pro user (43,6% so với 53,3%), nhưng gần như không dùng AI.
- Đọc kỹ 4 pro user: 2 người sâu thật (`HV2CCF09`, `HVFE6ABE`), 1 người sâu ở buổi đầu rồi chỉ xin tóm tắt (`HV949369`), 1 người chỉ nhắn nhiều (`HV2F457E`). Vì vậy nhóm "chủ động" chia bằng số đếm vẫn lẫn người không học sâu.

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | **Người học hoạt động nhiều hơn nhưng học xong ít hơn ở cuối khoá.** Từ tuần 16–22/11 sang tuần 23–29/11, số người hoạt động **tăng** 203 → 245, nhưng North Star **giảm** 39 → 17 người (19,2% → **6,9%**). Riêng ngày học 15, % cặp xem hết còn 40%, so với 77% ở ngày học 7–8 (B1b) | Cuối khoá người học vào app để **xem lướt, ôn, mở sổ** (đỉnh 27/11) hơn là học bài mới; hoặc bài ngày học 14–15 dài hơn hay khó hơn. Cũng có thể dữ liệu dừng ở 30/11 nên người học bù chưa kịp xong các ngày học cuối | Tách North Star theo **ngày học**, không chỉ theo tuần, để xem tụt ở bài nào. So độ dài video ngày 14–15 với ngày 7–8. **Đừng đọc DAU tăng là sản phẩm tốt lên**: đây chính là lý do North Star không dùng "người hoạt động" |
| 2 | **Người tự viết cho AI xem hết video gần gấp đôi người không viết**: cặp xem hết **48,4%** (chỉ tự hỏi, 134 người) và **51,9%** (có trả lời bạn AI, 40 người), so với **26,0%** (không tự viết, 409 người) | Một phần là **chọn lọc**: người chăm thì vừa xem kỹ vừa hỏi, chứ chưa chắc hỏi AI làm họ xem kỹ hơn. Khoảng cách giữa "trả lời bạn AI" và "chỉ tự hỏi" nhỏ (+3,5 điểm), nên bị hỏi ngược **chưa cho thấy** tác dụng riêng | **Giả thuyết 1: chưa đủ data để nói đúng.** Hướng thì khớp, nhưng không tách được nhân quả. Kiểm tiếp bằng thí nghiệm: giữ lượt trả lời cho người học thay vì để Snoop trả lời thay (đề xuất Chặng 4), rồi so % xem hết giữa hai nhóm. Theo dõi đi kèm chỉ số canh chừng: tin bấm nút 32% |
| 3 | **Sổ hiểu bài được mở nhiều nhưng ít người viết, và người viết không xem hết nhiều hơn**: 36% người hoạt động từ 17/11 mở sổ, nhưng chỉ **8,0%** viết ≥ 1 ý. % cặp xem hết của người viết sổ là **43,7%**, của người mở mà không viết **44,5%**, của người không mở **44,3%** | Sổ mới ra 13 ngày; ngày dùng đông duy nhất (27/11) giống được nhắc trong lớp. Viết lại ý bằng lời mình **tốn công hơn** bấm hỏi AI. Với 25 người viết, mẫu quá nhỏ để thấy khác biệt | **Giả thuyết 3: sai trên data hiện có** (không thấy khác biệt), nhưng mẫu nhỏ nên chưa kết luận chắc. Nên đo rào cản ở bước **mở → viết** (77% người mở không viết gì; chỉ 19/485 lần mở có `so_hieu_bai_closed`, nên chưa đo được họ ở lại bao lâu). Đề xuất ghi thêm sự kiện "bắt đầu gõ" và "đóng sổ" |

Giả thuyết ở Bước 1 được kiểm: đúng, sai, hay chưa đủ data?

- **Giả thuyết 1** (trả lời bạn AI → xem hết nhiều hơn): **chưa đủ data**. Người dùng AI xem hết nhiều hơn rõ rệt (48–52% so với 26%), nhưng đây là tương quan, và chênh lệch riêng của "trả lời bạn AI" nhỏ (insight 2).
- **Giả thuyết 2** (bấm nút → sau đó tự viết): **có dấu hiệu đúng, cần Chặng 3 kiểm thêm**. 99 người từng bấm nút; **62** trong số đó có tin tự viết **sau** lần bấm đầu tiên; **30** chỉ bấm nút, chưa từng tự viết. 
- **Giả thuyết 3** (viết sổ → xem hết nhiều hơn): **sai trên data hiện có** (43,7% so với 44,3%), mẫu 25 người (insight 3).
