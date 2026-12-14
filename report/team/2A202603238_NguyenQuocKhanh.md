# Báo cáo cá nhân — NguyenQuocKhanh-2A202603238

## 1. Thông tin thành viên

- Họ tên: Nguyễn Quốc Khánh
- MSSV: `2A202603238`
- Email: `26ai.khanhnq3@vinuni.edu.vn`
- Bí danh & vai trò trong nhóm: `P2` — Người chạy lệnh (cài đặt môi trường và CVAT local `>= v2.84`, đóng gói/nạp task CVAT `sequence_02` và `sequence_05`, chạy bộ kiểm tra và cập nhật `checked`/`correct` cho `flags_01..04.csv` + `flags_holdout.csv`, kiểm các checkpoint `labkit`)

## 2. Phần việc phụ trách và đóng góp cụ thể

- **Phần việc thực tế đã thực hiện:**
  - Cài đặt thư viện Python từ `requirements.txt`, nâng cấp CVAT local từ `v2.83.0` lên `v2.85.0` bằng `scripts/upgrade_cvat.sh` để bật chiếu cuboid 3D lên ảnh camera, chạy `check_setup.py --data data --cvat-url http://localhost:8080`.
  - Đóng gói và đẩy task 3D lên CVAT local cho `sequence_02` (`D27-NGUYENGIAHUY-seq02`, Task ID `54`, 10 Track) và `sequence_05` (`D27-NGUYENGIAHUY-seq05`, Task ID `55`, 10 Track).
  - Tổng hợp các file `ket-qua/flags_01.csv` đến `ket-qua/flags_04.csv` theo `ket-qua/thresholds.yaml`, cập nhật trạng thái `checked=yes, correct=yes` cho cả 8/8 cờ trên tập thực hành sau khi nhóm xác nhận trên CVAT.
  - Sau khi lead `P1` gắn và đẩy tag `lock-d27` tại commit `0c9f86d`, chạy `scripts/fusion_checks_l2.py` **đúng một lần duy nhất** trên `sequence_05` tạo `ket-qua/flags_holdout.csv` (3 cờ), phối hợp mở CVAT xác nhận xe đỗ/xe chạy và tráo ID để cập nhật `checked=yes, correct=yes` cho 3/3 cờ.
- **Ngưỡng đã đề xuất và con số làm căn cứ:**
  - `no_support_frames: 3` (cùng `min_points: 10`): toàn bộ 600 track-frame ở `sequence_01..03` đều có từ 336 điểm LiDAR trở lên (mọi frame đều đạt `>= 10` điểm); riêng `sequence_04` `track 90` có một đoạn liên tục 8 frame (`4–11`) có `0` điểm LiDAR bên trong cuboid trên mặt đường, nên ngưỡng `3` frame liên tiếp tách sạch box ma kéo dài mà không bắt nhầm nhiễu che khuất thoáng qua.
  - `v_max_car_ms: 50`: tốc độ trung vị cao nhất trong 41 track của `sequence_01..04` là `13.36 m/s`, nên ngưỡng `50 m/s` đủ thoáng cho xe chạy nhanh bình thường nhưng bắt gọn các bước nhảy tức thời do tráo ID (`84 m/s` ở `sequence_03` `track 4` & `track 6`).
- **Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao):**
  - `sequence_04` / frame `4` / `track 90` / `cam01` (luật `no_support`, giá trị `< 10 pts`): **đúng (`checked=yes, correct=yes`)**, vì khi mở CVAT trên máy `P4` ở frame `4–11` không thấy cụm điểm LiDAR nào hỗ trợ bên trong cuboid `track 90` trên mặt đường (đo thực tế `0` điểm), là box ma thuộc lỗi `LBL`/`MDL`.
  - Ngoài ra ở `sequence_05` (Task `55`), đã trực tiếp kiểm chứng trên CVAT: đối chiếu xe đỗ `track 5` (`0.55 m/s`, độ lệch trung vị `12.49 px` ở f`12–19` trên `cam01`) với xe chạy `track 7` (`7.90 m/s`, trung vị `11.92 px` ở f`12–19` trên `cam01`) và xác nhận `track 3` với `track 8` tráo ID cho nhau tại frame `14–15`.
- **Một lần đổi ý khi thấy số liệu mới:**
  - Khi mới chạy xong bộ kiểm tra và thấy `ket-qua/flags_02.csv` ra `0` cờ, ban đầu tôi băn khoăn ngưỡng của nhóm có đang bị đặt quá lỏng làm bỏ sót lỗi ở `sequence_02` hay không. Tuy nhiên sau khi kiểm tra lại `ket-qua/track_health_02.csv` và bảng độ lệch theo camera của `sequence_02` (`10/10` track có `size_cv=0.0` và `max_yaw_jump_deg=0.0`, `min_points=336`, độ lệch trung vị xe đỗ `1.60–2.07 px` và xe chạy `2.31–3.06 px` trên cả 3 camera), số liệu chứng minh `sequence_02` thực sự sạch nên tôi giữ nguyên bộ ngưỡng thay vì siết ngưỡng cảm tính (tránh phát sinh cờ giả trên tập sạch và hold-out).
- **Dấu hiệu tin nhất để phân biệt calibration và đồng bộ:**
  - So sánh trực tiếp **xe đỗ và xe chạy trên cùng một camera và cùng đoạn frame**:
    - **Lệch calibration (`SNS`)**: cả xe đỗ lẫn xe chạy đều lệch **gần như nhau** và thường bắt đầu dạng **bước nhảy từ một frame** rồi giữ nguyên (ví dụ `sequence_01` `cam03` f`8–19`: nhóm đỗ lệch `18.7 px`, nhóm chạy lệch `20.5 px`; `sequence_05` `cam01` f`12–19`: xe đỗ `track 5` lệch `12.49 px`, xe chạy `track 7` lệch `11.92 px`).
    - **Lệch đồng bộ (`SNS`/`PRC`)**: xe đỗ vẫn khớp thân xe, chỉ **xe chạy bị lệch** theo hướng chuyển động và tăng theo vận tốc (ví dụ `sequence_03` `cam05` f`0–9`: nhóm xe đỗ chỉ lệch `1.9 px`, trong khi nhóm xe chạy lệch trung vị `12.5 px`).

## 3. Bằng chứng

- `ket-qua/flags_01.csv`, `ket-qua/flags_02.csv`, `ket-qua/flags_03.csv`, `ket-qua/flags_04.csv`: khởi tạo và cập nhật `checked=yes, correct=yes` cho 8/8 cờ trên `sequence_01..04` (`fe00afb` / PR #2, `c7f60dc` / PR #3).
- `ket-qua/flags_holdout.csv`: kết quả chạy duy nhất trên `sequence_05` sau tag `lock-d27` (`0c9f86d`), cập nhật `checked=yes, correct=yes` cho 3/3 cờ (`5d7aea0` / PR #4).
- `ket-qua/audit_log.csv` (dòng 10–14): các lượt mở ảnh của `P2` tại `sequence_04` (frame `4`, `track 90`, `cam01`) và `sequence_05` (frame `12`, `14`, `15`, các `track 5, 7, 3, 8` trên `cam01`).
- Đã chạy kiểm chứng các checkpoint `python -m labkit --checkpoint thresholds`, `flags` và `holdout` đều trả về mã thoát `0`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi nhiều khả năng là **lệch đồng bộ thời gian** giữa camera và LiDAR/nhãn cuboid: xe đỗ đứng yên nên chênh lệch thời điểm $\Delta t$ không làm hộp chiếu lệch khỏi thân xe, trong khi xe chạy đã di chuyển thêm một đoạn trong khoảng $\Delta t$ nên hộp chiếu bị trượt theo hướng chuyển động. Mã nguyên nhân gốc là **`SNS`** (lỗi timestamp/đồng bộ cảm biến) hoặc **`PRC`** (quy trình xử lý/đồng bộ dữ liệu).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Vì `sequence_05` là tập kiểm định độc lập (hold-out) dùng để kiểm chứng khách quan bộ ngưỡng và luật đã chọn trên `sequence_01..04`. Nếu nhìn kết quả `sequence_05` rồi mới sửa ngưỡng sẽ gây **rò rỉ dữ liệu / quá khớp (overfitting)** vào tập hold-out, làm mất giá trị đánh giá tổng quát của lần kiểm định. Việc khóa bằng tag Git `lock-d27` đảm bảo ngưỡng và mã dùng cho `sequence_05` không bị chỉnh sửa sau khi xem kết quả.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân có thể gồm: (1) **hoán đổi ID (`ID swap`, mã `LBL`)** làm cùng một `track_id` nhảy từ xe này sang xe khác giữa hai frame liên tiếp; hoặc (2) **lỗi đặt cuboid sai vị trí / box ma (`LBL`/`MDL`)** tại một frame (hoặc **nối nhầm track qua khoảng mất dữ liệu**, mã `PRC`). Một lượt mở ảnh để phân biệt: mở **đúng frame chuyển tiếp trên camera thấy được cả hai vị trí** — nếu thấy cả hai xe thật đang cùng tồn tại ở hai vị trí và bị đổi `track_id` cho nhau (tương tự `track 3` và `track 8` ở `sequence_05` f`14–15`) thì là **ID swap (`LBL`)**; còn nếu vị trí mới không có xe thật tương ứng hoặc cuboid nằm lệch/trống điểm LiDAR thì là **lỗi đặt box sai / box ma (`LBL`/`MDL`)**.
