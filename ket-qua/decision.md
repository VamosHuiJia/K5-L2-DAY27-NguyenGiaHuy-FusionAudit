# Quyết định bàn giao · Day 27

| Sequence | Đơn vị (camera/track/đoạn) | Quyết định | Con số làm bằng chứng | Điều kiện |
| --- | --- | --- | --- | --- |
| sequence_01 | cam03, frame 8–19 | Rework (`SNS`) | 1,10°; xe đỗ 18,7 px, xe chạy 20,5 px | Calibrate lại cam03, `calib_step` không còn cờ |
| sequence_01 | track 3, frame 10–19 | Rework (`LBL`) | Kích thước đổi 25% so với các frame đầu | Sửa cuboid, `size_drift` không còn cờ |
| sequence_02 | track 7 và 9, frame 0–17 (cả 3 camera nhìn thấy) | Hold (`PRC`) | 6 luật báo 0 cờ, ảnh frame 10 khớp, nhưng cuboid chồng nhau 1–71% diện tích nhìn từ trên | Thêm luật kiểm chồng lấn, xác minh với coach là lỗi nhãn hay do dữ liệu mô phỏng, rồi mới Release |
| sequence_03 | cam05, frame 0–9 | Rework (`SNS`) | Xe đỗ 1,9 px, xe chạy 12,5 px | Đồng bộ lại timestamp, `moving_only` không còn cờ; kiểm thêm frame 10–19 (xe chạy còn 5,0 px, ngưỡng 6 px) |
| sequence_03 | track 2, frame 6–9 | Rework (`LBL`) | Hướng lật 180° | Sửa yaw, `yaw_flip` không còn cờ |
| sequence_03 | track 4 và 6, từ frame 12 | Rework (`LBL`) | Tốc độ suy ra 84 m/s giữa frame 11–12, hai ID hoán đổi | Đổi lại ID, `implied_speed` không còn cờ |
| sequence_04 | track 5, frame 0–19 | Rework (`LBL`) | Cuboid dài 9,50 m, cụm điểm khoảng 4,8 m, ngưỡng 3,0–6,0 m | Sửa chiều dài, `size_plausible` không còn cờ |
| sequence_04 | track 90, frame 4–11 | Rework (`LBL`) | 0 điểm LiDAR trên mặt đường trong cuboid (32–40 điểm mặt đường) | Xóa cuboid, `no_support` không còn cờ |
| sequence_04 | cam03 | Release | Lệch trung vị xe đỗ 1,8 px, xe chạy 2,9 px; frame 10 track 2 và 8: mép ngoài lệch tối đa 2,5 px, ảnh khớp (P4) | Không |
| sequence_05 | cam01, frame 12–19 | Rework (`SNS`) | 0,75°; xe đỗ track 5: 12,49 px (f0–11: 1,67 px), xe chạy track 7: 11,92 px (f0–11: 2,55 px) | Calibrate lại cam01, `calib_step` không còn cờ |
| sequence_05 | track 3 và 8, frame 14–15 | Rework (`LBL`) | Tốc độ suy ra 95 và 91 m/s, hai ID hoán đổi | Đổi lại ID, `implied_speed` không còn cờ |
| sequence_05 | cam03, cam05 | Hold (`LBL`) | 0 cờ; xe đỗ/xe chạy: cam03 2,29/2,62 px, cam05 2,18/2,09 px; ảnh frame 10 khớp (P2) | Sửa ID track 3/8, `implied_speed` không còn cờ thì Release |

Mã nguyên nhân: `LBL` (người gán nhãn; box ma chấp nhận cả `MDL`), `MDL` (mô hình tiền gán nhãn / box ma), `SNS` (cảm biến/calib; đồng bộ chấp nhận cả `PRC`), `PRC` (quy trình/xử lý dữ liệu; đồng bộ chấp nhận cả `SNS`).
Hold: ghi rõ cần kiểm gì thêm.

Cách tính trong `qc6.csv`:

- Lỗi cuboid/ID dùng chung cho mọi camera, nên camera nào có track lỗi trong khung thì dòng đó tính cờ và ghi Rework. Cột `flags_confirmed` vì vậy đếm trùng giữa các camera.
- `sync_signature=khong` ở cam05 của seq01 và seq04, cam03 của seq03 dựa trên số đo xe đỗ/xe chạy, chưa mở ảnh camera đó.
- Chồng lấn cuboid cũng có ở seq01 track 8/10 (frame 11–19, 4–54%) và seq04 track 8/10 (frame 0–19, 44–98%); 6 luật hiện tại không kiểm mục này.
