# Xưởng tính năng CVAT · Nhóm NguyenGiaHuy

Nhánh chính: A. Bonus làm sau `lock-d27`, độc lập với bộ kiểm tra đã khóa. Yêu cầu đối chiếu: [đề nâng cao, dòng 31–36](../ngay-27/nang-cao-cvat.md#ba-bước) và [mẫu](../templates/cvat_features.md).

## Nhật ký chỗ đau khi dùng CVAT

Nhóm dùng lỗi nhãn kèm số liệu làm căn cứ đề xuất. Chưa đo số click hoặc thời gian thao tác CVAT; các khoảng frame dưới đây là phạm vi cần kiểm, không phải số lượt nhóm đã mở.

| # | Đang làm gì | Số đo đã có | Mong CVAT làm gì | Bản trả phí có chưa? |
| --- | --- | --- | --- | --- |
| 1 | Tìm vấn đề ngoài sáu luật mặc định | Seq02: 0 cờ nhưng tracks 7/9 chồng lấn ở 18/20 frame (0–17) | Báo cặp cuboid chồng lấn, gom đoạn và gợi ý frame cần xem trước | Không rõ; chưa kiểm chứng khả năng này ở bản trả phí |
| 2 | Kiểm kích thước vật cứng theo thời gian | Seq01 track 3 đổi kích thước 25% ở frame 10–19 | So với kích thước chuẩn và đưa danh sách frame cần sửa | Không rõ |
| 3 | Phân biệt calibration với đồng bộ | Seq01 cam03: xe đỗ/chạy 18.7/20.5 px; seq03 cam05: 1.9/12.5 px | Tự tách xe đỗ/chạy, hiển thị số đo cạnh kết luận gợi ý | Không rõ |

## Thẻ 1 · Kiểm chồng lấn và xếp hàng frame cần duyệt

| Mục | Nội dung |
| --- | --- |
| Nguồn | Lỗi hình học được nhóm ghi trong `check_report.md` và `decision.md`; chỗ đau số 1 |
| Lỗi thật hoặc chỗ đau hôm nay | Seq02, tracks 7/9, frame 0–17, tỷ lệ giao/box nhỏ hơn 1.0–71.3%; `flags_02.csv` có 0 cờ. Camera không áp dụng cho phép đo BEV |
| Họ lỗi | Vật lý / chồng lấn cuboid, cần xác minh nguyên nhân |
| Người gán nhãn đang khổ ở đâu | Không có cờ chồng lấn trong bộ luật nhóm đang dùng, phải tự tìm cặp track và đoạn frame |
| Hành vi mong muốn trong CVAT | Khi hai cuboid chồng lấn kéo dài, CVAT gom thành một mục trong hàng đợi, hiển thị tỷ lệ theo frame và gợi ý frame cực đại để người duyệt bắt đầu kiểm |
| CVAT hiện có | Theo đề, CVAT hiển thị cuboid và hình chiếu camera. Sáu luật trong script thực hành chưa kiểm giao footprint của hai track |
| Còn thiếu | Hàng đợi cặp track theo mức chồng lấn và đoạn frame trên quy trình nhóm đang dùng; chưa kết luận mọi phiên bản CVAT đều thiếu |
| Tier | ⭐⭐, ghép hai ý tưởng “Kiểm tra vật lý” và “Bộ định tuyến lượt mở ảnh” |

## Thẻ 2 · Giữ kích thước chuẩn của vật cứng

| Mục | Nội dung |
| --- | --- |
| Nguồn | `flags_01.csv`, `check_report.md`; chỗ đau số 2 |
| Lỗi thật hoặc chỗ đau hôm nay | Seq01, track 3, frame 10–19, size drift 25%; kiểm trên cam01 |
| Họ lỗi | Size drift (`LBL`) |
| Người gán nhãn đang khổ ở đâu | Một track kéo dài nhiều frame nhưng không dễ biết kích thước thay đổi từ lúc nào |
| Hành vi mong muốn trong CVAT | Khi kích thước lệch khỏi trung vị đoạn tham chiếu, CVAT tô rõ frame đầu sai và đề xuất L/W/H chuẩn để người gán nhãn duyệt trước khi áp dụng |
| CVAT hiện có | Có cuboid và thao tác chỉnh kích thước; script thực hành báo `size_drift` |
| Còn thiếu | Đề xuất kích thước tham chiếu cùng danh sách frame cần duyệt trong quy trình hiện tại |
| Tier | ⭐; mới đề xuất, chưa triển khai |

## Thẻ 3 · Đèn camera kèm chẩn đoán xe đỗ/xe chạy

| Mục | Nội dung |
| --- | --- |
| Nguồn | `check_report.md`; chỗ đau số 3 |
| Lỗi thật hoặc chỗ đau hôm nay | Seq01 cam03 f8–19: xe đỗ/chạy lệch 18.7/20.5 px; seq03 cam05 f0–9: 1.9/12.5 px |
| Họ lỗi | Calibration / đồng bộ (`SNS` hoặc `PRC`) |
| Người gán nhãn đang khổ ở đâu | Hình chiếu lệch ở cả hai kiểu lỗi nên nhìn một xe đang chạy chưa đủ kết luận |
| Hành vi mong muốn trong CVAT | Khi camera lệch, CVAT hiển thị lưới frame × camera và median residual hai nhóm xe, gợi ý calibration, đồng bộ hoặc chưa rõ |
| CVAT hiện có | Có hình chiếu cuboid; bộ kiểm tra thực hành xuất `calib_step` và `moving_only` |
| Còn thiếu | Kết hợp diễn biến theo frame với hai nhóm xe trong một bảng chẩn đoán trực tiếp của nhóm |
| Tier | ⭐⭐, ghép “Đèn tín hiệu camera” và “Bác sĩ xe đỗ / xe chạy”; chưa triển khai |

## Tính năng đã làm thật: thẻ số 1

Mã: [`tinh-nang/overlap_review.py`](tinh-nang/overlap_review.py). Python ≥ 3.10, chỉ dùng thư viện chuẩn, không cài thêm gói. Đầu vào là `labels.json` của bốn sequence thực hành và `flags_01..04.csv` đã có; không cần mật khẩu hoặc kết nối CVAT.

**Xem ngay:** mở [`tinh-nang/overlap_report.html`](tinh-nang/overlap_report.html) trong trình duyệt. Trang đã nhúng số liệu tổng hợp nên mở trực tiếp sau khi clone, không cần Python, dữ liệu gốc hoặc server. Ba CSV nằm cùng thư mục để tải từ trang hoặc mở riêng trong Excel.

**Chạy lại (3 dòng PowerShell, từ gốc repo; cần dữ liệu thực hành):**

```powershell
python ket-qua/tinh-nang/overlap_review.py --self-check
python ket-qua/tinh-nang/overlap_review.py
Start-Process .\ket-qua\tinh-nang\overlap_report.html
```

**Đầu ra trong `ket-qua/tinh-nang/`:**

- [`overlap_report.html`](tinh-nang/overlap_report.html): trang demo độc lập, chọn sequence rồi chọn nút frame để xem biểu đồ và frame gợi ý.
- [`overlap_summary.csv`](tinh-nang/overlap_summary.csv): 4 dòng tổng hợp, mỗi sequence một dòng, kèm ngưỡng đã dùng.
- [`overlap_candidates.csv`](tinh-nang/overlap_candidates.csv): 3 đoạn ứng viên và thứ tự ưu tiên.
- [`overlap_frames.csv`](tinh-nang/overlap_frames.csv): 42 dòng phần trăm chồng lấn tương ứng với biểu đồ.

HTML và CSV chỉ chứa số liệu tổng hợp, track ID và chỉ số frame, không chứa ảnh, tọa độ cuboid, nhãn gốc hoặc point cloud. Tỷ lệ trong CSV có đơn vị phần trăm (ví dụ `71.3217` nghĩa là `71.3217%`); mỗi đoạn vẫn mang trạng thái chưa xác nhận trực quan. Các tệp này được đưa cùng mã bonus để xem trực tiếp; dữ liệu gói trong `data/` không đưa vào repo.

**Cách tính và ngưỡng bonus:**

- Tính giao hai footprint chữ nhật có xoay yaw, dùng cắt polygon lồi. Tỷ lệ = diện tích giao / diện tích footprint nhỏ hơn, **không phải IoU**.
- Chỉ xét cặp `Car` khác track trong cùng frame. Gắn ứng viên nếu tỷ lệ ≥ 10% trong ít nhất 3 frame liên tiếp. Đây là ngưỡng sàng lọc bonus, chưa tối ưu bằng ground truth.
- Gom các frame liên tiếp theo cặp track. Xếp hàng theo tỷ lệ cực đại giảm dần, rồi độ dài đoạn giảm dần. Chọn frame cực đại đầu tiên của mỗi đoạn để bắt đầu kiểm.
- Có thể đổi tham số `--min-overlap` / `--min-frames` khi thử trên thực hành. Các tham số này không đọc hay ghi `thresholds.yaml` và không đổi cấu hình hold-out.

**Số đo trước / sau:**

Trước là CSV do bộ luật cũ của chính nhóm tạo: tổng 8 cờ nhưng không có luật chồng lấn. Sau là đầu ra chạy tính năng trên cùng sequence 01–04. Cột cặp-frame chỉ đếm frame thuộc các đoạn vượt cả hai ngưỡng.

| Sequence | Trước: tổng cờ / cờ chồng lấn | Sau: cặp-frame qua ngưỡng | Sau: đoạn / frame gợi ý | Track, đoạn, giá trị cực đại |
| --- | --- | ---: | --- | --- |
| 01 | 2 / 0 | 7 | 1 / 1 | 8/10, f13–19, 54.0% ở f19 |
| 02 | 0 / 0 | 15 | 1 / 1 | 7/9, f0–14, 71.3% ở f0 |
| 03 | 4 / 0 | 0 | 0 / 0 | Không có ứng viên chồng lấn qua ngưỡng |
| 04 | 2 / 0 | 20 | 1 / 1 | 8/10, f0–19, 97.7% ở f8 |
| Tổng | 8 / 0 | 42 | 3 / 3 | 80 frame đầu vào, 3,680 phép so cặp-frame |

Phát hiện mới ở mức hình học: từ **0 cờ chồng lấn trong bộ cũ thành 3 đoạn ứng viên**. Router gom **42 cặp-frame qua ngưỡng thành 3 frame gợi ý ban đầu**, mỗi frame đại diện một đoạn. Đây là số điểm bắt đầu kiểm do công cụ đề xuất, **chưa phải số lượt camera hay thời gian thực tế tiết kiệm**. Người duyệt vẫn phải xác minh phạm vi trước khi xác nhận cờ. Chưa tính precision vì chưa mở ảnh xác nhận riêng ba ứng viên bonus; không dùng `3/3` làm precision.

Kiểm tra tất cả giao dương trước khi lọc: seq01 tracks 8/10 có 9 frame f11–19, 3.9–54.0%; seq02 tracks 7/9 có 18 frame f0–17, 1.0–71.3%; seq04 tracks 8/10 có 20 frame f0–19, 44.3–97.7%. Phạm vi hẹp hơn trong hàng đợi là do ngưỡng ≥ 10%, không mâu thuẫn với ghi nhận 1–71% trong báo cáo chính.

**Giới hạn đã biết:**

- Đang đo footprint BEV, chưa kiểm độ cao, mặt đường, cầu vượt hoặc hình học mesh xe. Hai vật ở khác cao độ vẫn có thể chồng lấn khi nhìn từ trên xuống.
- Phép đo không tự phân biệt lỗi nhãn, dữ liệu mô phỏng, vật thể thực sự chạm nhau hoặc box rộng quá mức. Cần người duyệt và Coach xác minh trước khi sửa dữ liệu.
- Ngưỡng 10% / 3 frame có thể bỏ qua chồng lấn nhỏ hoặc ngắn. Seq03 không có ứng viên không đồng nghĩa sạch mọi họ lỗi.
- Chọn một frame cực đại chỉ hỗ trợ bắt đầu kiểm, không chứng minh đúng cả đoạn. Chưa đo thời gian thao tác, precision hay số lượt ảnh thực tế tiết kiệm.
- Chưa tích hợp panel vào CVAT hoặc sửa tự động. Chỉ đọc bốn sequence thực hành; không sửa `flags_holdout.csv`, nhãn, nhật ký hay ngưỡng khóa.

**Dùng AI?** Có: Codex hỗ trợ mã và tài liệu trên số liệu. Đã kiểm 12/12 so sánh hình học có đáp án giải tích (trùng, tách, tiếp xúc, giao nửa, chứa trong, xoay 45° và tính đối xứng); đối chiếu thêm 3,680/3,680 phép giao trên dữ liệu thực hành với công thức giao chữ nhật trục thẳng độc lập (yaw dữ liệu là 0 hoặc ±π). Không đưa ảnh camera cho AI trong phần bonus. Việc dùng AI trong buổi lab vẫn theo sự cho phép của Coach như đề quy định.

**Tốn lượt mở ảnh?** Không phát sinh lượt camera trong phần triển khai này; chỉ xem số và biểu đồ. Khi nhóm mở CVAT để xác nhận ứng viên, phải ghi lượt thật vào `audit_log.csv` và tuân thủ quỹ còn lại.

## Kịch bản demo tối đa 2 phút · Slide 6

| Giây | Nội dung và thao tác |
| --- | --- |
| 0–20 | Nêu seq02: bộ cũ 0 cờ, tracks 7/9 có chồng lấn 1.0–71.3% ở f0–17. Cho thấy giới hạn của bộ sáu luật |
| 20–45 | Chạy lệnh số 2, mở HTML bằng lệnh số 3, chỉ bảng trước/sau |
| 45–80 | Chọn seq02, bấm “Frame 0”, đọc biểu đồ đoạn f0–14 và cực đại 71.3%; chuyển “Tất cả” để thấy seq04 đứng đầu hàng đợi |
| 80–105 | Nêu 0 cờ chồng lấn cũ thành 3 đoạn ứng viên; 42 cặp-frame thành 3 điểm bắt đầu kiểm. Phân biệt số gợi ý với lượt ảnh thực tế |
| 105–120 | Nêu giới hạn BEV và nhu cầu xác minh với LiDAR/camera; đề xuất CVAT có hàng đợi kiểm tại đúng frame |

Đã bổ sung nội dung này vào trang 6 của `ket-qua/present.pdf` theo dòng 36 của đề nâng cao. Nhóm cần tự diễn tập và demo trực tiếp; tài liệu này không ghi nhận rằng nhóm đã trình diễn hoặc đã được Coach chấm điểm bonus.
