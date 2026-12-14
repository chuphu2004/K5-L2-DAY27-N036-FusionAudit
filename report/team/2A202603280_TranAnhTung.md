# Báo cáo cá nhân — Trần Anh Tùng · 2A202603280

## 1. Thông tin thành viên

- Họ tên: Trần Anh Tùng
- MSSV: 2A202603280
- Email: trantung110604@gmail.com
- Bí danh & vai trò trong nhóm: P3 · Trưởng nhật ký, ghi `ket-qua/audit_log.csv`

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Không phụ trách chốt ngưỡng; P1 chịu trách nhiệm trong `thresholds.yaml`.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): `sequence_03`, `yaw_flip`, track 2, cam01, frame 5–6 — cờ đúng. So hai frame cho thấy hướng hộp ở frame 5 ngược frame 6, phù hợp với yaw nhảy 180°.
- Một lần đổi ý khi thấy số liệu mới: Ở frame 6, hướng track 2 trông ngược các xe khác nên ban đầu chưa rõ đó là hướng cố định hay lỗi đổi hướng. So lại frame 5 cho thấy hướng hộp đổi giữa hai frame; xác nhận đây là `yaw_flip`.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: So độ lệch của xe đỗ với xe chạy trên cùng camera. Nếu cả hai lệch gần bằng nhau thì nghi calibration; nếu xe đỗ khớp nhưng xe chạy lệch thì nghi đồng bộ. Ở `sequence_03` cam05, độ lệch ghi nhận cho xe chạy/xe đỗ là khoảng 9,7/2,1 px, phù hợp với nghi vấn đồng bộ.

## 3. Bằng chứng

- Ghi 9 lượt xác nhận `sequence_03` trong `ket-qua/audit_log.csv`, gồm `moving_only`, `yaw_flip` và `implied_speed`; P2 đã đánh dấu các cờ tương ứng trong `flags_03.csv` là `yes/yes`.
- Chuẩn bị trước các lượt xem seq04 và seq05 trong nhật ký theo phân công; các phát hiện CVAT cuối cùng của seq04 do P4 và của seq05 do P5 ghi.
- Các commit liên quan gồm `4b84cce` (nhật ký seq03), `a252da9` và `6c5131c` (làm rõ phát hiện seq03), `7dfbf50` (finding seq04).

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Nghi lệch đồng bộ camera–LiDAR, mã `SNS`: xe chạy đã di chuyển trong thời gian lệch nên hình chiếu bị trượt, còn xe đỗ vẫn khớp. Nếu cả xe đỗ và xe chạy cùng lệch thì mới nghi calibration.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để sequence 05 là dữ liệu kiểm tra độc lập. Nếu chỉnh ngưỡng sau khi xem kết quả hold-out thì đã khớp ngưỡng theo dữ liệu kiểm tra, làm kết quả đánh giá kém khách quan. Tag `lock-d27` ghi nhận ngưỡng đã chốt trước đó.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Có thể track bị đổi sang xe khác (ID swap), hoặc hộp bị đặt sai vị trí ở một frame. Mở camera tại frame có bước nhảy và so với frame liền trước: nếu track đang ôm chiếc xe khác thì là ID swap; nếu hộp nằm ngoài xe hoặc vùng không có điểm LiDAR thì nghi box sai.
