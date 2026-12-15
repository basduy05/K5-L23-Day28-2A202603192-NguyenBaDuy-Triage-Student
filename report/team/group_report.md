# Báo cáo gửi đội mô hình — Nhóm T005

Một trang. Chỉ ghi số tổng hợp; không dán ảnh, nhãn hay số liệu từng hộp của dữ liệu VinFast.

## Kết luận ngắn (2 câu)

Tái lập độc lập xác nhận recall gộp giảm **3,59 điểm phần trăm** từ **83,4% (5683/6816)** ở v1 xuống **79,8% (5438/6816)** ở v2, trong khi **IDSW tăng từ 49 lên 94 (+45)**; riêng **Class 5** sụt **40,23 điểm phần trăm** (210/245 TP bị mất) đẩy mức giảm recall có trọng số lên **-5,42 điểm phần trăm**. Trong mẫu 40 episode v2, **MDL chiếm 19/40 (47,5%)**, còn lại **LBL 7/40, SNS 7/40, PRC 7/40** — nhóm khuyến nghị **Rework** mô hình v2 đồng thời **Rework** bộ nhãn (30 thao tác LiDAR) và xử lý lệch frame ở `sequence_03` trước khi đánh giá phát hành lại.

## Suy giảm recall và phân loại nguyên nhân

Recall gộp v1 = **83,4% (5683/6816)**, v2 = **79,8% (5438/6816)**. Chênh lệch = **-3,59 điểm phần trăm** (-245 TP), khớp 100% thẻ công bố. Precision gộp giảm từ **96,8% (5683/5869)** xuống **95,9% (5438/5673)** (-0,98 điểm phần trăm); Frag tăng từ **207** lên **225** (+18).

| Nguyên nhân | Số episode trong mẫu v2 | Số đã phân loại dùng làm mẫu số |
| --- | ---: | ---: |
| MDL | 19 (47,5%) | 40 |
| LBL | 7 (17,5%) | 40 |
| SNS | 7 (17,5%) | 40 |
| PRC | 7 (17,5%) | 40 |

**Giới hạn kết luận:** Mẫu 40 episode v2 ưu tiên các lỗi `id`, `cls`, `yaw`, `size` trước khi chọn đoạn `miss`/`fp` dài và nhiều episode có thể thuộc cùng một sự kiện. Do đó bảng trên mô tả phân bố mẫu v2; **chưa đủ chứng cứ để quy trực tiếp phần chênh lệch recall v1 → v2 cho từng nguyên nhân** khi chưa so cùng hộp/frame toàn tập và chưa hiệu chỉnh thiên lệch lấy mẫu.

## Căn cứ sửa nhãn

Đã chốt **30/30 thao tác hợp lệ** (áp từ trên xuống) trong `ket-qua/fixes.csv`:
- **`delete_label` (10 thao tác — dòng 3, 4, 6, 8–11, 14, 16, 19):** 7 track có 0 điểm LiDAR ở mọi frame, cách xe < 45 m, không nằm chủ yếu trong vùng mất điểm; 3 đoạn nhãn chồng lên track dài hơn với IoU > 0,7.
- **`merge` (9 thao tác — dòng 1, 2, 5, 7, 12, 13, 15, 17, 18):** 9 cặp track đứt giữa 2 frame liền kề, cùng class, vị trí dự báo lệch < 1,5 m và hướng lệch < 20°.
- **`set_class` (5 thao tác — dòng 20–24):** 5 track có một class chiếm ≥ 80% số frame, đưa các frame lẻ còn lại về class thống nhất.
- **`set_yaw` (6 thao tác — dòng 25–30):** 6 hộp ngược hướng ~180° so với các frame kề và hướng di chuyển, có ≥ 10 điểm LiDAR; chỉ đảo đầu đuôi, giữ nguyên trục hộp.
- **Ngoài phạm vi 6 thao tác:** `sequence_03` nghi lệch 1 frame giữa nhãn và LiDAR ở frame 22–28 (sau khoảng đứt trước frame 21) và 48–50 (trung bình chỉ 16% hộp < 30 m có ≥ 5 điểm ở cùng frame nhưng đạt 56% khi ghép frame kế tiếp), cùng các ca thiếu hộp nhãn giữa track. *(Điểm chất lượng nhãn tổng hợp từ coach sẽ bổ sung khi coach trả kết quả sau mốc `fixes-d28`.)*

## Phát hiện

| # | Nguyên nhân gốc | Bằng chứng (số) | Khuyến nghị | Ưu tiên |
| --- | --- | --- | --- | --- |
| 1 | MDL (Class 5, dải 10–30 m, kích thước & IDSW) | **19/40 (47,5%)** mẫu v2; Class 5 tụt **-40,23 đpt** (`84,5% → 44,3%`, mất 210/245 TP); dải 10–<30 m giảm **-7,01 đpt**; hộp ≥ 8 điểm giảm **-4,10 đpt**; IDSW tăng **49 → 94**; một số hộp class 3 v2 ngắn còn 0,59–0,65× nhãn. | Sửa đầu phát hiện Class 5, chuẩn hóa ước lượng chiều dài/hướng và bộ liên kết track của v2 trước khi phát hành. | Cao |
| 2 | PRC (lệch frame quanh khoảng đứt `sequence_03`) | **7/40 (17,5%)** mẫu v2; khi ghép 75 hộp nhãn ở đoạn nghi lệch thời gian với dự đoán muộn hơn 1 frame, số cặp khớp tăng từ **4 lên 66**; ở `sequence_03` f22–28 & 48–50, hộp < 30 m có ≥ 5 điểm tăng **16% → 56%** khi ghép frame kế tiếp. | Ghép lại nhãn và LiDAR theo timestamp cho `sequence_03`; kiểm đồng bộ quanh mọi khoảng đứt `ego = null`. | Cao |
| 3 | LBL (nhãn thừa, chồng, đứt track, sai class/yaw) | **7/40 (17,5%)** mẫu v2; đã lập **30/30 thao tác** sửa nhãn có căn cứ LiDAR trong `fixes.csv` (10 xóa, 9 gộp, 5 sửa class, 6 sửa yaw); còn ca thiếu nhãn giữa track và nhãn chồng khác class (IoU > 0,7). | Áp dụng `fixes.csv`, bổ sung kiểm tra nhãn chồng/thiếu giữa track trước khi dùng làm mốc chấm v1/v2. | Trung bình |
| 4 | SNS (điểm LiDAR thưa / vùng mất cung quét) | **7/40 (17,5%)** mẫu v2; lát **< 8 điểm LiDAR** thấp ở cả hai bản: v1 **8,2% (73/888)**, v2 **8,0% (71/888)** (-0,23 đpt); nhiều ca 0 điểm ở 28–47 m hoặc mất ≥ 90% điểm trong cung 10°. | Tách riêng lát `< 8 điểm LiDAR` khi đánh giá mô hình để không tính nhầm giới hạn cảm biến vào lỗi mô hình. | Trung bình |

## Recall có trọng số theo class

Dùng cùng bộ trọng số dương và giao thức khớp BEV IoU ≥ 0,3 cho cả v1 và v2: **Class 1–3 = 1**, **Class 4–5 = 2** (ưu tiên cao hơn cho nhóm đối tượng class 4–5 nhạy cảm về an toàn theo kịch bản đánh giá của lab).

| Phiên bản | Tổng trọng số hộp nhãn đã khớp | Tổng trọng số mọi hộp nhãn | Recall có trọng số |
| --- | ---: | ---: | ---: |
| v1 | 7231 | 8658 | 83,5% |
| v2 | 6762 | 8658 | 78,1% |

So với recall thường (**-3,59 điểm phần trăm**), mức suy giảm v1 → v2 theo recall có trọng số tăng lên **-5,42 điểm phần trăm** (nặng hơn **1,83 điểm phần trăm**) do Class 5 giảm sâu nhất (**-40,23 điểm phần trăm**). **IDSW báo riêng:** tăng từ **49** (v1) lên **94** (v2), tăng **+45 lần đổi ID** (đếm giữa hai lần khớp liên tiếp của track nhãn; ngay cả khi chỉ đếm frame liền kề cũng tăng **27 → 51**).

## Quyết định: Rework (Mô hình v2, Bộ nhãn & Đồng bộ `sequence_03`) / Hold (Đánh giá vùng < 8 điểm LiDAR) — điều kiện: sửa đầu phát hiện Class 5 & tracker v2, áp dụng `fixes.csv`, ghép lại timestamp `sequence_03` rồi đo lại v1/v2.

Chi tiết trong `ket-qua/decision.md`.
