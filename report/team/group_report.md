# Báo cáo nhóm · Day 27

## 1. Thông tin nhóm

- Tên nhóm: N036 · Lớp L2 · repo `K5-L2-DAY27-N036-FusionAudit`
- Nhánh thực hiện: B (thêm 2 luật `points_drop`, `height_class` và bảng độ lệch xe đỗ / xe chạy theo camera)
- Danh sách thành viên, MSSV và phân công vai: xem [TEAM.md](../../TEAM.md) và [PHAN-CONG.md](../../PHAN-CONG.md)

## 2. Tóm tắt ngưỡng và kết quả kiểm định

- Bảng ngưỡng đã khóa tại tag `lock-d27` (commit `771a07c`): xem `ket-qua/thresholds.yaml`. Giữ `calib_deg: 0.5`; đổi so với mặc định `moving_speed_ms` 1,0 → 3,0, `yaw_jump_deg` 120 → 90, `v_max_car_ms` 50 → 30, đều dựa trên phân bố 41 track của `track_health_01..04.csv`.
- Bảng đúng/sai bộ kiểm tra và tách calibration vs đồng bộ: xem `ket-qua/check_report.md`.
- Sequence 01–04: 8 cờ trên 6 luật, đã xem 8/8, đúng **8/8**. Hai luật nhánh B không sinh cờ (0 cờ ở cả 4 sequence). `sequence_02` có 0 cờ; siết ngưỡng (`moving_px` 4,0, `v_max_car_ms` 15, `size_cv` 0,01) vẫn 0 cờ nên coi là sequence sạch.

| Seq | Luật | Camera / track | Frame | Số đo | Kết luận |
| --- | --- | --- | --- | --- | --- |
| 01 | `calib_step` | cam03 | 8–19 | 1,10°; frame 10–19 xe đỗ 18,5 px / xe chạy 20,4 px (cam01, cam05 ≈ 2 px) | Calibration (`SNS`) |
| 01 | `size_drift` | track 3 | 10–19 | dài 4,35 → 5,44 m (+25 %) | Kích thước trôi (`LBL`) |
| 03 | `moving_only` | cam05 | 0–9 | xe chạy − xe đỗ 9,7 px; cả sequence 9,59 / 2,08 px | Đồng bộ (`SNS`) |
| 03 | `yaw_flip` | track 2 | 6–9 | yaw nhảy 180° | Lật hướng (`LBL`) |
| 03 | `implied_speed` | track 4, 6 | 11–12 | 84 m/s | Đổi ID (`LBL`) |
| 04 | `size_plausible` | track 5 | 0–19 | l = 9,50 m, điểm LiDAR chỉ trải 4,77 m | Kích thước sai (`LBL`) |
| 04 | `no_support` | track 90 | 4–11 | 0 điểm LiDAR / 8 frame, detection gần nhất 157 px | Box ma (`LBL`/`MDL`) |

- Quỹ lượt mở ảnh đã dùng: **22 / 30** lượt (seq01 5, seq03 9, seq04 2, seq05 6; tối đa 3 lượt/track, ≤ 10 lượt/sequence), chi tiết trong `ket-qua/audit_log.csv`.

## 3. Kết quả sequence kiểm tra (sequence 05)

Chạy **một lần** `fusion_checks_l2.py` trên `sequence_05` sau tag `lock-d27` (commit `26b2fe2`), ngưỡng giống hệt bản đã khóa. `ket-qua/flags_holdout.csv` có 3 cờ:

| Luật | Camera / track | Frame | Số đo | Nghi vấn |
| --- | --- | --- | --- | --- |
| `calib_step` | cam01 | 12–19 | 0,75°; cam01 xe đỗ / xe chạy 2,3 / 2,1 px (frame 0–11) → 13,4 / 12,4 px (frame 12–19); cam03, cam05 ≈ 2 px | Calibration cam01 từ frame 12 (`SNS`) |
| `implied_speed` | track 3 (xe đỗ, 0,7 m/s) | 14–15 | 95 m/s | Đổi ID với track 8 (`LBL`) |
| `implied_speed` | track 8 (xe chạy, 6,2 m/s) | 14–15 | 91 m/s | Đổi ID với track 3 (`LBL`) |

Xác nhận trên ảnh (6 lượt): đúng/đã xem = **3/3**. cam01 frame 12 xe đỗ lệch 14,6 px, xe chạy lệch 11,4 px, cùng chiều → calibration. Tọa độ 3D cho thấy từ frame 15 track 3 nhận quỹ đạo của track 8 (x 14,3 → 13,6 m) và track 8 nhận vị trí xe đỗ của track 3 (x = 18,9 m, y = -6,1 m) → đổi ID.

## 4. Quyết định bàn giao và điều kiện

Đề xuất theo đơn vị nhỏ nhất (P4 chốt trong `ket-qua/qc6.csv` và `ket-qua/decision.md`):

| Đơn vị | Quyết định | Điều kiện mở lại |
| --- | --- | --- |
| seq01 cam03 từ frame 8 | Rework (`SNS`) | Hiệu chỉnh lại ngoại tham số cam03, `calib_step` < 0,5° trên frame 8–19 |
| seq01 track 3 frame 10–19 | Rework (`LBL`) | Sửa kích thước về trung vị frame 0–9 (dài ≈ 4,35 m), `size_drift` hết cờ |
| seq01 cam01, cam05 | Rework chỉ track 3 (`LBL`), không có lỗi camera | Như dòng track 3 ở trên; `qc6.csv` ghi Rework vì cuboid track 3 thấy trên cả ba camera |
| seq02 cả 3 camera | Release | — |
| seq03 cam05 frame 0–9 | Rework (`SNS`) | Đồng bộ lại timestamp, chênh xe chạy − xe đỗ < 6 px |
| seq03 track 2 frame 6–9; track 4, 6 từ frame 12 | Rework (`LBL`) | Sửa yaw +180°, tách lại ID 4/6; `yaw_flip`, `implied_speed` hết cờ |
| seq04 track 5; track 90 | Rework (`LBL`) | Sửa chiều dài track 5; xoá box ma track 90 |
| seq05 cam01 từ frame 12; track 3, 8 từ frame 15 | Rework (`SNS` cam01; `LBL` track 3/8) | Hiệu chỉnh lại ngoại tham số cam01, `calib_step` < 0,5° trên frame 12–19; tách lại ID 3/8 từ frame 15, `implied_speed` hết cờ |

## 5. Tổng hợp đóng góp và phần nâng cao (nếu có)

- Chi tiết đóng góp cá nhân và Exit ticket nằm trong từng tệp `report/team/<MSSV>_<HoTen>.md`.
- Việt Anh (P1) chốt ngưỡng; Hân (P2) xuất bảng sức khỏe, cờ và 2 luật nhánh B; Tùng (P3) giữ nhật ký mở ảnh; Phong (P4) bảng xe đỗ / xe chạy theo camera và xác nhận seq04; Phú (P5) điều phối, chạy CVAT, tag `lock-d27`, hold-out.
- Công cụ phụ trợ trên máy chung: tô màu point cloud theo độ cao trong `scripts/build_cvat_task.py` và nền tối `scripts/cvat_dark.py` để soát CVAT dễ hơn.
- Phần cộng điểm Xưởng tính năng CVAT: nhóm không làm (tùy chọn, không bị trừ).
