# Báo cáo nhóm · Day 27

## 1. Thông tin nhóm

- Tên nhóm: `NguyenGiaHuy`
- Lớp / Level: `K5 / L2`
- Nhánh thực hiện: A
- Thành viên và phân công:
  - Nguyễn Gia Huy (`2A202603215`, P1): lead, chốt ngưỡng, tích hợp và tổng hợp báo cáo.
  - Nguyễn Quốc Khánh (`2A202603238`, P2): chạy health/flags, checkpoint và hold-out.
  - Mai Quang Khải (`2A202603204`, P3): nhật ký kiểm ảnh, precision và điều phối nội dung.
  - Đoàn Quang Minh (`2A202603228`, P4): QC 6, nguyên nhân gốc và quyết định bàn giao.

## 2. Tóm tắt ngưỡng và kết quả kiểm định

- Bộ ngưỡng được khóa tại tag `lock-d27`, commit `0c9f86d`; chi tiết và căn cứ nằm trong `ket-qua/thresholds.yaml`.
- Trên `sequence_01..04`, bộ luật phát hiện 8 cờ và nhóm xác nhận đúng cả 8 (`precision 8/8`). Nhóm không ghi nhận cờ sai trong mẫu đã xem. Đây là precision trên các cờ được kiểm tra, không phải recall.
- `sequence_02` không có cờ. Khi đối chiếu thêm nhãn, nhóm thấy `track 7` và `track 9` chồng nhau 1–71% trong frame 0–17; các luật hiện có không kiểm tra chồng lấn. Nhóm quyết định Hold và ghi điều kiện xác minh trong `ket-qua/decision.md`.
- Nhóm ghi 13 lượt mở ảnh trong `ket-qua/audit_log.csv`, còn trong giới hạn 30 lượt của đề.

## 3. Kết quả sequence kiểm tra (`sequence_05`)

P2 chạy bộ kiểm tra một lần sau tag `lock-d27`, dùng ngưỡng đã khóa. `ket-qua/flags_holdout.csv` có 3 cờ; nhóm xác nhận đúng cả 3 (`3/3`):

- `calib_step`, `cam01`, frame 12–19: `0.75°`. Xe đỗ lệch trung vị `12.49 px`, xe chạy `11.92 px`, phù hợp chữ ký calibration (`SNS`).
- `implied_speed`, tracks 3 và 8, frame 14–15: tốc độ suy ra lần lượt `95 m/s` và `91 m/s`; nhóm xác nhận hai ID bị tráo (`LBL`).
- `cam03` và `cam05` không có cờ trong CSV. Nhóm chỉ ghi nhận ảnh frame 10 khớp và giữ Hold cho đến khi sửa ID tracks 3/8, chạy lại kiểm tra theo quy trình bàn giao và xác minh đủ phạm vi.

## 4. Quyết định bàn giao và điều kiện

`ket-qua/qc6.csv` bao phủ 15 cặp sequence × camera: 9 Rework, 5 Hold và 1 Release. `ket-qua/decision.md` ghi quyết định ở phạm vi nhỏ nhất có bằng chứng:

- `sequence_01`: sửa calibration `cam03` ở frame 8–19; sửa kích thước track 3 ở frame 10–19.
- `sequence_02`: Hold tracks 7/9 ở frame 0–17 trên cả ba camera đến khi xác minh chồng lấn và bổ sung bước kiểm phù hợp.
- `sequence_03`: đồng bộ lại `cam05` ở frame 0–9; sửa yaw track 2 ở frame 6–9; sửa ID tracks 4/6 từ frame 12.
- `sequence_04`: sửa chiều dài track 5 và xóa box ma track 90; `cam03` được Release theo bằng chứng kiểm tra đã ghi.
- `sequence_05`: hiệu chỉnh `cam01` ở frame 12–19 và sửa ID tracks 3/8 ở frame 14–15. `cam03` và `cam05` vẫn Hold đến khi hoàn tất điều kiện sửa và kiểm lại.

## 5. Tổng hợp đóng góp và phần nâng cao

- P1 chốt ngưỡng, ghi nhận T1 trên `sequence_01`, rà soát kết luận calibration/đồng bộ và tích hợp mốc khóa.
- P2 chạy các bộ kiểm tra và checkpoint, xác nhận cờ thực hành và chạy hold-out một lần sau tag.
- P3 giữ `audit_log.csv` và `check_report.md`, tổng hợp precision và quỹ lượt kiểm ảnh.
- P4 lập `qc6.csv` và `decision.md`, gắn nguyên nhân gốc với điều kiện Rework/Hold/Release.
- Nhóm thực hiện nhánh A. Báo cáo cá nhân của từng thành viên là phần riêng trong `report/team/`.
- Bonus Xưởng tính năng CVAT: `ket-qua/cvat_features.md` có ba thẻ đề xuất và hướng dẫn chạy `ket-qua/tinh-nang/overlap_review.py`. Tính năng ghép kiểm giao footprint BEV với hàng đợi frame cần duyệt, chỉ đọc sequence 01–04.
- Bản demo mở trực tiếp: `ket-qua/tinh-nang/overlap_report.html`, kèm `overlap_summary.csv`, `overlap_candidates.csv` và `overlap_frames.csv`; chỉ chứa số liệu tổng hợp để người xem không cần giải nén dữ liệu thực hành.
- Kết quả bonus: bộ luật cũ có 0 cờ chồng lấn; công cụ tạo 3 đoạn ứng viên (seq01 tracks 8/10, seq02 tracks 7/9, seq04 tracks 8/10). Công cụ gom 42 cặp-frame qua ngưỡng thành 3 frame gợi ý ban đầu, chưa tính precision hoặc số lượt ảnh thực tế tiết kiệm. Slide 6 trong `ket-qua/present.pdf` phục vụ demo tối đa 2 phút.
