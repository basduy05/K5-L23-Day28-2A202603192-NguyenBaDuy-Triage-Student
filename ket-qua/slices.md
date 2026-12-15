# Cắt lát recall và phân tích theo thời gian

Cùng tập hộp nhãn cho v1/v2. Tử số là số hộp có `lab_match >= 0` ở ngưỡng IoU 0,3. Số điểm tra theo `(src=label, frame, track ID)` trong từng sequence. Hộp thiếu số đo nằm ở lát riêng.

| Lát | Recall v1 | Recall v2 | v2 − v1 (điểm %) |
| --- | --- | --- | --- |
| Khoảng cách BEV < 10 m | 92,3% (492/533) | 91,2% (486/533) | -1,13 |
| Khoảng cách BEV 10 đến < 30 m | 86,9% (2121/2441) | 79,9% (1950/2441) | -7,01 |
| Khoảng cách BEV ≥ 30 m | 79,9% (3070/3842) | 78,1% (3002/3842) | -1,77 |
| Class 1 | 82,8% (3808/4597) | 82,4% (3787/4597) | -0,46 |
| Class 2 | 91,0% (202/222) | 91,0% (202/222) | +0,00 |
| Class 3 | 80,6% (125/155) | 80,6% (125/155) | +0,00 |
| Class 4 | 83,9% (1107/1320) | 82,8% (1093/1320) | -1,06 |
| Class 5 | 84,5% (441/522) | 44,3% (231/522) | -40,23 |
| < 8 điểm LiDAR | 8,2% (73/888) | 8,0% (71/888) | -0,23 |
| ≥ 8 điểm LiDAR | 94,6% (5610/5928) | 90,5% (5367/5928) | -4,10 |
| Thiếu số đo LiDAR | 0/0 (không có mẫu) | 0/0 (không có mẫu) | — |
| Đầu sequence (1/3 đầu) | 88,0% (2427/2758) | 83,8% (2310/2758) | -4,24 |
| Giữa sequence (1/3 giữa) | 83,2% (1808/2174) | 79,2% (1722/2174) | -3,96 |
| Cuối sequence (1/3 cuối) | 76,9% (1448/1884) | 74,6% (1406/1884) | -2,23 |
| Gần khoảng đứt (±1 frame quanh hai đầu) | 89,9% (968/1077) | 85,7% (923/1077) | -4,18 |
| Ngoài cửa sổ khoảng đứt | 82,2% (4715/5739) | 78,7% (4515/5739) | -3,48 |

## Theo thời gian

Số lượt track bị bỏ sót được đếm theo cặp (frame, track nhãn). Cột nhiều track đếm số frame có ít nhất 2 track nhãn bị bỏ sót.

| Sequence | Bỏ sót v1 đầu / giữa / cuối | Frame nhiều track v1 | Bỏ sót v2 đầu / giữa / cuối | Frame nhiều track v2 |
| --- | --- | --- | --- | --- |
| sequence_01 | 41 / 35 / 155 | 47/60 | 64 / 66 / 182 | 53/60 |
| sequence_02 | 51 / 24 / 17 | 26/60 | 84 / 38 / 26 | 35/60 |
| sequence_03 | 32 / 124 / 130 | 36/60 | 59 / 139 / 132 | 43/60 |
| sequence_04 | 140 / 144 / 28 | 39/60 | 162 / 158 / 31 | 46/60 |
| sequence_05 | 67 / 39 / 106 | 45/60 | 79 / 51 / 107 | 48/60 |

Các lát có thể chồng lấp. Ô dưới 30 hộp được đánh dấu ít mẫu.

Lát giảm nhiều nhất trong các lát đủ mẫu là **Class 5**, -40,23 điểm phần trăm.

Lát có mức recall cao hơn giữa hai bản thấp nhất là **< 8 điểm LiDAR** (v1 8,2% (73/888), v2 8,0% (71/888)). Dùng kết quả này để chọn vị trí kiểm nguyên nhân trong triage.
