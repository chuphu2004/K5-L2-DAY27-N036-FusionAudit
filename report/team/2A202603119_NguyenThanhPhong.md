# Báo cáo cá nhân — Nguyễn Thanh Phong

## 1. Thông tin thành viên

- Họ tên: Nguyễn Thanh Phong
- MSSV: 2A202603119
- Email: phongtrieu2048@gmail.com
- Bí danh & vai trò: P4 · Trưởng QC, phụ trách phân tích `sequence_04`, bảng precision và quyết định bàn giao.

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã soát và số làm căn cứ: `moving_px: 6.0`. Ở các camera × frame bình thường, chênh trung vị xe chạy trừ xe đỗ tối đa 4,5 px; đoạn nghi lệch đồng bộ ở `sequence_03`/`cam05` có chênh 6,3–13,8 px. Ngưỡng 6,0 nằm giữa hai nhóm. Nhóm đã chốt giá trị này trong `ket-qua/thresholds.yaml` trước holdout.
- Hai cờ tôi phụ trách là `size_plausible` cho track 5 ở frame 0–19 và `no_support` cho track 90 ở frame 4–11. P3 đã ghi trước hai lượt; tôi xem ảnh gốc `cam01` frame 0 và 4 với phép chiếu cuboid từ calibration. Track 5 có box dài 9,50 m nhưng điểm LiDAR của xe chỉ trải khoảng 4,77 m theo trục dài; track 90 có 0 điểm LiDAR phía trên mặt đường và hình chiếu chủ yếu rơi vào khoảng trống giữa hai xe. Hai cờ được số liệu và ảnh ủng hộ; cần đối chiếu lại giao diện CVAT trước khi chốt trong `flags_04.csv`.
- Một lần đổi nhận định khi thấy số liệu mới: cờ kích thước của track 5 thoạt đầu có thể gợi ý box ma, nhưng phép đếm LiDAR cho thấy 357–386 điểm/frame trong suốt 20 frame. Ảnh cam01 cũng có xe thật tại vùng hình chiếu. Vì vậy tôi chuyển trọng tâm kiểm từ “có đối tượng không?” sang “box dài quá mức”: box dài 9,50 m trong khi điểm LiDAR của xe chỉ trải khoảng 4,77 m theo trục dài.
- Dấu hiệu tin nhất để phân biệt calibration với đồng bộ: so cùng camera, cùng khoảng frame giữa xe đỗ và xe chạy. `sequence_01`/`cam03` lệch cả hai nhóm (15,84 và 13,28 px trên toàn sequence; 18,52 và 20,37 px ở frame 10–19), nghi calibration. `sequence_03`/`cam05` xe đỗ lệch 2,08 px còn xe chạy 9,59 px, chênh +7,51 px; P3 xem lại frame 0 ghi track 7/3 lệch 18,4/1,6 px và frame 9 là 9,4/0,2 px. Dòng `moving_only` đã được P2 đánh dấu đúng.

## 3. Bằng chứng và tình trạng

- Tôi đã đối chiếu `ket-qua/flags_01..04.csv` với bộ luật bằng ngưỡng đã chốt: 8 cờ tổng cộng, 2 cờ ở `sequence_04`.
- Bảng 12 camera × sequence, số quan sát, trung vị pixel và phần số điểm LiDAR của hai track tôi phụ trách nằm trong `ket-qua/check_report.md`.
- Task CVAT local của `sequence_04` đã có 20 frame 3D và 11 track cuboid. `audit_log.csv` đã có hai lượt của P4 nhưng `finding` còn trống; P2 chưa điền `checked/correct` cho hai cờ. Tôi chưa chốt precision hoặc quyết định cuối cùng cho sequence 04.

## 4. Exit ticket

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Nghi lệch đồng bộ thời gian ảnh với LiDAR/nhãn. Xe đứng yên không đổi vị trí trong khoảng lệch thời gian, còn xe chạy đổi vị trí; calibration sai thường làm cả hai nhóm lệch. Mã nguyên nhân `SNS` nếu lỗi timestamp cảm biến, hoặc `PRC` nếu bước ghép dữ liệu dùng sai thời điểm. Kiểm thêm xe chạy ở tốc độ khác trên cùng camera: lệch tăng theo tốc độ sẽ củng cố giả thuyết đồng bộ.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Sequence 05 là dữ liệu kiểm tra độc lập. Nếu nhìn kết quả của nó rồi chỉnh ngưỡng, nhóm đã dùng chính dữ liệu kiểm tra để tối ưu bộ luật; kết quả sẽ lạc quan giả. Tag `lock-d27` ghi lại bộ ngưỡng trước khi nhận holdout và giúp coach kiểm được thứ tự làm bài.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Có thể track ID bị gán sang xe khác giữa hai frame, hoặc cuboid của cùng xe bị đặt lệch mạnh ở một frame. Chọn một lượt mở ảnh ở `frame_to` và camera nhìn rõ vị trí box bị nhảy; đối chiếu xe/điểm LiDAR ở `frame_from` bằng dữ liệu track đã có. Nếu ID chuyển sang xe khác thì là đổi ID; nếu ID vẫn là xe đó nhưng box rời khỏi thân xe thì là lỗi đặt cuboid. Nếu phải mở thêm ảnh `frame_from`, ghi thêm một lượt vào nhật ký.
