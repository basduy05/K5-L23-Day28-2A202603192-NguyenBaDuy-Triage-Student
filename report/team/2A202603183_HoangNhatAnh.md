# Báo cáo cá nhân · Day 28

- Hoàng Nhật Anh · 2A202603183
- Nhóm T005 · P2, Trưởng phân loại

## Việc đã thực hiện

Ở chặng T4, em dùng mã T005 để tạo [mẫu 40 episode](../../ket-qua/sample40.json) cho v2 và chia mỗi thành viên 10 mục theo thứ tự ban đầu. Em đã chuẩn bị bản phân loại cho mục 11–20 và bảng đối chiếu cho 5 mục đầu của P3. Bản nhóm còn chờ phản hồi kiểm chéo và các tệp của những thành viên khác.

## Kiểm chứng và điều đã học

Em đối chiếu danh sách do evalkit tạo với hàm lấy mẫu của giao diện. Cả 40 ID đều khác nhau và khớp đúng thứ tự. Khi phân tích lỗi đổi ID, em so sánh cùng đoạn ở v1 và v2 rồi kiểm tra số điểm LiDAR và độ chồng giữa các hộp nhãn.

Trong 10 mục của em, có 3 mục đổi ID liên quan tới cùng một vùng có hai hộp nhãn chồng nhau. Khi thử ghép riêng theo class, một số lần đổi ID biến mất. Qua đó em thấy cần kiểm tra cả cách ghép và quỹ đạo nhãn trước khi kết luận mô hình mất dấu. Em giữ nguyên cách ghép gốc của bài khi lấy mẫu.
