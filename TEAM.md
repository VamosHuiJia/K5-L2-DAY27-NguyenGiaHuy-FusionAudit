# Team · Day 27 · Kiểm định hợp nhất Camera–LiDAR

## 1. Thông tin nhóm

- Tên nhóm / mã dùng khi tạo task CVAT: `NguyenGiaHuy` (theo tên repo hiện tại).
- Lớp / Level: `K5 / L2`.
- Nhánh thực hiện dự kiến: **A**; hoàn thành phần bắt buộc trước, cân nhắc lên B ở phút 40 nếu đúng tiến độ và đủ khả năng sửa Python.
- Repo nhóm: [K5-L2-DAY27-NguyenGiaHuy-FusionAudit](https://github.com/VamosHuiJia/K5-L2-DAY27-NguyenGiaHuy-FusionAudit) — URL lấy từ Git remote `origin`; lead cần kiểm tra trạng thái public và quan hệ fork trước khi nộp.
- Lead: **Nguyễn Gia Huy**.
- Hướng dẫn chính thức của bài lab: [ngay-27/lab-27.md](ngay-27/lab-27.md).
- Trạng thái lúc phân công: chưa có `data/`, `ket-qua/` chỉ có `.gitkeep`; chưa có kết luận kiểm định. Đã bổ sung email của bốn thành viên theo thông tin lead cung cấp.

## 2. Thành viên và vai trò

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | --- | --- | --- | --- | --- |
| 1 | Nguyễn Gia Huy | 2A202603215 | 26ai.huyng@vinuni.edu.vn | P1 | Lead, Trưởng guideline: chốt ngưỡng, tích hợp Git, báo cáo nhóm và duyệt quyết định |
| 2 | Nguyễn Quốc Khánh | 2A202603238 | 26ai.khanhnq3@vinuni.edu.vn | P2 | Người chạy lệnh: môi trường, health/flags, checkpoint, thực thi hold-out đúng một lần |
| 3 | Mai Quang Khải | 2A202603204 | 26ai.khaimq@vinuni.edu.vn | P3 | Trưởng nhật ký kiêm Điều phối: quỹ lượt mở ảnh, lịch xác nhận cờ, precision và 5 slide |
| 4 | Đoàn Quang Minh | 2A202603228 | 26ai.minhdq6@vinuni.edu.vn | P4 | Trưởng QC: chữ ký lỗi, nguyên nhân gốc, QC 6, quyết định và đối chiếu bằng chứng |

Mỗi người đều phải đọc hiểu số liệu, tham gia xác nhận ít nhất một cờ thực tế và tự viết báo cáo cá nhân. Các vai trò ở trên xác định người giữ tệp và chịu trách nhiệm cuối cùng, không thay thế đóng góp cá nhân.

## 3. Phần việc cụ thể và tiêu chí bàn giao

### P1 · Nguyễn Gia Huy — Lead và Trưởng guideline

- Trước buổi: kiểm tra fork công khai, mời ba thành viên làm collaborator; thống nhất một phiên bản mã và cách chuyển các tệp kết quả bằng Git.
- T1: hoàn thiện thông tin nhóm, ghi nhận quan sát ba nhân chứng trên máy giữ sequence 01.
- T2: nhận đủ bốn bảng health; cùng nhóm xem phân bố rồi chốt `ket-qua/thresholds.yaml`. Giữ `calib_deg: 0.5`; sáu ngưỡng bắt buộc có `# lý do:` kèm căn cứ số liệu.
- T3: ghi lại lý do mọi lần thay ngưỡng trước khi khóa; cùng P4 kiểm tra giả thuyết calibration/đồng bộ. Tổng hợp vào bản `check_report.md` do P3 giữ.
- Phút 80: nhận xác nhận checkpoint từ P2, tích hợp đủ tệp T1–T3, commit và push nhánh cùng tag `lock-d27`. Nếu chọn B, mã luật mới cũng phải nằm trong commit được tag.
- T4: đối chiếu mã và ngưỡng trên máy P2 với commit đã khóa trước khi P2 chạy hold-out.
- T5: viết `report/team/group_report.md`; duyệt tính nhất quán giữa flags, audit, QC 6, quyết định và slide; tích hợp và push bản cuối trước phút 135.
- Bàn giao đạt khi: ngưỡng có căn cứ trên cả sequence 01–04, tag khóa đúng bản, báo cáo nhóm trỏ được tới bằng chứng và mọi hồ sơ cá nhân đã có.

### P2 · Nguyễn Quốc Khánh — Người chạy lệnh

- Trước buổi: hỗ trợ cả nhóm cài Python ≥ 3.10, phụ thuộc và CVAT local ≥ 2.84 theo đề; hướng dẫn tạo task 3D kèm cuboid. Mỗi người dùng tài khoản CVAT local riêng.
- T2: điều phối chạy health trên các máy được phân sequence; gom `track_health_01.csv` đến `track_health_04.csv` cho P1, không yêu cầu chuyển ảnh hoặc point cloud qua Git.
- T3: bảo đảm cả bốn máy chạy cùng ngưỡng; gom `flags_01.csv` đến `flags_04.csv`. Chỉ P2 cập nhật `checked=yes` và `correct=yes` hoặc `correct=no` sau khi có kết quả xác nhận.
- Nếu chạy lại sequence thực hành sau khi đổi ngưỡng: lưu đối chiếu bản cũ ở `local/`, đối chiếu lại các dòng cờ trước khi điền trạng thái; script xuất lại CSV có thể ghi đè các cột xác nhận.
- T4: là **người duy nhất chạy bộ kiểm tra trên sequence 05**, sau khi P1 xác nhận tag đã push; dùng mã và ngưỡng đã khóa, xuất `ket-qua/flags_holdout.csv`, chuyển lệnh và commit sử dụng cho P3 ghi vào `check_report.md`. Không chạy thử hold-out trên máy khác.
- Chạy các checkpoint theo mốc; bàn giao lỗi cấu trúc cho đúng người giữ tệp để sửa trước khi tích hợp.
- Bàn giao đạt khi: CSV đúng tên/cột, kết quả thực hành cùng một cấu hình, trạng thái cờ khớp nhật ký và hold-out có một lần chạy sau tag.

### P3 · Mai Quang Khải — Nhật ký và Điều phối

- Là **người duy nhất chỉnh sửa `ket-qua/audit_log.csv`**; ghi đúng người xem ở cột `reviewer` bằng P1–P4.
- T3: lập danh sách cờ cần xem theo từng luật trước khi mở ảnh. Điều phối đủ ít nhất ba cờ mỗi luật hoặc tất cả nếu luật có ít hơn ba cờ; luật không có cờ ghi rõ không có mẫu để tính precision.
- Trước mỗi lượt mới: kiểm tra tổng quỹ, số lượt của sequence và track; sau lượt xem ghi ngay `seq,frame,track_id,cam,reviewer,reason,finding`.
- Giữ `ket-qua/check_report.md`: tổng hợp số cờ báo/đã xem/đúng/sai, precision dạng `đúng/đã xem`, cả sequence không có cờ, lịch sử đổi ngưỡng và bảng xe đỗ/xe chạy do P4 cung cấp. Nếu có cờ `yaw_flip`, ghi thêm dòng riêng.
- T5: dựng năm slide, xuất `ket-qua/present.pdf`; chỉ dùng bảng, biểu đồ, sơ đồ, mỗi kết luận có số và nguồn tệp. Thu thập nội dung từ P1, P2, P4.
- Nhắc mốc phút 40, 75, 80, 95, 125 và 135; chốt trước phút 135 để không làm slide vào lúc trình bày.
- Bàn giao đạt khi: nhật ký đầy đủ, không vượt quỹ, precision khớp các dòng flags đã xác nhận và PDF có đủ năm nội dung bắt buộc.

### P4 · Đoàn Quang Minh — Trưởng QC

- T2: cùng P1 đọc các track bất thường; đề xuất căn cứ chọn ngưỡng và danh sách cặp xe đỗ/xe chạy đáng so sánh.
- T3: tổ chức so hai nhóm xe trên cùng camera và cùng đoạn frame; ghi độ lệch trung vị bằng px, camera, track và khoảng frame. Không kết luận nguyên nhân chỉ từ tên luật báo cờ.
- Phân loại nguyên nhân: calibration → `SNS`; đồng bộ → `SNS` hoặc `PRC`; ghost → `LBL` hoặc `MDL`; lỗi cuboid/ID thông thường → `LBL`.
- T5: giữ `ket-qua/qc6.csv` và `ket-qua/decision.md`; lập một dòng QC 6 cho từng cặp sequence × camera, tức 15 dòng khi bao phủ đủ năm sequence và ba camera.
- Quyết định theo phạm vi nhỏ nhất có bằng chứng: một camera từ frame xác định, một track hay một đoạn. Mọi Hold/Rework có điều kiện kiểm lại hoặc sửa rồi kiểm lại cụ thể.
- Phần chưa kiểm: ghi `sync_signature=chua_kiem`, chọn `Hold`, nêu điều kiện; không suy ra Release chỉ vì script không báo cờ.
- Bàn giao đạt khi: nhận định có số, nguyên nhân phù hợp chữ ký lỗi, QC 6 và quyết định thống nhất với flags/audit và chưa kiểm được ghi trung thực.

## 4. Chia máy CVAT và quyền chỉnh sửa tệp

| Sequence | Máy CVAT giữ sequence | Tệp do máy đó tạo ban đầu | Phối hợp |
| --- | --- | --- | --- |
| `sequence_01` | Máy Huy / P1 | `track_health_01.csv`, `flags_01.csv` | Nhóm làm T1 trên máy này; P2 gom CSV |
| `sequence_02` | Máy Khánh / P2 | `track_health_02.csv`, `flags_02.csv` | P2 gom CSV |
| `sequence_03` | Máy Khải / P3 | `track_health_03.csv`, `flags_03.csv` | P2 gom CSV |
| `sequence_04` | Máy Minh / P4 | `track_health_04.csv`, `flags_04.csv` | P2 gom CSV |
| `sequence_05` | Máy Khánh / P2, sau khóa | `flags_holdout.csv` | P2 chạy một lần; P3 giữ quỹ, P4 cùng xác nhận |

- Một sequence chỉ được dựng trên một máy CVAT được phân công; muốn xem sequence đó thì cùng xem trên máy giữ nó. Mỗi người vẫn chuẩn bị CVAT local của mình, không dùng server/tài khoản chung.
- Dùng Git để trao đổi mã và tệp số liệu được phép nộp; không dùng Git để chuyển dữ liệu cảm biến hoặc zip CVAT.
- Sau khi P2 nhận bàn giao CSV, chủ máy không sửa tiếp bản flags riêng. Bản tổng hợp flags chỉ P2 chỉnh; audit và check report chỉ P3 chỉnh; thresholds chỉ P1 chỉnh; QC 6 và decision chỉ P4 chỉnh.
- P1 tích hợp theo từng mốc. Mỗi người đồng bộ bản mới trước chặng tiếp theo, đặc biệt trước khi chạy flags và hold-out.

## 5. Ngân sách mở ảnh và lịch xác nhận

- Giới hạn của đề: **30 lượt cả nhóm**, **tối đa 10 lượt/sequence**, **tối đa 3 lượt/track trong sequence đó**.
- Dự trù ban đầu của nhóm: 24 lượt cho sequence 01–04 và giữ 6 lượt cho sequence 05. Không chia cứng sáu lượt mỗi sequence; P3 điều chuyển theo số cờ, vẫn giữ các giới hạn của đề.
- Lượt mới là một bộ sequence/frame/camera mới, có track cụ thể làm đối tượng kiểm và được ghi một dòng audit. Cùng ảnh đã mở thì xem lại không tính thêm; đổi frame hoặc camera là lượt mới.
- Nếu một ảnh đã mở đủ bằng chứng cho nhiều cờ, ghi rõ các cờ đó trong finding/check report; không đếm lại lượt mở cùng ảnh.
- Riêng quan sát làm quen **frame 0, sequence 01 của T1** không tính vào quỹ theo đề; ghi ở mục T1 bên dưới, không trừ quỹ 30.
- Chạy script và xem bảng số không tốn lượt. Không lướt ảnh ngoài danh sách đã được P3 kiểm quỹ.
- Khi sắp hết quỹ, ưu tiên bổ sung luật còn thiếu mẫu và kiểm các giả thuyết quan trọng. Không đủ bằng chứng thì ghi Hold thay vì mở vượt quỹ hoặc suy đoán.

## 6. Tiến độ và điều kiện chuyển chặng

Các phút tính từ lúc bắt đầu buổi lab, không phải giờ đồng hồ.

| Mốc | Người điều phối chính | Sản phẩm phải bàn giao | Điều kiện chuyển chặng |
| --- | --- | --- | --- |
| T1 · 0–15 phút | P1 + P2 | `TEAM.md` có ghi nhận T1 thực tế | Môi trường/task sẵn sàng; checkpoint `team` |
| T2 · 15–40 phút | P1, cả nhóm đọc số | Bốn bảng `track_health`, `thresholds.yaml` có lý do | Checkpoint `thresholds`; chốt nhánh A/B |
| T3 · 40–80 phút | P2 + P3; P4 xác nhận | Bốn bảng `flags`, `audit_log.csv`, `check_report.md` | Checkpoint `flags`; P1 commit/push và tag `lock-d27` ở phút 80 |
| T4 · 80–95 phút | P2; P1 giám sát | `flags_holdout.csv` | Chạy một lần sau tag bằng cấu hình đã khóa; checkpoint `holdout` |
| T5 · 95–135 phút | P4 làm QC, P3 làm slide, P1 tổng hợp | `qc6.csv`, `decision.md`, `present.pdf`, báo cáo nhóm và bốn báo cáo cá nhân | Checkpoint `submit`; commit/push bản cuối |
| T6 · 135–180 phút | Cả nhóm | Trình bày 6 phút, chất vấn 3 phút | Mỗi kết luận truy được về số liệu; mỗi người tự nộp LMS |

Phụ thuộc: health đủ bốn sequence → ngưỡng thống nhất → flags → xác nhận và nhật ký → khóa mã/ngưỡng → hold-out → QC/quyết định → báo cáo/slide. P3 có thể dựng khung slide sớm; chỉ điền số đã có bằng chứng.

## 7. Ghi nhận T1 · Ba nhân chứng, frame 0, sequence 01

**Đã quan sát task 92, job 167, frame 0.** Point cloud có điểm nằm trong các cuboid; ở cả `cam01`, `cam03` và `cam05`, đường viền hình chiếu cuboid chồng lên các hộp 2D màu tương ứng, không thấy độ dời rõ ở frame này. Ảnh gói thực hành là hình mô phỏng nền trời/đường với hộp màu, không phải ảnh xe chân thực; vì vậy đối chiếu hình chiếu với hộp 2D và điểm LiDAR, không nhận dạng xe bằng chi tiết ảnh.

- Xe đỗ đại diện: track `1`; vị trí nhãn chỉ dịch chuyển khoảng `0,03 m` từ frame 0 đến 19.
- Xe chạy đại diện: track `7`; vị trí nhãn dịch chuyển khoảng `24,82 m` từ frame 0 đến 19.
- `cam01`: viền hình chiếu chồng lên hộp 2D; không thấy lệch rõ ở frame 0.
- `cam03`: viền hình chiếu chồng lên hộp 2D; không thấy lệch rõ ở frame 0.
- `cam05`: viền hình chiếu chồng lên hộp 2D; không thấy lệch rõ ở frame 0.
- Kết luận T1: ba nhân chứng **khớp ở frame 0 trong quan sát ban đầu**; cần dùng số liệu T2/T3 và các frame sau để kết luận cho cả sequence.
- Người ghi nhận: P1; task tạo từ dữ liệu `sequence_01`.

## 8. Báo cáo cá nhân và trình bày

Mỗi thành viên tự tạo từ mẫu [report/team/MSSV_HoTen.md](report/team/MSSV_HoTen.md), hoàn thành trước phút 135:

- Huy: `report/team/2A202603215_NguyenGiaHuy.md`.
- Khánh: `report/team/2A202603238_NguyenQuocKhanh.md`.
- Khải: `report/team/2A202603204_MaiQuangKhai.md`.
- Minh: `report/team/2A202603228_DoanQuangMinh.md`.

Mỗi báo cáo có phần việc thực tế, một ngưỡng đề xuất và căn cứ, một cờ đã xem, một lần đổi ý theo số liệu, bằng chứng trong tệp nhóm và câu trả lời riêng cho đủ ba câu Exit ticket. Không chép kết luận chưa tự kiểm chứng.

Phân nội dung năm slide; P3 dựng PDF chung:

1. Ngưỡng và lý do — P1 trình bày, khoảng 60 giây.
2. Một cờ đúng, một cờ sai, precision có mẫu số — P3, khoảng 60 giây. Nếu mẫu chưa có cờ sai thì nêu đúng kết quả và giới hạn mẫu, không tự tạo ví dụ như kết quả thật.
3. Calibration hay đồng bộ, số px xe đỗ/xe chạy — P4, khoảng 90 giây.
4. Sequence 05 và giới hạn kết luận — P2, khoảng 60 giây.
5. Quyết định và điều kiện bàn giao — P1, khoảng 90 giây.

Tổng khoảng 6 phút; cả nhóm chuẩn bị chất vấn 3 phút. Hết dữ liệu kiểm chứng thì trả lời rõ “chưa kiểm”.

## 9. Nhánh mở rộng và điểm cộng — chỉ làm khi đủ tiến độ

- Mặc định A: dùng sáu luật có sẵn, chỉnh ngưỡng, không sửa logic bộ kiểm tra. Theo rubric, A làm trọn thường đạt khoảng 85–90 điểm, không phải cam kết điểm.
- Nếu lên B ở phút 40: P2 tích hợp hai luật mới theo `rule_template()`; P1 phụ trách ý tưởng phát hiện đáy cuboid lơ lửng, P4 phụ trách ý tưởng cuboid trùng/chồng bất thường. Ngưỡng phải có căn cứ và luật phải được xác nhận trên sequence 01–04, có precision riêng. P4 lập bảng xe đỗ/xe chạy theo camera; P2 + P4 sửa thử một lỗi LBL trên bản thử riêng trong CVAT và kiểm lại theo hướng dẫn HTML. Mã/luật dùng cho hold-out phải khóa trước khi chạy sequence 05.
- Không mặc định chọn C trong kế hoạch này. C có thêm yêu cầu luật tự viết, CUSUM, hồi quy và recall; đối chiếu [đề HTML](docs/lab-day27.html) trước khi đổi nhánh.
- Phần cộng tối đa 10 điểm chỉ xét khi bài chính đúng mốc. P2 làm một tính năng nhỏ, P3 giữ `ket-qua/cvat_features.md`, P4 kiểm số trước/sau; cần ít nhất ba thẻ đề xuất, một thẻ chạy được bằng tối đa năm dòng lệnh và demo tối đa hai phút. Không sửa kết quả hold-out bằng tính năng bổ sung.

## 10. Checklist lead trước khi nộp

- [ ] Đã kiểm tra repo là fork public đúng tên và ba thành viên có quyền cộng tác.
- [ ] Đã bổ sung email và ghi nhận T1 thực tế; tên/MSSV của bốn người chính xác.
- [ ] Ngưỡng có lý do, giữ `calib_deg: 0.5`; phần đổi ngưỡng được ghi lại.
- [ ] Cờ xác nhận đủ mẫu theo luật, precision có tử/mẫu, audit đủ reason/finding và không vượt quỹ.
- [ ] Tag `lock-d27` đã push trước lần chạy duy nhất trên sequence 05; mã và ngưỡng đúng commit khóa.
- [ ] QC 6 phủ các cặp camera × sequence; Hold/Rework có điều kiện, phần chưa kiểm ghi rõ.
- [ ] Đủ năm slide, báo cáo nhóm, bốn báo cáo cá nhân và ba câu Exit ticket mỗi người.
- [ ] `python -m labkit --checkpoint submit` trả về 0; nhóm tự kiểm nội dung vì labkit chỉ kiểm cấu trúc.
- [ ] Không đưa dữ liệu cảm biến, zip, ảnh chụp CVAT, dữ liệu/nhãn VinFast, mật khẩu hoặc `.env` lên repo; không mở/tìm đáp án coach.
- [ ] Nếu dùng AI trong thực hành: theo sự cho phép của coach, chỉ trên mã/số liệu, không đưa ảnh vào và ghi cách kiểm chứng gợi ý.
- [ ] Đã push bản cuối và mở thử URL repo bằng cửa sổ ẩn danh.
- [ ] Mỗi thành viên đã tự nộp cùng URL fork trên LMS. Ca sáng: trước 23:59 GMT+7 cùng ngày; ca chiều/tối: trước 11:59 GMT+7 hôm sau, trừ khi coach công bố mốc khác.
