# Kế hoạch thực hành Day 28 cho nhóm 4 người

Mục tiêu là tái lập đánh giá mô hình 3D v1/v2, phân loại nguyên nhân gốc cho 40 episode, sửa nhãn có căn cứ LiDAR và đưa ra quyết định Release / Hold / Rework. Các mốc dưới đây tính từ khi bắt đầu buổi lab. Đường dẫn tệp và lệnh tính từ gốc repo.

## Phân công và mốc bàn giao

| Thành viên | Phụ trách | Phần mẫu T4 theo thứ tự ban đầu | Kiểm chéo |
| --- | --- | --- | --- |
| Nguyễn Bá Duy | Trưởng đánh giá, tái lập chỉ số và cắt lát | Mục 01–10 | Mục 11–15 của Hoàng Nhật Anh |
| Hoàng Nhật Anh | Trưởng phân loại, quản lý mẫu và hợp nhất bằng chứng | Mục 11–20 | Mục 21–25 của Nguyễn Đức Cường |
| Nguyễn Đức Cường | Trưởng sửa nhãn kiêm điều phối, thực hiện nộp GitHub | Mục 21–30 | Mục 31–35 của Phạm Mạnh Hùng |
| Phạm Mạnh Hùng | Trưởng báo cáo, quyết định và trình bày | Mục 31–40 | Mục 01–05 của Nguyễn Bá Duy |

| Khi nào | Người gửi → Người nhận | Đầu ra và điều kiện bàn giao |
| --- | --- | --- |
| Phút 10 | Nguyễn Đức Cường → Cả nhóm | Mã nhóm đã chốt, vai và đường dẫn repo nộp đã được lớp duyệt. Cả nhóm xác nhận `python check_setup.py` báo “Sẵn sàng.” |
| Phút 30 | Nguyễn Bá Duy → Hoàng Nhật Anh, Phạm Mạnh Hùng | `ket-qua/metrics_repro.md` gồm v1/v2, từng sequence và gộp, tử số/mẫu số và cách giải thích chênh lệch |
| Phút 45 | Nguyễn Bá Duy → Hoàng Nhật Anh, Nguyễn Đức Cường, Phạm Mạnh Hùng | `ket-qua/slices.md` có lát suy giảm nhiều nhất, lát thấp ở cả hai bản và dấu hiệu theo thời gian |
| Phút 50 | Hoàng Nhật Anh → Cả nhóm | Mẫu 40 cố định và bảng nội bộ ghép số thứ tự với ID episode, gồm 10 mục mỗi vai |
| Phút 75 | Cả nhóm → Người kiểm chéo | Bản nháp 10 episode theo phân công, đủ số để người kiểm đối chiếu |
| Phút 82 | Cả nhóm → Hoàng Nhật Anh | JSON xuất từ công cụ sau khi xử lý phản hồi, kèm danh sách mục còn tranh luận |
| Phút 90 | Hoàng Nhật Anh → Coach, Nguyễn Đức Cường, Phạm Mạnh Hùng | Coach nhận `triage.json` và `sample40.json` qua kênh đã công bố. Nguyễn Đức Cường nhận ứng viên LBL và bằng chứng, Phạm Mạnh Hùng nhận số đếm theo nguyên nhân và giới hạn kết luận |
| Phút 105 | Nguyễn Đức Cường → Nguyễn Bá Duy, Phạm Mạnh Hùng | Bản nháp `fixes.csv` cho Nguyễn Bá Duy kiểm chéo. Phạm Mạnh Hùng nhận số thứ tự thao tác, căn cứ tổng hợp và các lỗi cần khuyến nghị |
| Phút 110 | Nguyễn Đức Cường → Coach | `ket-qua/fixes.csv` được chốt và tag `fixes-d28` có trên repo nộp. Tệp chỉ nộp một lần |
| Phút 125 | Cả nhóm → Phạm Mạnh Hùng | Bốn báo cáo cá nhân. Nguyễn Bá Duy gửi thêm recall có trọng số, Nguyễn Đức Cường gửi điểm tổng hợp nếu coach đã phản hồi |
| Phút 130 | Phạm Mạnh Hùng → Nguyễn Đức Cường | Báo cáo nhóm, quyết định, PDF và bốn báo cáo cá nhân đã rà tên tệp. Cả nhóm xác nhận các số chính trước khi chốt |
| Phút 135 | Nguyễn Đức Cường → Coach, cả nhóm | Tag `nop-d28`, nhánh nộp và URL repo để từng người nộp LMS |
| Phút 175–180 | Từng người → Coach | Ba câu exit ticket theo kênh coach thông báo |

Mỗi lần bàn giao, gửi đường dẫn tệp hoặc gửi tệp qua kênh nội bộ được duyệt. Ghi rõ người gửi, người nhận, trạng thái (bản nháp hay bản chốt), số mục đã xong và phần còn vướng. Người nhận xác nhận đã mở đúng bản và báo lại nếu thiếu nội dung. Mỗi tệp nộp có một người giữ bản chính theo bảng trên.

## Nguyễn Bá Duy · Trưởng đánh giá

**Nhận từ ai.** Nguyễn Đức Cường gửi mã nhóm và repo nộp. Coach cấp gói dữ liệu. Hoàng Nhật Anh gửi danh sách episode đầu giờ T4. Nguyễn Đức Cường gửi bản nháp thao tác ở T5 để kiểm chéo.

1. **Phút 10–30.** Sao chép [mẫu tái lập](templates/metrics_repro.md) sang `ket-qua/metrics_repro.md`. Chạy hai lệnh dưới đây. Ghi TP, số hộp nhãn, số hộp dự đoán, recall, precision, IDSW và Frag cho năm sequence và dòng gộp ở cả hai phiên bản.

   ```sh
   python -m evalkit --metrics all --v1
   python -m evalkit --metrics all
   ```

   Dùng BEV IoU ≥ 0,3, khớp tham lam theo IoU và bỏ qua class khi khớp. Tính recall gộp bằng tổng TP chia tổng hộp nhãn, precision bằng tổng TP chia tổng hộp dự đoán. Ghi IDSW và Frag dưới dạng số lần, kèm quy tắc đếm. So với thẻ công bố, ghi chênh lệch tỷ lệ theo điểm phần trăm. Nếu cần giải thích, thử từng yếu tố riêng như `--iou 0.5` hoặc `--consecutive-idsw`, rồi ghi rõ phần chênh lệch còn chưa giải thích được. **Gửi Hoàng Nhật Anh và Phạm Mạnh Hùng trước phút 30.**
2. **Phút 30–45.** Sao chép [mẫu cắt lát](templates/slices.md). Dùng cùng điều kiện lọc hộp nhãn cho hai phiên bản và đếm hộp khớp bằng `lab_match >= 0`. Phân tích ít nhất bốn lát, bao phủ khoảng cách BEV, class, mật độ điểm LiDAR và vị trí trong sequence. Với mật độ điểm, dùng `n_points` của dòng `src=label` trong `support.csv`, ghép theo sequence, frame và ID nhãn. Với thời gian, so đầu/giữa/cuối và định nghĩa cửa sổ quanh khoảng đứt từ `ego.json`. Ghi `TP/số hộp nhãn` cho mỗi ô, đánh dấu mẫu dưới 30, ghi riêng lát không có hộp. Chỉ ra nơi nhiều track lỗi đồng thời, lát giảm nhiều nhất và lát thấp ở cả hai bản. **Gửi `ket-qua/slices.md` cho Hoàng Nhật Anh, Nguyễn Đức Cường, Phạm Mạnh Hùng trước phút 45.**
3. **Phút 45–90.** Phân loại 10 mục 01–10 theo quy trình T4 bên dưới. Kiểm mục 11–15 của Hoàng Nhật Anh, trả nhận xét cho Hoàng Nhật Anh theo ID episode. Gửi bản xuất của mình lại Hoàng Nhật Anh trước phút 82.
4. **Phút 90–125.** Kiểm cùng Nguyễn Đức Cường phần bằng chứng LiDAR và thứ tự áp dụng của bản nháp `fixes.csv` trước phút 108. Tính recall có trọng số từ class của hộp nhãn bằng cách lấy tổng trọng số hộp khớp chia tổng trọng số mọi hộp nhãn. Dùng cùng trọng số dương và giao thức khớp cho v1/v2. **Gửi Phạm Mạnh Hùng** bảng trọng số và lý do chọn, tử số/mẫu số có trọng số từng bản, chênh lệch so với recall thường và IDSW riêng. Gửi báo cáo cá nhân trước phút 125.

## Hoàng Nhật Anh · Trưởng phân loại

**Nhận từ ai.** Nguyễn Đức Cường gửi mã nhóm đã chốt. Nguyễn Bá Duy gửi bảng chỉ số và cắt lát. Nguyễn Bá Duy, Nguyễn Đức Cường, Phạm Mạnh Hùng gửi bản xuất JSON và phản hồi kiểm chéo. Nguyễn Bá Duy phản biện mục 11–15 do Hoàng Nhật Anh phụ trách.

1. **Phút 45–50.** Chạy lệnh dưới đây với mã đã chốt, rồi nhập cùng mã và lấy mẫu tại thẻ 3 của `error_triage.html`. Đối chiếu đủ 40 ID và thứ tự ban đầu. **Gửi cả nhóm** danh sách ID và dải 10 mục theo bảng phân công. Giữ nguyên mã nhóm trong mọi bản xuất.

   ```sh
   python -m evalkit --sample MA_NHOM
   ```

2. **Phút 50–82.** Làm mục 11–20 và phản biện mục 21–25 của Nguyễn Đức Cường. Báo sớm ứng viên LBL có điểm LiDAR rõ cho Nguyễn Đức Cường. Hỏi lại người làm nếu bằng chứng mới liệt kê số mà chưa giải thích con số ủng hộ nguyên nhân nào. Kiểm chéo cả các trường hợp có nhiều giả thuyết.
3. **Phút 82–90.** Giữ bản xuất dự phòng, nhập lần lượt các JSON vào bản nhóm trong giao diện. Đối chiếu trùng ID hoặc xung đột với người làm và người kiểm. Kiểm đúng mã nhóm và mẫu v2, đủ 40 ID duy nhất, giao diện hiện “Đã gán 40/40”, “có số 40/40”, và tập ID gán trùng với `sample40.json`. Xuất `ket-qua/triage.json` và `ket-qua/sample40.json`.
4. **Bàn giao.** Phút 90, **gửi coach** hai tệp qua kênh nội bộ đã công bố và **gửi Nguyễn Đức Cường** danh sách LBL có ID episode/track, frame liên quan, số đo LiDAR và mức chắc chắn. **Gửi Phạm Mạnh Hùng** số đếm MDL/LBL/SNS/PRC trên 40 episode, các phát hiện tổng hợp và giới hạn do cách lấy mẫu. Tổng bốn nhóm nguyên nhân phải bằng 40. Gửi báo cáo cá nhân cho Phạm Mạnh Hùng trước phút 125.

### Cách làm chung cho 10 episode của mỗi người

1. Mở đúng ID được giao ở thẻ 3. Xem BEV và các frame trước, trong, sau episode. Đọc trung vị/tối thiểu số điểm, khoảng cách, độ ổn định của nhãn, dấu hiệu gần khoảng đứt và số track lỗi đồng thời. Khi cần, dùng `python -m evalkit --episodes sequence_01 --v1` với sequence tương ứng để đối chiếu v1.
2. Chọn `MDL` (mô hình), `LBL` (nhãn), `SNS` (cảm biến) hoặc `PRC` (quy trình). Viết `evidence` theo cấu trúc **số đo + điều nó giải thích + phép kiểm nếu còn nghi ngờ**. Khi hai giả thuyết cùng phù hợp, chọn mã tạm, ghi giả thuyết còn lại và phép đo phân biệt. Dùng bằng chứng từng episode để quyết định, kể cả khi các episode cùng loại lỗi.
3. Phút 75, gửi bản nháp cho người kiểm. Người kiểm trả theo ID với nhận xét cụ thể về số đo, logic hoặc phép kiểm cần thêm. Phút 82, gửi Hoàng Nhật Anh tệp xuất của mình và vấn đề còn mở. Dùng tên bản bàn giao có mã vai để Hoàng Nhật Anh nhận đúng bản. Giữ các bản trung gian trong thư mục `local/` hoặc kênh nội bộ được duyệt.

## Nguyễn Đức Cường · Trưởng sửa nhãn kiêm điều phối

**Nhận từ ai.** Coach xác nhận gói dữ liệu, kênh nội bộ, repo và quyền truy cập. Nguyễn Bá Duy gửi lát đáng xem và phản hồi kiểm `fixes.csv`. Hoàng Nhật Anh gửi danh sách ứng viên LBL và hai tệp T4. Phạm Mạnh Hùng gửi bộ hồ sơ cuối.

1. **Phút 0–10.** Chốt tên và mã nhóm với cả đội, dùng 2–24 ký tự in hoa không dấu, chữ số, `-` hoặc `_`. Điền `TEAM.md` trong repo nộp được lớp duyệt, gửi mã và phân công cho cả nhóm. Sau khi coach phát gói, giải nén `student_pack/` cạnh `error_triage.html`, chạy `python check_setup.py` và `python -m evalkit --metrics sequence_01`. Nếu có tệp ngoài danh sách phát hoặc thiếu gói, báo coach để xử lý. Xác minh quyền đọc của coach trước phút 110.
2. **Phút 45–90.** Làm mục 21–30, phản biện mục 31–35 của Phạm Mạnh Hùng. Gửi bản xuất cho Hoàng Nhật Anh trước phút 82. Xem trước các ứng viên LBL có số đo đủ rõ để vào T5 đúng giờ.
3. **Phút 90–108.** Từ danh sách Hoàng Nhật Anh, mở track ở thẻ 4 và kiểm điểm LiDAR qua các frame liên quan. Ưu tiên lỗi có căn cứ trực tiếp, chọn tối đa 30 thao tác. Công cụ hỗ trợ `delete_label`, `set_size`, `set_yaw`, `set_class`, `merge` và `split`. Dùng phép đo LiDAR để quyết định giá trị sửa. Rà bảng từ trên xuống và kiểm ID các dòng sau mỗi thao tác tách/gộp. Khi mọi dòng hợp lệ, xuất `ket-qua/fixes.csv` với header `op,seq,track,a1,a2,a3,a4`. Gửi bản nháp Nguyễn Bá Duy ở phút 105 và xử lý nhận xét trước phút 108. Với mỗi dòng, chuẩn bị cho Phạm Mạnh Hùng số thứ tự thao tác và diễn giải phép đo ở mức tổng hợp. Ghi lỗi ngoài khả năng các thao tác thành khuyến nghị.
4. **Phút 110 và 135.** Thực hiện hai mốc Git bên dưới. Phút 110 chỉ chốt tệp sửa nhãn và tag tương ứng. Nếu coach trả điểm chất lượng nhãn tổng hợp, gửi cho Phạm Mạnh Hùng. Phút 130 nhận hồ sơ chốt từ Phạm Mạnh Hùng, đối chiếu đủ tên tệp và quyền repo, rồi nộp đúng phút 135. Gửi Phạm Mạnh Hùng báo cáo cá nhân trước phút 125.

## Phạm Mạnh Hùng · Trưởng báo cáo

**Nhận từ ai.** Nguyễn Bá Duy gửi bảng tái lập, lát, trọng số và IDSW. Hoàng Nhật Anh gửi số đếm nguyên nhân và giới hạn suy luận. Nguyễn Đức Cường gửi căn cứ LiDAR theo số thứ tự dòng sửa và kết quả tổng hợp của coach nếu có. Mỗi vai gửi báo cáo cá nhân do chính mình viết.

1. **Phút 10–45.** Mở [mẫu báo cáo nhóm](report/team/group_report.md) và [mẫu quyết định](templates/decision.md). Dựng trước bố cục một trang và năm slide. Điền số đã kiểm từ Nguyễn Bá Duy vào các phần tương ứng.
2. **Phút 45–90.** Làm mục 31–40, phản biện mục 01–05 của Nguyễn Bá Duy và gửi bản xuất cho Hoàng Nhật Anh trước phút 82. Phút 90, nhận bảng đếm từ Hoàng Nhật Anh và kiểm tổng 40 trước khi đưa vào báo cáo. Mẫu v2 ưu tiên một số loại lỗi và độ dài, nên dùng tỷ lệ trên 40 để mô tả mẫu. Chỉ ước lượng phần suy giảm recall theo nguyên nhân khi đã so cùng hộp và frame giữa v1/v2, giải thích cách xử lý thiên lệch lấy mẫu và ghi giả định. Nếu thiếu căn cứ, ghi rõ phần suy giảm chưa thể quy cho từng nguyên nhân.
3. **Phút 90–130.** Hoàn thành `report/team/group_report.md` với recall gộp, chênh lệch điểm phần trăm, số đếm nguyên nhân, căn cứ sửa, phát hiện có số đo và khuyến nghị ưu tiên. Bổ sung recall có trọng số và IDSW riêng. Viết `ket-qua/decision.md` cho mô hình v2 hoặc bộ nhãn liên quan. Mỗi dòng ghi quyết định, lý do định lượng, điều kiện và người làm tiếp. Với Hold, ghi phép đo cần bổ sung. Với Rework, ghi phần cần làm lại. Với Release, ghi điều kiện sử dụng tiếp.
4. **Xuất `ket-qua/present.pdf`.** Năm slide lần lượt là giả thuyết và phương pháp, số liệu tái lập, phân tích lát, kết quả phân loại có bằng chứng tổng hợp, quyết định và điều kiện. Mở PDF kiểm đủ trang và số liệu khớp báo cáo. **Bàn giao Nguyễn Đức Cường trước phút 130** báo cáo nhóm, quyết định, PDF và bốn báo cáo cá nhân.
5. **Chuẩn bị trình bày.** Nếu lớp có 5 nhóm, dùng 6 phút trình bày và 2 phút chất vấn. Phạm Mạnh Hùng mở và chốt quyết định, Nguyễn Bá Duy giải thích tái lập và lát, Hoàng Nhật Anh giải thích bằng chứng triage, Nguyễn Đức Cường giải thích căn cứ sửa. Dùng công cụ trực tiếp nếu cần minh họa theo hướng dẫn của lớp.

## Báo cáo cá nhân, GitHub và LMS

- Mỗi người sao chép [mẫu báo cáo cá nhân](templates/individual_report.md) thành `report/team/<MSSV>_<HoTenKhongDau>.md` trên repo nộp được duyệt. Ghi vai, phần việc thực sự làm, đường dẫn sản phẩm, một kết quả đã tự kiểm, cách kiểm và một điều học được. Gửi Phạm Mạnh Hùng kiểm đủ trước phút 125.
- Nguyễn Đức Cường chạy các lệnh dưới đây trên nhánh nộp của repo được Key Coach xác nhận. Kiểm `git remote -v`, `git status --short`, và `git diff --cached --name-only` trước mỗi commit. Mốc 110 chỉ stage `fixes.csv`. Mốc 135 thay bốn đường dẫn mẫu bằng tên báo cáo thật. Dùng `git ls-remote --tags origin fixes-d28 nop-d28` và kiểm lại các tag cùng quyền đọc trên GitHub. Nếu push lỗi, kiểm remote và quyền trước khi thử lại bằng chính commit đã chốt.

  ```sh
  # Phút 110
  git add -- ket-qua/fixes.csv
  git diff --cached --name-only
  git commit -m "Nộp sửa nhãn Day 28"
  git tag fixes-d28
  git push origin fixes-d28

  # Phút 135: thay bốn đường dẫn mẫu bằng đường dẫn thật trước khi chạy
  git add -- TEAM.md ket-qua/metrics_repro.md ket-qua/slices.md ket-qua/triage.json ket-qua/sample40.json ket-qua/decision.md ket-qua/present.pdf report/team/group_report.md report/team/BAO_CAO_P1.md report/team/BAO_CAO_P2.md report/team/BAO_CAO_P3.md report/team/BAO_CAO_P4.md
  git diff --cached --name-only
  git commit -m "Nộp hồ sơ nhóm Day 28"
  git tag nop-d28
  git push origin nop-d28
  git push origin HEAD
  git ls-remote --tags origin fixes-d28 nop-d28
  ```

- Từng người nộp URL repo nhóm trên tài khoản LMS cá nhân theo giờ GMT+7 và mục do Key Coach xác nhận. Phút 175–180, tự điền [exit ticket](templates/exit_ticket.md) và gửi qua kênh coach công bố.
- Giữ `student_pack/`, ảnh chụp, nhãn gốc và bản xuất tạm ngoài Git. Dùng số tổng hợp trong báo cáo và slide. Hồ sơ có số liệu episode/track, họ tên và MSSV chỉ dùng trong repo nộp hoặc kênh có quyền truy cập được lớp xác nhận, theo [quy định dữ liệu](RULES.md).

Đối chiếu [mốc tự kiểm](CHECKPOINTS.md), [cách nộp](SUBMISSION.md), [rubric](RUBRIC.md) và [bài Lab đầy đủ](docs/lab-day28.html) trước khi chốt.
