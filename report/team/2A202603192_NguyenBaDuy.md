# Báo cáo cá nhân · Day 28

- **Họ và tên** Nguyễn Bá Duy
- **MSSV** `2A202603192`
- **Vai trò** P1 · Trưởng đánh giá
- **Mã nhóm** `T005`

## Việc đã thực hiện

- **Tái lập chỉ số.** Đo cả hai phiên bản trên 5 sequence với BEV IoU ≥ 0,3 và tổng hợp trong `ket-qua/metrics_repro.md`. Recall v1 là 83,4% (5683/6816), v2 là 79,8% (5438/6816), giảm 3,59 điểm phần trăm. Precision lần lượt là 96,8% (5683/5869) và 95,9% (5438/5673). IDSW tăng từ 49 lên 94, Frag từ 207 lên 225.
- **Cắt lát.** Dùng cùng tập hộp nhãn khi so v1 và v2. Phân tích theo khoảng cách, class, số điểm LiDAR và vị trí theo thời gian trong `ket-qua/slices.md`. Trong các lát đủ mẫu, class 5 giảm nhiều nhất, từ 84,5% (441/522) xuống 44,3% (231/522).
- **Recall có trọng số.** Dùng kịch bản của lab với trọng số 1 cho class 1–3 và 2 cho class 4–5. Recall giảm từ 83,5% (7231/8658) xuống 78,1% (6762/8658), giảm 5,42 điểm phần trăm. Bảng bàn giao cho Phạm Mạnh Hùng ghi tử số và mẫu số có trọng số, cùng IDSW theo số sự kiện.
- **Triage mục 01–10.** Xuất `triage_P1.json` để Hoàng Nhật Anh hợp nhất. Trong 10 episode được giao của T005, 8 mục được gán MDL và 2 mục được gán PRC. Mục 02, 07, 09 và 10 dùng mã tạm. Bằng chứng trong tệp ghi giả thuyết còn lại hoặc phép đo cần làm để xác nhận.
- **Kiểm tra bản triage của P2.** Tái tạo mẫu T005 bằng `evalkit` và đối chiếu thứ tự 40 ID với bản bàn giao. Cả 5 mục được giao kiểm chéo có mã hợp lệ và bằng chứng chứa số qua kiểm tra định dạng. Phần xác nhận số đo và nguyên nhân trên BEV/LiDAR còn chờ thực hiện.

## Kiểm chứng và điều đã học

- **Kiểm chứng chỉ số.** Đối chiếu dòng gộp trong Markdown với đầu ra của `python -m evalkit --metrics all --v1` và `python -m evalkit --metrics all`, kiểm cả số hộp khớp lẫn mẫu số. Bảng gộp khớp thẻ công bố ở mức hiển thị cho recall, precision, IDSW và Frag.
- **Kiểm chứng triage.** Dùng AI hỗ trợ phân tích số đo LiDAR và so khớp v1/v2 từ `evalkit` chạy trên máy, gồm số điểm trong hộp, IoU, chuỗi đổi ID và khoảng cách đến điểm đứt dữ liệu. Đã đối chiếu 10/10 ID với đúng thứ tự mẫu T005, kiểm mã nguyên nhân và xác nhận cả 10 bằng chứng có số.
- **Nhận xét từ phép kiểm.** Mức giảm 40,23 điểm phần trăm của class 5 lớn hơn mức giảm gộp 3,59 điểm phần trăm. Xem cả hai giúp xác định class cần phân tích sâu ở T4. Kết quả cắt lát cho biết lỗi tập trung ở đâu, còn bằng chứng từng episode giúp xác định nguyên nhân.

## Phần chờ bổ sung sau khi kiểm thực tế

Ghi kết quả đối chiếu BEV/LiDAR mục 11–15 và nhận xét về bản nháp sửa nhãn khi nhận từ Nguyễn Đức Cường.
