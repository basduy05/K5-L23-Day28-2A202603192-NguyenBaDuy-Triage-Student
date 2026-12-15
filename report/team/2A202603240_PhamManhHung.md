# Báo cáo cá nhân · Day 28

- **MSSV:** 2A202603240
- **Họ và tên:** Phạm Mạnh Hùng
- **Mã nhóm và vai trò:** T005 — P4, Trưởng báo cáo, quyết định và trình bày

## Việc đã thực hiện

- **Chặng T4 (Phân loại lỗi & kiểm chéo):**
  - Hoàn thành phân loại 10/10 episode (Mục 31–40) trong [mẫu 40 episode](../../ket-qua/sample40.json) của nhóm `T005` (`4 SNS, 3 MDL, 2 PRC, 1 LBL`), kèm bằng chứng có số đo cho từng mục; bàn giao cho Hoàng Nhật Anh (P2) hợp nhất và Nguyễn Đức Cường (P3) kiểm chéo mục 31–35.
  - Phản biện chéo 5/5 mục 01–05 trong `triage_P1.json` của Nguyễn Bá Duy (P1).
- **Chặng T6 (Báo cáo, quyết định và trình bày):**
  - Hoàn thiện [báo cáo nhóm một trang](group_report.md), [bảng quyết định](../../ket-qua/decision.md) và bộ 5 slide [ket-qua/present.pdf](../../ket-qua/present.pdf).
  - Thu gom, đối chiếu tên tệp đủ 4/4 báo cáo cá nhân trong `report/team/` và bàn giao cho Nguyễn Đức Cường (P3) chốt nộp mốc `nop-d28`.

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm:** Đối chiếu tổng hợp đủ **40/40 episode** của nhóm `T005` (`19 MDL, 7 LBL, 7 SNS, 7 PRC`), khớp thứ tự `ket-qua/sample40.json`, 40/40 bằng chứng có số; khớp số liệu tái lập (`83,4% → 79,8%`, -3,59 đpt), recall có trọng số (`83,5% → 78,1%`, -5,42 đpt), IDSW (`49 → 94`) và 30 thao tác `ket-qua/fixes.csv` giữa `group_report.md`, `decision.md` và 5 trang `present.pdf`.
- **Cách kiểm:** Chạy đối chiếu tự động 40 ID và số đếm với `ket-qua/sample40.json`, kiểm tra từng ô số liệu giữa `metrics_repro.md`, `slices.md`, báo cáo nhóm và mở kiểm đủ 5 trang của `ket-qua/present.pdf`.
- **Điều đã học:** Cùng một loại lỗi (`miss` hay `fp`) có thể xuất phát từ nhiều nguyên nhân gốc khác nhau (mô hình, nhãn, cảm biến, quy trình). Khi tổng hợp báo cáo và ra quyết định, không thể quy thẳng toàn bộ mức giảm recall cho mô hình mà phải kết hợp cắt lát (Class 5 giảm -40,23 đpt), recall có trọng số, IDSW riêng và nêu rõ giới hạn thiên lệch lấy mẫu.
