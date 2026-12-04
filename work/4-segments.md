# Chặng 4 · Phân nhóm, pro user, trả lời sếp

> Phần 4.1–4.2 do Người 1 làm. Code: [`work/analysis/segments_base.py`](analysis/segments_base.py), [`segments.py`](analysis/segments.py). Bảng theo người: [`work/clean/per_person.csv`](clean/per_person.csv). Bảng cho dashboard phần C: [`work/dashboard/data/C_phan_nhom.csv`](dashboard/data/C_phan_nhom.csv).
> Phạm vi giống Chặng 2: **đã lọc tài khoản** (CP 2.2), **cửa sổ 07/10–30/11**, mẫu số là **588 người hoạt động**.

## Định nghĩa nhóm

Chia bằng **số đếm hành vi**, không dùng nhãn. Hai trục: **độ đều đặn** (số ngày có hoạt động) và **mức chủ động** (tin tự viết, đã bỏ tin bấm nút; số lần trả lời bạn học AI; số ý viết trong Sổ hiểu bài).

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---:|---:|
| **Ghé qua** | Hoạt động **≤ 2 ngày** khác nhau | 302 | 51,4% |
| **Học đều** | **≥ 3 ngày**, và không đạt điều kiện chủ động | 212 | 36,1% |
| **Học chủ động (pro user)** | **≥ 3 ngày** VÀ (≥ 5 tin tự viết HOẶC ≥ 2 lần trả lời bạn học AI HOẶC ≥ 1 ý trong Sổ hiểu bài) | 74 | 12,6% |

**Vì sao chọn các ngưỡng này:**
- 3 ngày: nhịp tự nhiên là **một ngày học mỗi buổi** (Chặng 1), nên ≥ 3 ngày nghĩa là đã quay lại qua ít nhất ba buổi. Trung vị số ngày là 2.
- 5 tin tự viết rơi vào khoảng top 12% (414/588 người chưa tự viết tin nào).
- Pro user vào nhóm nhờ: chỉ tin tự viết 38 người · chỉ Sổ hiểu bài 11 · chỉ trả lời bạn AI 7 · từ hai điều kiện trở lên 18.

**Giới hạn:** lớp K4 (3A, 3B) học chủ yếu trước 07/10, khi file video chưa ghi. Trong cửa sổ chỉ còn 84 người K4, 69 người trong số đó rơi vào "Ghé qua". Vì vậy phân nhóm này nói về **đợt AI20K tháng 11**, không phải về K4.

**Đã kiểm nhóm pro user không lẫn tài khoản test, UAT, nội bộ:**
- 74/74 pro user đều có `giu = True` trong `learners_clean.csv`: không thuộc `dev`, `labcoach-k3`, `(không ghi)`, không phải `HVEDABCD`. Theo nhóm lớp: AI20K Level 3-4 có 71, 3B có 2, 3A có 1.
- Không ai vào nhóm "nhiều" chỉ vì **bấm nút**: điều kiện chia nhóm đã bỏ tin bấm nút.
- **Để video chạy ở tab khác:** có. Pro user `HV2F457E` có **94%** lần gửi của trình phát mang lý do `hidden`, và chỉ xem hết **4/17** video. Người này vẫn ở lại trong nhóm (đúng định nghĩa), nhưng khi đọc kỹ thì là **nhắn nhiều chứ không học sâu**; xem chân dung bên dưới. Đây là bằng chứng định nghĩa nhóm bằng số đếm có lỗ hổng.

## So sánh ba tính năng giữa các nhóm

Chỉ dùng các chỉ số **không** dùng để chia nhóm, để tránh vòng lặp. Số ngày, số tin tự viết, số lần trả lời bạn AI và số ý trong sổ đã dùng để chia nên không đem ra so.

| Nhóm | Video: số cặp người × video mở / xem hết (TB mỗi người) · % cặp xem hết | Trợ giảng AI: % người có dùng nút hỏi · tin bấm nút TB | Sổ hiểu bài: % người từng mở sổ | % lần gửi video có lý do `hidden` |
|---|---|---|---|---|
| Ghé qua (302) | 3,8 / 0,3 · **7,7%** | 6,0% · 0,1 | 9,9% | 74,7% |
| Học đều (212) | 11,8 / 5,1 · **43,6%** | 20,3% · 1,3 | 23,1% | 60,6% |
| Học chủ động (74) | 17,4 / 9,3 · **53,3%** | 51,4% · 3,2 | 45,9% | 58,3% |

**Đọc bảng:**
- **Ba nhóm khác nhau thật**, không chỉ ở ngưỡng: pro user xem hết **53%** số video đã mở (nhóm Ghé qua: 8%), dùng nút hỏi gấp 2,5 lần nhóm Học đều, và gần một nửa từng mở Sổ hiểu bài.
- Nhưng **khoảng cách Học đều → Học chủ động về video nhỏ** (43,6% → 53,3%), còn khoảng cách về AI và sổ lớn. Học đều là người **xem video tử tế nhưng gần như không đụng tới AI** (0,4 tin tự viết mỗi người).
- Nhóm Ghé qua có 74,7% lần gửi là `hidden`: mở video rồi chuyển tab.

## Chân dung 4 pro user (mỗi người đọc 2)

Chọn 4 người có kiểu chủ động khác nhau, từ danh sách pro user xếp theo (tin tự viết + 2 × trả lời bạn AI + 2 × ý trong sổ):
- Người 1 đọc `HV2CCF09` (trả lời bạn AI nhiều nhất: 30 lần) và `HV2F457E` (tự viết nhiều nhất: 46 tin).
- Người 2 đọc `HVFE6ABE` (dùng cả ba tính năng: 19 ý trong sổ, 51 video xem hết) và `HV949369` (28 tin tự viết, xem hết 21/25 video).

Nhãn A của toàn bộ tin 4 người: [`work/3-labeling/pro_labels_A.csv`](3-labeling/pro_labels_A.csv), do model Claude Opus 5.5 gắn theo bộ nhãn A; bước này đề cho dùng model, Người 1 soát lại.

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin (bao nhiêu tin mỗi mức) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| `HV2CCF09` | 5 ngày (10–17/11), gom thành **2 đợt**: sáng 11/11 9h30–10h30 (ngày học 3 và 5) và tối 15/11 22h50–23h25 (ngày học 8). Xem hết **21/24** video, chỉ 29% `hidden`, không tua | Ít tự hỏi (2 `tu_hoi`). **30/38 tin là trả lời bạn học AI**: Ducky, Naveen hỏi dồn về agent/workflow, ngưỡng chất lượng, idempotency | 38 tin: `neu_y_rieng` **10** · `hoi_sau` 2 · `tu_hoi` 2 · `dap_ngan` 24 | **Sâu thật, nhưng do bị hỏi dồn.** Câu đầu thường chung chung (`T01003` "vì mỗi việc đều có mức độ quan trọng khác nhau"), AI hỏi tiếp thì cụ thể dần (`T01004`, `T01005`). Có lúc tự lý luận tốt (`T01422` dùng key cho từng request; `T01441` email không thu hồi được nên là công cụ có tác động). Khi bị hỏi quá sâu thì bỏ (`T01420` "mình ko biết") | **Để hiểu**: thảo luận, không xin đáp án; câu làm bài thì tự nêu lựa chọn (`T00980`) | `T00980` **sai**: người học nói "ở mức B", Snoop trả lời như thể họ chọn C. `T00983` đúng, rõ, trả lời đủ 3 câu hỏi con. `T01011` đúng, sửa hiểu lầm gọn. `T01428` đúng ý bài nhưng **bám bài quá chặt**: chê ý "trả về tôi không biết" là "lệch", dù chính Snoop ở `T00978` khuyên làm vậy (hai ngày học khác nhau trả lời ngược nhau). `T01441` đúng, rõ, nối lại với ví dụ bài | Người 1 |
| `HV2F457E` | 15 ngày (10–28/11), rải rác, đỉnh **20h** tối. **94%** lần gửi video là `hidden`, xem hết **4/17** video. **32/49** tin gửi ở **giây 0**, tức chưa phát video | Hỏi định nghĩa lặp lại (`T01382`–`T01384` hỏi y một câu ba lần; `T01385`, `T01389`, `T01391` "nội dung chính buổi hôm nay" ba lần), xin file, slide, gửi email, đưa số điện thoại (`T01323`, `T01336`, `T01334`), chào nhiều lần, dò hệ thống (`T01381`, `T02133`) | 49 tin: `tu_hoi` 22 · `ngoai_bai` **14** · `coc_loc` **8** · `hoi_sau` 2 · `dap_ngan` 2 · `bam_nut` 1 · `neu_y_rieng` **0** | **Chỉ nhắn nhiều.** 22/49 tin (45%) không về bài; không có tin nào nêu ý riêng; hai `hoi_sau` duy nhất là xin giải thích dễ hơn (`T00987`) và sửa khi AI hiểu sai câu (`T00992`). Dùng AI như **công cụ tra cứu và chatbot đa năng**, không học theo video | Để **lấy thông tin nhanh** (định nghĩa, tóm tắt, file), không để hiểu sâu | `T00918` **sai**: hỏi "máy tính tay có được xem là AI không", Snoop trả lời về câu quiz phân loại cảm xúc. `T00991` **sai**: hỏi "MCP là gì", Snoop đáp "Bạn chọn B là đúng rồi" như thể đó là đáp án quiz. `T01337` **từ chối nhầm một phần**: nói MCP "ngoài bài giảng", dù ngày học 3 có dạy (Snoop tự giải thích ở `T00991`/`T00992`); vì đang đứng ở ngày 1 nên AI chỉ bám bài hiện tại. `T01346` đúng, rõ, dẫn đúng mốc 04:46–05:24. `T01381` đòi mã API: AI né mơ hồ ("chưa trả lời chắc được") thay vì từ chối rõ | Người 1 |
| `HVFE6ABE` | | | | | | | Người 2 |
| `HV949369` | | | | | | | Người 2 |

## So với số đông

- **Trả lời bạn học AI là việc hiếm:** chỉ **40/588 (6,8%)** người hoạt động từng trả lời bạn học AI một lần; nhóm Học đều và Ghé qua trung bình **0,0** lần. `HV2CCF09` trả lời 30 lần, và chính chuỗi trả lời đó tạo ra 10 tin `neu_y_rieng`. Số đông **không bao giờ vào được** cơ chế tạo độ sâu này.
- **Học đều ≈ xem video, không hỏi:** nhóm Học đều xem hết 43,6% video (gần pro user), nhưng chỉ 0,4 tin tự viết mỗi người. Họ không thiếu chăm chỉ; họ không dùng AI.
- **Điều pro user làm mà nhóm khác không làm**, và có thể **dạy qua thiết kế:** ở lại trả lời khi bạn học AI hỏi ngược. Hiện tại nếu người học không bấm "Trả lời" trong vài giây thì Snoop tự trả lời thay (Chặng 1); thiết kế này **lấy mất lượt suy nghĩ** của số đông.
- **Điều không nên nhân rộng:** kiểu `HV2F457E`. Số tin cao nhưng gần nửa không về bài, và video để chạy ở tab khác. Nếu đo "pro" bằng số tin, kiểu này sẽ được thưởng.

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)

1. **Snoop hay đọc nhầm câu hỏi thành đáp án quiz khi người học đang làm bài.** `HV2F457E` hỏi "MCP là gì" thì được trả lời "Bạn chọn B là đúng rồi" (`T00991`); hỏi máy tính tay có phải AI không thì được giải thích câu quiz phân loại cảm xúc (`T00918`). `HV2CCF09` trả lời "ở mức B" thì bị chấm như thể đã chọn C (`T00980`). Cả ba tin đều có `dang_lam_bai` khác trống. **Hướng kiểm tiếp:** đếm tỷ lệ câu trả lời AI mở đầu bằng "đáp án / bạn chọn" trên tin có `dang_lam_bai`, so với tin không làm bài.
2. **Độ sâu xuất hiện khi bạn học AI hỏi dồn, không phải khi người học nhắn nhiều.** `HV2CCF09` (38 tin) có 10 tin `neu_y_rieng`, gần hết nằm trong chuỗi bạn AI hỏi tiếp (`T01003` → `T01004` → `T01005`; `T01440` → `T01441`). `HV2F457E` nhắn nhiều hơn (49 tin) nhưng có **0** `neu_y_rieng`, và hỏi lặp y câu cũ (`T01382`–`T01384`). Số tin **không** đo được độ sâu.

**Đề xuất cho sản phẩm:** khi bạn học AI hỏi ngược, **giữ lượt cho người học** (đừng để Snoop trả lời thay sau vài giây), và cho phép người học trả lời lúc sau. Đồng thời, khi `dang_lam_bai` có giá trị, Snoop phải **hỏi lại** "bạn đang gửi đáp án hay hỏi khái niệm?" trước khi chấm.

**Sự kiện còn thiếu:**
- `quiz_answered` (câu hỏi nào, chọn gì, đúng hay sai): hiện không có file nào ghi câu trả lời quiz, nên không đo được "hiểu bài" (outcome).
- `ai_reply_skipped` hoặc `ai_reply_timeout` (bạn học AI hỏi, người học không trả lời, Snoop trả lời thay): không có thì không biết bao nhiêu lượt suy nghĩ bị mất.

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận** (Có / Không / Chưa đủ chứng cứ):

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| | | |
| | | |
| | | |

**Một đề xuất cho đội sản phẩm:**

**Một điều tracking còn thiếu:**
