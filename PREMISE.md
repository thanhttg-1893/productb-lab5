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
