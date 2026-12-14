# Quyết định bàn giao · Day 27

Ngưỡng được khóa ở tag `lock-d27` (`771a07c`), trước lần chạy duy nhất trên `sequence_05`. Với lỗi cuboid 3D, quyết định sửa track áp dụng cho cả ba camera; cùng một cờ được nhắc ở nhiều dòng `qc6.csv` nhưng chỉ tính một lần trong tổng số cờ. `sequence_01..04` có 8/8 cờ đã xem và đúng; `sequence_05` có 3/3 cờ đúng theo 6 lượt ảnh camera và hình chiếu do P5 kiểm, P5 ghi `finding` trong `audit_log.csv`, P2 ghi `yes/yes` trong `flags_holdout.csv`. Tổng cộng 11/11 cờ đúng trên 22 lượt mở ảnh đã ghi.

| Sequence | Đơn vị nhỏ nhất | Quyết định | Bằng chứng số | Điều kiện mở lại |
| --- | --- | --- | --- | --- |
| 01 | `cam03` từ frame 8 đến 19 | **Rework · SNS** | Calibration 1.10° > ngưỡng 0.5°; frame 8 xe đỗ/chạy lệch 19.1/22.2 px; `cam01` cùng frame ≤ 4.6 px. | Hiệu chỉnh ngoại tham số `cam03` từ frame 8; chạy lại kiểm để `calib_step` < 0.5° và hình chiếu ôm xe đỗ lẫn xe chạy. |
| 01 | Cuboid track 3 từ frame 10 đến 19 · cả ba camera | **Rework · LBL** | Chiều dài 4.35 → 5.44 m (+25%); frame 9 còn khớp xe. | Sửa box theo xe và LiDAR khoảng 4.35 m; kiểm lại `size_drift` không còn cờ. |
| 01 | Các camera/track ngoài hai phạm vi trên | **Release** | `cam01` frame 8 ≤ 4.6 px; lỗi đã khoanh ở `cam03` và track 3. | — |
| 02 | Cả ba camera | **Release** | 0 cờ trên 6 luật; siết `moving_px` 6 → 4 px và `v_max_car_ms` 30 → 15 vẫn 0 cờ. | — |
| 03 | `cam05` frame 0 đến 9 | **Rework · SNS** | Trung vị xe chạy/đỗ 9.59/2.08 px; frame 0 track 7/3 lệch 18.4/1.6 px, frame 9 là 9.4/0.2 px. | Đồng bộ lại timestamp ảnh với LiDAR/nhãn; kiểm chênh xe chạy trừ xe đỗ < 6 px và xe đỗ vẫn khớp. |
| 03 | Cuboid track 2 từ frame 6 đến 9 · cả ba camera | **Rework · LBL** | Yaw đổi 180° giữa frame 5 và 6. | Sửa hướng cuboid nhất quán qua frame 5–9; chạy lại `yaw_flip` hết cờ. |
| 03 | Cuboid track 4 và 6 tại chuyển tiếp frame 11 → 12 · cả ba camera | **Rework · LBL** | Hai ID nhảy tương đương 84 m/s, so CVAT thấy đổi ID. | Tách lại ID theo đúng xe ở frame 12; chạy lại `implied_speed` hết hai cờ. |
| 03 | Các camera/track ngoài ba phạm vi trên | **Release** | Các cờ đã xác nhận đều nằm trong `cam05` 0–9 hoặc track 2/4/6. | — |
| 04 | Cuboid track 5 frame 0 đến 19 · cả ba camera | **Rework · LBL** | CVAT hiển thị `L=9.5 m`; điểm LiDAR của xe chỉ trải khoảng 4.77 m theo trục dài và có 357–386 điểm/frame. | Chỉnh box ôm đúng xe và điểm LiDAR trên 20 frame; chạy lại `size_plausible` hết cờ. |
| 04 | Cuboid track 90 frame 4 đến 11 · cả ba camera | **Rework · LBL** | CVAT frame 4 `cam01`: box chủ yếu ở khoảng trống; 0 điểm LiDAR trong cả 8 frame. | Xóa box ma hoặc gắn lại vào đúng đối tượng nếu chứng minh có xe; chạy lại `no_support` hết cờ. |
| 04 | Các camera/track ngoài track 5 và 90 | **Release** | Chênh trung vị xe chạy trừ xe đỗ trên cam01/03/05 lần lượt -0.49/+1.13/-0.77 px, đều < ngưỡng 6 px. | — |
| 05 | `cam01` từ frame 12 đến 19 | **Rework · SNS** | `calib_step=0.75°`; frame 11 xe đỗ lệch 2.9 px, frame 12 xe đỗ/chạy lệch 14.6/11.4 px cùng chiều; cả đoạn sau 13.4/12.4 px. P5 xác nhận cờ đúng. | Hiệu chỉnh ngoại tham số `cam01` từ frame 12; chạy lại để `calib_step` < 0.5° và cả xe đỗ/chạy khớp ảnh. |
| 05 | Cuboid track 3 và 8 ở chuyển tiếp frame 14 → 15 · cả ba camera | **Rework · LBL** | Hai cờ `implied_speed` 95 và 91 m/s; ảnh `cam05` và tọa độ cho thấy track 3 nhận xe chạy tím còn track 8 nhận xe đỗ vàng chanh ở frame 15. P5 xác nhận hai cờ đúng. | Tách lại ID hai xe từ frame 15; chạy lại `implied_speed` hết hai cờ và kiểm liên tục track qua frame 14–15. |
| 05 | Phần còn lại của sequence | **Release** | Lần chạy holdout với ngưỡng khóa chỉ sinh 3 cờ trên và cả 3 đã xác nhận. | — |

Không đổi `thresholds.yaml` sau tag. Bằng chứng xác nhận `sequence_05` đến từ ảnh camera và hình chiếu tính từ calibration do P5 xem; task CVAT 81 không có trên máy P4 nên P4 chưa tự đối chiếu giao diện của task này.
