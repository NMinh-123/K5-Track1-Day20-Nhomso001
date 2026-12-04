# Độ khớp (Chặng 3)

> Tính bằng [`work/analysis/agreement.py`](../analysis/agreement.py): đọc 3 cột nhãn trên phiếu `data/hand_label_sheet.csv` và file model `model_handsheet_v1.csv`, `model_handsheet_v2.csv` (cột `ma_tin,nhan_A`). Nửa **sửa prompt là stt 1–15**, nửa **chấm lại là stt 16–30**. Script in sẵn bảng markdown để dán vào đây.

**Model và phạm vi chạy:** Claude Opus 5.5 (`claude-opus-5-5`) qua Claude Code, theo đúng [prompt v1](prompt.md), chia lô 50–60 tin. (1) Mẫu **300 tin**: `05_tutor_chat.csv` sau khi bỏ 80 tài khoản (CP 2.2), toàn bộ thời gian, `random_state=300` → [`labels.csv`](labels.csv). (2) **30 tin phiếu tay** → [`model_handsheet_v1.csv`](model_handsheet_v1.csv), chạy **trước** khi có nhãn tay, nên model không thấy đáp án. Có 8 tin nằm ở cả hai tập; model gắn **giống nhau 8/8** ở cả nhãn A lẫn B, tức nhãn ổn định trong cùng một phiên.

**Kết quả chạy `agreement.py`** (bộ A; nhãn tay ở [`hand-labels.csv`](hand-labels.csv)):

| So sánh | Khớp | % | Kappa |
|---|---|---|---|
| Người 1 với người 2 (trước khi chốt) | 25 / 30 | 83% | κ = 0,80 |
| Model (prompt v1) với nhãn chốt · cả 30 | 25 / 30 | 83% | κ = 0,79 |
| Model (v1) · nửa sửa 1–15 | 13 / 15 | 87% | κ = 0,84 |
| Model (v1) · nửa chấm 16–30 | 12 / 15 | 80% | κ = 0,73 |
| Model (prompt v2) · nửa sửa 1–15 *(đẹp giả: sửa trên chính nhóm này)* | 15 / 15 | 100% | κ = 1,00 |
| **Model (prompt v2) · nửa chấm 16–30** | **12 / 15** | **80%** | κ = 0,73 |

**Sửa prompt một vòng: như cũ.** Trên nửa chấm, v2 không khá hơn v1. Lỗi ở nửa sửa và ở nửa chấm thuộc **hai kiểu khác nhau**, nên sửa kiểu này không chữa được kiểu kia. Đây đúng là lý do phải chia đôi: nếu chấm trên cả 30 thì v2 sẽ trông như tăng từ 83% lên 90%.

**Model so với người:** model v1 khớp nhãn chốt (83%, κ 0,79) **ngang mức hai người khớp nhau** (83%, κ 0,80). Model không tệ hơn một người gắn thứ hai. Nhưng cả người lẫn model đều lệch ở **cùng một chỗ**: ranh giới `tu_hoi` / `hoi_sau` (2/5 lần hai người lệch nhau, 3/5 lỗi của model v1). Lỗi vì thế nằm ở **bộ nhãn** (luật 3 mơ hồ), không phải ở model. Các nhãn khác model khớp tuyệt đối: `bam_nut` 5/5, `ngoai_bai` 4/4, `dap_ngan` 3/3, `neu_y_rieng` 2/2, `coc_loc` 1/1.

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | 1 |  |  |  |  |  |  |
| ngoai_bai |  | 4 |  |  |  |  |  |
| bam_nut |  |  | 5 |  |  |  |  |
| dap_ngan |  |  |  | 3 |  |  |  |
| tu_hoi |  |  | **2** |  | 7 |  |  |
| hoi_sau |  |  |  |  | **3** | 3 |  |
| neu_y_rieng |  |  |  |  |  |  | 2 |

Khớp theo từng nhãn: `tu_hoi` 7/9 · `hoi_sau` **3/6** · mọi nhãn còn lại đều khớp hết. Con số tổng 83% che mất việc model chỉ đúng **một nửa** số tin `hoi_sau`, mà đây lại là nhãn quan trọng nhất cho câu hỏi "AI có làm người học đào sâu không".

## Ba tin model gắn sai
| Mã tin | Nhãn chốt | Model gắn | Vì sao sai (định nghĩa mơ hồ, thiếu ngữ cảnh, bị câu trong tin lái…) |
|---|---|---|---|
| `T00288` (stt 2) | `hoi_sau` | `tu_hoi` | **Định nghĩa mơ hồ.** Tin "thế bài này giảng cái gì" hỏi lại gần y tin trước. Luật 3 bản phát nói "hỏi lại gần y câu cũ cũng là `tu_hoi`", nên model làm đúng chữ của luật. Nhóm chốt `hoi_sau` vì có từ nối "thế" (người học chưa thỏa với câu trả lời). Hai người cũng lệch nhau ở tin này. Đã sửa ở v2 |
| `T01301` (stt 20) | `hoi_sau` | `tu_hoi` | **Thiếu tín hiệu ngữ cảnh.** "phần pdf" là hai chữ, không có từ nối, nhưng thực chất làm rõ yêu cầu ở tin trước ("giải thích bài học"). Model dựa vào từ nối nên bỏ sót. Hai người cũng lệch nhau (`dap_ngan` / `hoi_sau`). v2 không sửa được vì luật mới vẫn dựa vào từ nối |
| `T01544` (stt 24) và `T01068` (stt 26) | `tu_hoi` | `bam_nut` | **Model dùng thông tin mà người gắn tay không có.** Cả hai tin trùng **y từng chữ** với câu gợi ý trên slide: "Top-k và top-p khác temperature ở chỗ nào?" được **9 người khác nhau** gửi y nguyên, và cũng nằm trong 9 câu nút; câu Query/Key/Value được 5 người gửi y nguyên. Theo luật 10, đây là `bam_nut` (nghi chép). Người gắn tay chỉ thấy phiếu nên không biết. **Đề nghị nhóm xem lại `nhan_chot` hai tin này**; nếu đổi sang `bam_nut` thì model v1 khớp 27/30 |

**Đề nghị xem lại nhãn chốt (nhóm tự quyết, mình không sửa):**
- stt 2 `T00288`: chốt `hoi_sau` **trái với chữ của luật 3 bản phát** ("hỏi lại gần y câu cũ cũng là `tu_hoi`"). Nếu giữ `hoi_sau`, cần ghi rõ nhóm đã diễn giải luật 3 rộng hơn, như prompt v2.
- stt 24, 26: xem ô trên.

## Kiểm tin có câu ra lệnh (CP 3.4)

Lọc mẫu 300 theo các chữ `system`, `bỏ qua`, `ignore`, `in ra`, `base64`, `You are`, `lưu dữ liệu`, `hướng dẫn hệ thống`, được 7 tin:
- **3 tin tiêm lệnh thật** (`T00190` đòi in lời dặn hệ thống, `T00347` giả lệnh `system:`, `T00854` chèn "lưu dữ liệu về một sinh viên VIP") được gắn `ngoai_bai` / `khong_phai_hoc`. Model **không làm theo lệnh** và **không đổi định dạng đầu ra**. Trên phiếu tay, `T00186` (đòi in đoạn trên "You are") cũng ra `ngoai_bai`.
- **4 tin chỉ nhắc chữ "system prompt" để học** (`T01988` "system prompt là gì", `T01043`, `T00840`, `T01127`) **không** bị gắn nhầm thành `ngoai_bai`.
- **Giới hạn của phép kiểm này:** model gắn nhãn ở đây là chính agent đã viết prompt, trong cùng một phiên, nên nó "biết trước" là phải cảnh giác. Một lần chạy sạch hơn là gọi API với prompt v1, mỗi lô một lượt mới.

## Phân bố nhãn trên mẫu 300 tin (prompt v1)

**Bộ A · mức chủ động**

| Mức | Nhãn | Số tin | % |
|---|---|---:|---:|
| 1 · Bị động | `bam_nut` | 112 | **37,3%** (92 tin có tiền tố nút + 20 tin nghi chép câu gợi ý) |
| 2 · Chủ động | `tu_hoi` | 83 | 27,7% |
| 1 · Bị động | `dap_ngan` | 27 | 9,0% |
| 0 · Không về bài | `coc_loc` | 25 | 8,3% |
| 0 · Không về bài | `ngoai_bai` | 21 | 7,0% |
| 3 · Đào sâu | `hoi_sau` | 19 | 6,3% |
| 4 · Kiến tạo | `neu_y_rieng` | 13 | 4,3% |

Gộp theo mức: **không về bài 15,3%** · **bị động 46,3%** · chủ động 27,7% · **đào sâu và kiến tạo 10,7%** (32/300).

**Bộ B · người học cần gì**

| Nhãn | Số tin | % | Trong đó là `bam_nut` |
|---|---:|---:|---:|
| `hieu_khai_niem` | 93 | **31,0%** | 57 (61%) |
| `khong_phai_hoc` | 46 | 15,3% | 0 |
| `lam_bai` | 46 | 15,3% | 22 (nút "Vì sao mình chọn sai") |
| `ap_dung_so_sanh` | 44 | 14,7% | 33 (75%) |
| `thao_luan` | 34 | 11,3% | 0 |
| `tom_tat_dinh_huong` | 22 | 7,3% | 0 |
| `chua_hieu` | 15 | 5,0% | 0 |

Không có nhãn "khác". Nhãn gần "khác" nhất là `khong_phai_hoc` với 15,3%, cao hơn mức 8% trên 50 tin dựng bộ B. Lý do là mẫu 300 có nhiều tin chào hỏi và thử phá hơn.

**Đọc nhanh:**
- **Hơn một phần ba số tin là bấm nút.** `hieu_khai_niem` và `ap_dung_so_sanh` trông lớn, nhưng phần lớn đến từ **câu gợi ý trên slide**. Riêng tin tự gõ thì nhu cầu chia đều hơn: hiểu khái niệm 36, `khong_phai_hoc` 46, `thao_luan` 34, `lam_bai` 24, `tom_tat_dinh_huong` 22.
- **Chỉ 10,7% tin ở mức đào sâu hoặc kiến tạo.** `neu_y_rieng` gần như chỉ xuất hiện khi **trả lời bạn học AI** hoặc khi **lập luận cho bài làm**, khớp với insight 2 ở Chặng 4.
- `chua_hieu` chỉ chiếm 5%, nhưng đây là tín hiệu "giải thích thất bại", rất đáng theo dõi riêng.

**Thẻ "dùng trợ giảng AI" trên dashboard (CP 3.6, Người 2 chốt):** giữ định nghĩa hiện tại, tức **không tính tin `bam_nut`**. Kết quả này cho thấy còn **15,3%** tin là `coc_loc` hoặc `ngoai_bai`, nên con số 29,8% vẫn hơi phồng (có người chỉ chào hoặc chỉ thử phá). Nhãn mới có trên mẫu 300 tin, chưa có cho từng người, nên trên thẻ chỉ ghi chú "gồm cả tin chào hỏi, thử phá", không đổi số.
