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

### Người 2 dùng thử (Đào Hồng Thắng)

Bài đã dùng thử: **Ngày 1 · AI & LLM Foundation**, Phần 1 (bản đồ AI, Generative AI và LLM).

Các bước đã làm: mở video Phần 1, tự gõ một câu hỏi cho Snoop lúc 15:41, đọc câu trả lời, rồi xem hai nút nghe lại mốc giây Snoop đưa kèm (Phần 1 · 02:39 và 03:05).

**Câu hỏi Snoop và câu trả lời** (ảnh chụp): ![](./img/snoop-2.png)

Câu hỏi (15:41): *"cho em hỏi Generative AI ngoài LLM còn bao gồm gì nữa"*

Câu trả lời đó có giúp bạn hiểu không, vì sao:

> **Giúp được phần "phân biệt", chưa giúp được phần "kể tên".**
> - **Phần làm được:** Snoop sửa đúng chỗ hay nhầm: LLM chỉ là **một phần** của Generative AI, và hệ tạo ảnh không nhất thiết dùng LLM. Câu trả lời kèm mốc trong bài (Phần 1 · 02:39 và 03:05) để nghe lại.
> - **Phần chưa làm được:** câu tôi hỏi là "**còn gồm gì nữa**", nhưng Snoop chỉ nêu chung chung "chữ, code, hình ảnh". Nó không kể tên loại mô hình nào khác (ví dụ mô hình sinh ảnh, sinh âm thanh, sinh video), nên tôi vẫn chưa có câu trả lời cho điều mình hỏi.
> - **Một chỗ lệch nhỏ:** lời trả lời ghi "02:53 tới 03:05", còn nút nghe lại ghi **02:39**.
>
> Bài học cho việc đo cũng giống ảnh của Người 1: **AI đã trả lời ≠ người học đã được giải đáp**. Trong log, lượt này trông như một lượt hỏi đáp trọn vẹn.
>
> **Dấu vết có thể nói sai (thêm vào bản đồ):**
> - Nút "Trong bài giảng ở Phần 1 · 02:39" là cách người học **nghe lại** sau khi hỏi, tức tín hiệu "đang gỡ chỗ chưa hiểu".
> - Nhưng từ điển data **không có sự kiện nào** cho việc bấm mốc này. Nhiều khả năng nó chỉ hiện ra như một `video_seeked` hay `video_opened` bình thường trong `04`, không phân biệt được với tua tay.
> - `so_hieu_bai_nghe_lai` chỉ ghi khi nghe lại từ Sổ hiểu bài, không ghi khi nghe lại từ chat.


## Core Action Card (Bước 2)

> Số liệu: [`work/analysis/core_cadence.py`]

**Core job của người học:** *Khi sắp tới buổi lớp của ngày học N, tôi muốn **nắm trước nội dung chính** của buổi đó, tới mức **tự giải thích lại được**, để vào lớp theo kịp và dùng giờ lớp cho thực hành, hỏi sâu thay vì nghe lần đầu.* Không có Preclass, người học vẫn làm việc này bằng cách đọc slide, xem lại record, hỏi bạn hay ChatGPT. Nếu Preclass biến mất, họ mất **bài giảng cắt theo từng ngày học kèm người giải đáp ngay tại chỗ chưa hiểu**, chứ không mất "một cái app để mở".

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| **Cả Preclass** | **Người học** của một lớp · **học xong bài của ngày học N** · bằng video, trợ giảng AI, Sổ hiểu bài của ngày học đó · **xong** khi, trong cửa sổ của buổi lớp N (từ trước tới hết 2 ngày sau ngày đỉnh của lớp, xem phần nhịp), người đó **xem hết ≥ 1 video** của ngày học N **và** có **≥ 1 lần tự xử lý nội dung**: tự viết câu hỏi (không tính tin bấm nút), trả lời bạn học AI, hoặc viết một ý trong Sổ hiểu bài | Người học **hiểu được ý chính của ngày học N trước buổi lớp N**.. Gần nhất là một ý trong Sổ hiểu bài được Snoop nhận xét, hoặc một câu trả lời bạn học AI bằng ý riêng | "Vào app", "mở video" là **output** của sản phẩm: **42%** cặp người × video (2.069/4.930) mở mà **không phát giây nào**. Luật "xong" buộc có cả **tiếp nhận** (xem hết) lẫn **tự xử lý** (viết bằng lời mình), và gắn với **đúng ngày học, đúng lúc** trước buổi lớp |
| **Xem video** | **Người học** · **xem phần giảng** · của **một video thuộc ngày học N** · **xong** khi phần đã phát, gộp đoạn trùng và bỏ lần gửi bị nhảy, **≥ 90% độ dài video** (luật N3 của Người 1) | Nội dung bài **đã tới tai** người học đủ để theo được. Đo được: **1.862/4.930** cặp (37,8%) đạt | `video_opened` không cho biết đã xem: 2.069 cặp mở mà không phát. `video_ended` cũng không: **72** cặp có `video_ended` nhưng chỉ phát dưới 50% (tua tới cuối). Ngay cả "đã phát" cũng chưa chắc là đã xem: **62%** lần gửi của trình phát mang lý do `hidden` (chuyển tab). Vì vậy video chỉ là điều kiện cần, không đủ để nói hiểu bài |
| **Trợ giảng AI** | **Người học** · **tự đặt câu hỏi** về chỗ chưa hiểu, hoặc **trả lời câu hỏi ngược** của bạn học AI · với **nội dung bài đang học** · **xong** khi **không phải hỏi lại cùng điều đó** và người học **học tiếp**: không có tin hỏi lại cùng câu  hay tin báo chưa hiểu về cùng đoạn, và video tiếp tục phát sau câu trả lời | **Chỗ chưa hiểu được gỡ**: người học hiểu ra sau lượt hỏi, hoặc nêu được ý riêng khi bạn học AI hỏi dồn. Log **không ghi trực tiếp** (không có nút "đã hiểu" hay đánh giá câu trả lời). Phải suy gián tiếp qua việc không hỏi lại, học tiếp. | "Nhắn AI" là output: **526/1.636** tin (32%) là câu **do nút tự điền**. Số tin tăng có khi vì **AI trả lời chưa trúng** nên người học phải hỏi lại (26 tin hỏi lại cùng câu; ca `HV2F457E` hỏi y một câu ba lần). Dòng `06` lại càng không phải tương tác vì Snoop **tự trả lời thay**. Lượt trả lời bạn học AI, dấu hiệu học sâu nhất, chỉ có **167 tin từ 40 người** |
| **Sổ hiểu bài** | **Người học** · **viết lại một ý chính bằng lời mình** rồi nhờ Snoop nhận xét · với **một ý chính soạn sẵn** của phần bài · **xong** khi bản viết **đã được Snoop nhận xét**. Mức cao hơn: **viết lại sau nhận xét** hoặc **trả lời khi ôn tập** | Người học **tự giải thích được** ý chính và biết mình còn sai ở đâu. Đây là dấu vết **gần nhất với "hiểu bài"** trong data, vì có chính chữ người học viết kèm nhận xét đúng/sai | "Mở sổ" là thao tác: **113** người mở sổ (485 lần mở) nhưng chỉ **24** người có bản được nhận xét, **25** người có ý đã viết. Trong 101 ý, chỉ **36** ý được viết lại sau nhận xét và **6** ý được ôn lại |

**Vì sao "mở video" hay "nhắn AI" mới là thao tác, chưa phải giá trị:** cả hai đều là thứ sản phẩm **làm ra** (một video được phát, một câu trả lời được sinh), không phải điều **xảy ra với người học**. Mở video rồi chuyển tab vẫn sinh dấu vết. Bấm nút trên slide vẫn sinh một "câu hỏi". AI trả lời sai khiến người học hỏi lại thì số tin còn **tăng**. Nếu lấy chúng làm core action, ta sẽ thưởng cho đúng những hành vi không mang lại hiểu bài. Với sản phẩm AI, **"AI đã trả lời" chưa phải là xong**: xong là khi người học **làm được gì sau đó**, như tự viết lại ý đúng hay trả lời được câu hỏi ngược.

**Giới hạn cần nói khi bảo vệ:** core value event của cả sản phẩm (hiểu bài) **không đo trực tiếp được** vì bản xuất không có kết quả quiz. Luật "xong" ở trên là **proxy**: "xem hết + tự xử lý". Sổ hiểu bài là proxy tốt nhất nhưng chỉ có từ 17/11 và mới 25 người dùng, nên chưa làm mẫu số chung được. 

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action **"học xong bài của ngày học N"** thường xảy ra **mỗi ngày học một lần, dồn quanh buổi lớp của ngày học đó** (đúng ngày lớp xem nhiều nhất hoặc 1–2 ngày sau), **và chỉ trong đợt học của lớp**, vì Preclass là app **học trước buổi lớp**: nhu cầu sinh ra từ lịch khoá học, không từ thói quen mở app hằng ngày. Vì vậy nhịp đo hợp là **theo ngày học của khoá**: với mỗi ngày học N, người học có hoàn thành core action cho ngày N **trong cửa sổ buổi lớp N** không, rồi gộp theo **đợt học**. Không phải **DAU/WAU theo ngày lịch**.

**Lý do, từ data** (dựa trên quan sát của Người 1 ở dưới và số tính thêm trong `core_cadence.py`):

1. **Đơn vị tự nhiên là ngày học, không phải ngày lịch.** Mỗi ngày học của đợt tháng 11 có một **ngày đỉnh** riêng, đi gần theo thứ tự: ngày học 5 → 12/11, 6 → 13/11, 7 → 14/11, 8 → 16/11, 9 → 17/11, 10 → 18/11, 11 → 19/11. Với từng người, bài của một ngày học được xem gọn trong **1 ngày lịch ở 53%** trường hợp, và **≤ 2 ngày lịch ở 81%**.
2. **Phần lớn học đúng lúc, nhưng có một phần học bù.** Lần đầu một người mở bài của ngày học N so với ngày đỉnh của lớp: **19% trước**, **37% đúng ngày**, **18% muộn 1–2 ngày**, **26% muộn hơn 2 ngày**. Vì vậy cửa sổ "buổi lớp N" lấy **từ trước tới hết ngày đỉnh + 2**, phủ khoảng **74%**. Phần học muộn hơn nên đếm riêng thành "học bù", không gộp chung vào "học trước buổi lớp".
3. **DAU theo ngày lịch sẽ báo động sai.** Trong 09–29/11, số người hoạt động trung bình theo thứ là: T2 **114**, T3 109, T4 82, T5 73, T6 86, T7 62, CN **51**. Cuối tuần chỉ còn một nửa, và giữa hai đợt app gần như im lặng (quan sát 1 của Người 1). Người học không bỏ app; chỉ là hôm đó không có buổi lớp. Ngược lại, **55%** ngày lịch có xem video của một người chứa **từ 2 ngày học trở lên** (học dồn, học bù), nên một "ngày active" không tương ứng với một bài đã học.

**Nhịp thật có khớp với điều đoán không?** Khớp phần lớn: người học đến theo đợt và theo từng ngày học, đúng kiểu "học trước buổi lớp". Chỗ không khớp là **khoảng một phần tư lượt học bị muộn hơn 2 ngày** và nhiều người học dồn nhiều ngày học trong một hôm. Đây là chỗ sản phẩm có thể cải thiện (nhắc học trước buổi lớp), và là lý do nhịp đo phải tách "đúng hạn" với "học bù".

**Người dùng tốt là ai?** Một người chỉ vào app 2 lần mỗi tuần, đúng lúc có bài mới, và học xong bài đó trước buổi lớp là **người dùng tốt** theo nhịp này, dù DAU/WAU sẽ xếp họ vào nhóm "ít dùng". Data không có lịch buổi lớp, nên **ngày đỉnh của cả lớp** cho mỗi ngày học được dùng làm proxy cho ngày buổi lớp.

**Quan sát từ data** (đã lọc tài khoản nội bộ, UAT theo CP 2.2; file 02, 04, 05, 08; `work/analysis/dashboard_tables.py`)

1. **Người học đến theo đợt, không rải đều.** Số người có hoạt động mỗi tuần: 89 (14–20/09) → 7–14 các tuần sau → 73 (12–18/10) → 10–13 → 74 (02–08/11) → **402 (09–15/11)** → 203 → 245. Mỗi đỉnh trùng với lúc một lớp bắt đầu khoá học. Giữa hai đợt, app gần như im lặng.
2. **Nội dung ngày học N được xem dồn vào một ngày lịch, theo thứ tự.** Lấy ngày có nhiều lượt mở video nhất cho từng ngày học, trong đợt tháng 11: ngày học 6 → 13/11, 7 → 14/11, 8 → **16/11 (55% lượt mở của ngày 8 rơi vào đúng một ngày)**, 9 → 17/11, 10 → 18/11, 11 → 19/11. Mỗi ngày lịch đi kèm đúng một ngày học. Người học xem bài **ngay trước buổi lớp tương ứng**, không xem trước cả tuần.
3. **Theo lịch học, không theo giờ rảnh.** Phiên mở app (`session_started`) nhiều nhất vào thứ Hai (435) và thứ Ba (364), ít nhất chủ nhật (109). Theo giờ, đỉnh lúc **9h (376 phiên)** và **14h (195)**, giống giờ lên lớp hơn là giờ tự học buổi tối.
4. Khoảng cách giữa hai ngày hoạt động liên tiếp của cùng một người: trung vị **1 ngày**, 75% ≤ 4 ngày, nhưng có người cách tới 45 ngày (học xong đợt rồi bỏ).

Gợi ý cho kết luận nhịp: nhịp tự nhiên đi theo **ngày học của khoá** (mỗi buổi học một lần) trong **đợt học** của lớp. Đo DAU theo ngày lịch sẽ thấy "tụt" vào cuối tuần và giữa các đợt, dù người học không bỏ app. Đo "có học bài của ngày học N trước buổi lớp N" hợp hơn.
