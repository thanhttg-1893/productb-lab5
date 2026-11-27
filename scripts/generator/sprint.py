# -*- coding: utf-8 -*-
SPRINT = {"name":"Sprint 1","start":"2026-11-30","end":"2026-12-11","next":("Sprint 2","2026-12-14","2026-12-25")}
# key -> status at end of simulated sprint (day 10)
STATUS = {
 "F-COM-01.1":"Done","F-COM-02.1":"Done","F-COM-02.3":"Done","F-MST-07.1":"Done","F-SCH-03.1":"Done","F-SCH-03.2":"Done",
 "F-SCH-03.4":"Done","F-ALC-05.1":"Done","F-ALC-05.2":"Done","F-OUT-04.1":"Done","F-TMP-03.1":"Done","F-REC-02.4":"Done","Q-01":"Done",
 "F-SCH-08.2":"In Progress","F-OUT-03.1":"In Progress","F-REC-02.2":"In Progress",
 "F-SCH-08.3":"Todo","Q-02":"Todo","F-OUT-03.3":"Todo",
}
BLOCKED = {"F-SCH-08.3":"Chờ khách trả lời Q18 (nguồn số dư giờ)","Q-02":"Khách chưa phản hồi","F-OUT-03.3":"Phụ thuộc F-OUT-03.1 chưa xong"}
REMAIN = [216,212,204,196,188,176,160,140,120,100,82]  # remaining hours at end of day 0..10 (only Done counts)
