# Báo cáo cá nhân · Day 28

- Hoàng Nhật Anh · 2A202603183
- Nhóm T005 · P2, Trưởng phân loại

## Việc đã thực hiện

Ở chặng T4, em dùng mã T005 để tạo [mẫu 40 episode](../../ket-qua/sample40.json) cho v2 và chia mỗi thành viên 10 mục theo thứ tự ban đầu. Em phụ trách mục 11–20, đối chiếu số đo của mục 21–25 với bản P3 và gộp [kết quả phân loại của bốn thành viên](../../ket-qua/triage.json).

Bản gộp giữ nguyên lựa chọn của từng người, gồm 19 MDL, 7 LBL, 7 SNS và 7 PRC. Nhóm còn cần thống nhất một số trường hợp đổi ID và nhãn chồng nhau. Mẫu ưu tiên một số loại lỗi nên em chỉ dùng số đếm để mô tả 40 mục đã xem.

## Kiểm chứng và điều đã học

Em đối chiếu danh sách do evalkit tạo với hàm lấy mẫu của giao diện. Sau khi chạy thử các hàm nhập và xuất JSON, cả 40 ID đều khác nhau, đúng thứ tự và đủ bằng chứng có số. Em dùng AI hỗ trợ viết mã và phân tích, sau đó đối chiếu số đo bằng evalkit trên máy.

Khi kiểm tra một đoạn nghi lệch thời gian, em giữ nguyên 75 hộp nhãn và thử ghép với dự đoán muộn hơn một frame. Số cặp khớp tăng từ 4 lên 66. Phép thử này giúp phân biệt lỗi đồng bộ với tín hiệu LiDAR thưa. Em giữ nguyên dữ liệu gốc.

Trong 10 mục của em, có 3 mục đổi ID liên quan tới cùng một vùng có hai hộp nhãn chồng nhau. Khi thử ghép riêng theo class, một số lần đổi ID biến mất. Qua đó em thấy cần kiểm tra cả cách ghép và quỹ đạo nhãn trước khi kết luận mô hình mất dấu. Em giữ nguyên cách ghép gốc của bài khi lấy mẫu.
