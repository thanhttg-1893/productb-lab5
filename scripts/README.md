# scripts

| Script | Dùng để |
|---|---|
| `create_project.py` | Tạo nhãn, 146 issue (epic → issue → sub-issue), GitHub Project public, các field SWP / Giờ ước lượng / Người phụ trách (giả định) / Iteration, đặt Status và Iteration cho Sprint 1 |
| `fill_numbers.py` | Thay các mã `#[KEY]` trong tài liệu bằng số issue thật sau khi tạo |
| `update_swp.py` | Ghi SWP đã kiểm vào field SWP (bước Agent); bỏ qua issue đã đóng có điểm |
| `generator/` | Mã sinh backlog và tài liệu từ một nguồn (`backlog.json`) |

Thứ tự chạy: `gh auth refresh -s project` → `create_project.py --dry-run` → `create_project.py` → `fill_numbers.py` → commit lại các file `.md`.
