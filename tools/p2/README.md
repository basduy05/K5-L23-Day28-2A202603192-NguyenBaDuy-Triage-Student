# Công cụ P2 · Day 28

Chạy tại gốc repo với Python 3.10 trở lên, NumPy và Node.js 18 trở lên. Đặt gói dữ liệu trong `student_pack/`. Thay `MA_NHOM` bằng mã nhóm đã chốt.

```powershell
python check_setup.py
python tools/p2/p2.py MA_NHOM
python tools/p2/do_luong.py
```

Lệnh thứ hai đối chiếu mẫu v2 của evalkit với hàm lấy mẫu của giao diện. Nếu khớp, công cụ tạo `ket-qua/sample40.json`, bảng phân công và phiếu P2 trong `local/P2/nhom_MA_NHOM/`. Công cụ giữ nguyên mẫu có sẵn và báo lỗi nếu mẫu khác kết quả tính lại.

Lệnh cuối in số đo theo track cho mục 11–25. Để chọn riêng từng mục, chạy `python tools/p2/do_luong.py 11 15`. Với lỗi đổi ID phía dự đoán, công cụ so sánh hai phiên bản trên cùng các track nhãn liên quan.

## Kiểm và gộp bản xuất từ thẻ 3

Ví dụ dưới đây dùng bốn tệp đã lưu trong thư mục `local/`.

```powershell
node tools/p2/kiem_json.cjs local/P2.json
python tools/p2/p2.py MA_NHOM --parts local/P1.json local/P2.json local/P3.json local/P4.json
python tools/p2/p2.py MA_NHOM --check ket-qua/triage.json
```

Lệnh Node.js chạy hàm nhập và xuất của giao diện trong bộ nhớ, kiểm đúng mục 11–20 theo thứ tự mẫu. Lệnh `--parts` yêu cầu mỗi vai nộp đúng 10 ID được giao, mã nguyên nhân hợp lệ và bằng chứng có chữ số. Bản gộp nằm ở `local/P2/nhom_MA_NHOM/triage_nhap.json`. Nhập bản này vào thẻ 3 để rà lập luận, xử lý xung đột rồi xuất tệp nhóm trước khi chạy `--check`.

Các kiểm tra định dạng không đánh giá độ đúng của nguyên nhân. Chỉ chia sẻ dữ liệu và bản xuất trong phạm vi nhóm được phép.
