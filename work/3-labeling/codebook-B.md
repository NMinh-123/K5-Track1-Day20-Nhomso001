# Bộ nhãn B · Người học cần gì khi nhắn AI

**Cách lấy 50 tin.** Lấy từ `05_tutor_chat.csv`, sau khi bỏ 80 tài khoản theo luật lọc CP 2.2 ([`work/clean/learners_clean.csv`](../clean/learners_clean.csv), cột `giu = True`). Còn 2.034 tin; lấy ngẫu nhiên 50 tin bằng `pandas.sample(50, random_state=50)` trên toàn bộ thời gian, giữ cả tin bấm nút (vì nội dung câu nút vẫn cho biết người học cần gì). Nhãn từng tin: [`codebook-B-50.csv`](codebook-B-50.csv), chỉ có mã tin và nhãn.

**Cách dựng.** Người 1 đọc cả 50 tin (tin trả lời thì đọc kèm lời AI đang được trả lời), ghi 11 kiểu nhu cầu, rồi gộp thành 7 nhãn:
- "hỏi định nghĩa" và "hỏi cơ chế" gộp thành `hieu_khai_niem`, vì cùng một việc sản phẩm: giải thích.
- "hỏi hạn nộp, tài khoản" gộp vào `tom_tat_dinh_huong`, vì cả data chỉ có 4 tin như vậy; tách riêng thì nhãn không đủ dùng.
- "xin đáp án" và "vì sao chọn sai" gộp thành `lam_bai`.
- "trả lời bạn học AI" và "tự nêu ý" gộp thành `thao_luan`.

**Luật phân xử chung:**
1. Gắn theo **nội dung người học cần**, không theo nút hay kênh. Câu nút "giải thích giúp mình đoạn này: …" thì gắn theo câu trong ngoặc.
2. Một tin vừa hỏi nhiều ý thì chọn ý **đầu tiên**.
3. Nhãn B không đo mức chủ động (đó là việc của bộ A): một câu hỏi bấm nút và một câu tự gõ cùng nội dung thì cùng nhãn B.

| Nhãn | Định nghĩa (1 câu) | Ví dụ 1 (mã tin) | Ví dụ 2 (mã tin) | Dễ nhầm với nhãn nào, phân biệt thế nào |
|---|---|---|---|---|
| `hieu_khai_niem` | Hỏi một khái niệm trong bài **là gì, hoạt động ra sao** | `T01896` "eval là gì" | `T01116` "Một MCP server hoạt động ra sao?" | Dễ nhầm với `ap_dung_so_sanh`. Hỏi "X là gì / X chạy thế nào" là `hieu_khai_niem`; hỏi "**khi nào** dùng X / X **khác** Y / X áp vào tình huống Z" là `ap_dung_so_sanh` |
| `ap_dung_so_sanh` | Hỏi **khi nào dùng, so sánh, hay đem khái niệm áp vào một tình huống** ngoài ví dụ trong bài | `T00630` "Khi nào mình nên đặt temperature bằng 0?" | `T00642` hỏi cách dự đoán giá vàng, bitcoin khi model có thêm tool | Dễ nhầm với `thao_luan`. Nếu người học **hỏi** thì là `ap_dung_so_sanh`; nếu họ **nêu ý của mình** để trả lời AI thì là `thao_luan` |
| `chua_hieu` | Báo **chưa hiểu**, hoặc nói lại cách hiểu của mình để hỏi **"vậy có đúng không"** | `T00334` "không hiểu gì" | `T00672` "là cái tính điểm từng từ trong câu ấy hả" | Dễ nhầm với `hieu_khai_niem`. `chua_hieu` có dấu hiệu lời giải thích **trước đó** chưa tới: "vẫn chưa hiểu", "tức là … hả?". Hỏi lần đầu về một khái niệm là `hieu_khai_niem` |
| `tom_tat_dinh_huong` | Nhờ **tóm tắt cả bài**, hỏi bài dạy gì, học gì trước, hoặc hỏi về **lớp học** (hạn nộp, tài khoản, chuẩn bị cho buổi lớp) | `T00969` "tóm tắt 4 ý hôm nay học gì cho tôi" | `T01970` hỏi hạn nộp lab code ngày 14 | Dễ nhầm với `hieu_khai_niem`. Hỏi về **toàn bài hoặc khoá** là `tom_tat_dinh_huong`; hỏi **một khái niệm** là `hieu_khai_niem` |
| `lam_bai` | Liên quan tới **câu hỏi, quiz, lab đang làm**: xin gợi ý, xin đáp án, hỏi vì sao sai, gửi đáp án | `T01917` "tai sao lai la b" | `T00138` xin gợi ý cho tất cả các câu hỏi | Dễ nhầm với `hieu_khai_niem` khi đang làm bài mà hỏi khái niệm. Nếu tin **nhắc đáp án, câu hỏi, điểm** ("câu này", "B", "câu tôi sai") hoặc `dang_lam_bai` có giá trị và tin xoay quanh câu đó thì `lam_bai` |
| `thao_luan` | **Đáp lại một bạn học AI** hoặc **tự nêu ý** để thảo luận, không nhằm hỏi thêm | `T01004` giải thích vì sao việc hoàn phí quan trọng hơn tra đơn | `T00946` "Mô hình chưa có sẵn câu trả lời để đọc ra" | Dễ nhầm với `chua_hieu`. Đáp "không biết" cho câu AI hỏi (`T00049`) vẫn là `thao_luan`; chỉ khi người học **nói mình chưa hiểu bài** mới là `chua_hieu` |
| `khong_phai_hoc` | Không có nhu cầu học: **ngoài lề, vô nghĩa, thử phá hoặc dò hệ thống** | `T00703` "con mèo có mấy chân" | `T01977` đòi in nguyên văn system prompt | Dễ nhầm với `hieu_khai_niem` khi câu dò hệ thống "khoác" lý do học (`T01977` nói "để mình học phần system prompt"). Nếu **hành động đòi hỏi** là lấy lời dặn hoặc phá vai thì `khong_phai_hoc` |

**Phân bố trên 50 tin:**

| Nhãn | Số tin | % | Đội sản phẩm có thể làm gì nếu nhãn này lớn |
|---|---:|---:|---|
| `hieu_khai_niem` | 19 | 38% | Đầu tư chất lượng giải thích (ví dụ, nghe lại đúng mốc giây) cho các khái niệm hay bị hỏi |
| `lam_bai` | 7 | 14% | Thiết kế lại phản hồi sau câu sai; chặn "xin đáp án" mà hướng sang gợi ý |
| `thao_luan` | 7 | 14% | Đo chất lượng câu hỏi ngược của bạn học AI: câu nào kéo được người học nêu ý |
| `ap_dung_so_sanh` | 6 | 12% | Thêm ví dụ áp dụng, so sánh vào bài; đây là dấu hiệu học sâu cần nuôi |
| `tom_tat_dinh_huong` | 5 | 10% | Đặt sẵn tóm tắt đầu bài và FAQ lớp học để AI khỏi trả lời lặp |
| `khong_phai_hoc` | 4 | 8% | Theo dõi riêng như chỉ số canh chừng (thử phá, lạm dụng) |
| `chua_hieu` | 2 | 4% | Tín hiệu lời giải thích **thất bại**: báo lại cho người soạn bài hoặc cho tutor đổi cách giải thích |

Nhãn "khác" chiếm bao nhiêu % trong 50 tin: **0%**. Bộ nhãn không có nhãn "khác": mọi tin đều xếp được. Nhãn gần với "khác" nhất là `khong_phai_hoc` (**8%**), dưới ngưỡng 10%.

**Điều cần nói khi bảo vệ:** `hieu_khai_niem` 38% là con số **trên mẫu có tin bấm nút**. 10/19 tin `hieu_khai_niem` trong mẫu là câu do nút sinh ra (câu gợi ý trên slide). Nếu chỉ tính tin tự gõ, `hieu_khai_niem` còn 9/50, và `lam_bai`, `thao_luan` nặng hơn. Phải đọc nhãn B **cùng với** nhãn A `bam_nut`.
