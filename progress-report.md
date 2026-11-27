# Progress report — Sprint 1 (giả lập)

**Iteration trên Project:** Sprint 1 · **Thời gian giả lập:** 2026-11-30 → 2026-12-11 (10 ngày làm việc) · Capacity: 4 người × 10 ngày × 6 giờ = 240 giờ; cam kết 216 giờ.

## 1. Trạng thái

| Trạng thái | Số issue | Tổng SWP | Tổng giờ | Ghi chú |
|---|---|---|---|---|
| Done | 13 | chờ skill | 134 | #[F-COM-01.1], #[F-COM-02.1], #[F-COM-02.3], #[F-MST-07.1], #[F-SCH-03.1], #[F-SCH-03.2] … |
| In Progress | 3 | chờ skill | 64 | #[F-SCH-08.2], #[F-OUT-03.1], #[F-REC-02.2] |
| Todo | 3 | chờ skill | 18 | #[F-SCH-08.3]: Chờ khách trả lời Q18 (nguồn số dư giờ); #[Q-02]: Khách chưa phản hồi; #[F-OUT-03.3]: Phụ thuộc F-OUT-03.1 chưa xong |
| **Tổng** | **19** | — | **216** | Hoàn thành 134/216 giờ = 62% |

## 2. Burndown

![Burndown Sprint 1](img/burndown-sprint1.png)

| Ngày | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Lý tưởng (giờ còn lại) | 216 | 194 | 173 | 151 | 130 | 108 | 86 | 65 | 43 | 22 | 0 |
| Thực tế (giờ còn lại) | 216 | 212 | 204 | 196 | 188 | 176 | 160 | 140 | 120 | 100 | 82 |

**Lệch kế hoạch ở đâu:**
- **Ngày 1–5 chậm hơn đường lý tưởng.** Team bắt đầu bằng các sub-issue lớn của epic giờ lái (#[F-SCH-03.1], #[F-SCH-03.2]) và #[F-MST-07.1]; các việc này chỉ được tính khi xong.
- **Ngày 6–9 bắt kịp một phần.** Các việc nhỏ (thông báo lỗi đăng nhập, test fixture phân bổ, deviation nhiệt độ xe) xong liên tiếp.
- **Cuối sprint còn 82 giờ.** Nguyên nhân chính:
  - #[F-SCH-08.2] (luỹ kế tháng/năm, 24h) phức tạp hơn dự kiến, vì cần dữ liệu nhiều ngày.
  - #[F-REC-02.2] (ảnh chứng từ) phải chờ chốt bucket private (P-5).
  - #[F-SCH-08.3] bị chặn vì khách chưa trả lời Q18.

## 3. Rủi ro trễ

| Rủi ro | Issue | Ảnh hưởng tới mốc nào | Hành động | Ai làm, khi nào |
|---|---|---|---|---|
| Khách chưa trả lời nguồn số dư giờ tài xế (Q18) | #[Q-02], #[F-SCH-08.3] | Hoàn thành epic giờ lái 2024 trước UAT | Gửi lại câu hỏi kèm phương án mặc định (bắt đầu từ 0 tại go-live) | PL — 2026-12-14 |
| Luỹ kế tháng/năm phức tạp hơn ước lượng | #[F-SCH-08.2] | Sprint 2 | Tách thêm sub-issue (tháng / năm / 960h); ước lại | BE2 — planning Sprint 2 (2026-12-14) |
| Chưa có SWP nên velocity chưa đo được | Toàn bộ | Báo cáo tiến độ các sprint sau | Lấy Sun Estimate skill, chấm SWP, ghi lên Project bằng Agent | PL — trước 2026-12-14 |
| Ngoại lệ giờ lái có thể phát sinh (Q15) | #[Q-01], #[F-SCH-03] | Có thể thêm 15–25 MD vào epic E08 | Đã đóng #[Q-01] theo giả định A-4; theo dõi phản hồi khách | PL — mỗi buổi họp tuần với khách |
| Ảnh chứng từ chờ quyết định lưu trữ | #[F-REC-02.2] | Sprint 2 | Chốt bucket private + hash (P-5) | BE1 — 2026-12-15 |
