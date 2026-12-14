# Bảng đúng/sai của bộ kiểm tra · Day 27

## Precision theo luật

Số cờ báo dưới đây đã đối chiếu với `flags_01..04.csv` do P2 xuất bằng `ket-qua/thresholds.yaml`: tổng cộng 8 cờ, khớp lần chạy kiểm độc lập của P4. Chỉ chốt precision khi `checked`/`correct` trong cờ khớp với nhật ký xem ảnh. Precision ghi **đúng/đã xem**, không suy từ cờ chưa kiểm.

| Luật                   | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú                                                                                              |
| ---------------------- | -------- | -----: | -----: | ---: | --: | ----------------------- | ---------------------------------------------------------------------------------------------------- |
| calib_step             | 01       |      1 |      1 |    1 |   0 | 1/1                     | P1 xem frame 7–8: cam03 từ khớp sang lệch, xe đỗ/chạy ở frame 8 lệch 19,1/22,2 px; P2 ghi `yes/yes`. |
| moving_only            | 03       |      1 |      1 |    1 |   0 | 1/1                     | P3 xem lại cam05: frame 0 track 7/3 lệch 18,4/1,6 px; frame 9 lệch 9,4/0,2 px. P2 ghi `yes/yes`.     |
| size_plausible         | 04       |      1 |      1 |    1 |   0 | 1/1                     | P4 xem frame 0/cam01: có xe nhưng box 9,50 m, phần xe có LiDAR khoảng 4,77 m; P2 ghi `yes/yes`.     |
| size_drift             | 01       |      1 |      1 |    1 |   0 | 1/1                     | P1 xem frame 9–10: box track 3 dài 4,35→5,44 m, tràn sang xe khác; P2 ghi `yes/yes`.                 |
| yaw_flip               | 03       |      1 |      1 |    1 |   0 | 1/1                     | P3 so frame 5 và 6: track 2 đổi hướng cuboid; cờ đúng.                                               |
| implied_speed          | 03       |      2 |      2 |    2 |   0 | 2/2                     | P3 so frame 11 và 12: track 4 và 6 đổi ID; hai cờ đúng.                                              |
| no_support             | 04       |      1 |      1 |    1 |   0 | 1/1                     | P4 xem frame 4/cam01: box chủ yếu ở khoảng trống, 0 điểm LiDAR; P2 ghi `yes/yes`.                     |
| points_drop (nhánh B)  | 01–04    |      0 |      0 |    0 |   0 | —                       | Không có cờ để xem.                                                                                  |
| height_class (nhánh B) | 01–04    |      0 |      0 |    0 |   0 | —                       | Không có cờ để xem.                                                                                  |

## Độ lệch hình chiếu: xe đỗ và xe chạy theo camera

Số dưới đây được tính từ `residuals()` trong `scripts/fusion_checks_l2.py` trên `sequence_01..04` hiện có, với `ket-qua/thresholds.yaml` đã chốt. Mỗi độ lệch là khoảng cách pixel giữa tâm cuboid 3D chiếu lên ảnh và tâm detection 2D gần nhất trong cổng ghép 120 px. Script phân xe chạy khi tốc độ track > 3,0 m/s. `n` là số quan sát frame × track có phép ghép, **không phải số lượt mở ảnh**.

| Sequence | Camera | Xe đỗ: trung vị px (n) | Xe chạy: trung vị px (n) | Xe chạy trừ xe đỗ, px |
| -------- | ------ | ---------------------: | -----------------------: | --------------------: |
| 01       | cam01  |             2,41 (120) |                2,01 (69) |                 -0,40 |
| 01       | cam03  |             15,84 (80) |               13,28 (69) |                 -2,56 |
| 01       | cam05  |             2,44 (100) |                2,15 (60) |                 -0,29 |
| 02       | cam01  |             1,70 (100) |                2,31 (70) |                 +0,61 |
| 02       | cam03  |              1,60 (60) |                3,06 (71) |                 +1,46 |
| 02       | cam05  |              2,07 (80) |                2,50 (60) |                 +0,43 |
| 03       | cam01  |             2,19 (120) |                1,71 (69) |                 -0,48 |
| 03       | cam03  |              2,05 (80) |                2,23 (69) |                 +0,18 |
| 03       | cam05  |             2,08 (100) |                9,59 (61) |                 +7,51 |
| 04       | cam01  |             2,58 (120) |                2,09 (76) |                 -0,49 |
| 04       | cam03  |              1,79 (60) |                2,92 (76) |                 +1,13 |
| 04       | cam05  |              3,08 (80) |                2,31 (63) |                 -0,77 |

`sequence_01` cam03 lệch ở cả hai nhóm xe; trong frame 10–19, trung vị xe đỗ/xe chạy là 18,52/20,37 px, phù hợp nghi vấn calibration từ khoảng frame 8 mà P1 đã nêu. `sequence_03` cam05 có xe đỗ 2,08 px và xe chạy 9,59 px; chênh 7,51 px phù hợp nghi vấn đồng bộ. Đây là chữ ký **từ số liệu**, cần đối chiếu cờ và CVAT trước khi xác nhận nguyên nhân.

### Chi tiết sequence 04 do P4 phụ trách

| Camera | Xe đỗ: trung vị px (n) | Xe chạy: trung vị px (n) | Xe chạy trừ xe đỗ, px |
| ------ | ---------------------: | -----------------------: | --------------------: |
| cam01  |             2,58 (120) |                2,09 (76) |                 -0,49 |
| cam03  |              1,79 (60) |                2,92 (76) |                 +1,13 |
| cam05  |              3,08 (80) |                2,31 (63) |                 -0,77 |

Theo nửa sequence, cam01 lần lượt có xe đỗ/xe chạy 2,32/2,34 px (frame 0–9) và 2,68/1,88 px (10–19); cam03 là 2,11/2,98 và 1,77/2,36 px; cam05 là 2,98/3,25 và 3,27/1,61 px. Chưa thấy khoảng chênh toàn sequence trên 6 px theo chữ ký `moving_only`. Trung vị toàn sequence có thể che khuất một đoạn lỗi ngắn; chưa kết luận Release trước khi xác nhận cờ và xem phạm vi frame.

## Ưu tiên kiểm chứng sequence 04

Đây là **hai cờ chính thức trong `flags_04.csv`**: `size_plausible` chỉ ra track 5 ở frame 0–19 (`l=9,50 m`, khoảng xe con 3,0–6,0 m); `no_support` chỉ ra track 90 ở frame 4–11 (`<10` điểm LiDAR trong box). Hai luật nhánh B `points_drop` và `height_class` không sinh cờ trên sequence này với ngưỡng đã chốt.

Kiểm tra số điểm LiDAR trong box bằng cùng hàm của bộ luật: track 5 có **357–386 điểm/frame** trong đủ 20 frame, nên vấn đề là kích thước hoặc lớp xe, không phải thiếu hỗ trợ LiDAR; 9 track xe còn lại (không tính track 90) dài trung vị **4,25–4,79 m**. Track 90 có **0 điểm/frame trong cả 8 frame 4–11**. Phần đối chiếu ảnh gốc và hình chiếu cho hai track nằm ngay dưới đây.

P3 đã ghi trước hai lượt `sequence_04` frame 0/cam01/track 5 và frame 4/cam01/track 90 vào `audit_log.csv`. P4 đã mở job CVAT local ở đúng hai frame, xem cuboid chiếu trên `cam01` và đối chiếu với ảnh gốc, detection 2D, phép chiếu từ calibration và điểm LiDAR:

- **Track 5, frame 0:** box 3D dài 9,50 m; phần điểm LiDAR phía trên mặt đường trong box chỉ trải khoảng 4,77 m theo trục dài. Có xe thật tại vùng hình chiếu và 378 điểm LiDAR hỗ trợ, nhưng chiều dài nhãn vượt xe khoảng 4,73 m. Cờ `size_plausible` được bằng chứng ảnh + LiDAR ủng hộ; nghi lỗi kích thước cuboid (`LBL`), không phải box ma.
- **Track 90, frame 4:** vùng box chiếu lên `cam01` là x≈1297–1466, y≈518–597, chủ yếu ở khoảng trống giữa hai xe; 0 điểm LiDAR phía trên mặt đường trong box, và detection 2D gần tâm nhất cách 157,3 px (> cổng ghép 120 px). Cờ `no_support` được bằng chứng ảnh + LiDAR ủng hộ; nghi box ma (`LBL` hoặc `MDL`, tùy nguồn tạo nhãn).

Trong CVAT, mục có thuộc tính `track_id=5` hiển thị `L=9,5 m` ở frame 0. Ở frame 4, mục số 11 của giao diện có thuộc tính `track_id=90`; cuboid của mục này nằm chủ yếu trong khoảng trống giữa xe vàng xanh và xe đỏ. Số thứ tự mục của CVAT khác `track_id` trong dữ liệu. P3 đã hoàn thiện `finding` trong `audit_log.csv` và P2 ghi `checked=yes, correct=yes` cho cả hai cờ trong `flags_04.csv`, nên precision ở bảng trên đã chốt theo nhật ký và lượt xem CVAT. Không đưa ảnh hoặc ảnh chụp vào repo.

Hai lượt trên đã được ghi trước khi mở ảnh; xem lại chính các ảnh này để đối chiếu trong CVAT không tiêu thêm quỹ lượt.

## Sequence sạch và điều chỉnh ngưỡng

`sequence_02` có 0 cờ ở cả 8 luật (6 luật gốc và 2 luật nhánh B). Để chắc đây là sequence sạch thật chứ không phải do ngưỡng quá lỏng, nhóm (P1) kiểm khoảng cách tới ngưỡng: lệch calibration tối đa 0.24° (ngưỡng 0.5°), chênh xe chạy − xe đỗ tối đa 4.5 px (cam03 frame 1, ngưỡng 6.0), size_cv = 0 và yaw jump = 0° ở cả 10 track, bước nhảy tâm tối đa 13.6 m/s (ngưỡng 30), không track nào có frame < 10 điểm LiDAR. Chạy lại seq02 với bộ ngưỡng siết (`moving_px` 4.0, `v_max_car_ms` 15, `size_cv` 0.01) vẫn 0 cờ, nên giữ nguyên ngưỡng, không hạ thêm để "kiếm cờ" trên seq02. Điều chỉnh đã làm so với mặc định (đều dựa trên phân bố 4 sequence, trước tag `lock-d27`): `moving_speed_ms` 1.0 → 3.0 (xe đỗ có tốc độ nhiễu tới 0.75 m/s, quá sát 1.0; số cờ 01..04 không đổi, chỉ tăng biên an toàn), `yaw_jump_deg` 120 → 90, `v_max_car_ms` 50 → 30 (gấp ~2 lần xe nhanh nhất 14.1 m/s). Không sửa ngưỡng sau tag `lock-d27`.

## Sequence 05 (hold-out, sau tag `lock-d27`)

Chạy một lần với ngưỡng đã khóa (commit `26b2fe2`), 3 cờ, xác nhận bằng 6 lượt đã ghi trong `audit_log.csv` (P5):

| Luật | Camera / track | Frame | Đã xem | Đúng | Precision | Bằng chứng |
| --- | --- | --- | ---: | ---: | --- | --- |
| calib_step | cam01 | 12–19 | 1 | 1 | 1/1 | Xe đỗ track 4: 2,9 px (frame 11) → 14,6 px (frame 12); xe chạy track 9: 11,4 px cùng chiều. Trung vị cam01 xe đỗ/xe chạy 2,3/2,1 px (frame 0–11) → 13,4/12,4 px (12–19); cam03, cam05 ≈ 2 px → calibration (`SNS`). |
| implied_speed | track 3, 8 | 14–15 | 2 | 2 | 2/2 | Từ frame 15 track 3 nhận quỹ đạo xe chạy (x 14,3 → 13,6 m), track 8 nằm ở vị trí xe đỗ (x 18,9, y −6,1 m, dài 4,40 m) → đổi ID (`LBL`). |

Tổng cộng 01–05: **11/11** cờ đúng trên **22/30** lượt mở ảnh.
