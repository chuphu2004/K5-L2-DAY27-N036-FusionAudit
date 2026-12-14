# Báo cáo cá nhân — Chu Thiên Phú · 2A202603114

## 1. Thông tin thành viên

- Họ tên: Chu Thiên Phú
- MSSV: 2A202603114
- Email: chuphu2004@gmail.com
- Bí danh & vai trò trong nhóm: P5 · Điều phối (giữ giờ, máy chung chạy lệnh + CVAT, tag `lock-d27`, 5 slide, `group_report.md`)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: không phụ trách ngưỡng (P1 chốt). Góp số cho T1: seq01 frame 0 mọi track lệch ≤ 3,4 px trên cả 3 camera, nhưng trung vị cả sequence của cam03 là 15,8 px (xe đỗ) / 13,3 px (xe chạy) so với ~2 px ở cam01/cam05 → báo nhóm nghi calibration cam03 trước khi chạy cờ.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): seq05 `calib_step` cam01 từ frame 12 — **đúng**. Frame 11 track 4 (xe đỗ) lệch 2,9 px; frame 12 track 4 lệch 14,6 px và track 9 (xe chạy 11,3 m/s) lệch 11,4 px cùng chiều. Xe đỗ và xe chạy lệch như nhau, xuất hiện đột ngột rồi giữ → calibration, không phải đồng bộ.
- Một lần đổi ý khi thấy số liệu mới: ban đầu định xem cờ đổi ID seq05 trên cam01 cho gần cờ calibration, nhưng số liệu cho thấy cam01 lệch ~13 px từ frame 12 nên hình chiếu ở đó không tin được; chuyển sang cam05 (≈ 2 px) để chỉ còn một nguồn sai.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: so độ lệch trung vị xe đỗ với xe chạy trên cùng camera. Calibration: cả hai lệch như nhau (seq05 cam01: 13,4 / 12,4 px). Đồng bộ: xe đỗ khớp, xe chạy lệch và tăng theo tốc độ (seq03 cam05: 2,1 / 9,6 px).

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`): tag `lock-d27` (`771a07c`); chạy hold-out một lần ra `flags_holdout.csv` (`26b2fe2`) và xác nhận 3/3 cờ; 6 dòng `sequence_05` trong `audit_log.csv` (reviewer P5); mục T1 trong `TEAM.md`; `report/team/group_report.md`; `present.pdf`. Trên máy chung: tạo 5 task CVAT có màu theo độ cao + calibration.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lệch đồng bộ thời gian giữa camera và LiDAR. Xe đỗ đứng yên nên lệch thời gian không làm hình chiếu dời; xe chạy đã di chuyển trong khoảng trễ nên hộp tụt khỏi thân xe, và lệch tăng theo tốc độ. Nếu là calibration thì xe đỗ cũng lệch như xe chạy. Mã gốc `SNS` (hoặc `PRC` nếu do khâu xử lý timestamp).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để sequence 05 đo đúng khả năng tổng quát của bộ ngưỡng. Nếu chỉnh ngưỡng sau khi thấy cờ của sequence 05 thì ngưỡng bị khớp theo chính dữ liệu kiểm tra (overfit), kết quả hold-out không còn nói gì về lô dữ liệu mới. Tag `lock-d27` là bằng chứng ngưỡng được chốt trước.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: (1) ID swap: track ID nhảy sang một xe khác ở xa, tâm cuboid dịch vài mét trong 0,1 s; (2) cuboid đặt sai vị trí ở một frame (lỗi gán nhãn, box ma lệch khỏi điểm LiDAR). Mở ảnh camera đúng frame xảy ra bước nhảy: nếu hộp mang ID đó đang ôm một xe khác (khác màu/dáng so với frame trước) là ID swap; nếu hộp nằm chỗ không có xe hoặc không có điểm LiDAR là lỗi đặt box.
