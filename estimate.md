# Estimate — Product B

**Báo cáo HTML của skill chấm SWP:** `swp-report/` — **chưa có**. Chưa được cấp Sun Estimate skill (đã gửi yêu cầu cho giảng viên và PL/SDM). Trường SWP trên Project đã tạo nhưng còn trống. Script `scripts/update_swp.py` sẵn sàng để Agent ghi điểm sau khi kiểm.

## 1. Issue mẫu skill chọn để kiểm

| Issue | Skill chấm (Scope × Complexity → SWP) | Bạn chốt | Lý do |
|---|---|---|---|
| — | Chưa chạy skill | — | Không tự chọn mẫu thay skill. Khi chạy, ưu tiên kiểm các issue chịu ràng buộc giờ lái 2024 (#[F-SCH-03], #[F-SCH-08]) và phân bổ (#[F-ALC-05]), vì logic nhiều biến dễ bị chấm thấp hơn thực tế |

## 2. Cách quy ra giờ

**Cách đã chọn:** ước giờ **trực tiếp từ issue**, chưa đổi từ SWP. Lý do: SWP chưa có. Dùng chung chuẩn với LAB-1 để so sánh được.

**Quy tắc, áp dụng như nhau cho mọi issue:**

| Loại hạng mục | Cách tính giờ |
|---|---|
| Sub-issue | Ước trực tiếp theo phạm vi trong spec LAB-4, mỗi sub-issue ≤ 24 giờ, 1 người làm |
| Issue có sub-issue | Bằng tổng giờ các sub-issue (không cộng thêm) |
| Issue không có sub-issue, chưa có trong prototype | Effort LAB-1 theo độ phức tạp × 8 giờ: S = 24, M = 48, L = 96, XL = 176 giờ (gồm BE + FE + unit test) |
| Issue không có sub-issue, đã chạy trong prototype | 40% của mức trên: còn lại hoàn thiện, phân quyền, test (PREMISE.md A-3) |
| Issue làm rõ (`clarify`) | Cố định 2 giờ (PL/BA) |
| Issue NFR | Theo WBS LAB-1 (MD × 8) |

**Sau khi có SWP:** đối chiếu với quy ước **1 SWP ≈ 4 giờ**. Đây là quy ước đổi điểm ra giờ đang dùng trong công cụ estimate nội bộ của công ty. Issue nào lệch quá 50% giữa giờ ước trực tiếp và SWP × 4 thì xem lại cả hai và ghi lý do vào bảng mục 1.

## 3. Tổng theo epic

| Epic | Số issue | Tổng SWP | Tổng giờ | Ghi chú |
|---|---|---|---|---|
| #[E01] Nền tảng, xác thực & phân quyền | 7 (+8 sub-issue) | chờ skill | 270 |  |
| #[E02] Master & phiên bản chính sách | 8 (+6 sub-issue) | chờ skill | 254 |  |
| #[E03] Nhập hàng (kiểm hàng nhập) | 7 (+4 sub-issue) | chờ skill | 243 |  |
| #[E04] Tồn kho & 3 dải nhiệt | 7 (+3 sub-issue) | chờ skill | 311 |  |
| #[E05] Hạn dùng & phân bổ (日付逆転) | 7 (+6 sub-issue) | chờ skill | 88 |  |
| #[E06] Xuất hàng (kiểm hàng xuất) | 7 (+4 sub-issue) | chờ skill | 309 |  |
| #[E07] Giao hàng & POD (app tài xế) | 5 (+0 sub-issue) | chờ skill | 370 |  |
| #[E08] Lập tuyến & giới hạn giờ lái xe tải 2024 | 10 (+10 sub-issue) | chờ skill | 499 | Ràng buộc giờ lái 2024 |
| #[E09] Nhiệt độ & HACCP | 8 (+2 sub-issue) | chờ skill | 444 |  |
| #[E10] Truy xuất & thu hồi | 6 (+0 sub-issue) | chờ skill | 268 |  |
| #[E11] Báo cáo & kiểm toán | 4 (+0 sub-issue) | chờ skill | 416 |  |
| #[E12] Tích hợp & lưu trữ | 3 (+0 sub-issue) | chờ skill | 240 |  |
| #[E13] Di chuyển dữ liệu | 3 (+0 sub-issue) | chờ skill | 240 |  |
| #[E14] NFR, kiểm thử & vận hành | 7 (+0 sub-issue) | chờ skill | 480 |  |
| **Tổng** | **89** (+43 sub-issue) | — | **4432** (≈ 554 MD) | |

## 4. So với estimate LAB-1

So ở phần **phát triển** (LAB-1 WBS mục 3: 713 MD, tức 5.704 giờ) và NFR. Các giai đoạn khác của LAB-1 (thiết kế, di chuyển dữ liệu, UAT, đào tạo, PM, BrSE, dự phòng) không phải issue phát triển nên không có trong backlog này.

| Phần (epic) | LAB-1 (giờ) | LAB-5 (giờ) | Chênh | Vì sao |
|---|---|---|---|---|
| E01 Nền tảng, xác thực & phân quyền | 480 | 270 | -210 (-44%) | Lõi xác thực/middleware đã chạy trong prototype; ước lại bằng sub-issue, vẫn thêm SSO, MFA, RLS theo role, màn hình gán role (P-2) |
| E02 Master & phiên bản chính sách | 384 | 254 | -130 (-34%) | Ước lại F-MST-02/07 bằng sub-issue; thêm policy_versions (P-4) |
| E03 Nhập hàng (kiểm hàng nhập) | 384 | 243 | -141 (-37%) | 3 issue đã chạy trong prototype (× 0,4); ước lại bằng sub-issue theo detail design LAB-4 |
| E04 Tồn kho & 3 dải nhiệt | 480 | 311 | -169 (-35%) | 3 issue đã chạy trong prototype (× 0,4); ước lại bằng sub-issue theo detail design LAB-4 |
| E05 Hạn dùng & phân bổ (日付逆転) | 512 | 88 | -424 (-83%) | Engine phân bổ và 日付逆転 đã chạy trong prototype; còn test fixture, test đồng thời, lưu bằng chứng tính |
| E06 Xuất hàng (kiểm hàng xuất) | 504 | 309 | -195 (-39%) | 2 issue đã chạy trong prototype (× 0,4); ước lại bằng sub-issue theo detail design LAB-4 |
| E07 Giao hàng & POD (app tài xế) | 368 | 370 | +2 (+1%) | +2 giờ issue làm rõ |
| E08 Lập tuyến & giới hạn giờ lái xe tải 2024 | 784 | 499 | -285 (-36%) | Kiểm tra trong ngày và chèn nghỉ đã chạy trong prototype; thêm các hạng mục nhiều ngày/tháng/năm (P-3). Vẫn là epic lớn nhất của backlog |
| E09 Nhiệt độ & HACCP | 528 | 444 | -84 (-16%) | 1 issue đã chạy trong prototype (× 0,4); ước lại bằng sub-issue theo detail design LAB-4; +2 giờ issue làm rõ |
| E10 Truy xuất & thu hồi | 384 | 268 | -116 (-30%) | 3 issue đã chạy trong prototype (× 0,4) |
| E11 Báo cáo & kiểm toán | 416 | 416 | +0 (+0%) | Giữ như LAB-1 (chưa có detail design) |
| E12 Tích hợp & lưu trữ | 240 | 240 | +0 (+0%) | Giữ như LAB-1 (chưa có detail design) |
| E13 Di chuyển dữ liệu | 240 | 240 | +0 (+0%) | Giữ như LAB-1 (chưa có detail design) |
| E14 NFR, kiểm thử & vận hành | 624 | 480 | -144 (-23%) | Môi trường Vercel/Supabase đã dựng ở LAB-2 nên CI/CD còn ít hơn; thêm việc dời DB sang Tokyo |
| **Tổng** | **6328** | **4432** | **-1896 (-30%)** | Prototype LAB-2 đã làm phần lớn logic lõi; phần việc thêm mới đến từ PREMISE P-2 … P-5 |
