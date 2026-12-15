# Báo cáo cá nhân · Day 28

- **MSSV:** 2A202603240
- **Họ và tên:** Phạm Mạnh Hùng
- **Mã nhóm và vai trò:** T005 — P4, Trưởng báo cáo, quyết định và trình bày

## Việc đã thực hiện

- **Chặng T4 (Phân loại lỗi & kiểm chéo):**
  - Hoàn thành phân loại 10/10 episode (Mục 31–40) trong [mẫu 40 episode](../../ket-qua/sample40.json) của nhóm `T005`, kèm bằng chứng có số đo cho từng mục; bàn giao cho Hoàng Nhật Anh (P2) hợp nhất vào `ket-qua/triage.json` và cho Nguyễn Đức Cường (P3) kiểm chéo mục 31–35 (báo sớm ứng viên liên quan lỗi nhãn).
  - Phối hợp phản biện chéo mục 01–05 của Nguyễn Bá Duy (P1).
- **Chặng T6 (Báo cáo, quyết định và trình bày):**
  - Dựng khung [báo cáo nhóm](group_report.md), [bảng quyết định](../../ket-qua/decision.md) và bộ 5 slide cho `ket-qua/present.pdf`; tiếp nhận và rà soát báo cáo cá nhân trong `report/team/` để tổng hợp bàn giao cho Nguyễn Đức Cường (P3) chốt nộp mốc `nop-d28`.

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm:** Trong 10 mục 31–40 đã phân loại, phân bố nguyên nhân gốc gồm **4 SNS, 3 MDL, 2 PRC và 1 LBL** (10/10 mục đủ định dạng JSON và có bằng chứng định lượng; 3/10 mục có ghi nhận thêm giả thuyết phụ khi hai nguyên nhân cùng có thể góp phần).
- **Cách kiểm:** Đối chiếu toàn bộ 10 mã episode khớp thứ tự mẫu cố định `T005` trong `ket-qua/sample40.json`, kiểm tra vị trí lỗi so với các khoảng đứt dữ liệu trên bản đồ nhiệt, kết hợp kiểm tra số điểm LiDAR, khoảng cách và tính liên tục của hộp nhãn qua các frame trước–trong–sau episode.
- **Điều đã học:** Cùng một loại lỗi (`miss` hoặc `fp`) có thể xuất phát từ nhiều nguyên nhân gốc rất khác nhau (thiếu điểm LiDAR ở xa `SNS`, cụm lỗi đồng thời ngay sau khoảng đứt `PRC`, thiếu nhãn giữa track `LBL`, hay mô hình bỏ sót dù còn nhiều điểm `MDL`). Vì vậy khi tổng hợp báo cáo nhóm, không thể gán nguyên nhân hàng loạt theo loại lỗi hay quy thẳng toàn bộ mức giảm recall v1 → v2 cho mô hình mà phải nêu rõ giới hạn lấy mẫu và bằng chứng tách nguyên nhân.
