# Tái lập số liệu v1/v2

Lệnh đối chiếu từ gốc repo (thêm `--pack` nếu gói nằm tại đường dẫn khác).

```sh
python -m evalkit --metrics all --v1
python -m evalkit --metrics all
```

Giao thức gốc dùng BEV IoU ≥ 0,3, khớp tham lam theo IoU, bỏ qua class khi khớp. Recall và precision gộp lấy tổng tử số chia tổng mẫu số. IDSW đếm lần đổi ID dự đoán giữa hai lần khớp liên tiếp của một track nhãn. Frag cộng số đoạn khớp trừ một trên mỗi track có khớp.

## Gộp 5 sequence

| Bản | Chỉ số | Công bố | Tái lập | Chênh lệch (điểm % hoặc số sự kiện) | Đối chiếu |
| --- | --- | --- | --- | --- | --- |
| v1 | Recall | 83,4% | 83,4% (5683/6816) | -0,00 | Khớp mức hiển thị |
| v1 | Precision | 96,8% | 96,8% (5683/5869) | +0,00 | Khớp mức hiển thị |
| v1 | IDSW | 49 | 49 | +0 | Khớp mức hiển thị |
| v1 | Frag | 207 | 207 | +0 | Khớp mức hiển thị |
| v2 | Recall | 79,8% | 79,8% (5438/6816) | +0,00 | Khớp mức hiển thị |
| v2 | Precision | 95,9% | 95,9% (5438/5673) | -0,00 | Khớp mức hiển thị |
| v2 | IDSW | 94 | 94 | +0 | Khớp mức hiển thị |
| v2 | Frag | 225 | 225 | +0 | Khớp mức hiển thị |

## Theo sequence (v1)

| Sequence | Hộp nhãn | Hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1450 | 1431 | 86,1% (1431/1662) | 98,7% (1431/1450) | 18 | 57 |
| sequence_02 | 1079 | 987 | 987 | 91,5% (987/1079) | 100,0% (987/987) | 0 | 26 |
| sequence_03 | 1155 | 1006 | 869 | 75,2% (869/1155) | 86,4% (869/1006) | 12 | 33 |
| sequence_04 | 1422 | 1125 | 1110 | 78,1% (1110/1422) | 98,7% (1110/1125) | 10 | 50 |
| sequence_05 | 1498 | 1301 | 1286 | 85,8% (1286/1498) | 98,8% (1286/1301) | 9 | 41 |

## Theo sequence (v2)

| Sequence | Hộp nhãn | Hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1378 | 1350 | 81,2% (1350/1662) | 98,0% (1350/1378) | 25 | 62 |
| sequence_02 | 1079 | 941 | 931 | 86,3% (931/1079) | 98,9% (931/941) | 11 | 32 |
| sequence_03 | 1155 | 969 | 825 | 71,4% (825/1155) | 85,1% (825/969) | 22 | 34 |
| sequence_04 | 1422 | 1099 | 1071 | 75,3% (1071/1422) | 97,5% (1071/1099) | 20 | 54 |
| sequence_05 | 1498 | 1286 | 1261 | 84,2% (1261/1498) | 98,1% (1261/1286) | 16 | 43 |

## Thử độ nhạy

| Bản | Recall IoU 0,3 | Recall IoU 0,5 | IDSW gốc | IDSW IoU 0,5 | IDSW chỉ frame liền kề (IoU 0,3) |
| --- | --- | --- | --- | --- | --- |
| v1 | 83,4% (5683/6816) | 82,1% (5598/6816) | 49 | 48 | 27 |
| v2 | 79,8% (5438/6816) | 78,6% (5359/6816) | 94 | 92 | 51 |
