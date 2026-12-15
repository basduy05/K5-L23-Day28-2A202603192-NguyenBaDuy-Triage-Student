# Báo cáo cá nhân · Day 28

- MSSV: 2A202603040
- Họ và tên: Nguyễn Đức Cường
- Mã nhóm và vai trò: T005 · P3 Trưởng sửa nhãn kiêm P5 Điều phối

## Việc đã thực hiện

| Chặng | Phần việc | Kết quả |
| --- | --- | --- |
| T1 | Chốt mã nhóm T005, điền phân công, kiểm gói dữ liệu | `TEAM.md`; `check_setup.py` báo "Sẵn sàng." |
| T4 | Phân loại mục 21–30 | 10/10 mục: MDL 3, LBL 2, SNS 2, PRC 3 |
| T4 | Kiểm chéo mục 31–35 của Phạm Mạnh Hùng | 5/5 mục (MDL 2, SNS 2, PRC 1). Số đo ủng hộ rõ 4 mục: 2 mục MDL vẫn có điểm LiDAR ở mọi frame lỗi; 2 mục SNS mất điểm ở mọi frame lỗi và đều nằm trong vùng mất điểm. Mục PRC 33 nằm trong đoạn nghi lệch frame nhưng không có nhãn nào gần hộp dự đoán ở frame trước, cùng frame và sau, nên đề nghị bổ sung giả thuyết LBL (thiếu nhãn) |
| T5 | Sửa nhãn theo điểm LiDAR | `ket-qua/fixes.csv`, bản nháp 30 thao tác: 10 `delete_label`, 9 `merge`, 6 `set_yaw`, 5 `set_class` |

Căn cứ sửa nhãn ở mức tổng hợp:

- `delete_label`: 7 track có 0 điểm LiDAR trong hộp ở mọi frame, cách xe dưới 45 m, không nằm chủ yếu trong vùng mất điểm; 3 đoạn nhãn chồng lên một track dài hơn với IoU trên 0,7.
- `merge`: 9 cặp track đứt giữa hai frame liền kề, vị trí dự báo lệch dưới 1,5 m, hướng lệch dưới 20°, cùng class.
- `set_class`: 5 track có một class chiếm ít nhất 80% số frame, đưa các frame còn lại về class đó.
- `set_yaw`: 6 hộp ngược hướng với các frame kề và với hướng đi của vật, có ít nhất 10 điểm trong hộp; chỉ đảo đầu đuôi, giữ nguyên trục hộp.

Lỗi nhãn không sửa được bằng công cụ: sequence_03 có hai đoạn nghi nhãn lệch frame so với LiDAR, ở frame 22–28 (ngay sau khoảng đứt trước frame 21) và 48–50. Trong các đoạn này, trung bình 16% hộp nhãn cách xe dưới 30 m có từ 5 điểm trở lên khi so với điểm cùng frame, nhưng là 56% khi so với điểm của frame kế tiếp. Khuyến nghị ghép lại nhãn và LiDAR theo timestamp cho sequence_03.

## Kiểm chứng và điều đã học

- Kết quả đã kiểm: 10 episode trong bản nháp trùng đúng mục 21–30 của mẫu T005, không lặp ID, và cả 10 bằng chứng đều có số.
- Cách kiểm: so ID và thứ tự với `sample40.json` bằng script chạy trên máy. Phép kiểm này chỉ xác nhận định dạng, chưa xác nhận mã nguyên nhân là đúng.
- Kết quả kiểm `fixes.csv`: 30/30 dòng hợp lệ khi áp lần lượt từ trên xuống. Phép kiểm này xác nhận thao tác chạy được, chưa xác nhận nhãn sau sửa là đúng.
- Điều đã học: hộp nhãn có 0 điểm LiDAR chưa chắc là nhãn thừa. Cần loại trừ vùng mất điểm và đoạn lệch frame trước khi xóa.

## Sử dụng công cụ AI

Claude chay script trên máy
