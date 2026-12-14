# Báo cáo cá nhân — Nguyễn Gia Huy - 2A202603215

## 1. Thông tin thành viên

- Họ tên: Nguyễn Gia Huy
- MSSV: `2A202603215`
- Email: `26ai.huyng@vinuni.edu.vn`
- Bí danh & vai trò trong nhóm: `P1` — Lead và Trưởng guideline, phụ trách chốt ngưỡng, tích hợp Git và tổng hợp quyết định.

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: giữ `moving_px: 6.0`. Ở `sequence_03/cam05`, chênh lệch trung vị giữa nhóm xe chạy và xe đỗ là `9.7 px`; trung vị lớn nhất trong 11 đối chiếu còn lại là `1.4 px`. Ngưỡng này tách được trường hợp lệch theo chuyển động mà vẫn cách xa các đối chiếu bình thường.
- Một cờ đã xem trên CVAT: `sequence_01`, frame `8`, track `2`, `cam03`, luật `calib_step`. Cờ đúng (`checked=yes, correct=yes`): đoạn frame 8–19 có lệch khoảng `1.10°`; xe đỗ và xe chạy đều lệch gần tương đương, trung vị lần lượt `18.7 px` và `20.5 px`, phù hợp lỗi calibration.
- Một lần đổi ý khi thấy số liệu mới: ban đầu `sequence_02` có 0 cờ và các chỉ số health không cho thấy lệch chiếu rõ, nên tôi xem đây là sequence sạch theo các luật hiện có. Sau khi nhóm đối chiếu nhãn, `track 7` và `track 9` chồng nhau từ 1–71% ở frame 0–17. Tôi cập nhật kết luận sang Hold vì bộ sáu luật chưa kiểm tra chồng lấn cuboid.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: so sánh xe đỗ với xe chạy trên cùng camera và cùng đoạn frame. Nếu cả hai nhóm lệch gần nhau, như `sequence_01/cam03` (`18.7` và `20.5 px`), nghiêng về calibration. Nếu xe đỗ khớp nhưng xe chạy lệch, như `sequence_03/cam05` (`1.9` và `12.5 px`), nghiêng về đồng bộ thời gian.

## 3. Bằng chứng

- `TEAM.md`: ghi nhận quan sát T1 trên task 92, job 167, frame 0 của `sequence_01` và phân công vai trò P1.
- `ket-qua/thresholds.yaml`: ngưỡng nhóm và căn cứ số liệu, gồm `moving_px: 6.0`.
- `ket-qua/flags_01.csv` và `ket-qua/audit_log.csv`: xác nhận cờ calibration tại `sequence_01/cam03`, frame 8–19; audit ghi reviewer P1.
- `ket-qua/check_report.md` và `ket-qua/decision.md`: số đo calibration/đồng bộ và kết luận Hold cho vùng chồng lấn của `sequence_02`.
- Tag `lock-d27` trỏ tới commit `0c9f86d`; P2 chạy hold-out sau tag theo `ket-qua/check_report.md`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Khả năng cao là lệch đồng bộ thời gian giữa camera và LiDAR. Xe đỗ gần như không đổi vị trí theo thời gian, còn xe chạy dịch chuyển trong khoảng lệch timestamp nên hình chiếu bị trượt. Mã nguyên nhân phù hợp là `SNS`; nếu lỗi phát sinh từ quy trình ghép timestamp thì có thể ghi `PRC`.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: `sequence_05` là hold-out để đánh giá bộ ngưỡng đã chọn từ `sequence_01..04`. Nếu sửa ngưỡng sau khi xem kết quả hold-out, ta đã dùng tập kiểm tra để tinh chỉnh và kết quả không còn là đánh giá độc lập. Tag `lock-d27` cố định commit dùng cho lần chạy đó.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Có thể hai track bị tráo ID giữa hai frame, hoặc một cuboid bị đặt sai vị trí ở một frame. Mở một lượt tại đúng cặp frame chuyển tiếp trên camera thấy được xe và vị trí cuboid; đối chiếu hai xe cùng điểm LiDAR. Nếu ID đổi qua lại giữa hai xe đang hiện diện thì là tráo ID; nếu một cuboid nhảy khỏi xe tương ứng thì là lỗi box.
