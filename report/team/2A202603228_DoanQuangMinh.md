# Báo cáo cá nhân — Đoàn Quang Minh - 2A202603228

## 1. Thông tin thành viên

- Họ tên: Đoàn Quang Minh
- MSSV: 2A202603228
- Email: 26ai.minhdq6@vinuni.edu.vn
- Bí danh & vai trò trong nhóm: P4, Trưởng QC

## 2. Phần việc phụ trách và đóng góp cụ thể

Mình giữ seq04. Việc chính là so xe đỗ với xe chạy xem lệch do calib hay do đồng bộ, rồi điền QC 6 và quyết định.

- Ngưỡng đã đề xuất và con số làm căn cứ: mình xem lại `size_cv: 0.05` và thấy giữ được. 40/41 track có size_cv từ 0,021 trở xuống, riêng seq01 track 3 tới 0,111.
- Một cờ đã xem trên CVAT: seq04, frame 0, track 5, cam01. Cờ `size_plausible` đúng, hộp dài 9,5 m mà điểm LiDAR chỉ chiếm khoảng 4,8 m.
- Một lần đổi ý khi thấy số liệu mới: ở seq04 cam03 frame 10, mình nhìn thấy track 2 và 8 bị lệch. Đo lại thì mép ngoài lệch nhiều nhất 2,5 px, còn xa mức 9 px. Có lẽ mình đã nhìn vào cạnh trong của khung 3D, nên đổi từ Hold sang Release.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: nhìn xe đỗ. seq01 cam03 (frame 8–19) xe đỗ lệch 18,7 px, xe chạy 20,5 px, lệch cả đám nên là calib. seq03 cam05 (frame 0–9) xe đỗ chỉ 1,9 px mà xe chạy 12,5 px nên là đồng bộ.

## 3. Bằng chứng

- `ket-qua/qc6.csv` (15 dòng) và `ket-qua/decision.md` do mình phụ trách.
- `ket-qua/flags_04.csv`: 2 cờ của seq04 (track 5 và track 90).
- `ket-qua/audit_log.csv`: dòng seq04, frame 0, track 5, cam01, P4.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi đồng bộ thời gian giữa ảnh và LiDAR, vì nếu sai calib thì xe đỗ cũng lệch theo. Mã `SNS` (hoặc `PRC`).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để seq05 thật sự là bài kiểm tra mới. Xem kết quả xong mới chỉnh ngưỡng thì mình đang chỉnh theo đáp án, con số không còn ý nghĩa.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Có thể hai xe bị đổi ID cho nhau, hoặc hộp bị đặt sai chỗ ở một frame. Mở ảnh đúng frame bị nhảy: hộp nằm trên xe khác là đổi ID, hộp nằm chỗ trống hoặc trật khỏi xe là đặt sai.
