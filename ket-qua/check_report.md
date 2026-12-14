# Bảng đúng/sai của bộ kiểm tra · Day 27

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | sequence_01 | 1 | 1 | 1 | 0 | 1/1 | cam03 f8–19 (1.10 deg): xe đỗ (18.7 px) và xe chạy (20.5 px) lệch như nhau → lỗi calibration (SNS) |
| moving_only | sequence_03 | 1 | 1 | 1 | 0 | 1/1 | cam05 f0–9: xe đỗ track 1 khớp (trung vị nhóm đỗ 1.9 px), xe chạy track 10 cuboid tụt sau thân xe (trung vị nhóm chạy 12.5 px) → lệch đồng bộ |
| size_plausible | sequence_04 | 1 | 1 | 1 | 0 | 1/1 | track 5 f0–19 (l=9.50 m): chiều dài vượt ngưỡng lớp Car (3.0–6.0 m) |
| size_drift | sequence_01 | 1 | 1 | 1 | 0 | 1/1 | track 3 f10–19 (25% vs first frames): kích thước cuboid biến dạng từ frame 10–19 |
| yaw_flip | sequence_03 | 1 | 1 | 1 | 0 | 1/1 | track 2 f6–9: mũi tên hướng lật 180° từ frame 5→6 và giữ đến frame 9 |
| implied_speed | sequence_03 | 2 | 2 | 2 | 0 | 2/2 | track 4 & track 6 f11–12 (84 m/s): xác nhận hoán đổi ID |
| no_support | sequence_04 | 1 | 1 | 1 | 0 | 1/1 | track 90 f4–11 (< 10 pts): box ma không có cụm điểm LiDAR hỗ trợ |

Sequence không có cờ: `sequence_02` có 0 cờ. Bảng health của 10 track cho thấy `size_cv=0` ở 10/10, `max_yaw_jump_deg=0` ở 10/10, `median_residual_px` từ 1.4 đến 4.6 px, `l_mean` từ 4.21 đến 4.63 m và `speed_ms` cao nhất 13.06 m/s. Các số này không gợi ý ngưỡng quá lỏng hoặc bất thường bị bỏ sót trong các chỉ số health; chưa mở ảnh sequence này. Cả 8/8 cờ trên `sequence_01, 03, 04` đều đúng (precision tổng 8/8), không có tín hiệu giả; giữ nguyên ngưỡng trong `thresholds.yaml` để khóa `lock-d27`.

Phân biệt đồng bộ và calibration:
- **Lệch đồng bộ (`sequence_03`, `cam05`, frame 0–9)**: xe đỗ track 1 (và nhóm đỗ) lệch trung vị `1.9 px` (track 1 riêng `4.0 px`), xe chạy track 10 lệch `79.8 px` (trung vị nhóm chạy `12.5 px`) → chỉ xe chạy lệch, tăng theo tốc độ.
- **Lệch calibration (`sequence_01`, `cam03`, frame 8–19)**: xe đỗ track 2 lệch `16.2 px` (trung vị nhóm đỗ `18.7 px`), xe chạy track 7 lệch `21.7 px` (trung vị nhóm chạy `20.5 px`) → cả xe đỗ và xe chạy lệch gần như nhau (~19 px ≈ 1.1°).

Nhánh thực hiện: A; không tính recall mở rộng của nhánh C.
