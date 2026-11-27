# Product B — Backlog, GitHub Project và báo cáo tiến độ (LAB-5)

**Dự án:** Product B — hệ thống kho lạnh 3 dải nhiệt (khách hư cấu) · **Mã học viên:** [[mã học viên]] · **Đề:** Product B

## Tổng quan

- Backlog break từ bản LAB-4 nộp ngày [[ngày nộp LAB-4]] (folder `specs`: 8 screen spec, business rules, ERD, 9 ADR).
- PREMISE.md: **có thay đổi** so với LAB-4: 5 thay đổi spec, 5 giả định, 2 hướng chốt.
- 14 epic · 89 issue · 43 sub-issue.
- Sprint giả lập đã chạy: **Sprint 1** (2026-11-30 → 2026-12-11).

## Link

| Mục | Link |
|---|---|
| Repo (public) | [[https://github.com/<user>/productb-lab5]] |
| GitHub Project (public) | [[https://github.com/users/<user>/projects/<số>]] |
| Báo cáo HTML skill chấm SWP | `swp-report/` (chờ Sun Estimate skill, xem estimate.md) |

Đã mở thử repo và Project bằng cửa sổ ẩn danh: [[ghi ngày đã kiểm]].

## Cấu trúc repo

| File / thư mục | Nội dung |
|---|---|
| `README.md` | Tổng quan, link, cấu trúc, ánh xạ spec → epic |
| `PREMISE.md` | Backlog khác bản LAB-4 ở đâu: spec thêm/bỏ/sửa, giả định, hướng chốt |
| `task-breakdown.md` | Nguyên tắc chia task, spec → issue, hạng mục giờ lái 2024, chỗ hở của spec |
| `estimate.md` | Kiểm SWP, cách quy ra giờ, tổng theo epic, so với LAB-1 |
| `progress-report.md` | Trạng thái, burndown, rủi ro trễ của Sprint 1 (giả lập) |
| `AI-report.md` | Cách dùng AI, cách review, điểm đặc biệt |
| `swp-report/` | Báo cáo HTML của skill chấm SWP (chờ skill) |
| `backlog/backlog.csv`, `backlog/backlog.json` | Backlog đầy đủ: nguồn dữ liệu để tạo issue trên Project |
| `scripts/` | Script tạo issue / sub-issue / Project / field (`create_project.py`), ghi SWP (`update_swp.py`), điền số issue vào tài liệu (`fill_numbers.py`) |
| `img/burndown-sprint1.png` | Biểu đồ burndown Sprint 1 |

## Spec → epic

| Spec (mã/file LAB-4, hoặc dòng PREMISE) | Epic trên Project (#số — tên) | Ghi chú |
|---|---|---|
| `06_detail-design/screens/SCR-COM-01_login.md` | #[E01] — Nền tảng, xác thực & phân quyền | Thông báo lỗi tách theo loại (rút kinh nghiệm deploy LAB-2) |
| `06_detail-design/common-spec.md` §2 (7 role) | #[E01] — Nền tảng, xác thực & phân quyền | Ma trận quyền ở API + RLS |
| `06_detail-design/screens/SCR-MST-02_customer-sku-agreements.md` | #[E02] — Master & phiên bản chính sách | AGR-008/014 chưa chốt quy tắc → BUSINESS-REVIEW |
| `04_adr/ADR-005` (quy tắc có phiên bản) | #[E02] — Master & phiên bản chính sách | Ngưỡng 3 dải nhiệt, quy tắc giờ lái theo phiên bản |
| `06_detail-design/screens/SCR-REC-02_receiving-inspection.md` | #[E03] — Nhập hàng (kiểm hàng nhập) | Ngoài dải nhiệt → tự cách ly; mã bò 10 số, nơi SX gạo |
| `06_detail-design/business-rules.md` §1 | #[E04] — Tồn kho & 3 dải nhiệt | 3 dải nhiệt: 15–25°C / 0–5°C / ≤ −18°C |
| `06_detail-design/screens/SCR-INV-02_lot-detail.md` | #[E04] — Tồn kho & 3 dải nhiệt | Máy trạng thái lô, lịch sử append-only |
| `06_detail-design/screens/SCR-OUT-03_allocation.md`, `business-rules.md` §2–5 | #[E05] — Hạn dùng & phân bổ (日付逆転) | 賞味/消費期限, 1/3–1/2 là tập quán, 日付逆転 theo khách–SKU |
| `06_detail-design/screens/SCR-OUT-06_outbound-inspection.md` | #[E06] — Xuất hàng (kiểm hàng xuất) | Kiểm tra lại 日付逆転 trong transaction |
| `04_adr/ADR-009`, PREMISE LAB-4 §4 | #[E07] — Giao hàng & POD (app tài xế) | App tài xế PWA, POD offline |
| `06_detail-design/screens/SCR-SCH-02_route-compliance.md`, `business-rules.md` §6 | #[E08] — Lập tuyến & giới hạn giờ lái xe tải 2024 | **Giới hạn giờ lái xe tải từ 2024** — tách epic riêng |
| `06_detail-design/screens/SCR-TMP-03_temperature-alarms.md` | #[E09] — Nhiệt độ & HACCP | Alarm SLA 15 phút |
| `06_detail-design/business-rules.md` §7 | #[E10] — Truy xuất & thu hồi | Truy xuất gạo/bò bắt buộc theo luật |
| `01_screen-list` (màn hình báo cáo), PREMISE LAB-4 §4 | #[E11] — Báo cáo & kiểm toán | — |
| `03_architecture/architecture.md` §4 | #[E12] — Tích hợp & lưu trữ | Các tích hợp đang mock |
| `05_database/database-design.md`, `seed.sql` | #[E13] — Di chuyển dữ liệu | — |
| `03_architecture/architecture.md` §3, §5 | #[E14] — NFR, kiểm thử & vận hành | — |
| PREMISE.md P-1 … P-5 (thay đổi khi break) | #[E01] — Nền tảng, xác thực & phân quyền, #[E02] — Master & phiên bản chính sách, #[E03] — Nhập hàng (kiểm hàng nhập), #[E05] — Hạn dùng & phân bổ (日付逆転), #[E08] — Lập tuyến & giới hạn giờ lái xe tải 2024 | Xem PREMISE.md |
