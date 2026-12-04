# Phiếu kiểm tay 10 cặp người × video (CP 2.4)

Chọn ngẫu nhiên 10 cặp từ 4930 cặp (đã lọc, cửa sổ 07/10–30/11, bỏ video thiếu độ dài), `pandas.sample(random_state=20)`.
Luật đang kiểm: **xem hết = phần video đã phát, gộp đoạn trùng, bỏ lần gửi khai phát nhiều hơn 2 lần thời gian thực trôi qua (+10s), ≥ 90% độ dài**. Dòng có ⚠ là lần gửi bị luật bỏ.
Cách kiểm tay: đọc từng dòng, tự vẽ các đoạn đã xem lên trục 0 → độ dài, rồi kết luận *trước khi* nhìn cột 'Luật nói'.

## 1. `HV8B8633` × `d01-r1-v03` · độ dài 195s

| Thời điểm | Sự kiện | Chi tiết |
|---|---|---|
| 23/11 23:32:24 | video_opened | mở từ giây 0 |
| 23/11 23:32:57 | video_segments_flushed | đoạn: 0-27.7 · lý do: hidden · tốc độ 1 |
| 23/11 23:40:18 | video_segments_flushed | đoạn: 27.7-124.2 · lý do: pause · tốc độ 1 |
| 23/11 23:41:11 | video_segments_flushed | đoạn: 124.2-195.1 · lý do: ended · tốc độ 1 |
| 23/11 23:41:11 | video_ended |  |

- Luật nói: phủ sạch **100%** (chưa bỏ bất thường 100%, cộng thẳng 100%), video_ended: có → **XEM HẾT**
- Kiểm tay kết luận: ……  · Khớp luật: ……

## 2. `HVBE2A01` × `d03-r2-v01` · độ dài 229s

| Thời điểm | Sự kiện | Chi tiết |
|---|---|---|
| 11/11 18:19:50 | video_opened | mở từ giây 0 |
| 11/11 18:20:40 | video_opened | mở từ giây 0 |

- Luật nói: phủ sạch **0%** (chưa bỏ bất thường 0%, cộng thẳng 0%), video_ended: không → **chưa hết**
- Kiểm tay kết luận: ……  · Khớp luật: ……

## 3. `HV29842F` × `d08-r1-v03` · độ dài 220s

| Thời điểm | Sự kiện | Chi tiết |
|---|---|---|
| 28/11 09:43:21 | video_opened | mở từ giây 0 |
| 28/11 09:45:04 | video_seeked | tua 91.9 → 70.5 |
| 28/11 09:46:47 | video_segments_flushed | đoạn: 0-91.9;70.5-154.4 · lý do: pause · tốc độ 1 |
| 28/11 09:47:10 | video_segments_flushed | đoạn: 154.4-178.4 · lý do: hidden · tốc độ 1 |
| 28/11 09:47:48 | video_segments_flushed | đoạn: 178.4-205.8 · lý do: pause · tốc độ 1 |
| 28/11 09:48:36 | video_seeked | tua 205.8 → 0 |
| 28/11 09:48:51 | video_seeked | tua 205.8 → 191.8 |
| 28/11 09:49:09 | video_segments_flushed | đoạn: 0-205.8;191.8-205.8 · lý do: unmount · tốc độ 1 ⚠ bị bỏ |

- Luật nói: phủ sạch **93%** (chưa bỏ bất thường 93%, cộng thẳng 203%), video_ended: không → **XEM HẾT**
- Kiểm tay kết luận: ……  · Khớp luật: ……

## 4. `HVE3FF21` × `d14-r1-v01` · độ dài 268s

| Thời điểm | Sự kiện | Chi tiết |
|---|---|---|
| 28/11 12:46:22 | video_opened | mở từ giây 0 |
| 28/11 12:46:33 | video_segments_flushed | đoạn: (trống) · lý do: hidden · tốc độ 1 |
| 28/11 12:47:30 | video_segments_flushed | đoạn: (trống) · lý do: hidden · tốc độ 1 |
| 28/11 12:50:02 | video_segments_flushed | đoạn: (trống) · lý do: hidden · tốc độ 1 |
| 28/11 12:53:30 | video_opened | mở từ giây 0 |
| 28/11 12:53:31 | video_segments_flushed | đoạn: (trống) · lý do: hidden · tốc độ 1 |
| 28/11 13:45:44 | video_opened | mở từ giây 0 |
| 28/11 13:45:45 | video_segments_flushed | đoạn: (trống) · lý do: hidden · tốc độ 1 |

- Luật nói: phủ sạch **0%** (chưa bỏ bất thường 0%, cộng thẳng 0%), video_ended: không → **chưa hết**
- Kiểm tay kết luận: ……  · Khớp luật: ……

## 5. `HV576963` × `d03-r2-v02` · độ dài 182s

| Thời điểm | Sự kiện | Chi tiết |
|---|---|---|
| 11/11 11:21:50 | video_opened | mở từ giây 0 |
| 11/11 11:21:54 | video_segments_flushed | đoạn: (trống) · lý do: hidden · tốc độ 1 |
| 11/11 11:21:55 | video_opened | mở từ giây 0 |
| 11/11 11:22:11 | video_segments_flushed | đoạn: 0-5.6 · lý do: unmount · tốc độ 1 |

- Luật nói: phủ sạch **3%** (chưa bỏ bất thường 3%, cộng thẳng 3%), video_ended: không → **chưa hết**
- Kiểm tay kết luận: ……  · Khớp luật: ……

## 6. `HVFA5331` × `d14-r1-v06` · độ dài 252s

| Thời điểm | Sự kiện | Chi tiết |
|---|---|---|
| 26/11 10:57:21 | video_opened | mở từ giây 0 |
| 26/11 11:00:47 | video_segments_flushed | đoạn: 0-196.5 · lý do: pause · tốc độ 1 |
| 26/11 11:01:01 | video_segments_flushed | đoạn: 196.5-252.4 · lý do: ended · tốc độ 1 ⚠ bị bỏ |
| 26/11 11:01:01 | video_ended |  |

- Luật nói: phủ sạch **78%** (chưa bỏ bất thường 100%, cộng thẳng 100%), video_ended: có → **chưa hết**
- Kiểm tay kết luận: ……  · Khớp luật: ……

## 7. `HVC710AE` × `d04-r3-v06` · độ dài 232s

| Thời điểm | Sự kiện | Chi tiết |
|---|---|---|
| 09/11 23:09:14 | video_opened | mở từ giây 0 |
| 09/11 23:09:59 | video_segments_flushed | đoạn: 0-31 · lý do: hidden · tốc độ 1 |
| 09/11 23:10:03 | video_segments_flushed | đoạn: 31-43.4 · lý do: hidden · tốc độ 1 |
| 09/11 23:11:12 | video_segments_flushed | đoạn: 43.4-100.6 · lý do: hidden · tốc độ 1 |
| 09/11 23:12:19 | video_segments_flushed | đoạn: 100.6-157.5 · lý do: pause · tốc độ 1 |
| 09/11 23:13:31 | video_segments_flushed | đoạn: (trống) · lý do: pause · tốc độ 1 |
| 09/11 23:13:55 | video_segments_flushed | đoạn: 157.5-232.4 · lý do: ended · tốc độ 1 ⚠ bị bỏ |
| 09/11 23:13:55 | video_ended |  |

- Luật nói: phủ sạch **68%** (chưa bỏ bất thường 100%, cộng thẳng 100%), video_ended: có → **chưa hết**
- Kiểm tay kết luận: ……  · Khớp luật: ……

## 8. `HVFA75C6` × `d13-r1-v01` · độ dài 292s

| Thời điểm | Sự kiện | Chi tiết |
|---|---|---|
| 25/11 06:19:59 | video_opened | mở từ giây 0 |
| 25/11 06:21:44 | video_segments_flushed | đoạn: 0-104.7 · lý do: hidden · tốc độ 1 |
| 25/11 06:23:24 | video_opened | mở từ giây 0 |
| 25/11 06:23:26 | video_segments_flushed | đoạn: (trống) · lý do: hidden · tốc độ 1 |
| 25/11 06:23:30 | video_segments_flushed | đoạn: (trống) · lý do: hidden · tốc độ 1 |

- Luật nói: phủ sạch **36%** (chưa bỏ bất thường 36%, cộng thẳng 36%), video_ended: không → **chưa hết**
- Kiểm tay kết luận: ……  · Khớp luật: ……

## 9. `HVAB72D7` × `d05-r2-v03` · độ dài 225s

| Thời điểm | Sự kiện | Chi tiết |
|---|---|---|
| 30/11 00:32:51 | video_opened | mở từ giây 0 |
| 30/11 00:33:52 | video_seeked | tua 88 → 59.6 |
| 30/11 00:34:27 | video_seeked | tua 109.3 → 59.6 |
| 30/11 00:35:47 | video_segments_flushed | đoạn: 0-88;59.6-109.3;59.6-171.9 · lý do: pause · tốc độ 1 |
| 30/11 00:36:17 | video_seeked | tua 184.7 → 144.3 |
| 30/11 00:36:18 | video_seeked | tua 144.3 → 144.3 |
| 30/11 00:36:50 | video_segments_flushed | đoạn: 171.9-184.7;144.3-184.7 · lý do: pause · tốc độ 1 |
| 30/11 00:37:20 | video_segments_flushed | đoạn: 184.7-225 · lý do: ended · tốc độ 1 |
| 30/11 00:37:20 | video_ended |  |

- Luật nói: phủ sạch **100%** (chưa bỏ bất thường 100%, cộng thẳng 153%), video_ended: có → **XEM HẾT**
- Kiểm tay kết luận: ……  · Khớp luật: ……

## 10. `HV96C2EC` × `d03-r2-v02` · độ dài 182s

| Thời điểm | Sự kiện | Chi tiết |
|---|---|---|
| 11/11 08:43:05 | video_opened | mở từ giây 0 |
| 11/11 08:44:10 | video_segments_flushed | đoạn: 0-51 · lý do: pause · tốc độ 1 |
| 11/11 08:45:01 | video_segments_flushed | đoạn: 51-67.7 · lý do: pause · tốc độ 1 |
| 11/11 08:45:22 | video_segments_flushed | đoạn: 67.7-80.7 · lý do: pause · tốc độ 1 |
| 11/11 08:46:19 | video_segments_flushed | đoạn: 80.7-124.3 · lý do: pause · tốc độ 1 |
| 11/11 08:47:08 | video_segments_flushed | đoạn: 124.3-134.5 · lý do: pause · tốc độ 1 |
| 11/11 08:47:45 | video_segments_flushed | đoạn: (trống) · lý do: hidden · tốc độ 1 |
| 11/11 09:06:42 | video_segments_flushed | đoạn: (trống) · lý do: hidden · tốc độ 1 |
| 11/11 09:28:53 | video_segments_flushed | đoạn: (trống) · lý do: hidden · tốc độ 1 |
| 11/11 09:29:38 | video_segments_flushed | đoạn: (trống) · lý do: hidden · tốc độ 1 |
| 11/11 09:31:23 | video_segments_flushed | đoạn: (trống) · lý do: hidden · tốc độ 1 |
| 11/11 11:40:03 | video_segments_flushed | đoạn: (trống) · lý do: hidden · tốc độ 1 |
| 11/11 11:40:26 | video_segments_flushed | đoạn: (trống) · lý do: hidden · tốc độ 1 |

- Luật nói: phủ sạch **74%** (chưa bỏ bất thường 74%, cộng thẳng 74%), video_ended: không → **chưa hết**
- Kiểm tay kết luận: ……  · Khớp luật: ……
