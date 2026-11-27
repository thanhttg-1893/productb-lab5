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
| SCR-COM-01 | #1 | #15 → #104, #105, #106, #107; #17 | Nút SSO cần IdP của khách: sub-issue SSO đã tạo nhưng chưa xếp sprint |
| common-spec §2 (role) | #1 | #16 → #108, #109, #110, #111 | — |
| SCR-MST-02 | #2 | #23 → #112, #113, #114; #29 | — |
| ADR-005, business-rules §6 (phiên bản) | #2 | #28 → #115, #116, #117 | — |
| SCR-REC-02 | #3 | #31 → #118, #119, #120, #121; #33, #34, #36 | — |
| SCR-INV-02 | #4 | #41 → #122, #123, #124 | — |
| SCR-OUT-03 | #5 | #45, #47, #48, #49 và sub-issue | Override có phê duyệt (Q10): chưa thành issue làm việc, chỉ có #94 |
| SCR-OUT-06 | #6 | #52 → #131, #132, #133; #53 → #134 | POD thật: thuộc E07 |
| SCR-SCH-02, business-rules §6 | #8 | #63 → #135, #136, #137, #138, #139; #64; #68 → #141, #142, #143, #144; #92, #93 | Ngoại lệ giờ lái: chờ Q15 nên chưa có issue làm việc |
| SCR-TMP-03 | #9 | #71 → #145, #146; #69 | Khoá lô khi có alarm: chờ Q23 (#95) |
| 01_screen-list: 54 màn hình chưa có detail design | E02–E13 | Mỗi feature LAB-1 = 1 issue (chưa chia sub-issue) | Chia sub-issue khi viết detail design của màn hình đó, trước sprint đưa vào |
| architecture §3, §5 (NFR) | #14 | #97, #98, #99, #100, #101, #102, #103 | — |

## 3. Hạng mục chịu ràng buộc đặc thù: giới hạn giờ lái xe tải từ 2024

Tất cả nằm trong epic #8 và gắn nhãn `driver-hours-2024` để lọc riêng trên Project.

| Ràng buộc | Issue | Vì sao tách riêng |
|---|---|---|
| Lái liên tục ≤ 4h, gián đoạn tổng ≥ 30 phút (mỗi mảnh ≥ 10 phút) | #64, #140 | Đã có trong prototype nhưng quy tắc mảnh 10 phút và "bốc dỡ không phải nghỉ" cần test riêng |
| 拘束時間 ngày 13h / tối đa 15h, > 14h tối đa 2 lần/tuần | #137 | Cần dữ liệu nhiều ngày, logic khác hẳn kiểm tra trong ngày |
| 休息期間 11h cơ bản / tối thiểu 9h | #135 | Liên quan 2 tuyến của 2 ngày liền nhau |
| Lái TB 2 ngày ≤ 9h, TB 2 tuần ≤ 44h/tuần | #136 | Cửa sổ trượt, cần dữ liệu thực tế |
| 284h/tháng, 3.300h/năm, tăng ca 960h/năm | #141, #142, #143, #144 | Cần bảng thực tế và số dư đầu kỳ (Q18); effort lớn nhất của epic |
| Ngưỡng theo phiên bản, tuyến gắn version khi publish | #115, #117, #65 | Quy định có thể đổi; phải tái hiện được kết quả cũ |
| Đối chiếu nguồn chính thức (OPS-LAW-01) | #138 | Ngưỡng hiện là bản tóm tắt; sai ngưỡng là sai pháp luật |
| Ngoại lệ (đường dài, nghỉ chia, 2 tài xế, phà) | #92 | Chưa có trả lời khách: chỉ có issue làm rõ |

Tổng giờ của các hạng mục này: **617 giờ** trên 20 issue/sub-issue. Bằng 14% tổng giờ backlog (xem estimate.md).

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
| `business-rules.md` §6 | Ngoại lệ giờ lái chưa rõ | Tạo issue làm rõ #92 |
| `SCR-SCH-02`, `business-rules.md` §6 | Không có nguồn số dư giờ tháng/năm tại go-live | Tạo issue làm rõ #93 |
| `SCR-OUT-03` / PREMISE LAB-4 §5 | LAB-1 đề xuất override, LAB-4 chặn cứng | Tạo issue làm rõ #94 |
| `SCR-TMP-03` item 4 | Khoá lô khi có alarm phụ thuộc Q23 | Tạo issue làm rõ #95 |
| `SCR-MST-02` item 4 | Ma trận bằng chứng POD chưa có nội dung | Tạo issue làm rõ #96 |
