# Phân công · Day 27 · Nhóm N036 (5 người)

Vai trò khớp với [TEAM.md](TEAM.md) (`P1`…`P5`). Môi trường (Python, CVAT, dữ liệu) chỉ chạy trên **một máy chung**, thành viên không cần cài đặt gì. Mỗi người phụ trách phân tích một sequence; cần mở ảnh thì báo P3 ghi nhật ký rồi xem trên máy chung.

| Người | Vai trò | Sequence phụ trách | Tệp chịu trách nhiệm |
| --- | --- | --- | --- |
| P1 · Việt Anh | Trưởng guideline | `sequence_01` | `ket-qua/thresholds.yaml` (6 ngưỡng + `# lý do:`), phần điều chỉnh ngưỡng trong `check_report.md` |
| P2 · Hân | Người chạy lệnh | `sequence_02` | `ket-qua/track_health_01..04.csv`, `ket-qua/flags_01..04.csv` (cột `checked`/`correct`), `ket-qua/flags_holdout.csv` |
| P3 · Tùng | Trưởng nhật ký | `sequence_03` | `ket-qua/audit_log.csv` — **người duy nhất ghi**, giữ quỹ 30 lượt (≤3/track, ≤10/sequence) |
| P4 · Phong | Trưởng QC | `sequence_04` | `ket-qua/qc6.csv`, `ket-qua/decision.md`, bảng precision "đúng/đã xem" trong `check_report.md` |
| P5 · Phú | Điều phối | `sequence_05` (hold-out, sau tag) | Giữ giờ, `ket-qua/present.pdf` (5 slide), `report/team/group_report.md`, tag `lock-d27`; điểm cộng `ket-qua/cvat_features.md` |

**Phần thêm của nhánh B** (làm trong T3, xong trước phút 80 để vào tag `lock-d27`):

- **Hân (P2):** thêm 2 luật mới vào `scripts/fusion_checks_l2.py` theo `rule_template()` (gợi ý: số điểm LiDAR trong box giảm đột ngột; chiều cao box bất thường theo lớp), chạy lại cờ 01..04.
- **Phong (P4):** bảng độ lệch trung vị xe đỗ / xe chạy theo từng camera (cam01, cam03, cam05) trong `ket-qua/check_report.md`.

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

## Việc của P5 · Phú (máy chung chạy toàn bộ lệnh)

Trước buổi: venv `.venv` (Python 3.11), CVAT v2.85.0 ở `localhost:8080`, thư mục `../d27-cvat/` đã sẵn. Mọi lệnh dưới đây chạy bằng `.venv/bin/python` từ gốc repo.

- [ ] **Đầu buổi:** giải nén `day27_practice.zip` vào `data/`, chạy `check_setup.py --data data --cvat-url http://localhost:8080`.
- [ ] **T1:** `build_cvat_task.py` + `push_cvat_labels.py create --group N036` cho `sequence_01..04`; nhắc cả nhóm điền họ tên + MSSV trong `TEAM.md`; chạy `labkit --checkpoint team`.
- [ ] **Phút 40:** `labkit --checkpoint thresholds`.
- [ ] **Phút 80:** `labkit --checkpoint flags` → `git add TEAM.md ket-qua` → commit → `git tag lock-d27` → `git push origin HEAD` → `git push origin lock-d27`. Báo coach để nhận `day27_holdout_seq05.zip`.
- [ ] **T4:** nạp `sequence_05` lên CVAT, xác nhận cờ hold-out bằng quỹ lượt còn lại (qua Tùng).
- [ ] **T5:** điền `report/team/group_report.md`; xuất `ket-qua/present.pdf`; nếu kịp thì làm `ket-qua/cvat_features.md` (đã chép sẵn mẫu); `labkit --checkpoint submit`; push.
- [ ] **Trước nộp:** repo đúng tên `K5-L2-DAY27-N036-FusionAudit`, để public, mở bằng cửa sổ ẩn danh kiểm.

**Khung 5 slide** (mỗi kết luận một con số, không dán ảnh dữ liệu):

1. Ngưỡng và lý do (từ `thresholds.yaml`) — Việt Anh cấp số.
2. Một cờ đúng, một cờ sai, kèm số (từ `flags_0N.csv`, `audit_log.csv`) — Hân, Tùng cấp số.
3. Calibration hay đồng bộ: px trung vị xe đỗ vs xe chạy theo camera (từ `check_report.md`) — Phong cấp số.
4. Kết quả sequence 05 (từ `flags_holdout.csv`).
5. Quyết định và điều kiện mở lại (từ `decision.md`) — Phong cấp số.
