# Phân công · Day 27 · Nhóm N036 (5 người)

Vai trò khớp với [TEAM.md](TEAM.md) (`P1`…`P5`). Môi trường (Python, CVAT, dữ liệu) chỉ chạy trên **một máy chung**, thành viên không cần cài đặt gì. Mỗi người phụ trách phân tích một sequence; cần mở ảnh thì báo P3 ghi nhật ký rồi xem trên máy chung.

| Bí danh | Vai trò | Sequence phụ trách | Tệp chịu trách nhiệm |
| --- | --- | --- | --- |
| P1 | Trưởng guideline | `sequence_01` | `ket-qua/thresholds.yaml` (6 ngưỡng + `# lý do:`), phần điều chỉnh ngưỡng trong `check_report.md` |
| P2 | Người chạy lệnh | `sequence_02` | `ket-qua/track_health_01..04.csv`, `ket-qua/flags_01..04.csv` (cột `checked`/`correct`), `ket-qua/flags_holdout.csv` |
| P3 | Trưởng nhật ký | `sequence_03` | `ket-qua/audit_log.csv` — **người duy nhất ghi**, giữ quỹ 30 lượt (≤3/track, ≤10/sequence) |
| P4 | Trưởng QC | `sequence_04` | `ket-qua/qc6.csv`, `ket-qua/decision.md`, bảng precision "đúng/đã xem" trong `check_report.md` |
| P5 | Điều phối | `sequence_05` (hold-out, sau tag) | Giữ giờ, `ket-qua/present.pdf` (5 slide), `report/team/group_report.md`, tag `lock-d27`; điểm cộng `ket-qua/cvat_features.md` |

**Mọi người:** tự viết `report/team/<MSSV>_<HoTen>.md` (chép từ `report/team/MSSV_HoTen.md`, đủ 3 câu Exit ticket) và tự nộp URL fork lên LMS.

## Theo chặng

| Phút | Task | Ai làm gì |
| --- | --- | --- |
| 0–15 | T1 Ba nhân chứng | Cả nhóm điền `TEAM.md`. Cả nhóm cùng xem `seq01` frame 0 trên máy chung, P1 ghi mục T1 trong `TEAM.md`. |
| 15–40 | T2 Ngưỡng | P2 xuất bảng sức khỏe 01..04. P1 đọc phân bố cả 4 sequence, chốt `thresholds.yaml` (giữ `calib_deg: 0.5`). P4 soát mỗi lý do có con số. |
| 40–80 | T3 Cờ | P2 xuất cờ 01..04. Mỗi người xác nhận cờ trên sequence mình phụ trách (≥3 cờ/luật), **báo P3 trước khi mở ảnh**. P3 ghi `audit_log.csv`, P2 điền `checked`/`correct`. P4 viết precision + bảng xe đỗ/xe chạy (px trung vị) trong `check_report.md`. |
| 80 | Khóa | P5 chốt hồ sơ T1–T3, gắn tag `lock-d27`. **Không ai sửa ngưỡng sau tag.** |
| 80–95 | T4 Hold-out | P2 chạy **một lần** trên `sequence_05`. P5 xác nhận cờ seq05 bằng quỹ lượt còn lại (qua P3). |
| 95–135 | T5 Quyết định | P4 viết `qc6.csv` + `decision.md` (đơn vị nhỏ nhất, Hold/Rework có `condition`). P1–P3 cấp bằng chứng số cho từng dòng. P5 làm `group_report.md` + 5 slide. Mọi người viết báo cáo cá nhân. P5 soát đủ tệp nộp. |
| 135–180 | T6 Trình bày | P5 dẫn 6′; mỗi người trả lời chất vấn phần mình giữ. |

## Quy tắc Git để không đè nhau

- Mỗi người chỉ sửa tệp mình chịu trách nhiệm; `audit_log.csv` chỉ P3 sửa.
- `git pull --rebase` trước khi `git push`.
- Không commit `data/`, zip CVAT, ảnh, mật khẩu (`git status --short` trước khi commit).
