# Báo cáo cá nhân — NguyenVietAnh-2A202603095

## 1. Thông tin thành viên

- Họ tên: Nguyễn Việt Anh
- MSSV: 2A202603095
- Email: ngvietanh240605@gmail.com
- Bí danh & vai trò trong nhóm: P1 · Trưởng guideline (chốt `ket-qua/thresholds.yaml`, ghi lý do từ phân bố), phụ trách phân tích `sequence_01`

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: chốt 6 ngưỡng gốc + 2 ngưỡng nhánh B (`points_drop_ratio`, `height_dev_m`) trong `ket-qua/thresholds.yaml` từ 41 track của seq01–04. Ví dụ `size_cv: 0.05`: 38/41 track có size_cv = 0, seq03 track 4 và 6 = 0.021 (đổi 4.4%), seq01 track 3 = 0.111 (đổi 25%); luật cắt ở 10% nằm giữa. `moving_px: 6.0`: 220 cam-frame bình thường chênh xe chạy − xe đỗ tối đa 4.5 px, seq03 cam05 frame 0–9 chênh 6.3–13.8 px.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): xác nhận cả 2 cờ của seq01 (task CVAT `D27-N036-seq01`), 5 lượt mở ảnh.
  - `calib_step` seq01 cam03 frame 8–19: **đúng**. Frame 8 cam03: mọi cuboid dời sang trái so với xe, xe đỗ track 4 lệch 19.0 px, track 6 lệch 19.2 px, xe chạy track 7 lệch 23.6 px, track 10 lệch 23.0 px (≈ 1.1°). Frame 7 cam03 trung vị xe đỗ 1.5 px, xe chạy 3.5 px, frame 8 cam01 ≤ 4.6 px. Xe đỗ lệch bằng xe chạy, bước nhảy từ frame 8 rồi giữ, chỉ cam03 → calibration, mã `SNS`.
  - `size_drift` seq01 track 3 frame 10–19: **đúng**. Chiều dài box 4.35 m (frame 0–9) nhảy lên 5.44 m (+25%) từ frame 10, trong khi đám điểm LiDAR của xe vẫn dài 4.35 m ở frame 9 và 10; trên cam01 frame 10 box tràn khỏi thân xe sang xe track 1 → lỗi gán nhãn, mã `LBL`.
- Một lần đổi ý khi thấy số liệu mới: ban đầu định giữ `moving_speed_ms: 1.0` mặc định, nhưng bảng sức khỏe cho thấy xe đỗ vẫn có tốc độ trung vị tới 0.75 m/s (nhiễu cuboid) trong khi xe chạy chậm nhất 6.77 m/s, nên đổi sang 3.0 để nằm giữa khe. Chạy lại thấy số cờ 01..04 không đổi, nên đổi này chỉ tăng biên an toàn chứ không tạo cờ mới.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: so độ lệch trung vị của xe đỗ và xe chạy trên cùng camera, cùng frame. seq01 cam03 frame 8: xe đỗ 19.1 px, xe chạy 22.2 px, lệch như nhau và giữ từ frame 8 đến 19 → calibration (`SNS`). seq03 cam05 frame 0: xe đỗ 1.6 px, xe chạy 15.0 px → đồng bộ thời gian (`SNS`/`PRC`).

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/`: `thresholds.yaml` (8 ngưỡng + lý do), đoạn "Sequence sạch và điều chỉnh ngưỡng" trong `check_report.md`, kết quả xác nhận 2 cờ trong `flags_01.csv` (5 lượt trong `audit_log.csv`, do P3 ghi), số liệu cho dòng `sequence_01` trong `qc6.csv` và slide 1 của `present.pdf`. Commit: `a971b9a` (TEAM.md, báo cáo), `0497f63` (ngưỡng, check_report), `5f54c58` (ngưỡng nhánh B).

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lệch đồng bộ thời gian giữa ảnh camera và nhãn/LiDAR, không phải calibration: calibration sai thì xe đỗ cũng lệch như xe chạy, còn ở đây độ lệch chỉ xuất hiện khi vật di chuyển (tăng theo vận tốc). Mã `SNS` (timestamp cảm biến) hoặc `PRC` (bước ghép/đồng bộ dữ liệu). Xác nhận bằng cách so thêm xe chạy nhanh hơn: nếu lệch lớn hơn 10 px thì càng chắc là đồng bộ.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để sequence 05 là phép thử độc lập. Nếu thấy kết quả rồi mới chỉnh ngưỡng thì ngưỡng bị "học" theo đúng dữ liệu kiểm tra (overfit), precision/recall trên seq05 không còn ước lượng được hiệu năng thật trên lô mới. Tag `lock-d27` chứng minh ngưỡng chốt trước khi có dữ liệu hold-out.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: (a) ID swap: track nhảy sang một xe khác ở xa giữa hai frame liền nhau; (b) cuboid đặt sai vị trí/nhảy ở một frame (lỗi gán nhãn, hoặc timestamp frame sai làm dt quá nhỏ). Mở một lượt ở frame `frame_to` của cờ, trên camera nhìn thấy track: nếu hộp nằm trên một xe khác so với frame trước (khác màu/kiểu xe) → ID swap (`LBL`); nếu hộp ở chỗ không có xe nào hoặc lệch khỏi chính xe đó rồi quay lại → nhảy vị trí cuboid (`LBL`).
