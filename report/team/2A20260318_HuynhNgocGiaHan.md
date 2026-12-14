# Báo cáo cá nhân — Huỳnh Ngọc Gia Hân - 2A20260318

## 1. Thông tin thành viên

- Họ tên: Huỳnh Ngọc Gia Hân
- MSSV: 2A20260318
- Email: huynh.han.ctc@gmail.com 
- Bí danh & vai trò trong nhóm: P2 · Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, giữ tên tệp); phụ trách phân tích `sequence_02`

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: hai ngưỡng cho 2 luật nhánh B mình viết. `points_drop_ratio: 0.3`: trên seq 01–04, tỉ lệ số điểm LiDAR trong box so với 3 frame trước thấp nhất là 0,70 (seq02 track 7 frame 18: 348/499 điểm), nên 0,3 chỉ bắt box tụt điểm đột ngột chứ không bắt dao động bình thường. `height_dev_m: 0.4`: mọi box `Car` cao 1,46–1,59 m, lệch trung vị < 0,1 m, nên 0,4 m nằm xa đuôi phân bố.
- Kết quả kiểm cờ trên sequence mình phụ trách: `flags_02.csv` có 0 cờ sau khi chạy với ngưỡng nhóm đã chốt. Hồ sơ hiện chưa có lượt xác nhận cờ trên CVAT của P2.
- Một lần điều chỉnh ngưỡng theo số liệu: Mình đề xuất `points_drop_ratio: 0.3` ban đầu. Nhóm chốt `0.5` để bắt các trường hợp box mất hơn nửa số điểm so với mức cao nhất trong ba frame trước. Tỉ lệ số điểm còn lại thấp nhất đo được trên seq01–04 là `348/499 ≈ 0,70` (seq02, track 7, frame 18), vẫn cao hơn ngưỡng `0.5`.
- Dấu hiệu mình tin nhất để phân biệt calibration và đồng bộ: So độ lệch hình chiếu của xe đỗ và xe chạy trên cùng camera, trong cùng khoảng frame. Ở seq01 cam03 (frame 10–19), cả hai nhóm đều lệch nhiều, lần lượt `18,52 px` và `20,37 px`, nên nghi calibration. Ở seq03 cam05, trung vị của xe đỗ là `2,08 px` và xe chạy là `9,59 px`, nên nghi lệch đồng bộ. Các số này lấy từ `ket-qua/check_report.md`.

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`):
  - `ket-qua/track_health_01..04.csv`: chạy `labkit --health`, 41 track (commit `f1998bf`).
  - 2 luật nhánh B `points_drop` và `height_class` trong `scripts/fusion_checks_l2.py` (commit `f1998bf`); không sinh cờ trên seq01–04, bật trong `rules_on` cho seq05.
  - `ket-qua/flags_01..04.csv`: xuất bằng `ket-qua/thresholds.yaml` đã chốt, 8 cờ (seq01: 2, seq02: 0, seq03: 4, seq04: 2), khớp lần chạy kiểm độc lập của P4 (commit `6627c22`).
  - Cột `checked`/`correct` trong `flags_01.csv` (2 cờ, theo 5 lượt xem của P1, commit `48c033f`) và `flags_03.csv` (4 cờ, theo nhật ký P3, commit `fafa650`, `5772590`), đối chiếu từng dòng với `ket-qua/audit_log.csv`.
  - Cờ `moving_only` seq03 cam05: nhật ký ban đầu ghi xe đỗ và xe chạy "đều khớp"; mình giữ dòng cờ chưa điền và gửi số đo frame 0 (xe chạy track 7 lệch 18,4 px, xe đỗ track 3 lệch 1,6 px; frame 9: 9,4 px so với 0,2 px). P3 xem lại cùng ảnh (không tốn lượt), sửa finding thành track 7 lệch, track 3 khớp (commit `a252da9`); mình điền `yes/yes` (commit `5772590`).

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Mình nghi camera và LiDAR bị lệch thời gian. Giữa hai thời điểm ghi dữ liệu, xe chạy đã đổi vị trí còn xe đỗ vẫn ở đó. Đây là dấu hiệu `moving_only`. Nếu calibration sai, hình chiếu của cả xe đỗ lẫn xe chạy thường bị lệch trên camera đó. Mình dùng mã `SNS` nếu lỗi do đồng hồ cảm biến, hoặc `PRC` nếu lỗi ở bước ghép timestamp.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Nhóm dùng sequence 05 để xem bộ ngưỡng đã chốt có hoạt động trên dữ liệu mới không. Nếu xem kết quả rồi chỉnh ngưỡng, mình đã dùng chính dữ liệu kiểm tra để chọn ngưỡng. Tag `lock-d27` ghi lại commit chứa bộ ngưỡng mà nhóm dùng cho lần chạy đó.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: 80 m/s tương đương 288 km/h, là tốc độ suy ra rất bất thường trong cảnh này. Mình nghi hai lỗi thuộc mã `LBL`: nhầm ID hoặc đặt lệch cuboid. Mình mở đúng một ảnh ở `frame_to`, ngay sau bước nhảy, trên camera thấy được vùng box. Nếu box ôm một xe khác, mình nghi `track_id` đã bị gán nhầm sang xe đó. Nếu box lệch khỏi thân xe hoặc nằm ở chỗ trống, mình nghi cuboid bị đặt sai.
