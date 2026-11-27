# -*- coding: utf-8 -*-
import json, csv, os
from collections import defaultdict
from backlog import EPICS, CLARIFY
from sprint import SPRINT, STATUS, BLOCKED, REMAIN
IT=json.load(open("backlog.json")); BY={i["key"]:i for i in IT}
T=lambda k: f"#[{k}]"   # token replaced by real issue number after create_project.py runs
EN={e[0]:e[2] for e in EPICS}
issues=[i for i in IT if i["type"]=="issue"]; subs=[i for i in IT if i["type"]=="sub"]
os.makedirs("backlog",exist_ok=True)
with open("backlog/backlog.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["key","type","epic","parent","title","hours","owner","labels","iteration","status"])
    for i in IT: w.writerow([i["key"],i["type"],i["epic"],i["parent"] or "",i["title"],i["hours"],i["owner"],";".join(i["labels"]),SPRINT["name"] if i["key"] in STATUS else "",STATUS.get(i["key"],"Todo")])
W=lambda n,s: open(n,"w").write(s.strip()+"\n")

# ---------- README ----------
spec_rows=[
("`06_detail-design/screens/SCR-COM-01_login.md`","E01","Thông báo lỗi tách theo loại (rút kinh nghiệm deploy LAB-2)"),
("`06_detail-design/common-spec.md` §2 (7 role)","E01","Ma trận quyền ở API + RLS"),
("`06_detail-design/screens/SCR-MST-02_customer-sku-agreements.md`","E02","AGR-008/014 chưa chốt quy tắc → BUSINESS-REVIEW"),
("`04_adr/ADR-005` (quy tắc có phiên bản)","E02","Ngưỡng 3 dải nhiệt, quy tắc giờ lái theo phiên bản"),
("`06_detail-design/screens/SCR-REC-02_receiving-inspection.md`","E03","Ngoài dải nhiệt → tự cách ly; mã bò 10 số, nơi SX gạo"),
("`06_detail-design/business-rules.md` §1","E04","3 dải nhiệt: 15–25°C / 0–5°C / ≤ −18°C"),
("`06_detail-design/screens/SCR-INV-02_lot-detail.md`","E04","Máy trạng thái lô, lịch sử append-only"),
("`06_detail-design/screens/SCR-OUT-03_allocation.md`, `business-rules.md` §2–5","E05","賞味/消費期限, 1/3–1/2 là tập quán, 日付逆転 theo khách–SKU"),
("`06_detail-design/screens/SCR-OUT-06_outbound-inspection.md`","E06","Kiểm tra lại 日付逆転 trong transaction"),
("`04_adr/ADR-009`, PREMISE LAB-4 §4","E07","App tài xế PWA, POD offline"),
("`06_detail-design/screens/SCR-SCH-02_route-compliance.md`, `business-rules.md` §6","E08","**Giới hạn giờ lái xe tải từ 2024** — tách epic riêng"),
("`06_detail-design/screens/SCR-TMP-03_temperature-alarms.md`","E09","Alarm SLA 15 phút"),
("`06_detail-design/business-rules.md` §7","E10","Truy xuất gạo/bò bắt buộc theo luật"),
("`01_screen-list` (màn hình báo cáo), PREMISE LAB-4 §4","E11","—"),
("`03_architecture/architecture.md` §4","E12","Các tích hợp đang mock"),
("`05_database/database-design.md`, `seed.sql`","E13","—"),
("`03_architecture/architecture.md` §3, §5","E14","—"),
("PREMISE.md P-1 … P-5 (thay đổi khi break)","E01, E02, E03, E05, E08","Xem PREMISE.md"),
]
W("README.md",f"""
# Product B — Backlog, GitHub Project và báo cáo tiến độ (LAB-5)

**Dự án:** Product B — hệ thống kho lạnh 3 dải nhiệt (khách hư cấu) · **Mã học viên:** [[mã học viên]] · **Đề:** Product B

## Tổng quan

- Backlog break từ bản LAB-4 nộp ngày [[ngày nộp LAB-4]] (folder `specs`: 8 screen spec, business rules, ERD, 9 ADR).
- PREMISE.md: **có thay đổi** so với LAB-4: 5 thay đổi spec, 5 giả định, 2 hướng chốt.
- {len(EPICS)} epic · {len(issues)} issue · {len(subs)} sub-issue.
- Sprint giả lập đã chạy: **{SPRINT['name']}** ({SPRINT['start']} → {SPRINT['end']}).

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
""" + "\n".join(f"| {s} | " + ", ".join(f"{T(e.strip())} — {EN[e.strip()]}" for e in ep.split(",")) + f" | {n} |" for s,ep,n in spec_rows))

# ---------- PREMISE ----------
W("PREMISE.md","""
# PREMISE — Backlog LAB-5 khác bản LAB-4 ở đâu

## 1. Spec thêm / bỏ / sửa so với LAB-4

| # | Spec (mã/file) | Thêm/Bỏ/Sửa | Trước → sau | Vì sao | Issue bị ảnh hưởng |
|---|---|---|---|---|---|
| P-1 | `SCR-OUT-03_allocation.md` item 4, `database-design.md` (bảng `orders`) | Sửa | "Đơn vào trạng thái BUSINESS-REVIEW" → BUSINESS-REVIEW là **trạng thái tính toán** khi xem phân bổ, không lưu ở `orders.status` | Khi break F-ALC-05 phát hiện `orders.status` chỉ có new/allocated/dispatched: spec và schema mâu thuẫn | #[F-ALC-05.3] |
| P-2 | `common-spec.md` §2, `01_screen-list` (SCR-ADM-01) | Thêm | Ma trận quyền 7 role, không có màn hình gán role → thêm màn hình quản trị người dùng/role | Không có chỗ gán role thì không test được cột "Phân quyền hiển thị" của 8 screen spec (user mới mặc định admin) | #[F-COM-02.3], #[F-COM-02.4] |
| P-3 | `database-design.md` §4 (`driver_duty_actuals`) | Sửa | Bảng target → đưa vào backlog gần | Không có dữ liệu thực tế nhiều ngày thì không kiểm được 284h/tháng, 3.300h/năm, 960h tăng ca (ràng buộc giờ lái 2024, `business-rules.md` §6) | #[F-SCH-08.1], #[F-SCH-08.2] |
| P-4 | `ADR-005` | Sửa | Quy tắc giờ lái là hằng số trong code (target chuyển bảng) → làm `policy_versions` ngay ở epic E02 | Tuyến lưu `rules_version` nhưng không có bảng để tra ngưỡng của version đó: không tái hiện được kết quả kiểm tra cũ | #[F-MST-07.1], #[F-MST-07.3] |
| P-5 | `SCR-REC-02` item 15, `architecture.md` | Thêm | Ảnh chứng từ "target", không nói nơi lưu → lưu Supabase Storage bucket private, hash SHA-256 lưu cùng lô | Chỗ hở phát hiện khi break: không có nơi lưu thì không estimate được | #[F-REC-02.2] |

## 2. Giả định bổ sung

| # | Giả định | Chỗ spec/RFP để ngỏ | Ảnh hưởng tới issue/estimate |
|---|---|---|---|
| A-1 | Sprint 10 ngày làm việc; team giả định PL, BA, BE1, BE2, FE1, QA1; 6 giờ hiệu dụng/người/ngày | LAB-4 không định nghĩa team và độ dài sprint | Iteration trên Project; capacity Sprint 1 ≈ 240 giờ (BE1, BE2, FE1, QA1) |
| A-2 | Thiết bị dùng chung ở cửa kho tự khoá sau 5 phút không thao tác | `common-spec.md`, NFR-SEC-02 không nêu số phút | #[F-COM-03] |
| A-3 | Feature đã chạy trong prototype chỉ còn 40% công (hoàn thiện, role, test) | LAB-4 không ước lượng phần còn lại | estimate.md §3 |
| A-4 | Chưa áp dụng ngoại lệ giờ lái (đường dài, nghỉ chia, 2 tài xế, phà) cho tới khi có trả lời | `business-rules.md` §6 (Q15) | #[F-SCH-03] không gồm ngoại lệ; nếu có thêm ~15–25 MD (ước tính LAB-1); issue làm rõ #[Q-01] |
| A-5 | "Tuần" khi đếm số lần 拘束時間 > 14h là tuần lịch Thứ Hai – Chủ Nhật | `business-rules.md` §6 chỉ ghi "tối đa 2 lần/tuần" | #[F-SCH-03.3] |

## 3. Hướng đã chốt

| Vấn đề | Các phương án ở LAB-4 | Phương án chốt | Vì sao |
|---|---|---|---|
| Vi phạm cửa sổ giao (Q10) | Chặn cứng (prototype, PREMISE LAB-4) / override có phê duyệt (đề xuất LAB-1) | Chặn cứng; override chỉ là issue làm rõ #[Q-03], chưa estimate | Chưa có trả lời của khách; chặn cứng không làm hỏng hàng giao cho chuỗi bán lẻ |
| App tài xế (ADR-009 "Proposed") | PWA có hàng đợi offline / native app | PWA; PoC trên thiết bị MDM trước khi làm POD | RFP loại native app; PoC xác định rủi ro đồng bộ nền trên iOS |
""")

# ---------- task-breakdown ----------
def keys(pref): return ", ".join(T(i["key"]) for i in IT if i["key"].startswith(pref) and i["type"]!="epic")
sb=[
("SCR-COM-01","E01",f"{T('F-COM-01')} → {keys('F-COM-01.')}; {T('F-COM-03')}","Nút SSO cần IdP của khách: sub-issue SSO đã tạo nhưng chưa xếp sprint"),
("common-spec §2 (role)","E01",f"{T('F-COM-02')} → {keys('F-COM-02.')}","—"),
("SCR-MST-02","E02",f"{T('F-MST-02')} → {keys('F-MST-02.')}; {T('F-MST-08')}","—"),
("ADR-005, business-rules §6 (phiên bản)","E02",f"{T('F-MST-07')} → {keys('F-MST-07.')}","—"),
("SCR-REC-02","E03",f"{T('F-REC-02')} → {keys('F-REC-02.')}; {T('F-REC-04')}, {T('F-REC-05')}, {T('F-REC-07')}","—"),
("SCR-INV-02","E04",f"{T('F-INV-05')} → {keys('F-INV-05.')}","—"),
("SCR-OUT-03","E05",f"{T('F-ALC-02')}, {T('F-ALC-04')}, {T('F-ALC-05')}, {T('F-ALC-06')} và sub-issue","Override có phê duyệt (Q10): chưa thành issue làm việc, chỉ có {T('Q-03')}".replace("{T('Q-03')}",T('Q-03'))),
("SCR-OUT-06","E06",f"{T('F-OUT-03')} → {keys('F-OUT-03.')}; {T('F-OUT-04')} → {keys('F-OUT-04.')}","POD thật: thuộc E07"),
("SCR-SCH-02, business-rules §6","E08",f"{T('F-SCH-03')} → {keys('F-SCH-03.')}; {T('F-SCH-04')}; {T('F-SCH-08')} → {keys('F-SCH-08.')}; {T('Q-01')}, {T('Q-02')}","Ngoại lệ giờ lái: chờ Q15 nên chưa có issue làm việc"),
("SCR-TMP-03","E09",f"{T('F-TMP-03')} → {keys('F-TMP-03.')}; {T('F-TMP-01')}","Khoá lô khi có alarm: chờ Q23 ({T('Q-04')})".replace("{T('Q-04')}",T('Q-04'))),
("01_screen-list: 54 màn hình chưa có detail design","E02–E13","Mỗi feature LAB-1 = 1 issue (chưa chia sub-issue)","Chia sub-issue khi viết detail design của màn hình đó, trước sprint đưa vào"),
("architecture §3, §5 (NFR)","E14",keys("N-"),"—"),
]
drv=[i for i in IT if "driver-hours-2024" in i["labels"] and i["type"]!="epic"]
W("task-breakdown.md","""
# Task breakdown — Product B

## 1. Nguyên tắc chia task

- **Ba cấp trên GitHub Project:**
  - **Epic** = một nhóm chức năng (FG) của LAB-1, cộng epic NFR. Là issue gắn nhãn `epic`.
  - **Issue** = một feature của LAB-1, hoặc một việc làm rõ (`clarify`) / NFR. Là sub-issue của epic.
  - **Sub-issue** = một việc làm được trong ≤ 3 ngày (≤ 24 giờ), do 1 người làm, kiểm được độc lập. Là sub-issue của issue.
- **Độ hạt, dừng chia khi:** việc ≤ 24 giờ và có tiêu chí xong rõ ràng.
- **Khi nào tách sub-issue:**
  - Feature có detail design LAB-4.
  - Feature chịu ràng buộc đặc thù (giờ lái 2024).
  - Feature > 24 giờ sẽ vào sprint gần.

  54 màn hình chưa có detail design giữ ở cấp issue, chia khi viết spec.
- **Định nghĩa xong:**
  - Code merge vào `main`, có unit test cho logic domain.
  - Đạt tiêu chí trong mục 3 / mục 6 của screen spec tương ứng.
  - Deploy lên Vercel và QA kiểm trên môi trường thật.
  - Message và quyền khớp spec.
- **Trên Project:**
  - Field **Iteration** = sprint.
  - **Status** = Todo / In Progress / Done; việc bị chặn gắn nhãn `blocked`.
  - **Người phụ trách (giả định)** = vai trò.
  - **SWP** = điểm đã review (chờ skill).
  - **Giờ ước lượng** = giờ theo estimate.md.

## 2. Spec → issue

| Spec | Epic | Issue / sub-issue | Phần spec chưa thành issue và vì sao |
|---|---|---|---|
""" + "\n".join(f"| {a} | {T(b) if b.startswith('E') and len(b)==3 else b} | {c} | {d} |" for a,b,c,d in sb) + """

## 3. Hạng mục chịu ràng buộc đặc thù: giới hạn giờ lái xe tải từ 2024

Tất cả nằm trong epic """ + T("E08") + """ và gắn nhãn `driver-hours-2024` để lọc riêng trên Project.

| Ràng buộc | Issue | Vì sao tách riêng |
|---|---|---|
""" + "\n".join(f"| {r} | {k} | {y} |" for r,k,y in [
("Lái liên tục ≤ 4h, gián đoạn tổng ≥ 30 phút (mỗi mảnh ≥ 10 phút)", f"{T('F-SCH-04')}, {T('F-SCH-04.1')}", "Đã có trong prototype nhưng quy tắc mảnh 10 phút và \"bốc dỡ không phải nghỉ\" cần test riêng"),
("拘束時間 ngày 13h / tối đa 15h, > 14h tối đa 2 lần/tuần", f"{T('F-SCH-03.3')}", "Cần dữ liệu nhiều ngày, logic khác hẳn kiểm tra trong ngày"),
("休息期間 11h cơ bản / tối thiểu 9h", f"{T('F-SCH-03.1')}", "Liên quan 2 tuyến của 2 ngày liền nhau"),
("Lái TB 2 ngày ≤ 9h, TB 2 tuần ≤ 44h/tuần", f"{T('F-SCH-03.2')}", "Cửa sổ trượt, cần dữ liệu thực tế"),
("284h/tháng, 3.300h/năm, tăng ca 960h/năm", f"{T('F-SCH-08.1')}, {T('F-SCH-08.2')}, {T('F-SCH-08.3')}, {T('F-SCH-08.4')}", "Cần bảng thực tế và số dư đầu kỳ (Q18); effort lớn nhất của epic"),
("Ngưỡng theo phiên bản, tuyến gắn version khi publish", f"{T('F-MST-07.1')}, {T('F-MST-07.3')}, {T('F-SCH-05')}", "Quy định có thể đổi; phải tái hiện được kết quả cũ"),
("Đối chiếu nguồn chính thức (OPS-LAW-01)", f"{T('F-SCH-03.4')}", "Ngưỡng hiện là bản tóm tắt; sai ngưỡng là sai pháp luật"),
("Ngoại lệ (đường dài, nghỉ chia, 2 tài xế, phà)", f"{T('Q-01')}", "Chưa có trả lời khách: chỉ có issue làm rõ"),
]) + f"""

Tổng giờ của các hạng mục này: **{sum(i['hours'] for i in drv)} giờ** trên {len(drv)} issue/sub-issue. Bằng {round(sum(i['hours'] for i in drv)/sum(i['hours'] for i in IT if i['type']!='issue' or i['key'] not in [s['parent'] for s in subs])*100)}% tổng giờ backlog (xem estimate.md).

## 4. Chỗ hở hoặc mâu thuẫn của spec LAB-4 phát hiện khi break

| Spec | Chỗ hở / mâu thuẫn | Xử lý |
|---|---|---|
| `SCR-OUT-03` item 4 vs `schema.sql` bảng `orders` | Spec nói đơn "vào BUSINESS-REVIEW" nhưng `orders.status` không có giá trị này | Đã sửa thiết kế (PREMISE.md P-1) |
| `common-spec.md` §2 vs `01_screen-list` | 7 role và ma trận quyền nhưng không có màn hình gán role; user mới mặc định admin | Đã sửa thiết kế (PREMISE.md P-2) |
| `business-rules.md` §6 vs `database-design.md` | Quy tắc tháng/năm cần giờ thực tế nhiều ngày nhưng bảng này chỉ là target | Đã sửa thiết kế (PREMISE.md P-3) |
| `ADR-005` vs `SCR-SCH-02` item 7 | Tuyến lưu `rules_version` nhưng không có bảng ngưỡng theo version | Đã sửa thiết kế (PREMISE.md P-4) |
| `SCR-REC-02` item 15 | Ảnh chứng từ không có nơi lưu | Đã sửa thiết kế (PREMISE.md P-5) |
| `common-spec.md` (NFR-SEC-02) | Không nêu thời gian tự khoá thiết bị dùng chung | Giả định (PREMISE.md A-2) |
| `business-rules.md` §6 | "> 14h tối đa 2 lần/tuần" không nói tuần tính thế nào | Giả định (PREMISE.md A-5) |
| `business-rules.md` §6 | Ngoại lệ giờ lái chưa rõ | Tạo issue làm rõ {T('Q-01')} |
| `SCR-SCH-02`, `business-rules.md` §6 | Không có nguồn số dư giờ tháng/năm tại go-live | Tạo issue làm rõ {T('Q-02')} |
| `SCR-OUT-03` / PREMISE LAB-4 §5 | LAB-1 đề xuất override, LAB-4 chặn cứng | Tạo issue làm rõ {T('Q-03')} |
| `SCR-TMP-03` item 4 | Khoá lô khi có alarm phụ thuộc Q23 | Tạo issue làm rõ {T('Q-04')} |
| `SCR-MST-02` item 4 | Ma trận bằng chứng POD chưa có nội dung | Tạo issue làm rõ {T('Q-05')} |
""")
print("ok")
