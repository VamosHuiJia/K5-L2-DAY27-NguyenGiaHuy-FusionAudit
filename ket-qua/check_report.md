# Bảng đúng/sai của bộ kiểm tra · Day 27

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | sequence_01 | 1 | | | | | Chờ P1 xác nhận |
| moving_only | sequence_03 | 1 | 1 | 1 | 0 | 1/1 | cam05 f0–9: xe đỗ track 1 khớp, xe chạy track 10 cuboid tụt sau thân xe (lệch đồng bộ) |
| size_plausible | sequence_04 | 1 | | | | | Chờ P4 xác nhận |
| size_drift | sequence_01 | 1 | | | | | Chờ P1 xác nhận |
| yaw_flip | sequence_03 | 1 | 1 | 1 | 0 | 1/1 | track 2 f6–9: mũi tên hướng lật 180° từ frame 5→6 và giữ đến frame 9 |
| implied_speed | sequence_03 | 2 | 2 | 2 | 0 | 2/2 | track 4 & track 6 f11–12 (84 m/s): xác nhận hoán đổi ID |
| no_support | sequence_04 | 1 | | | | | Chờ P4 xác nhận |

Sequence sạch (nếu có) và ngưỡng đã chỉnh vì nó: `sequence_02` có 0 cờ. (Chờ đối chiếu với P2/P1/P4 xem ngưỡng hiện tại có cần điều chỉnh trước `lock-d27` hay không.)

Phân biệt đồng bộ và calibration: xe đỗ track … lệch … px, xe chạy track … lệch … px trên cam … frame …–….

Nhánh C: recall = … / … (mẫu số = số lỗi nhóm đã xác nhận; đây là ước lượng).
