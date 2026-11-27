# AI-report — LAB-5

## 1. Skill và prompt cho từng việc

| Việc | Skill / công cụ | Cách viết prompt |
|---|---|---|
| Break task | Claude (claude.ai, cùng hội thoại từ LAB-1 đến LAB-4) | Đưa đề LAB-5 + bộ `specs` LAB-4 + file Excel LAB-1. Yêu cầu: epic = nhóm chức năng LAB-1; issue = feature; chỉ tách sub-issue cho màn hình có detail design và hạng mục giờ lái 2024; mỗi sub-issue ≤ 24 giờ; ghi lại mọi chỗ spec hở hoặc mâu thuẫn |
| Chấm SWP | Sun Estimate skill — **chưa được cấp** | Dự định: chạy skill trên backlog; chỉ chấm theo mô tả issue; kiểm issue mẫu skill chọn |
| Quy giờ | Claude + script Python (`backlog.py`) | Yêu cầu một bảng quy tắc duy nhất (estimate.md §2) và sinh giờ bằng code từ quy tắc, không ước tay từng dòng |
| Báo cáo tiến độ | Claude + script (`sprint.py`, matplotlib) | Giả lập Sprint 1: chọn issue ≈ capacity, đặt trạng thái cuối sprint, kiểm số giờ còn lại ngày 10 phải bằng tổng giờ issue chưa Done |
| Ghi lên Project bằng Agent | `scripts/create_project.py` (tạo issue, sub-issue, Project, field, iteration) và `scripts/update_swp.py` (ghi SWP), chạy qua `gh` CLI hoặc Claude Code | Prompt cho Agent: "Chạy `update_swp.py --csv swp.csv --dry-run`, đối chiếu danh sách, rồi chạy thật; chỉ ghi field SWP; báo lại issue nào không tìm thấy" |

## 2. Review output của AI

| Bước | Con người review | Vấn đề phát hiện | Xử lý |
|---|---|---|---|
| Chọn nguồn | Cung cấp đề, xác nhận dùng specs LAB-4 | — | — |
| Break task | Kiểm tra trên Project: cấu trúc epic → issue → sub-issue, các field Iteration, Giờ ước lượng, Người phụ trách, nhãn driver-hours-2024 | AI phát hiện 5 chỗ spec mâu thuẫn hoặc hở, ví dụ `orders.status` không có BUSINESS-REVIEW | Ghi vào PREMISE P-1…P-5 |
| Quy giờ | Đối chiếu tiến độ F-SCH-03 (3/5) trên Project với progress-report.md | Bản đầu tính tỷ lệ giờ của epic giờ lái bằng công thức sai (cộng trùng issue cha và sub-issue) | Tính lại theo hạng mục lá: 4432 giờ tổng |
| Burndown | Xem biểu đồ burndown trong progress-report.md | Script kiểm: tổng cam kết = 216 giờ, giờ còn lại ngày 10 = tổng giờ issue chưa Done | Khớp |
| SWP | — | Chưa có skill | Ghi rõ trong estimate.md |



## 3. Điểm đặc biệt

- **Hiệu quả:**
  - Một nguồn dữ liệu (`backlog.json`) sinh ra cả tài liệu, CSV và Project, nên số issue và giờ khớp ở mọi nơi.
  - Số issue thật được điền vào tài liệu bằng script sau khi tạo.
- **Chưa tốt:**
  - Chưa có SWP. Trường point trên Project trống, velocity chưa đo được.
  - Sprint là giả lập, trạng thái do AI đặt.
  - Script tạo Project chưa chạy thử được trên GitHub thật từ phía AI.
- **Chưa có ý tưởng:** cách để skill chấm SWP và ước giờ trực tiếp tự đối chiếu với nhau mà không làm điểm bị ảnh hưởng bởi giờ.
