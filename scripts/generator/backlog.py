# -*- coding: utf-8 -*-
"""Single source of truth for the LAB-5 backlog (epic -> issue -> sub-issue)."""
import json
F = json.load(open(__import__("os").path.join(__import__("os").path.dirname(__file__),"..","..","backlog","features.json")))

EPICS = [
 ("E01","FG-00","Nền tảng, xác thực & phân quyền","BE1"),("E02","FG-01","Master & phiên bản chính sách","BE2"),
 ("E03","FG-02","Nhập hàng (kiểm hàng nhập)","BE1"),("E04","FG-03","Tồn kho & 3 dải nhiệt","BE2"),
 ("E05","FG-04","Hạn dùng & phân bổ (日付逆転)","BE1"),("E06","FG-05","Xuất hàng (kiểm hàng xuất)","BE2"),
 ("E07","FG-06","Giao hàng & POD (app tài xế)","FE1"),("E08","FG-07","Lập tuyến & giới hạn giờ lái xe tải 2024","BE2"),
 ("E09","FG-08","Nhiệt độ & HACCP","BE1"),("E10","FG-09","Truy xuất & thu hồi","BE2"),
 ("E11","FG-10","Báo cáo & kiểm toán","FE1"),("E12","FG-11","Tích hợp & lưu trữ","BE1"),
 ("E13","FG-12","Di chuyển dữ liệu","BE2"),("E14","—","NFR, kiểm thử & vận hành","QA1"),
]
FG2E = {e[1]: e[0] for e in EPICS}
MD = {"S":3,"M":6,"L":12,"XL":22}
# Features already running in the LAB-2 prototype -> only hardening remains (factor 0.4)
PROTO = {"F-COM-04","F-COM-06","F-COM-07","F-MST-01","F-MST-04","F-REC-04","F-REC-05","F-REC-07","F-INV-06","F-INV-07",
         "F-ALC-01","F-ALC-03","F-OUT-01","F-OUT-07","F-SCH-05","F-SCH-07","F-TMP-02","F-TRC-01","F-TRC-02","F-TRC-04","F-INV-03"}
# LAB-4 detailed screens and the 2024 driver-hours constraint get explicit sub-issues (hours estimated directly)
SUBS = {
 "F-COM-01":[("Tách thông báo lỗi đăng nhập MSG-AUTH-001/002/003","FE1",4),("Đăng nhập SSO OIDC + ánh xạ nhóm IdP → role","BE1",24),("MFA cho admin/qa","BE1",8),("Test E2E middleware chặn trang và API (401)","QA1",6)],
 "F-COM-02":[("Ma trận quyền 7 role ở tầng API","BE1",16),("RLS theo role (thay policy authenticated-all)","BE1",16),("Màn hình quản trị người dùng và role (SCR-ADM-01)","FE1",16),("Test phân quyền theo bảng mục 6 của 8 screen spec","QA1",8)],
 "F-MST-02":[("Quy tắc cửa sổ giao có ngày hiệu lực","BE2",16),("Ma trận bằng chứng POD theo hợp đồng (chờ Q14)","BE2",16),("Khoá dropdown theo role trên SCR-MST-02","FE1",4)],
 "F-MST-07":[("Bảng policy_versions (ngưỡng nhiệt, nhịp HACCP, quy tắc giờ lái) có ngày hiệu lực","BE2",16),("Màn hình xem/kích hoạt phiên bản chính sách","FE1",12),("Chuyển RULES giờ lái từ hằng số code sang policy_versions","BE2",8)],
 "F-REC-02":[("Rà lại validation và trường theo lane (gạo/bò) theo SCR-REC-02","FE1",6),("Ảnh chứng từ: upload, hash, lưu Supabase Storage private","BE1",24),("Bộ message MSG-REC-*","FE1",4),("Test E2E nhập hàng: tự cách ly, mã bò 9 số, gửi trùng","QA1",8)],
 "F-INV-05":[("Kiểm role cho cách ly/giải phóng/huỷ theo SCR-INV-02","BE2",4),("Hiển thị lịch sử sự kiện và lần giao","FE1",4),("Test máy trạng thái lô","QA1",6)],
 "F-ALC-02":[("Lưu bằng chứng tính 1/3–1/2 vào kết quả phân bổ","BE1",8)],
 "F-ALC-04":[("Test 日付逆転 theo fixture CUS-003/CUS-004, dòng bị từ chối, cùng ngày hạn","QA1",8)],
 "F-ALC-05":[("Bộ test fixture R-06 cho thứ tự loại trừ ①〜⑥","QA1",12),("Test đồng thời confirm_allocation (không phân bổ vượt)","BE1",8),("Hiển thị BUSINESS-REVIEW chỉ tính toán, không lưu trạng thái đơn","BE1",4)],
 "F-ALC-06":[("Bảng ứng viên + chip lý do + cảnh báo 日付逆転 theo SCR-OUT-03","FE1",8)],
 "F-OUT-03":[("Parse mã vạch GS1-128 (lô, hạn) cho ô quét","FE1",16),("Ánh xạ mã lỗi dispatch_order → MSG-SHP-*","BE2",4),("Test E2E kiểm hàng xuất","QA1",8)],
 "F-OUT-04":[("Nhiệt độ xe ngoài dải → tạo deviation + chặn xuất","BE2",8)],
 "F-SCH-03":[("Kiểm tra 休息期間 giữa 2 ngày (11h cơ bản, tối thiểu 9h)","BE2",16),("Trung bình lái 2 ngày ≤ 9h, 2 tuần ≤ 44h/tuần","BE2",16),("拘束時間 ngày: đếm số lần > 14h/tuần (tối đa 2)","BE2",8),("Đối chiếu ngưỡng với nguồn chính thức (OPS-LAW-01)","BA",4),("Fixture test tuyến vi phạm / hợp lệ cho từng ngưỡng","QA1",12)],
 "F-SCH-04":[("Tự chèn nghỉ: tôn trọng mảnh ≥ 10 phút, không coi bốc dỡ/chờ là nghỉ","BE2",6)],
 "F-SCH-08":[("Bảng driver_duty_actuals (kế hoạch / thực tế / sự kiện có bằng chứng)","BE2",12),("Luỹ kế 284h/tháng, 3.300h/năm, tăng ca 960h/năm + cảnh báo sớm","BE2",24),("Nhập số dư đầu kỳ bằng CSV có phê duyệt (chờ Q18)","BE2",8),("Màn hình tổng hợp giờ tài xế SCR-SCH-05","FE1",12)],
 "F-TMP-03":[("Báo cáo KPI alarm review trễ (> 15 phút)","BE1",8),("Alarm → khoá phân bổ lô liên quan (chờ Q23)","BE1",12)],
}
CLARIFY = [ # (epic, title, related spec)
 ("E08","Làm rõ: có áp dụng ngoại lệ giờ lái (đường dài, nghỉ chia, 2 tài xế, phà)? (Q15)","business-rules.md §6"),
 ("E08","Làm rõ: nguồn số dư giờ tháng/năm của tài xế tại go-live (Q18)","business-rules.md §6, SCR-SCH-02"),
 ("E05","Làm rõ: vi phạm cửa sổ giao có cho override có phê duyệt không? (Q10)","SCR-OUT-03, PREMISE LAB-4 §5"),
 ("E09","Làm rõ: thời điểm cách ly lô khi có alarm (Q23)","SCR-TMP-03"),
 ("E07","Làm rõ: ma trận bằng chứng POD theo từng khách (Q14)","SCR-MST-02 item 4"),
]
NFR = [ # E14 issues (hours from LAB-1 WBS, MD*8)
 ("Môi trường dev/test/UAT/prod + CI/CD + chạy test domain lib","QA1",120),("Load test 80 CCU và truy xuất 3 năm","QA1",120),
 ("Bảo mật: threat model, SBOM, scan","QA1",80),("Accessibility WCAG 2.2 AA","QA1",64),("Restore drill RTO 4h / RPO 15 phút","QA1",40),
 ("Observability: alert, runbook, correlation ID","QA1",40),("Dời DB sang Tokyo + đặt function region gần DB","BE1",16),
]

def build():
    items=[]  # dict: key,type,epic,parent,title,hours,owner,labels,spec
    for eid,fg,name,owner in EPICS:
        items.append(dict(key=eid,type="epic",epic=eid,parent=None,title=f"[{eid}] {name}",owner=owner,labels=["epic"]+(["driver-hours-2024"] if eid=="E08" else []),hours=0,spec=fg))
    for f in F:
        e=FG2E[f["fg"]]; key=f["id"]
        subs=SUBS.get(key,[])
        if subs:
            h=sum(x[2] for x in subs); rule="tổng sub-issue"
        else:
            base=MD[f["cx"]]*8; h=round(base*0.4) if key in PROTO else base; rule="LAB-1 × 0,4 (đã có trong prototype)" if key in PROTO else "LAB-1 (MD × 8)"
        owner = "FE1" if "Màn hình" in (f["vi"] or "") else dict((x[0],x[3]) for x in EPICS)[e]
        labels=["driver-hours-2024"] if e=="E08" else []
        items.append(dict(key=key,type="issue",epic=e,parent=e,title=f"[{key}] {f['vi']}",owner=owner,labels=labels,hours=h,rule=rule,prio=f["prio"],cx=f["cx"],lab1h=MD[f["cx"]]*8,proto=key in PROTO,spec=f["req"]))
        for i,(t,o,hh) in enumerate(subs,1):
            items.append(dict(key=f"{key}.{i}",type="sub",epic=e,parent=key,title=f"[{key}.{i}] {t}",owner=o,labels=labels+["sub-task"],hours=hh,spec=key))
    for i,(e,t,s) in enumerate(CLARIFY,1):
        items.append(dict(key=f"Q-{i:02d}",type="issue",epic=e,parent=e,title=f"[Q-{i:02d}] {t}",owner="PL",labels=["clarify"]+(["driver-hours-2024"] if e=="E08" else []),hours=2,rule="cố định 2h (PL/BA)",spec=s,prio="P0",cx="—",lab1h=0,proto=False))
    for i,(t,o,h) in enumerate(NFR,1):
        items.append(dict(key=f"N-{i:02d}",type="issue",epic="E14",parent="E14",title=f"[N-{i:02d}] {t}",owner=o,labels=["nfr"],hours=h,rule="WBS LAB-1 (MD × 8)",spec="NFR-*",prio="P0",cx="—",lab1h={1:280,7:0}.get(i,h),proto=False))
    return items

if __name__=="__main__":
    it=build(); json.dump(it,open("backlog.json","w"),ensure_ascii=False,indent=1)
    from collections import Counter
    print(Counter(i["type"] for i in it), sum(i["hours"] for i in it if i["type"]=="issue"))
