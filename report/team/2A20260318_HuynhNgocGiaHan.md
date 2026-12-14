# Báo cáo cá nhân — Huỳnh Ngọc Gia Hân - 2A20260318

## 1. Thông tin thành viên

- Họ tên: Huỳnh Ngọc Gia Hân
- MSSV: 2A20260318
- Email: huynh.han.ctc@gmail.com 
- Bí danh & vai trò trong nhóm: P2 · Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, giữ tên tệp); phụ trách phân tích `sequence_02`

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: hai ngưỡng cho 2 luật nhánh B mình viết. `points_drop_ratio: 0.3`: trên seq 01–04, tỉ lệ số điểm LiDAR trong box so với 3 frame trước thấp nhất là 0,70 (seq02 track 7 frame 18: 348/499 điểm), nên 0,3 chỉ bắt box tụt điểm đột ngột chứ không bắt dao động bình thường. `height_dev_m: 0.4`: mọi box `Car` cao 1,46–1,59 m, lệch trung vị < 0,1 m, nên 0,4 m nằm xa đuôi phân bố.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): ...
- Một lần đổi ý khi thấy số liệu mới: ...
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: ...

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`): `ket-qua/track_health_01..04.csv` (chạy `labkit --health`, 41 track); 2 luật nhánh B `points_drop` và `height_class` trong `scripts/fusion_checks_l2.py` (commit `f1998bf`).

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Nhiều khả năng là lệch đồng bộ thời gian giữa ảnh camera và LiDAR/nhãn, không phải calibration. Nếu calibration sai thì camera bị xoay nên mọi hộp đều dời như nhau, cả xe đỗ lẫn xe chạy. Ở đây xe đỗ khớp mà chỉ xe chạy lệch, đúng chữ ký `moving_only`: độ lệch đến từ quãng đường xe đi được trong khoảng lệch thời gian, nên tăng theo tốc độ. Mã nguyên nhân: `SNS` (cảm biến/đồng hồ không đồng bộ), hoặc `PRC` nếu lệch do bước xử lý ghép timestamp. Để chắc chắn, so độ lệch của vài xe chạy ở tốc độ khác nhau: nếu lệch tăng gần tuyến tính theo tốc độ (hồi quy có hệ số dốc khác 0, hệ số chặn ≈ 0) thì là đồng bộ.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Sequence 05 là dữ liệu giữ lại để đo xem bộ ngưỡng có tổng quát hóa không. Nếu nhìn kết quả seq 05 rồi mới chỉnh ngưỡng thì ngưỡng bị "học" theo chính dữ liệu kiểm tra: số cờ đúng trông đẹp hơn thực tế, và không còn cách nào biết bộ ngưỡng có hoạt động trên lô dữ liệu mới hay không. Khóa ngưỡng bằng tag `lock-d27` trước khi chạy giúp kết quả hold-out trung thực và kiểm chứng được: coach chấm đúng commit mà tag trỏ tới, nên ngưỡng sửa sau tag không được tính.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: 80 m/s ≈ 288 km/h, không thể là tốc độ thật của xe con, nên tâm box đã nhảy bất thường giữa hai frame. Hai nguyên nhân có thể: (1) **nhầm ID (ID switch)**: cùng một `track_id` bị gán sang một xe khác ở xa, nên tâm box nhảy sang vị trí xe kia; (2) **box sai ở một frame**: người gán nhãn đặt lệch/kéo nhầm cuboid ở một frame (hoặc box ma), xe vẫn là xe đó nhưng box rời khỏi thân xe và điểm LiDAR. Cả hai đều mã `LBL`. Một lượt mở ảnh để phân biệt: mở frame ngay sau bước nhảy, trên camera đang nhìn thấy track đó. Nếu box nằm khít trên **một xe khác** thì là ID switch; nếu box nằm lệch khỏi xe, chỗ trống hoặc không ôm điểm LiDAR nào thì là box sai.
