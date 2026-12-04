# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | | | | | |

**Activation:** sự kiện bắt đầu · sự kiện activation · khung thời gian

**Retention (6 thành phần):**
1. Ai:
2. Mốc bắt đầu:
3. Hành vi tính là quay lại:
4. Nhịp:
5. Kỳ đo:
6. Mẫu số:

**North Star:**  · **Chỉ báo sớm:**  · **Chỉ số canh chừng:**

## Ba giả thuyết
1. Người học … thì … nhiều hơn, vì ….
2.
3.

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
| N4 | Ai dùng Sổ hiểu bài, mẫu số | | | | | |
| N5 | Thế nào là quay lại | | | | | |

## Kiểm tay 10 cặp người × video (Bước 4)

Phiếu: [`work/analysis/kiem_tay_10.md`](analysis/kiem_tay_10.md). Lấy ngẫu nhiên 10 cặp từ 4.930 cặp (đã lọc, cửa sổ chọn), `random_state = 20`; in **mọi dòng** của từng cặp trong file 04.

> ⏳ **Người 1 cần tự đọc và điền cột "Kiểm tay kết luận"** cho 10 cặp trước khi nộp. Dòng dưới chỉ ghi điều đã thấy khi soạn phiếu.

Khớp … / 10. Những trường hợp lệch và vì sao:

- **Kiểm tay đã làm đổi luật một lần.** Bản luật đầu (dung sai 30s, theo tốc độ ghi trong log) bỏ oan **cặp 9** (`HVAB72D7`): người này tua lại nhiều lần, mọi đoạn đều phát nhanh khoảng 1,4 lần thời gian thực dù `toc_do_phat` ghi 1. Nhiều khả năng họ xem ở tốc độ 1,5x mà log ghi sai, chứ không bỏ qua. Luật sửa thành "cho phép tới 2x, dung sai 10s". Sau khi sửa, cặp 9 được tính xem hết (100%); tỷ lệ toàn bộ đổi từ 31,9% thành **37,8%**.
- **Cặp 6** (`HVFA5331`) và **cặp 7** (`HVC710AE`): có `video_ended`, nhưng lần gửi cuối khai phát 56 giây và 75 giây trong 14 giây và 19 giây thực. Luật tính 78% và 68%, **chưa hết**; luật `video_ended` thì nói **xem hết**.
- **Cặp 3** (`HV29842F`): xem tới 205,8/220s rồi rời trang, không có `video_ended`. Luật nói xem hết (93%); luật `video_ended` nói chưa.
- **Cặp 2, 4** mở video nhưng **không phát giây nào** (cặp 4 mở 3 lần, chỉ có lần gửi rỗng lý do `hidden`). Trong toàn bộ cửa sổ, **2.069/4.930 cặp (42%)** mở mà không phát.

## Đối chiếu với AI (Bước 4)
**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- Câu trả lời của AI (dán nguyên):
- Số của chúng tôi:
- Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào:

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- Câu trả lời của AI:
- Số của chúng tôi:
- Khác ở đâu, vì sao:

## Dashboard (Bước 5)

**Ảnh dashboard:** `dashboard/dashboard.png` · **Nguồn:** link Sheets hoặc Looker Studio (quyền xem), hoặc file trong `dashboard/`

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| | | | | |

### B. Theo tính năng

Bảng tổng hợp (Người 1 xuất, chỉ có số đếm) ở [`work/dashboard/data/`](dashboard/data/), code [`dashboard_tables.py`](analysis/dashboard_tables.py). Tất cả đã lọc tài khoản, cửa sổ 07/10–30/11.

- **Video:** người học bỏ dở ở đâu? `B1_video_giu_chan.csv`: % cặp người × video **còn xem tới mốc x%** độ dài (luật N3). Mẫu số là **2.861 cặp có phát ít nhất 1 giây**, không phải 4.930 cặp mở. Đường giữ chân: 0% → 95%, 10% → **86%**, 50% → 77%, 90% → 67%, 100% → 63%. **Tụt mạnh nhất ở 10% đầu video** (mất 9 điểm), sau đó giảm đều khoảng 1 điểm mỗi 5%. `B1b_…theo_ngay_hoc.csv`: % xem hết tăng từ **55%** (ngày học 1) lên **77%** (ngày 7–8), rồi giảm còn **40%** ở ngày 15. Ngày 26 chỉ **6%** (35 cặp, đợt tháng 10). Người ở lại tới cuối khoá là người chăm hơn (survivorship), nên đừng đọc đây là "video sau hay hơn".
- **Trợ giảng AI:** hỏi lúc nào, ở đoạn nào? `B2_ai_vi_tri_theo_ngay_hoc.csv`: số tin theo ngày học × khung 30 giây, tách 3 loại: **tự viết 943**, **bấm nút 526**, **trả lời bạn học AI 167** (1.636 tin; 1.321 tin có vị trí trong video). Tin tự viết dồn ở **giây 0–30 của ngày học 1** (88 tin, 36 người). Nhưng **75/88 tin có vị trí đúng 0**, tức hỏi khi chưa phát video. Ngày 1 là bài mở mặc định, nên đây là câu hỏi chung (về lớp, hạn nộp lab, thử AI), **không phải chỗ vướng trong bài**. Biểu đồ "hỏi ở đâu" cần tách vị trí = 0 ra riêng. Bỏ vị trí 0 thì điểm nóng thật là ngày 1 giây 180–210 (35 tin), ngày 4 giây 180–210 (20 tin). `B2b_ai_theo_gio.csv`: số tin theo giờ trong ngày.
- **Sổ hiểu bài:**

### C. Phân nhóm người dùng (điền ở Chặng 4)

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

Giả thuyết ở Bước 1 được kiểm: đúng, sai, hay chưa đủ data?
