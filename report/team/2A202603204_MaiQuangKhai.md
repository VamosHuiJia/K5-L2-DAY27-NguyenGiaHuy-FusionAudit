# Báo cáo cá nhân — Mai Quang Khải - 2A202603204

## 1. Thông tin thành viên

- Họ tên: Mai Quang Khải
- MSSV: 2A202603204
- Email: 26ai.khaimq@vinuni.edu.vn
- Bí danh & vai trò trong nhóm: P3 — Trưởng nhật ký kiêm Điều phối (`audit_log.csv`, `check_report.md`, `present.pdf`, giữ quỹ 30 lượt mở ảnh, điều phối `sequence_03`)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Đề xuất giữ `moving_px: 6.0` và `yaw_jump_deg: 120` dựa trên phân bố `track_health_01..04.csv` — trên `sequence_03` (`cam05`), chênh lệch trung vị moving–static đạt `6.1 px` trong khi 11 cặp camera × sequence còn lại tối đa `1.4 px`; ngoài ra `track_health_03.csv` ghi nhận `track 2` có `max_yaw_jump_deg = 180.0` (40/41 track còn lại bằng `0°`).
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): `sequence_03 / frame 0 & 5 / track 1 & track 10 / cam05` (cờ `moving_only`, f0–9, `moving-static 9.7 px`) — **Đúng**. Xe đỗ `track 1` (`0.54 m/s`) nhích nhẹ giữa các frame nhưng cuboid vẫn khớp thân xe trên `cam05` (trung vị nhóm đỗ `1.9 px`); xe chạy `track 10` (`12.88 m/s`) cuboid ôm sát cụm điểm LiDAR nhưng trên `cam05` bị tụt lại phía sau thân xe (trung vị nhóm chạy `12.5 px`, riêng `track 10` `79.8 px`), xác nhận lệch đồng bộ thời gian. Ngoài ra đã xem và xác nhận `track 2` (f6–9, `yaw_flip` quay 180° từ frame 5→6) và `track 4 & 6` (f11–12, `implied_speed = 84 m/s` do hoán đổi ID).
- Một lần đổi ý khi thấy số liệu mới: Ban đầu thấy `track 10` trong `track_health_03.csv` có `median_residual_px = 6.6` (và lệch lớn trên `cam05`) nên dễ nghi `cam05` bị lệch calibration; nhưng khi đối chiếu xe đỗ `track 1` (`1.9 px` cả nhóm đỗ) với xe chạy (`12.5 px` cả nhóm chạy) trong cùng đoạn frame `0–9`, tôi chuyển sang kết luận đây là **lệch đồng bộ thời gian** chứ không phải lệch góc gắn camera.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: So sánh độ lệch hình chiếu (px) giữa **xe đỗ** và **xe chạy** trên cùng camera và cùng khoảng frame: nếu cả hai nhóm lệch tương đương (như `sequence_01 cam03` f8–19: đỗ `18.7 px`, chạy `20.5 px`; `sequence_05 cam01` f12–19: đỗ `12.49 px`, chạy `11.92 px`) thì là **calibration (`SNS`)**; nếu xe đỗ khớp (`1.9 px`) còn xe chạy lệch mạnh theo tốc độ (`12.5 px`) thì là **đồng bộ thời gian (`SNS`/`PRC`)**.

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`):
  - `ket-qua/flags_03.csv`: Chạy `fusion_checks_l2.py` trên `sequence_03` (4/4 cờ: `moving_only`, `yaw_flip`, 2× `implied_speed`).
  - `ket-qua/audit_log.csv`: Phụ trách ghi toàn bộ 13/30 lượt mở ảnh của nhóm (5 lượt `sequence_03` của P3, 2 lượt `sequence_01` của P1, 2 lượt `sequence_04` của P4/P2, 4 lượt `sequence_05` của P2).
  - `ket-qua/check_report.md`: Tổng hợp bảng precision dạng `đúng/đã xem` (8/8 trên `sequence_01..04`, 3/3 trên `sequence_05`), ghi nhận `sequence_02` sạch (0 cờ), bảng so sánh xe đỗ/xe chạy và ghi nhận chạy hold-out sau `lock-d27`.
  - `ket-qua/present.pdf`: Điều phối nội dung 5 slide và phụ trách trình bày Slide 2.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi nhiều khả năng ở **đồng bộ thời gian giữa camera và LiDAR** (timestamp/trigger lệch nhau khiến xe đang chạy di chuyển thêm một đoạn giữa lúc quét LiDAR và chụp ảnh, trong khi xe đỗ đứng yên nên vẫn khớp). Mã nguyên nhân: **`SNS`** (cảm biến/đồng bộ) hoặc **`PRC`** (quy trình xử lý/ghép timestamp).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để giữ `sequence_05` là tập kiểm tra mù (**hold-out**), tránh tinh chỉnh ngưỡng theo kết quả tập kiểm tra (**data leakage / overfitting**) làm sai lệch đánh giá tổng quát. Khóa tại tag `lock-d27` giúp chứng minh bộ ngưỡng rút ra từ `sequence_01–04` hoạt động khách quan trên dữ liệu mới.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân có thể là (1) **hoán đổi ID (`ID swap`)** giữa hai xe gần nhau qua 2 frame liên tiếp, hoặc (2) **hộp cuboid đặt sai vị trí đột ngột (`bad box`)** ở một frame. Dùng **1 lượt mở ảnh CVAT** ngay tại frame chuyển tiếp (`frame_from`–`frame_to`) trên camera thấy rõ xe đó: nếu `track_id` của hai xe đổi chỗ cho nhau thì là **ID swap**; nếu chỉ một hộp nhảy lệch khỏi thân xe/cụm điểm LiDAR thì là **bad box**.
