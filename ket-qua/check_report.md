# Bảng đúng/sai của bộ kiểm tra · Day 27

## Precision theo luật

Đếm từ `flags_01..04.csv` sau khi P2 xuất cờ bằng ngưỡng đã chốt; chỉ tính cờ có `checked=yes`. Cột precision ghi **đúng/đã xem**, không suy từ cờ chưa kiểm.

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | Chờ cờ chính thức | — | — | — | — | — | |
| moving_only | Chờ cờ chính thức | — | — | — | — | — | |
| size_plausible | Chờ cờ chính thức | — | — | — | — | — | |
| size_drift / yaw_flip | Chờ cờ chính thức | — | — | — | — | — | |
| implied_speed | Chờ cờ chính thức | — | — | — | — | — | |
| no_support | Chờ cờ chính thức | — | — | — | — | — | |
| points_drop (nhánh B) | Chờ cờ chính thức | — | — | — | — | — | Chỉ tính khi có trong `rules_on`. |
| height_class (nhánh B) | Chờ cờ chính thức | — | — | — | — | — | Chỉ tính khi có trong `rules_on`. |

## Độ lệch hình chiếu: xe đỗ và xe chạy trên sequence 04

Số dưới đây được tính từ `residuals()` trong `scripts/fusion_checks_l2.py` trên `sequence_04` hiện có. Mỗi độ lệch là khoảng cách pixel giữa tâm cuboid 3D chiếu lên ảnh và tâm detection 2D gần nhất trong cổng ghép 120 px. Script phân xe chạy khi tốc độ track > 1,0 m/s. `n` là số quan sát frame × track có phép ghép, **không phải số lượt mở ảnh**.

| Camera | Xe đỗ: trung vị px (n) | Xe chạy: trung vị px (n) | Xe chạy trừ xe đỗ, px |
| --- | ---: | ---: | ---: |
| cam01 | 2,58 (120) | 2,09 (76) | -0,49 |
| cam03 | 1,79 (60) | 2,92 (76) | +1,13 |
| cam05 | 3,08 (80) | 2,31 (63) | -0,77 |

Theo nửa sequence, cam01 lần lượt có xe đỗ/xe chạy 2,32/2,34 px (frame 0–9) và 2,68/1,88 px (10–19); cam03 là 2,11/2,98 và 1,77/2,36 px; cam05 là 2,98/3,25 và 3,27/1,61 px. Chưa thấy khoảng chênh toàn sequence trên 6 px theo chữ ký `moving_only`. Trung vị toàn sequence có thể che khuất một đoạn lỗi ngắn; chưa kết luận Release trước khi xác nhận cờ và xem phạm vi frame.

## Ưu tiên kiểm chứng sequence 04

Đây là **ứng viên từ số liệu**, chưa phải cờ đã xác nhận: với ngưỡng mặc định của script, `size_plausible` chỉ ra track 5 ở frame 0–19 (`l=9,50 m`, khoảng xe con 3,0–6,0 m); `no_support` chỉ ra track 90 ở frame 4–11 (`<10` điểm LiDAR trong box). Hai luật nhánh B `points_drop` và `height_class` không sinh cờ trên sequence này khi dùng ngưỡng mặc định. Kết quả chính thức phải lấy từ `ket-qua/flags_04.csv` do P2 chạy bằng `ket-qua/thresholds.yaml` đã chốt.

Trước mỗi lượt mở ảnh trên CVAT, P4 báo P3 để ghi `audit_log.csv`; sau khi xem, P2 cập nhật `checked`/`correct` trong `flags_04.csv`. Chưa điền số cờ đúng/sai khi chưa có nhật ký xác nhận.

## Sequence sạch và điều chỉnh ngưỡng

`sequence_02` có 0 cờ ở cả 6 luật. Để chắc đây là sequence sạch thật chứ không phải do ngưỡng quá lỏng, nhóm (P1) kiểm khoảng cách tới ngưỡng: lệch calibration tối đa 0.24° (ngưỡng 0.5°), chênh xe chạy − xe đỗ tối đa 4.5 px (cam03 frame 1, ngưỡng 6.0), size_cv = 0 và yaw jump = 0° ở cả 10 track, bước nhảy tâm tối đa 13.6 m/s (ngưỡng 30), không track nào có frame < 10 điểm LiDAR. Chạy lại seq02 với bộ ngưỡng siết (`moving_px` 4.0, `v_max_car_ms` 15, `size_cv` 0.01) vẫn 0 cờ, nên giữ nguyên ngưỡng, không hạ thêm để "kiếm cờ" trên seq02. Điều chỉnh đã làm so với mặc định (đều dựa trên phân bố 4 sequence, trước tag `lock-d27`): `moving_speed_ms` 1.0 → 3.0 (xe đỗ có tốc độ nhiễu tới 0.75 m/s, quá sát 1.0; số cờ 01..04 không đổi, chỉ tăng biên an toàn), `yaw_jump_deg` 120 → 90, `v_max_car_ms` 50 → 30 (gấp ~2 lần xe nhanh nhất 14.1 m/s). Không sửa ngưỡng sau tag `lock-d27`.
