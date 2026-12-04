# Chặng 4 · Phân nhóm, pro user, trả lời sếp

> Phần 4.1 và chân dung `HV2CCF09`, `HV2F457E` do Người 1 làm. Chân dung `HVFE6ABE`, `HV949369`, phần bổ sung "So với số đông", insight 3 và "Trả lời sếp" do Người 2 làm. Code: [`work/analysis/segments_base.py`](analysis/segments_base.py), [`segments.py`](analysis/segments.py). Bảng theo người: [`work/clean/per_person.csv`](clean/per_person.csv). Bảng cho dashboard phần C: [`work/dashboard/data/C_phan_nhom.csv`](dashboard/data/C_phan_nhom.csv).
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
| `HVFE6ABE` | **15 ngày** (09–25/11), gần như ngày nào cũng có. Hai khung giờ: **sáng sớm 5h–9h** và **tối 22h–23h**. Mở video của **12 ngày học**, có quay lại học bù ngày học 1 (16/11 và 23–24/11). Xem hết **51/57** video, **93** lần tua (tua lại để xem kỹ), 40% lần gửi là `hidden`. **Sổ hiểu bài: 19 ý** (ngày học 1–2, viết lúc 24–25/11 khi ôn lại), nhờ nhận xét **29 lần**; 12/19 nhận xét chỉ ra chỗ chưa đúng | Phần lớn đi qua nút: **11 lần "Vì sao mình chọn sai"** (làm quiz rồi hỏi vì sao sai) và 17 lần "giải thích đoạn này". Phần tự gõ hỏi **vì sao** và **xin ví dụ** (`T00830` vì sao bài toán được giao chỉ là triệu chứng; `T00832`–`T00834` xin ví dụ chi phí chìm cho nhóm học), so sánh với đời thường (`T01491` tin nhắn người–người thì chỉ người gửi trả tiền) | 51 tin: `bam_nut` **30** · `tu_hoi` 11 · `hoi_sau` 4 · `neu_y_rieng` **5** · `dap_ngan` 1 · không có tin `coc_loc` hay `ngoai_bai` | **Sâu thật, nhưng phần lớn qua nút.** 9/51 tin (18%) ở mức đào sâu hoặc kiến tạo. Khác `HV2CCF09`: ý riêng xuất hiện **cả khi tự hỏi** (`T01491`; `T01681` ví Agent Card như thẻ sinh viên), không chỉ khi bị bạn AI hỏi (`T00902`, `T00903`, `T00972` nêu ví dụ tự nhờ agent push file). Bỏ cuộc khi AI từ chối (`T00834` là lần hỏi thứ ba, sau đó không hỏi lại chủ đề này) | **Để hiểu.** Làm quiz trước, sai thì hỏi vì sao; không xin đáp án. Dùng sổ để tự viết lại ý rồi sửa theo nhận xét | `T00834` **từ chối nhầm**: nói "hai hiệu ứng chưa được nhắc tới trong bài", trong khi chính `T00832` (cùng video, cùng giây) vừa định nghĩa hai hiệu ứng đó. `T00972` **lạc đề**: người học nêu ví dụ tốt, Yorn đáp bằng câu chào "mừng bạn đến ngày học thứ tư". `T01707` **không trả lời điều được hỏi**: hỏi confusion matrix tính thế nào, AI lặp lại "đáp án đúng là A" của câu quiz. `T01877` **sai**: bấm "Mình chưa rõ ý AI, ML và LLM", AI đáp "Bạn chọn A là đúng rồi" về sampling. `T00903` **đúng, rõ**: khen đúng phần, chỉ ra còn thiếu ngân sách và nơi giao | Người 2 |
| `HV949369` | **8 ngày** (08–26/11), **toàn ban đêm** (22h–1h) và một ít 15h. Học **ngày học 1, 3, 4, 5**; xem hết **21/25** video nhưng **74%** lần gửi là `hidden`. Một đợt dày: tối 08/11 gửi **21 tin trong khoảng 75 phút**. Sổ hiểu bài: mở 2 lần, **0 ý** | **Ngày học 1 (08/11):** hỏi nối tiếp theo mạch bài, tự tóm lại để kiểm hiểu (`T00660` AI/ML/DL; `T00662` ba loại AI, "đúng k"), tự đặt ví dụ (`T00669` temperature = 0 thì luôn ra "nắng"). **Từ 09/11 trở đi:** gần như chỉ còn **"tóm tắt phần này"** (12/36 tin), có khi ở giây 12–32 của video (`T01906`, `T01781`, `T01168`) | 36 tin: `tu_hoi` 19 (12 là xin tóm tắt) · `bam_nut` 7 (5 tin chép y câu gợi ý trên slide, luật 10) · `neu_y_rieng` **6** · `dap_ngan` 3 · `hoi_sau` 1 | **Sâu ở buổi đầu, sau đó chỉ nhắn nhiều.** Cả 7 tin đào sâu và kiến tạo đều trong 08–09/11; 4/6 tin `neu_y_rieng` là khi **trả lời bạn AI** (`T00676` thời tiết đổi từng ngày nên model phải tra cứu; `T00694` lỗi ở công ty vì ràng buộc chưa chặt). Về sau dùng AI thay cho việc tự tóm tắt | Ban đầu **để hiểu** (tự tóm lại rồi hỏi "đúng không"). Về sau để **lấy bản tóm tắt** nhanh thay vì xem kỹ: gần với lấy đáp án hơn là hiểu | `T00660` **đúng, rõ**: chỉ ra "ML không chỉ là gán nhãn", sửa đúng hiểu lầm. `T00662` **đúng**: xác nhận ba nhóm, sửa chữ "từ label được train". `T00669` **lạc**: người học đưa ví dụ tự đặt, AI mở đầu bằng "bạn đã làm 2 câu quiz…", và không sửa chỗ sai "temperature = 2 thì tất cả ngang nhau". `T00683` **tự mâu thuẫn**: mở đầu "phần này ngoài bài giảng", rồi lại viết "trong bài có nhắc". `T00697` **đúng**: câu hỏi chỉ có hai chữ ("Cách handle"), AI hỏi lại đúng ý rồi trả lời gọn | Người 2 |

**Đếm chung 4 pro user (174 tin):** tin **trả lời bạn học AI** có `neu_y_rieng` **17/42 (40%)**; mọi tin còn lại chỉ **4/132 (3%)**. Ba trong bốn người có ý riêng, và ở cả ba người, phần lớn ý riêng nằm trong tin trả lời. `HV2F457E` gần như không trả lời bạn AI (2 tin) và có 0 `neu_y_rieng`.

## So với số đông

- **Trả lời bạn học AI là việc hiếm:** chỉ **40/588 (6,8%)** người hoạt động từng trả lời bạn học AI một lần; nhóm Học đều và Ghé qua trung bình **0,0** lần. `HV2CCF09` trả lời 30 lần, và chính chuỗi trả lời đó tạo ra 10 tin `neu_y_rieng`. Số đông **không bao giờ vào được** cơ chế tạo độ sâu này.
- **Học đều ≈ xem video, không hỏi:** nhóm Học đều xem hết 43,6% video (gần pro user), nhưng chỉ 0,4 tin tự viết mỗi người. Họ không thiếu chăm chỉ; họ không dùng AI.
- **Điều pro user làm mà nhóm khác không làm**, và có thể **dạy qua thiết kế:** ở lại trả lời khi bạn học AI hỏi ngược. Hiện tại nếu người học không bấm "Trả lời" trong vài giây thì Snoop tự trả lời thay (Chặng 1); thiết kế này **lấy mất lượt suy nghĩ** của số đông.
- **Điều không nên nhân rộng:** kiểu `HV2F457E`. Số tin cao nhưng gần nửa không về bài, và video để chạy ở tab khác. Nếu đo "pro" bằng số tin, kiểu này sẽ được thưởng.
- **Trên 4 pro user, cơ chế "trả lời bạn AI" lặp lại ở 3 người** (Người 2 kiểm thêm): tin trả lời bạn AI có ý riêng **17/42 (40%)**, mọi tin khác chỉ **4/132 (3%)**. Như vậy cơ chế này không chỉ đúng với `HV2CCF09`.
- **Làm quiz rồi hỏi vì sao sai:** `HVFE6ABE` bấm "Vì sao mình chọn sai" 11 lần. Cả lớp chỉ **61/588 người (10,4%)** từng bấm nút này, tổng 103 tin. Đây là một đường vào độ sâu có sẵn mà số đông chưa dùng. Snoop luôn kết thúc bằng một câu hỏi ngược ("Bạn thử tự hỏi…", `T00966`, `T01706`), nhưng `HVFE6ABE` không trả lời câu hỏi ngược nào trong 11 lần (tin kế tiếp luôn là chuyện khác, ví dụ `T01707` sau `T01706`). Trong log, tin "trả lời" chỉ có ở kênh thảo luận với bạn học AI (`video_discussion_reply`, 223 tin trong cả data), không có tin nào ghi là trả lời câu hỏi ngược sau quiz. Đây là chỗ thiết kế đang để mất lượt suy nghĩ.
- **Sổ hiểu bài là việc của rất ít người:** chỉ **25/588** người từng viết ý (trung vị 2 ý). Một mình `HVFE6ABE` viết 19/101 ý và nhờ nhận xét 29/169 lần. Người này dùng sổ để **viết lại rồi sửa** theo nhận xét (12/19 nhận xét chỉ ra chỗ chưa đúng). Số đông không đi tới bước tự viết.
- **Dùng AI như máy tóm tắt:** trong cả lớp có 26 tin mở đầu bằng "tóm tắt" (13 người); riêng `HV949369` gửi 12 tin. Người này sâu ở buổi đầu rồi chuyển sang xin tóm tắt. Kiểu này cũng có ở số đông, chỉ ít hơn. Nếu đo "dùng AI" bằng số tin, nó sẽ được tính là chủ động.

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)

1. **Snoop hay đọc nhầm câu hỏi thành đáp án quiz khi người học đang làm bài.** `HV2F457E` hỏi "MCP là gì" thì được trả lời "Bạn chọn B là đúng rồi" (`T00991`); hỏi máy tính tay có phải AI không thì được giải thích câu quiz phân loại cảm xúc (`T00918`). `HV2CCF09` trả lời "ở mức B" thì bị chấm như thể đã chọn C (`T00980`). Cả ba tin đều có `dang_lam_bai` khác trống. `HVFE6ABE` (Người 2 đọc) gặp đúng kiểu này hai lần: hỏi "confusion matrix được tính như thế nào?" thì AI lặp lại "đáp án đúng là A" (`T01707`); bấm "Mình chưa rõ ý AI, ML và LLM" thì được trả lời "Bạn chọn A là đúng rồi" về sampling (`T01877`). **Đã kiểm trên cả lớp** (đã lọc, 07/10–30/11): khi người học tự gõ câu hỏi lúc đang làm bài (trừ nút "Vì sao mình chọn sai"), câu trả lời của AI mở đầu (60 ký tự đầu) bằng "đáp án / bạn chọn / chọn A–D" ở **55/126 tin (43,7%, 30 người)**. Khi không làm bài, tỷ lệ này chỉ **16/804 (2,0%)**. Đây là đếm bằng mẫu chữ, nên là **mức trần**: có tin người học hỏi đúng về câu quiz. Cần đọc tay khoảng 30 tin để ra tỷ lệ trả lời nhầm thật.
2. **Độ sâu xuất hiện khi bạn học AI hỏi dồn, không phải khi người học nhắn nhiều.** `HV2CCF09` (38 tin) có 10 tin `neu_y_rieng`, gần hết nằm trong chuỗi bạn AI hỏi tiếp (`T01003` → `T01004` → `T01005`; `T01440` → `T01441`). `HV2F457E` nhắn nhiều hơn (49 tin) nhưng có **0** `neu_y_rieng`, và hỏi lặp y câu cũ (`T01382`–`T01384`). Hai người Người 2 đọc cho thấy cùng một kiểu: `HV949369` nêu lý do khi trả lời bạn AI (`T00676`, `T00694`), `HVFE6ABE` cũng vậy (`T00903`, `T00972`). Gộp cả 4 người: tin trả lời bạn AI có ý riêng **17/42 (40%)**, các tin khác chỉ **4/132 (3%)**. Số tin **không** đo được độ sâu.
3. **Snoop tự gọi chính câu gợi ý của bài là "ngoài bài giảng" rồi từ chối đi sâu.** `HVFE6ABE` bấm nút giải thích câu gợi ý trên slide thì nhận được "Phần này ngoài bài giảng… không đi sâu được" (`T01414`, `T01430`, `T01436`). Với `HV949369`, câu trả lời vừa nói "ngoài bài giảng" vừa nói "trong bài có nhắc" (`T00683`). AI còn từ chối nhầm cả nội dung nó vừa giảng: `T00834` nói "hai hiệu ứng chưa được nhắc tới" ngay sau khi `T00832` định nghĩa hai hiệu ứng đó (cùng video, cùng giây). `HV2F457E` gặp chuyện tương tự với MCP (`T01337`). **Đếm trên cả lớp** (đã lọc, 07/10–30/11): **166/423 (39,2%)** câu trả lời cho nút "giải thích giúp mình đoạn này trong bài giảng" có chữ "ngoài bài giảng" hoặc "ngoài phạm vi bài", và **37/59** người dùng nút này đã gặp ít nhất một lần. Nội dung trả lời thường vẫn đúng, nhưng câu từ chối cuối mỗi tin bảo người học **đừng hỏi tiếp**, đúng ở chỗ họ đang tò mò nhất.

**Đề xuất cho sản phẩm:** khi bạn học AI hỏi ngược, **giữ lượt cho người học** (đừng để Snoop trả lời thay sau vài giây), và cho phép người học trả lời lúc sau. Đồng thời, khi `dang_lam_bai` có giá trị, Snoop phải **hỏi lại** "bạn đang gửi đáp án hay hỏi khái niệm?" trước khi chấm.

**Sự kiện còn thiếu:**
- `quiz_answered` (câu hỏi nào, chọn gì, đúng hay sai): hiện không có file nào ghi câu trả lời quiz, nên không đo được "hiểu bài" (outcome).
- `ai_reply_skipped` hoặc `ai_reply_timeout` (bạn học AI hỏi, người học không trả lời, Snoop trả lời thay): không có thì không biết bao nhiêu lượt suy nghĩ bị mất.

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận: Chưa đủ chứng cứ.** Sản phẩm kéo được người học xem video và tự hỏi, nhưng log không ghi kết quả quiz nên chưa đo được "hiểu bài". AI đáng đầu tư tiếp **có điều kiện**: đầu tư vào việc để người học trả lời và suy nghĩ, không phải vào việc AI trả lời nhiều hơn.

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| **19,2%** (39 người), tuần 16–22/11 · tuần 9–15/11: 12,2% (49/402) · tuần 23–29/11: 6,9% (17/245) | **North Star:** người học xong ít nhất một ngày học trong tuần, tức xem hết ≥ 1 video của ngày học N **và** có ≥ 1 tin tự viết hoặc trả lời bạn học AI ở ngày học N | **203** người hoạt động trong tuần đó (đã lọc tài khoản) |
| **37,8%** (1.862 cặp) | **Xem hết video:** cặp người × video phát ≥ 90% độ dài, đã gộp đoạn xem trùng và bỏ lần gửi bất thường (luật N3) | **4.930** cặp người × video đã mở, 07/10–30/11 |
| **29,8%** (175 người) | **Dùng trợ giảng AI:** có ít nhất 1 tin tự viết hoặc trả lời bạn học AI, **không tính** tin bấm nút | **588** người hoạt động, 07/10–30/11 |

**Đọc ba số:**
- Chỉ khoảng **1/5** người hoạt động học trọn một ngày học trong tuần tốt nhất, và tỷ lệ giảm còn 6,9% ở tuần cuối.
- Video được xem hết khoảng **4/10** lần mở.
- AI có người dùng (**3/10** người), nhưng dùng **chưa sâu**: trên mẫu 300 tin, chỉ **10,7%** (32/300) ở mức đào sâu hoặc kiến tạo (`3-labeling/agreement.md`).
- Đọc 4 pro user cho thấy độ sâu đến từ lúc **bạn học AI hỏi ngược và người học trả lời**: ý riêng chiếm 40% tin trả lời, so với 3% ở các tin khác (insight 2).
- Có hai lỗi làm mất giá trị AI:
  - đọc nhầm câu hỏi thành đáp án quiz (mức trần 43,7%, insight 1);
  - gọi câu gợi ý của chính bài là "ngoài bài giảng" (39,2%, insight 3).

**Một đề xuất cho đội sản phẩm:** chạy thử A/B trong 2 tuần với một lớp. Nhóm thử tắt việc Snoop **tự trả lời thay** khi bạn học AI hỏi ngược: giữ lượt cho người học và cho trả lời lúc sau. Song song, sửa hai lỗi ở insight 1 và 3. Đo bằng North Star theo tuần và % tin trả lời bạn AI, kèm guardrail % tin bấm nút. Nếu North Star của nhóm thử không tăng thì chưa nên mở rộng AI.

**Một điều tracking còn thiếu:** sự kiện `quiz_answered`, ghi mỗi lần trả lời câu hỏi trong video: câu nào, chọn gì, đúng hay sai, **trước và sau** khi hỏi AI. Không có nó thì không biết người học có **hiểu** hơn sau khi dùng AI không. Mọi con số ở trên vẫn chỉ đo người học **làm** (xem, hỏi), chưa đo **hiểu**.
