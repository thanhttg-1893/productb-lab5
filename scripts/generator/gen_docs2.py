# -*- coding: utf-8 -*-
import json
from collections import defaultdict
from backlog import EPICS
from sprint import SPRINT, STATUS, BLOCKED, REMAIN
IT=json.load(open("backlog.json")); BY={i["key"]:i for i in IT}
T=lambda k: f"#[{k}]"; W=lambda n,s: open(n,"w").write(s.strip()+"\n")
par={i["parent"] for i in IT if i["type"]=="sub"}
leaf=[i for i in IT if i["type"]=="sub" or (i["type"]=="issue" and i["key"] not in par)]
TOT=sum(i["hours"] for i in leaf)
agg=defaultdict(lambda: dict(n=0,s=0,h=0,l1=0,proto=0,sub=0))
for i in IT:
    if i["type"]=="issue": agg[i["epic"]]["n"]+=1; agg[i["epic"]]["l1"]+=i.get("lab1h",0); agg[i["epic"]]["proto"]+=1 if i.get("proto") else 0
    if i["type"]=="sub": agg[i["epic"]]["s"]+=1
for i in leaf: agg[i["epic"]]["h"]+=i["hours"]
NOTE={"E01":"Lõi xác thực/middleware đã chạy trong prototype; ước lại bằng sub-issue, vẫn thêm SSO, MFA, RLS theo role, màn hình gán role (P-2)","E02":"Ước lại F-MST-02/07 bằng sub-issue; thêm policy_versions (P-4)","E05":"Engine phân bổ và 日付逆転 đã chạy trong prototype; còn test fixture, test đồng thời, lưu bằng chứng tính","E08":"Kiểm tra trong ngày và chèn nghỉ đã chạy trong prototype; thêm các hạng mục nhiều ngày/tháng/năm (P-3). Vẫn là epic lớn nhất của backlog","E14":"Môi trường Vercel/Supabase đã dựng ở LAB-2 nên CI/CD còn ít hơn; thêm việc dời DB sang Tokyo"}
rows=[]; tl1=tl5=0
for eid,fg,name,_ in EPICS:
    a=agg[eid]; tl1+=a["l1"]; tl5+=a["h"]
    diff=a["h"]-a["l1"]; pct=f"{diff/a['l1']*100:+.0f}%" if a["l1"] else "—"
    why=NOTE.get(eid,"")
    if not why:
        parts=[]
        if a["proto"]: parts.append(f"{a['proto']} issue đã chạy trong prototype (× 0,4)")
        if a["s"]: parts.append("ước lại bằng sub-issue theo detail design LAB-4")
        nq=sum(1 for i in IT if i["epic"]==eid and i["key"].startswith("Q-"))
        if nq: parts.append(f"+{nq*2} giờ issue làm rõ")
        why = "; ".join(parts) if parts else "Giữ như LAB-1 (chưa có detail design)"
    rows.append((eid,name,a,diff,pct,why))
W("estimate.md",f"""
# Estimate — Product B

**Báo cáo HTML của skill chấm SWP:** `swp-report/` — **chưa có**. Chưa được cấp Sun Estimate skill (đã gửi yêu cầu cho giảng viên và PL/SDM). Trường SWP trên Project đã tạo nhưng còn trống. Script `scripts/update_swp.py` sẵn sàng để Agent ghi điểm sau khi kiểm.

## 1. Issue mẫu skill chọn để kiểm

| Issue | Skill chấm (Scope × Complexity → SWP) | Bạn chốt | Lý do |
|---|---|---|---|
| — | Chưa chạy skill | — | Không tự chọn mẫu thay skill. Khi chạy, ưu tiên kiểm các issue chịu ràng buộc giờ lái 2024 ({T('F-SCH-03')}, {T('F-SCH-08')}) và phân bổ ({T('F-ALC-05')}), vì logic nhiều biến dễ bị chấm thấp hơn thực tế |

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
""" + "\n".join(f"| {T(e)} {n} | {a['n']} (+{a['s']} sub-issue) | chờ skill | {a['h']} | {'Ràng buộc giờ lái 2024' if e=='E08' else ''} |" for e,n,a,_,_,_ in rows) + f"""
| **Tổng** | **{sum(r[2]['n'] for r in rows)}** (+{sum(r[2]['s'] for r in rows)} sub-issue) | — | **{TOT}** (≈ {TOT/8:.0f} MD) | |

## 4. So với estimate LAB-1

So ở phần **phát triển** (LAB-1 WBS mục 3: 713 MD, tức 5.704 giờ) và NFR. Các giai đoạn khác của LAB-1 (thiết kế, di chuyển dữ liệu, UAT, đào tạo, PM, BrSE, dự phòng) không phải issue phát triển nên không có trong backlog này.

| Phần (epic) | LAB-1 (giờ) | LAB-5 (giờ) | Chênh | Vì sao |
|---|---|---|---|---|
""" + "\n".join(f"| {e} {n} | {a['l1']} | {a['h']} | {d:+d} ({p}) | {w} |" for e,n,a,d,p,w in rows) + f"""
| **Tổng** | **{tl1}** | **{tl5}** | **{tl5-tl1:+d} ({(tl5-tl1)/tl1*100:+.0f}%)** | Prototype LAB-2 đã làm phần lớn logic lõi; phần việc thêm mới đến từ PREMISE P-2 … P-5 |
""")

# ---------- progress ----------
st={"Done":[], "In Progress":[], "Todo":[]}
for k,v in STATUS.items(): st[v].append(BY[k])
tot=sum(BY[k]["hours"] for k in STATUS)
W("progress-report.md",f"""
# Progress report — {SPRINT['name']} (giả lập)

**Iteration trên Project:** {SPRINT['name']} · **Thời gian giả lập:** {SPRINT['start']} → {SPRINT['end']} (10 ngày làm việc) · Capacity: 4 người × 10 ngày × 6 giờ = 240 giờ; cam kết {tot} giờ.

## 1. Trạng thái

| Trạng thái | Số issue | Tổng SWP | Tổng giờ | Ghi chú |
|---|---|---|---|---|
""" + "\n".join(f"| {s} | {len(v)} | chờ skill | {sum(i['hours'] for i in v)} | " + ("; ".join(f"{T(i['key'])}: {BLOCKED[i['key']]}" for i in v if i['key'] in BLOCKED) or ", ".join(T(i['key']) for i in v[:6])+(" …" if len(v)>6 else "")) + " |" for s,v in st.items()) + f"""
| **Tổng** | **{len(STATUS)}** | — | **{tot}** | Hoàn thành {sum(i['hours'] for i in st['Done'])}/{tot} giờ = {sum(i['hours'] for i in st['Done'])/tot*100:.0f}% |

## 2. Burndown

![Burndown Sprint 1](img/burndown-sprint1.png)

| Ngày | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Lý tưởng (giờ còn lại) | """ + " | ".join(f"{tot-tot/10*d:.0f}" for d in range(11)) + """ |
| Thực tế (giờ còn lại) | """ + " | ".join(str(x) for x in REMAIN) + f""" |

**Lệch kế hoạch ở đâu:**
- **Ngày 1–5 chậm hơn đường lý tưởng.** Team bắt đầu bằng các sub-issue lớn của epic giờ lái ({T('F-SCH-03.1')}, {T('F-SCH-03.2')}) và {T('F-MST-07.1')}; các việc này chỉ được tính khi xong.
- **Ngày 6–9 bắt kịp một phần.** Các việc nhỏ (thông báo lỗi đăng nhập, test fixture phân bổ, deviation nhiệt độ xe) xong liên tiếp.
- **Cuối sprint còn {REMAIN[-1]} giờ.** Nguyên nhân chính:
  - {T('F-SCH-08.2')} (luỹ kế tháng/năm, 24h) phức tạp hơn dự kiến, vì cần dữ liệu nhiều ngày.
  - {T('F-REC-02.2')} (ảnh chứng từ) phải chờ chốt bucket private (P-5).
  - {T('F-SCH-08.3')} bị chặn vì khách chưa trả lời Q18.

## 3. Rủi ro trễ

| Rủi ro | Issue | Ảnh hưởng tới mốc nào | Hành động | Ai làm, khi nào |
|---|---|---|---|---|
| Khách chưa trả lời nguồn số dư giờ tài xế (Q18) | {T('Q-02')}, {T('F-SCH-08.3')} | Hoàn thành epic giờ lái 2024 trước UAT | Gửi lại câu hỏi kèm phương án mặc định (bắt đầu từ 0 tại go-live) | PL — 2026-12-14 |
| Luỹ kế tháng/năm phức tạp hơn ước lượng | {T('F-SCH-08.2')} | Sprint 2 | Tách thêm sub-issue (tháng / năm / 960h); ước lại | BE2 — planning Sprint 2 (2026-12-14) |
| Chưa có SWP nên velocity chưa đo được | Toàn bộ | Báo cáo tiến độ các sprint sau | Lấy Sun Estimate skill, chấm SWP, ghi lên Project bằng Agent | PL — trước 2026-12-14 |
| Ngoại lệ giờ lái có thể phát sinh (Q15) | {T('Q-01')}, {T('F-SCH-03')} | Có thể thêm 15–25 MD vào epic E08 | Đã đóng {T('Q-01')} theo giả định A-4; theo dõi phản hồi khách | PL — mỗi buổi họp tuần với khách |
| Ảnh chứng từ chờ quyết định lưu trữ | {T('F-REC-02.2')} | Sprint 2 | Chốt bucket private + hash (P-5) | BE1 — 2026-12-15 |
""")

W("AI-report.md",f"""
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
| Break task | [[Đọc lại danh sách epic/issue trên Project]] | AI phát hiện 5 chỗ spec mâu thuẫn hoặc hở, ví dụ `orders.status` không có BUSINESS-REVIEW | Ghi vào PREMISE P-1…P-5 |
| Quy giờ | [[Kiểm tổng theo epic]] | Bản đầu tính tỷ lệ giờ của epic giờ lái bằng công thức sai (cộng trùng issue cha và sub-issue) | Tính lại theo hạng mục lá: {TOT} giờ tổng |
| Burndown | [[Xem biểu đồ]] | Script kiểm: tổng cam kết = 216 giờ, giờ còn lại ngày 10 = tổng giờ issue chưa Done | Khớp |
| SWP | — | Chưa có skill | Ghi rõ trong estimate.md |

Cột "Con người review" đánh dấu `[[...]]`: người làm bài điền đúng việc đã làm trước khi nộp.

## 3. Điểm đặc biệt

- **Hiệu quả:**
  - Một nguồn dữ liệu (`backlog.json`) sinh ra cả tài liệu, CSV và Project, nên số issue và giờ khớp ở mọi nơi.
  - Số issue thật được điền vào tài liệu bằng script sau khi tạo.
- **Chưa tốt:**
  - Chưa có SWP. Trường point trên Project trống, velocity chưa đo được.
  - Sprint là giả lập, trạng thái do AI đặt.
  - Script tạo Project chưa chạy thử được trên GitHub thật từ phía AI.
- **Chưa có ý tưởng:** cách để skill chấm SWP và ước giờ trực tiếp tự đối chiếu với nhau mà không làm điểm bị ảnh hưởng bởi giờ.
""")
import os; os.makedirs("swp-report",exist_ok=True)
W("swp-report/README.md","# Báo cáo HTML của skill chấm SWP\n\nChưa có: chưa được cấp Sun Estimate skill. Khi chạy skill, đặt file HTML vào thư mục này và cập nhật đường dẫn trong `estimate.md` và `README.md`.")
print(TOT, tl1, tl5)
