# Báo cáo cá nhân — NguyenVietAnh-2A202603095

## 1. Thông tin thành viên

- Họ tên: Nguyễn Việt Anh
- MSSV: 2A202603095
- Email: ngvietanh240605@gmail.com
- Bí danh & vai trò trong nhóm: P1 · Trưởng guideline (chốt `ket-qua/thresholds.yaml`, ghi lý do từ phân bố), phụ trách phân tích `sequence_01`

## 2. Phần việc phụ trách và đóng góp cụ thể

<!-- TODO trong T3: điền cờ đã xem trên CVAT (sau khi P3 ghi audit_log.csv) và hash commit -->

- Ngưỡng đã đề xuất và con số làm căn cứ: chốt 6 ngưỡng trong `ket-qua/thresholds.yaml` từ 41 track của seq01–04. Ví dụ `size_cv: 0.05`: 38/41 track có size_cv = 0, seq03 track 4 và 6 = 0.021 (đổi 4.4%), seq01 track 3 = 0.111 (đổi 25%); luật cắt ở 10% nằm giữa. `moving_px: 6.0`: 220 cam-frame bình thường chênh xe chạy − xe đỗ tối đa 4.5 px, seq03 cam05 frame 0–9 chênh 6.3–13.8 px.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): TODO
- Một lần đổi ý khi thấy số liệu mới: ban đầu định giữ `moving_speed_ms: 1.0` mặc định, nhưng bảng sức khỏe cho thấy xe đỗ vẫn có tốc độ trung vị tới 0.75 m/s (nhiễu cuboid) trong khi xe chạy chậm nhất 6.77 m/s, nên đổi sang 3.0 để nằm giữa khe. Chạy lại thấy số cờ 01..04 không đổi, nên đổi này chỉ tăng biên an toàn chứ không tạo cờ mới.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: so độ lệch trung vị của xe đỗ và xe chạy trên cùng camera, cùng frame. seq01 cam03 frame 8: xe đỗ 19.1 px, xe chạy 22.2 px, lệch như nhau và giữ từ frame 8 đến 19 → calibration (`SNS`). seq03 cam05 frame 0: xe đỗ 1.6 px, xe chạy 15.0 px → đồng bộ thời gian (`SNS`/`PRC`).

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/`: `thresholds.yaml` (6 ngưỡng + lý do), đoạn "Sequence sạch và ngưỡng đã chỉnh" trong `check_report.md`, số liệu dòng `sequence_01` trong `qc6.csv`, slide 1 của `present.pdf`. Commit: TODO

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lệch đồng bộ thời gian giữa ảnh camera và nhãn/LiDAR, không phải calibration: calibration sai thì xe đỗ cũng lệch như xe chạy, còn ở đây độ lệch chỉ xuất hiện khi vật di chuyển (tăng theo vận tốc). Mã `SNS` (timestamp cảm biến) hoặc `PRC` (bước ghép/đồng bộ dữ liệu). Xác nhận bằng cách so thêm xe chạy nhanh hơn: nếu lệch lớn hơn 10 px thì càng chắc là đồng bộ.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để sequence 05 là phép thử độc lập. Nếu thấy kết quả rồi mới chỉnh ngưỡng thì ngưỡng bị "học" theo đúng dữ liệu kiểm tra (overfit), precision/recall trên seq05 không còn ước lượng được hiệu năng thật trên lô mới. Tag `lock-d27` chứng minh ngưỡng chốt trước khi có dữ liệu hold-out.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: (a) ID swap: track nhảy sang một xe khác ở xa giữa hai frame liền nhau; (b) cuboid đặt sai vị trí/nhảy ở một frame (lỗi gán nhãn, hoặc timestamp frame sai làm dt quá nhỏ). Mở một lượt ở frame `frame_to` của cờ, trên camera nhìn thấy track: nếu hộp nằm trên một xe khác so với frame trước (khác màu/kiểu xe) → ID swap (`LBL`); nếu hộp ở chỗ không có xe nào hoặc lệch khỏi chính xe đó rồi quay lại → nhảy vị trí cuboid (`LBL`).
