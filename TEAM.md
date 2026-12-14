# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): N036
- Lớp / Level: L2
- Nhánh thực hiện: B
- Repo nhóm: `K5-L2-DAY27-N036-FusionAudit`

## Thành viên

Điền đầy đủ thành viên (4–5 người). Dùng cột `Bí danh` (`P1` … `P5`) khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------- | ------- |
|   1 | Nguyễn Việt Anh | 2A202603095 | ngvietanh240605@gmail.com | P1      | Trưởng guideline (chốt ngưỡng `thresholds.yaml`, ghi lý do từ phân bố) |
|   2 | Huỳnh Ngọc Gia Hân | 2A20260318 | huynh.han.ctc@gmail.com    | P2      | Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, giữ tên tệp) |
|   3 | Trần Anh Tùng | 2A202603280 | trantung110604@gmail.com | P3      | Trưởng nhật ký (`audit_log.csv`, giữ quỹ 30 lượt; kiêm Điều phối nếu nhóm 4) |
|   4 | Nguyễn Thanh Phong | 2A202603119 | phongtrieu2048@gmail.com | P4      | Trưởng QC (`qc6.csv`, kiểm mỗi nhận định có một con số) |
|   5 | Chu Thiên Phú | 2A202603114 | chuphu2004@gmail.com | P5      | Điều phối (giữ giờ, 5 slide) |

Chia sequence 01–04 cho các máy: một sequence chỉ nằm trên một máy CVAT; ai mở ảnh của sequence nào thì sang máy đó. Trưởng nhật ký là người duy nhất ghi `audit_log.csv` để quỹ 30 lượt không bị đếm trùng.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ track: 4 (0,36 m/s) · lệch hình chiếu frame 0: cam01 1,6 px, cam03 1,3 px, cam05 2,9 px → LiDAR, ảnh, cuboid khớp
- Xe chạy track: 7 (13,05 m/s) · lệch frame 0: cam01 0,8 px, cam03 3,0 px, cam05 2,3 px → khớp
- Nhân chứng đang bất đồng (nếu có): không có ở frame 0 (mọi track ≤ 3,4 px trên cả 3 camera). Nhưng trung vị cả sequence của cam03 là 15,8 px (xe đỗ) và 13,3 px (xe chạy), so với ~2 px ở cam01/cam05: cam03 lệch đều cả xe đỗ lẫn xe chạy ở frame sau → nghi calibration, cần soát ở T3.

## Cá nhân

Mỗi thành viên tạo một báo cáo riêng trong `report/team/` theo dạng:

```text
report/team/MSSV_HoTen.md
```

Ví dụ: `report/team/2A20260001_NguyenVanAn.md`.
