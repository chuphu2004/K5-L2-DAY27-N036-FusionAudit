# Báo cáo cá nhân — NguyenVietAnh-2A202603095

## 1. Thông tin thành viên

- Họ tên: Nguyễn Việt Anh
- MSSV: 2A202603095
- Email: ngvietanh240605@gmail.com
- Bí danh & vai trò trong nhóm: P1 · Trưởng guideline (chốt `ket-qua/thresholds.yaml`, ghi lý do từ phân bố), phụ trách phân tích `sequence_01`

## 2. Phần việc phụ trách và đóng góp cụ thể

<!-- TODO sau T3: thay mọi dòng TODO bằng số thật từ track_health_0N.csv, flags_01.csv, audit_log.csv -->

- Ngưỡng đã đề xuất và con số làm căn cứ: TODO (ví dụ `size_cv: 0.05` vì N/M track < x, outlier y và z)
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): TODO
- Một lần đổi ý khi thấy số liệu mới: TODO
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: so độ lệch hình chiếu trung vị của xe đỗ và xe chạy trên cùng camera. Calibration: hai nhóm lệch như nhau, bước nhảy từ một frame rồi giữ. Đồng bộ: xe đỗ khớp, xe chạy lệch tăng theo tốc độ. Số đo seq01: TODO

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/`: `thresholds.yaml` (6 ngưỡng + lý do), đoạn "Sequence sạch và ngưỡng đã chỉnh" trong `check_report.md`, số liệu dòng `sequence_01` trong `qc6.csv`, slide 1 của `present.pdf`. Commit: TODO

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lệch đồng bộ thời gian giữa ảnh camera và nhãn/LiDAR, không phải calibration: calibration sai thì xe đỗ cũng lệch như xe chạy, còn ở đây độ lệch chỉ xuất hiện khi vật di chuyển (tăng theo vận tốc). Mã `SNS` (timestamp cảm biến) hoặc `PRC` (bước ghép/đồng bộ dữ liệu). Xác nhận bằng cách so thêm xe chạy nhanh hơn: nếu lệch lớn hơn 10 px thì càng chắc là đồng bộ.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để sequence 05 là phép thử độc lập. Nếu thấy kết quả rồi mới chỉnh ngưỡng thì ngưỡng bị "học" theo đúng dữ liệu kiểm tra (overfit), precision/recall trên seq05 không còn ước lượng được hiệu năng thật trên lô mới. Tag `lock-d27` chứng minh ngưỡng chốt trước khi có dữ liệu hold-out.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: (a) ID swap: track nhảy sang một xe khác ở xa giữa hai frame liền nhau; (b) cuboid đặt sai vị trí/nhảy ở một frame (lỗi gán nhãn, hoặc timestamp frame sai làm dt quá nhỏ). Mở một lượt ở frame `frame_to` của cờ, trên camera nhìn thấy track: nếu hộp nằm trên một xe khác so với frame trước (khác màu/kiểu xe) → ID swap (`LBL`); nếu hộp ở chỗ không có xe nào hoặc lệch khỏi chính xe đó rồi quay lại → nhảy vị trí cuboid (`LBL`).
