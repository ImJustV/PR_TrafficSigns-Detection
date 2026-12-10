---
title: "BÁO CÁO ĐỒ ÁN"
subtitle: "NHẬN DIỆN BIỂN BÁO GIAO THÔNG VIỆT NAM BẰNG YOLOv8"
---

::: {custom-style="Center"}
TRƯỜNG: _(bổ sung)_

KHOA: _(bổ sung)_

MÔN HỌC: _(bổ sung)_

GIẢNG VIÊN HƯỚNG DẪN: _(bổ sung)_

NHÓM SINH VIÊN THỰC HIỆN: _(bổ sung họ tên và MSSV)_

Tháng 12 năm 2026
:::

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# MỤC LỤC {.unnumbered}

```{=openxml}
<w:p><w:r><w:fldChar w:fldCharType="begin" w:dirty="true"/></w:r><w:r><w:instrText xml:space="preserve"> TOC \o "1-2" \h \z \u </w:instrText></w:r><w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>(Nhấn chuột phải, chọn Update Field để cập nhật mục lục)</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# DANH MỤC TỪ VIẾT TẮT {.unnumbered}

| Viết tắt | Tiếng Anh | Ý nghĩa |
|---|---|---|
| ADAS | Advanced Driver Assistance Systems | Hệ thống hỗ trợ lái xe nâng cao |
| AHE | Adaptive Histogram Equalization | Cân bằng histogram thích nghi |
| AP | Average Precision | Độ chính xác trung bình của một lớp |
| API | Application Programming Interface | Giao diện lập trình ứng dụng |
| ARI | Adjusted Rand Index | Chỉ số Rand hiệu chỉnh, đo độ giống nhau giữa hai cách gom cụm |
| BCE | Binary Cross-Entropy | Hàm mất mát entropy chéo nhị phân |
| CI | Confidence Interval | Khoảng tin cậy |
| CIoU | Complete IoU | Hàm mất mát hồi quy box dựa trên IoU |
| CLAHE | Contrast Limited Adaptive Histogram Equalization | Cân bằng histogram thích nghi có giới hạn tương phản |
| CLS | Class token | Vector đại diện cho toàn ảnh trong Vision Transformer |
| DFL | Distribution Focal Loss | Hàm mất mát phân phối cho toạ độ box |
| EMA | Exponential Moving Average | Trung bình trượt mũ |
| FN | False Negative | Đối tượng thật bị bỏ sót |
| FP | False Positive | Dự đoán sai |
| FPS | Frames Per Second | Số khung hình xử lý được mỗi giây |
| GPU | Graphics Processing Unit | Bộ xử lý đồ hoạ |
| HDBSCAN | Hierarchical Density-Based Spatial Clustering of Applications with Noise | Thuật toán gom cụm phân cấp dựa trên mật độ |
| HTTP | Hypertext Transfer Protocol | Giao thức truyền siêu văn bản |
| IoU | Intersection over Union | Tỉ lệ giao trên hợp giữa hai box |
| JSON | JavaScript Object Notation | Định dạng dữ liệu dạng văn bản |
| mAP | mean Average Precision | Trung bình AP trên các lớp |
| NMS | Non-Maximum Suppression | Loại bỏ các box trùng lặp |
| QCVN | – | Quy chuẩn kỹ thuật quốc gia |
| REST | Representational State Transfer | Kiểu kiến trúc cho API qua HTTP |
| TP | True Positive | Dự đoán đúng |
| UMAP | Uniform Manifold Approximation and Projection | Phương pháp giảm chiều để trực quan hoá |
| ViT | Vision Transformer | Mô hình Transformer cho ảnh |
| YOLO | You Only Look Once | Họ mô hình phát hiện đối tượng một giai đoạn |

# DANH MỤC HÌNH {.unnumbered}

<<LIST_FIG>>

# DANH MỤC BẢNG {.unnumbered}

<<LIST_TAB>>

# LỜI MỞ ĐẦU {.unnumbered}

Nhận diện biển báo giao thông là một bài toán điển hình của thị giác máy tính, có ứng dụng trực tiếp trong hệ thống hỗ trợ lái xe, xe tự hành, bản đồ số và giám sát giao thông. Các mô hình học sâu hiện nay, đặc biệt là họ YOLO, cho phép phát hiện và phân loại biển báo trong thời gian thực với độ chính xác cao. Tuy nhiên, độ chính xác báo cáo được chỉ có ý nghĩa khi cách đánh giá đúng: dữ liệu đánh giá phải thực sự "mới" đối với mô hình.

Trong đồ án này, nhóm xây dựng hệ thống nhận diện 56 loại biển báo giao thông Việt Nam dựa trên YOLOv8s. Điểm xuất phát của đồ án là một phát hiện về dữ liệu: cách chia train/valid/test ban đầu của bộ dữ liệu bị rò rỉ nặng, vì phần lớn ảnh đánh giá có bản sao gần như y hệt trong tập train. Nhóm dùng đặc trưng DINOv2 kết hợp gom cụm HDBSCAN để chia lại dữ liệu, rồi thực hiện ba thực nghiệm cải thiện mô hình: tăng tương phản cục bộ bằng CLAHE, Copy-Paste cho lớp hiếm và kết hợp hai phương pháp.

Nhóm cố gắng đánh giá các thực nghiệm một cách trung thực: dùng cùng một quy trình đánh giá cho mọi mô hình, chỉ chọn mô hình dựa trên tập validation, dùng bootstrap để biết chênh lệch nào có ý nghĩa thống kê, và ghi lại cả những kết quả không như kỳ vọng. Báo cáo cũng trình bày hệ thống phần mềm hoàn chỉnh gồm REST API và giao diện người dùng, có thể nhận diện trên ảnh, video và trực tiếp trên màn hình máy tính.

Do thời gian và tài nguyên tính toán có hạn, đồ án còn nhiều hạn chế đã được nêu rõ trong báo cáo. Nhóm rất mong nhận được góp ý của thầy cô để hoàn thiện thêm.

# Chương 1. Tổng quan

## 1.1. Đặt vấn đề

Biển báo giao thông là nguồn thông tin bắt buộc với người lái xe và với các hệ thống hỗ trợ lái (ADAS), xe tự hành hay camera giám sát. Bài toán nhận diện biển báo gồm hai việc: **định vị** biển trong ảnh (bounding box) và **phân loại** biển thuộc loại nào. Ở Việt Nam, hệ thống biển báo được quy định trong QCVN 41:2024/BGTVT [1], ban hành kèm Thông tư 51/2024/TT-BGTVT và có hiệu lực từ 01/01/2025. Nhiều biển chỉ khác nhau ở chi tiết nhỏ, chẳng hạn hướng mũi tên của biển "Cấm rẽ trái" và "Cấm rẽ phải", nên bài toán khó hơn nhận diện vật thể thông thường.

Đồ án sử dụng một bộ dữ liệu biển báo Việt Nam gồm 56 lớp ở định dạng YOLO. Trong quá trình làm, nhóm phát hiện cách chia train/valid/test ban đầu của bộ dữ liệu bị **rò rỉ dữ liệu (data leakage)** nghiêm trọng: các ảnh gần như giống hệt nhau nằm ở cả tập train và tập đánh giá. Khi đó điểm đánh giá cao không phản ánh khả năng tổng quát hoá của model. Vì vậy trước khi so sánh các phương pháp, nhóm phải chia lại dữ liệu.

## 1.2. Hệ thống biển báo theo QCVN 41:2024

QCVN 41:2024/BGTVT [1] phân biển báo hiệu đường bộ thành các nhóm cơ bản, mỗi nhóm có hình dạng và màu sắc đặc trưng để người lái nhận ra từ xa:

- **Biển báo cấm** (mã P): phần lớn có dạng hình tròn, viền đỏ, nền trắng, hình vẽ màu đen, biểu thị các điều cấm. Biển "Hết tất cả các lệnh cấm" (DP.135) cũng thuộc nhóm này.
- **Biển hiệu lệnh** (mã R): hình tròn nền xanh lam, hình vẽ màu trắng, biểu thị các hiệu lệnh người tham gia giao thông phải thi hành, chẳng hạn "Các xe chỉ được rẽ phải" hay "Nơi giao nhau chạy theo vòng xuyến".
- **Biển báo nguy hiểm và cảnh báo** (mã W): hình tam giác đều, viền đỏ, nền vàng, hình vẽ màu đen, báo trước các nguy hiểm trên đường như chỗ ngoặt, giao nhau, trẻ em, công trường.
- **Biển chỉ dẫn** (mã I hoặc IE): thường là hình vuông hoặc chữ nhật nền xanh, cung cấp thông tin định hướng như đường một chiều, bệnh viện, bến xe buýt.
- **Biển phụ** (mã S): hình chữ nhật hoặc vuông, đặt bên dưới biển chính để làm rõ hoặc bổ sung ý nghĩa, chẳng hạn chiều cao an toàn, khung giờ áp dụng.

Đặc điểm này có hai hệ quả cho bài toán nhận diện. Thứ nhất, màu và hình dạng giúp phân biệt **nhóm** biển khá dễ. Thứ hai, trong cùng một nhóm, nhiều biển chỉ khác nhau ở chi tiết nhỏ bên trong: con số trên biển tốc độ, loại xe trên biển cấm, hay hướng mũi tên trên các biển rẽ và chỗ ngoặt. Phân biệt các biển trong cùng nhóm mới là phần khó của bài toán.

## 1.3. Mục tiêu

1. Phân tích dữ liệu, phát hiện và giảm data leakage bằng đặc trưng DINOv2 kết hợp gom cụm HDBSCAN.
2. Thực hiện ba thực nghiệm cải thiện model YOLOv8s:
   - **Thực nghiệm 1 (EXP1):** tăng tương phản cục bộ bằng CLAHE (Localized Color Enhancement).
   - **Thực nghiệm 2 (EXP2):** Copy-Paste bổ sung mẫu cho lớp hiếm.
   - **Thực nghiệm 3 (EXP3):** kết hợp hai phương pháp trên.
3. Đánh giá thống nhất bốn model (Baseline và ba thực nghiệm), có kiểm định thống kê, và chọn model triển khai chỉ dựa trên tập validation.
4. Xây dựng hệ thống gồm REST API (FastAPI) và giao diện người dùng (Streamlit) giao tiếp với nhau qua HTTP.

## 1.4. Phạm vi và giới hạn

- Chỉ dùng model YOLOv8s của Ultralytics [2], kích thước ảnh đầu vào 640×640.
- Việc train được thực hiện trên Google Colab (GPU Tesla T4). Nhóm **không train lại** trong giai đoạn hoàn thiện; mọi đánh giá dùng lại weights đã train và được tính lại thống nhất trên máy cục bộ (GPU RTX 3050 Laptop, 4 GB).
- Mỗi thực nghiệm chỉ có một lần train (một seed), nên kết luận cần được đọc kèm khoảng tin cậy ở Chương 4.

## 1.5. Dữ liệu

Bộ dữ liệu có 9 635 ảnh, 56 lớp, nhãn ở định dạng YOLO. Tên file có hậu tố `.rf.<mã>` cho thấy dữ liệu được xuất từ nền tảng Roboflow. Phân tích tên file cho thấy hai đặc điểm quan trọng:

- Ảnh là **các frame trích từ video** quay đường phố (tiền tố dạng `IMG_xxxx-MOV_outNNNN`), cùng một chuỗi 181 ảnh chụp liên tiếp (`image_xxx`).
- Phần lớn frame có **5 bản augment của Roboflow**: 9 635 ảnh thực chất chỉ đến từ **2 280 frame gốc** của 397 video và nguồn ảnh.

Sau khi chia lại (Chương 3), tập train có 6 743 ảnh, valid 1 931 ảnh và test 961 ảnh, với tổng cộng 18 486 annotation. Phân bố lớp rất lệch: lớp nhiều nhất (P-127) có 3 994 annotation, trong khi 26 lớp có dưới 100 annotation và 4 lớp chỉ có 5–10 annotation (Hình [[f1_1]]).

![[[f1_1]] Phân bố số annotation theo lớp (thang log).](figures/00_class_distribution.png){width=16cm}

Tên tiếng Việt của 56 lớp được nhóm đối chiếu với QCVN 41:2024 [1]. Một số mã lớp của dataset khác mã trong quy chuẩn, chẳng hạn P-245a tương ứng W.245a, R-407a tương ứng I.407a. Bảng ánh xạ đầy đủ nằm trong file `class_names_vi.json` của backend.

Bảng [[t1_1]] liệt kê 56 lớp của bộ dữ liệu cùng tên tiếng Việt mà hệ thống hiển thị và số annotation trong từng tập sau khi chia lại. Cột "Nhóm" xếp theo tiền tố mã của dataset; bốn lớp R-407a, R-409, R-425 và R-434 mang tiền tố R nhưng theo QCVN 41:2024 thuộc nhóm biển chỉ dẫn (mã I). Lớp W-235 được hiển thị là "Trẻ em" vì nhãn gốc bị gán sai (mục 3.3).

Table: [[t1_1]] Danh sách 56 lớp và số annotation trong từng tập (sau khi chia lại).

| Mã | Tên tiếng Việt | Nhóm | Train | Valid | Test |
|---|---|---|---:|---:|---:|
| DP-135 | Hết tất cả các lệnh cấm | Hết cấm | 45 | 15 | 5 |
| P-102 | Cấm đi ngược chiều | Cấm | 588 | 160 | 85 |
| P-103a | Cấm xe ô tô | Cấm | 120 | 35 | 15 |
| P-103b | Cấm xe ô tô rẽ phải | Cấm | 30 | 10 | 5 |
| P-103c | Cấm xe ô tô rẽ trái | Cấm | 190 | 50 | 25 |
| P-104 | Cấm xe máy | Cấm | 84 | 24 | 10 |
| P-106a | Cấm xe tải | Cấm | 195 | 55 | 25 |
| P-106b | Cấm xe tải (khối lượng chuyên chở lớn hơn giá trị ghi trên biển) | Cấm | 265 | 90 | 35 |
| P-107a | Cấm xe ô tô khách | Cấm | 50 | 15 | 10 |
| P-112 | Cấm người đi bộ | Cấm | 35 | 10 | 5 |
| P-115 | Hạn chế trọng lượng xe | Cấm | 40 | 10 | 5 |
| P-117 | Hạn chế chiều cao | Cấm | 330 | 100 | 45 |
| P-123a | Cấm rẽ trái | Cấm | 25 | 10 | 5 |
| P-123b | Cấm rẽ phải | Cấm | 220 | 60 | 35 |
| P-124a | Cấm quay đầu | Cấm | 155 | 45 | 20 |
| P-124b | Cấm ô tô quay đầu | Cấm | 20 | 5 | 5 |
| P-124c | Cấm rẽ trái và quay đầu xe | Cấm | 15 | 5 | 5 |
| P-127 | Tốc độ tối đa cho phép | Cấm | 2755 | 825 | 414 |
| P-128 | Cấm sử dụng còi | Cấm | 5 | 5 | 0 |
| P-130 | Cấm dừng xe và đỗ xe | Cấm | 1849 | 526 | 255 |
| P-131a | Cấm đỗ xe | Cấm | 1495 | 425 | 210 |
| P-137 | Cấm rẽ trái và rẽ phải | Cấm | 45 | 10 | 5 |
| P-245a | Đi chậm | Cấm | 5 | 0 | 0 |
| R-301c | Các xe chỉ được rẽ trái | Hiệu lệnh / chỉ dẫn | 60 | 15 | 10 |
| R-301d | Các xe chỉ được rẽ phải | Hiệu lệnh / chỉ dẫn | 40 | 10 | 10 |
| R-301e | Các xe chỉ được rẽ trái | Hiệu lệnh / chỉ dẫn | 35 | 10 | 5 |
| R-302a | Hướng phải đi vòng sang phải | Hiệu lệnh / chỉ dẫn | 528 | 150 | 80 |
| R-302b | Hướng phải đi vòng sang trái | Hiệu lệnh / chỉ dẫn | 65 | 20 | 10 |
| R-303 | Nơi giao nhau chạy theo vòng xuyến | Hiệu lệnh / chỉ dẫn | 90 | 30 | 10 |
| R-407a | Đường một chiều | Hiệu lệnh / chỉ dẫn | 130 | 40 | 15 |
| R-409 | Chỗ quay xe | Hiệu lệnh / chỉ dẫn | 89 | 24 | 15 |
| R-425 | Bệnh viện | Hiệu lệnh / chỉ dẫn | 20 | 5 | 5 |
| R-434 | Bến xe bus | Hiệu lệnh / chỉ dẫn | 200 | 60 | 30 |
| S-509a | Chiều cao an toàn (biển phụ) | Biển phụ | 170 | 50 | 25 |
| W-201a | Chỗ ngoặt nguy hiểm | Nguy hiểm | 210 | 65 | 30 |
| W-201b | Chỗ ngoặt nguy hiểm | Nguy hiểm | 190 | 50 | 25 |
| W-202a | Chỗ ngoặt nguy hiểm liên tiếp | Nguy hiểm | 75 | 20 | 10 |
| W-202b | Chỗ ngoặt nguy hiểm liên tiếp | Nguy hiểm | 50 | 15 | 10 |
| W-203b | Đường bị thu hẹp về phía trái | Nguy hiểm | 60 | 15 | 10 |
| W-203c | Đường bị thu hẹp về phía phải | Nguy hiểm | 45 | 10 | 10 |
| W-205a | Nơi giao nhau của đường đồng cấp | Nguy hiểm | 110 | 30 | 15 |
| W-205b | Nơi giao nhau của đường đồng cấp | Nguy hiểm | 10 | 5 | 5 |
| W-205d | Nơi giao nhau của đường đồng cấp | Nguy hiểm | 85 | 25 | 10 |
| W-207a | Giao nhau với đường không ưu tiên | Nguy hiểm | 115 | 35 | 15 |
| W-207b | Giao nhau với đường không ưu tiên | Nguy hiểm | 510 | 145 | 75 |
| W-207c | Giao nhau với đường không ưu tiên | Nguy hiểm | 125 | 35 | 20 |
| W-208 | Giao nhau với đường ưu tiên | Nguy hiểm | 50 | 15 | 10 |
| W-209 | Giao nhau có tín hiệu đèn | Nguy hiểm | 40 | 10 | 10 |
| W-210 | Giao nhau với đường sắt có rào chắn | Nguy hiểm | 75 | 20 | 15 |
| W-219 | Dốc xuống nguy hiểm | Nguy hiểm | 5 | 5 | 0 |
| W-224 | Đường người đi bộ cắt ngang | Nguy hiểm | 535 | 155 | 75 |
| W-225 | Trẻ em | Nguy hiểm | 150 | 40 | 20 |
| W-227 | Công trường | Nguy hiểm | 45 | 15 | 5 |
| W-233 | Nguy hiểm khác | Nguy hiểm | 50 | 15 | 10 |
| W-235 | Trẻ em | Nguy hiểm | 5 | 0 | 0 |
| W-245a | Đi chậm | Nguy hiểm | 355 | 95 | 60 |

Bảng [[t1_1]] cho thấy mức mất cân bằng rất lớn. Ba lớp P-127 (tốc độ tối đa), P-130 (cấm dừng và đỗ xe) và P-131a (cấm đỗ xe) chiếm 8 754 trên 18 486 annotation, tức gần một nửa bộ dữ liệu. Ngược lại, bốn lớp P-128, P-245a, W-219 và W-235 chỉ có 5–10 annotation, và vì mỗi frame lặp lại 5 lần, các lớp này thực chất chỉ có 1–2 biển báo thật. Mất cân bằng này là lý do chính để thực hiện Thực nghiệm 2.

## 1.6. Các hướng tiếp cận liên quan

Các phương pháp phát hiện đối tượng bằng học sâu thường chia làm hai nhóm. Nhóm **hai giai đoạn**, tiêu biểu là Faster R-CNN [23], trước hết đề xuất các vùng có thể chứa đối tượng, sau đó phân loại và tinh chỉnh từng vùng. Cách làm này chính xác nhưng chậm hơn. Nhóm **một giai đoạn**, gồm SSD [24] và họ YOLO [3], dự đoán box và lớp trực tiếp trên lưới đặc trưng trong một lần lan truyền, nên đạt tốc độ thời gian thực. Các phiên bản YOLO về sau bổ sung nhiều cải tiến về kiến trúc và augmentation, chẳng hạn mosaic augmentation được phổ biến từ YOLOv4 [25]. Đồ án chọn YOLOv8 vì cân bằng tốt giữa độ chính xác và tốc độ, có sẵn công cụ train, đánh giá và suy luận thống nhất, phù hợp với yêu cầu chạy trực tiếp trên video và màn hình.

Với dữ liệu biển báo, hai khó khăn thường gặp là **biển nhỏ** (ở xa, chỉ vài chục pixel) và **mất cân bằng lớp**. Hướng xử lý phổ biến cho khó khăn thứ nhất là dùng đặc trưng nhiều mức phân giải như FPN [29], vốn đã có trong phần neck của YOLOv8. Với khó khăn thứ hai, các kỹ thuật sinh thêm dữ liệu như Copy-Paste [18], [19] cho phép tăng số mẫu của lớp hiếm mà không cần thu thập thêm ảnh. Ngoài ra, chất lượng ảnh thực tế (ngược sáng, thiếu sáng) gợi ý dùng các phép tăng cường tương phản như CLAHE [16]. Ba thực nghiệm của đồ án được xây dựng từ các hướng này.



## 1.7. Bố cục báo cáo

Chương 2 trình bày cơ sở lý thuyết. Chương 3 mô tả cách xử lý dữ liệu và ba thực nghiệm. Chương 4 trình bày kết quả đánh giá và lý do chọn model. Chương 5 mô tả hệ thống đã xây dựng, kết luận và hướng phát triển.

# Chương 2. Cơ sở lý thuyết

## 2.1. Bài toán phát hiện đối tượng và họ YOLO

Phát hiện đối tượng (object detection) nhận vào ảnh $I$ và trả về tập các bộ $(b_i, c_i, s_i)$, trong đó $b_i$ là bounding box, $c_i$ là lớp và $s_i$ là điểm tin cậy. YOLO (You Only Look Once) [3] giải bài toán bằng **một lần lan truyền** qua mạng: ảnh được chia thành lưới, mỗi vị trí trên lưới dự đoán trực tiếp box và lớp. Cách làm này nhanh hơn nhiều so với các phương pháp hai giai đoạn, nên phù hợp với ứng dụng thời gian thực.

**YOLOv8** [2] gồm ba phần:

- **Backbone** (CSPDarknet với khối C2f) trích đặc trưng ở nhiều mức phân giải.
- **Neck** (cấu trúc PAN-FPN) trộn đặc trưng giữa các mức, giúp phát hiện được cả biển nhỏ ở xa và biển lớn ở gần.
- **Head** dạng **anchor-free** và **decoupled**: nhánh phân loại và nhánh hồi quy box tách riêng, mỗi điểm trên lưới dự đoán trực tiếp khoảng cách tới bốn cạnh box.

Bản **YOLOv8s** (small) có khoảng 11 triệu tham số, cân bằng giữa độ chính xác và tốc độ.

Khi train, YOLOv8 dùng bộ gán nhãn Task-Aligned Assigner [4] để chọn điểm dự đoán nào chịu trách nhiệm cho mỗi đối tượng. Hàm mất mát tổng là tổng có trọng số của ba thành phần:

$$
\mathcal{L} = \lambda_{box}\,\mathcal{L}_{CIoU} + \lambda_{cls}\,\mathcal{L}_{BCE} + \lambda_{dfl}\,\mathcal{L}_{DFL}
$$

với trọng số mặc định của Ultralytics là $\lambda_{box}=7.5$, $\lambda_{cls}=0.5$, $\lambda_{dfl}=1.5$. Trong đó $\mathcal{L}_{BCE}$ là binary cross-entropy cho phân loại, $\mathcal{L}_{DFL}$ là Distribution Focal Loss [5] cho toạ độ box, và $\mathcal{L}_{CIoU}$ là Complete-IoU loss [6]:

$$
\mathcal{L}_{CIoU} = 1 - \mathrm{IoU} + \frac{\rho^2(\mathbf{b}, \mathbf{b}^{gt})}{c^2} + \alpha v,
\qquad v = \frac{4}{\pi^2}\left(\arctan\frac{w^{gt}}{h^{gt}} - \arctan\frac{w}{h}\right)^2
$$

Ở đây $\rho$ là khoảng cách giữa tâm hai box, $c$ là đường chéo của box nhỏ nhất bao cả hai, $v$ đo độ lệch tỉ lệ khung và $\alpha = v/\big((1-\mathrm{IoU})+v\big)$.

**Đầu ra của mô hình.** Với ảnh đầu vào $640\times640$, head của YOLOv8 dự đoán trên ba lưới có bước nhảy (stride) 8, 16 và 32 pixel, tức các lưới $80\times80$, $40\times40$ và $20\times20$. Tổng cộng có $80^2+40^2+20^2 = 8\,400$ vị trí dự đoán. Tại mỗi vị trí, mô hình dự đoán khoảng cách tới bốn cạnh của box (dưới dạng phân phối rời rạc, rồi lấy kỳ vọng) và $C = 56$ điểm phân loại độc lập qua hàm sigmoid. Lưới stride 8 có độ phân giải cao nhất, phụ trách các biển nhỏ ở xa; lưới stride 32 phụ trách các biển lớn ở gần.


## 2.2. Độ đo đánh giá

**IoU (Intersection over Union)** đo mức trùng khớp giữa box dự đoán $B_p$ và box thật $B_{gt}$:

$$
\mathrm{IoU}(B_p, B_{gt}) = \frac{\left| B_p \cap B_{gt} \right|}{\left| B_p \cup B_{gt} \right|}
$$

Một dự đoán là **đúng (TP)** nếu cùng lớp và có IoU với một box thật chưa được ghép lớn hơn hoặc bằng ngưỡng $t$. Từ đó có Precision và Recall:

$$
P = \frac{TP}{TP + FP}, \qquad R = \frac{TP}{TP + FN}
$$

**AP (Average Precision)** của một lớp là diện tích dưới đường cong Precision–Recall sau khi lấy bao trên, tính bằng nội suy 101 điểm như trong COCO [7]:

$$
AP_c(t) = \frac{1}{101}\sum_{r \in \left\{ 0, 0.01, \dots, 1 \right\}} \max_{\tilde r \ge r} P_c(\tilde r)
$$

**mAP50** là trung bình AP trên các lớp ở ngưỡng $t = 0.5$. **mAP50-95** trung bình thêm trên 10 ngưỡng IoU từ 0.5 đến 0.95 nên đòi hỏi box chính xác hơn:

$$
\mathrm{mAP}_{50\text{-}95} = \frac{1}{\left| C \right|}\sum_{c \in C}\frac{1}{10}\sum_{t \in \left\{ 0.50, 0.55, \dots, 0.95 \right\}} AP_c(t)
$$

Đồ án dùng **mAP50-95 trên tập validation** làm tiêu chí chính để chọn model.

## 2.3. Rò rỉ dữ liệu (data leakage)

Data leakage là việc thông tin mà model lẽ ra không được thấy lại lọt vào quá trình train [8]. Trong bài toán ảnh, dạng thường gặp là **ảnh gần trùng** (frame liền kề của cùng một video, hoặc các bản augment của cùng một ảnh) bị chia vào cả tập train và tập đánh giá. Khi đó model chỉ cần "nhớ" ảnh train là đạt điểm cao trên tập đánh giá, và điểm này **đánh giá quá cao** hiệu năng thật trên dữ liệu mới.

## 2.4. DINOv2 và HDBSCAN

**DINOv2** [9] là họ mô hình Vision Transformer [10] được huấn luyện **tự giám sát** (self-supervised) trên tập ảnh lớn đã được chọn lọc. Đặc trưng của DINOv2 dùng tốt cho tìm kiếm ảnh tương tự mà không cần train thêm. Đồ án dùng bản `dinov2-small` (ViT-S/14) chỉ như bộ trích đặc trưng. Mỗi ảnh được biểu diễn bằng vector CLS token $\mathbf{z} \in \mathbb{R}^{384}$ và chuẩn hoá L2:

$$
\hat{\mathbf{z}} = \frac{\mathbf{z}}{\lVert \mathbf{z} \rVert_2}, \qquad
\lVert \hat{\mathbf{z}}_i - \hat{\mathbf{z}}_j \rVert_2^2 = 2\big(1 - \cos(\mathbf{z}_i, \mathbf{z}_j)\big)
$$

Như vậy sau khi chuẩn hoá, khoảng cách Euclid và độ tương đồng cosine là tương đương.

**Vision Transformer.** ViT [10] chia ảnh thành các ô (patch) kích thước cố định, với ViT-S/14 là ô $14\times14$ pixel. Ảnh $224\times224$ tạo thành $16\times16 = 256$ ô. Mỗi ô được chiếu tuyến tính thành một vector, cộng thêm mã hoá vị trí, rồi đi qua các lớp self-attention. Một vector đặc biệt là **CLS token** được thêm vào đầu chuỗi; sau lớp cuối, vector này tổng hợp thông tin của toàn ảnh và thường được dùng làm đặc trưng đại diện.

**Huấn luyện tự giám sát.** DINO [27] và DINOv2 [9] huấn luyện theo kiểu tự chưng cất (self-distillation): một mạng "học sinh" học cách dự đoán đầu ra của mạng "giáo viên" trên các góc cắt khác nhau của cùng một ảnh, trong đó giáo viên là trung bình trượt của học sinh. Mô hình không cần nhãn mà vẫn học được đặc trưng phân biệt nội dung ảnh. Vì vậy hai ảnh có nội dung gần giống nhau, như hai frame liền kề của một video hay hai bản augment của cùng một frame, sẽ có vector đặc trưng rất gần nhau. Đây chính là tính chất cần để phát hiện ảnh gần trùng.


**HDBSCAN** [11], [12] là thuật toán gom cụm dựa trên mật độ. Thuật toán dựng cây phân cấp cụm theo khoảng cách "mutual reachability", sau đó chọn các cụm ổn định nhất. HDBSCAN không cần biết trước số cụm và tự đánh dấu điểm không thuộc cụm nào là nhiễu (nhãn $-1$). Tính chất này phù hợp để gom các ảnh gần trùng thành nhóm.

Để trực quan hoá không gian đặc trưng, đồ án dùng **UMAP** [13] chiếu vector 384 chiều xuống 2 chiều. Để so sánh hai kết quả gom cụm, đồ án dùng **Adjusted Rand Index (ARI)** [14]: ARI bằng 1 khi hai cách gom cụm trùng hoàn toàn và xấp xỉ 0 khi giống nhau chỉ ở mức ngẫu nhiên.

## 2.5. CLAHE

Cân bằng histogram toàn cục dễ làm cháy sáng vùng sáng và không giúp được vùng tối cục bộ. **Adaptive Histogram Equalization (AHE)** [15] cân bằng theo từng ô nhỏ của ảnh nhưng lại khuếch đại nhiễu ở vùng phẳng. **CLAHE (Contrast Limited AHE)** [16] khắc phục bằng cách giới hạn chiều cao histogram trước khi cân bằng. Với mỗi ô $t$ có $N_t$ pixel và $L$ mức xám:

$$
\beta = \text{clip\_limit}\cdot\frac{N_t}{L}, \qquad
E = \sum_{k}\max\big(0,\, h_t(k) - \beta\big), \qquad
\tilde h_t(k) = \min\big(h_t(k), \beta\big) + \frac{E}{L}
$$

$$
T_t(v) = \left\lfloor (L-1)\,\frac{1}{N_t}\sum_{k=0}^{v}\tilde h_t(k) \right\rfloor
$$

Giá trị cuối cùng của mỗi pixel được **nội suy song tuyến tính** từ ánh xạ $T$ của bốn ô lân cận để tránh đường ranh giới giữa các ô. Với ảnh màu, thư viện Albumentations [17] đổi ảnh sang không gian LAB, chỉ áp CLAHE lên kênh độ sáng L rồi đổi ngược lại. Vì vậy phương pháp thực chất là **tăng tương phản độ sáng cục bộ**, không trực tiếp biến đổi màu.

## 2.6. Copy-Paste augmentation

Copy-Paste là kỹ thuật cắt đối tượng từ ảnh này và dán vào ảnh khác để tạo thêm mẫu train. Dwibedi và cộng sự [18] dùng cách này để sinh dữ liệu phát hiện vật thể. Ghiasi và cộng sự [19] cho thấy chỉ cần dán ngẫu nhiên cũng cải thiện đáng kể kết quả phân đoạn, nhất là với lớp hiếm. Khi chỉ có bounding box (không có mask), vùng dán là cả hình chữ nhật. Để giảm đường viền gắt, đồ án dùng **feather blending**: trộn dần đối tượng với nền ở dải viền. Với $d$ là khoảng cách (pixel) tới mép gần nhất của vùng dán và $B$ là độ rộng dải viền:

$$
\alpha_0(d) = \min\!\Big(1, \frac{d+1}{B+1}\Big), \qquad
\alpha = G_{\sigma} * \alpha_0, \qquad
I_{out} = \alpha\, I_{obj} + (1-\alpha)\, I_{bg}
$$

trong đó $G_\sigma$ là bộ lọc Gauss làm mượt mặt nạ.

## 2.7. Bootstrap và khoảng tin cậy

Khi hai model chênh nhau vài phần nghìn mAP, cần biết chênh lệch đó có vượt mức dao động do mẫu đánh giá hay không. **Bootstrap** [20] ước lượng phân phối của một thống kê bằng cách lấy mẫu lại **có hoàn lại** từ dữ liệu. Với $B$ lượt lấy mẫu, mỗi lượt $b$ tính được hiệu số $\Delta^{(b)} = \mathrm{mAP}_A^{(b)} - \mathrm{mAP}_B^{(b)}$ trên **cùng** một mẫu (paired). Khoảng tin cậy 95% theo phương pháp percentile là:

$$
CI_{95\%} = \Big[\, Q_{0.025}\left( \left\{ \Delta^{(b)} \right\}_{b=1}^{B} \right),\; Q_{0.975}\left( \left\{ \Delta^{(b)} \right\}_{b=1}^{B} \right) \Big]
$$

Nếu khoảng này chứa 0 thì chưa đủ bằng chứng để kết luận hai model khác nhau.

## 2.8. Augmentation khi train YOLOv8

Ultralytics áp dụng một chuỗi augmentation trực tuyến cho từng batch khi train. Các phép quan trọng với đồ án gồm:

- **Mosaic** [25]: ghép 4 ảnh train thành một ảnh, mỗi ảnh chiếm một góc. Mô hình thấy nhiều đối tượng và bối cảnh hơn trong một ảnh, và học được đối tượng bị cắt ở mép. Mosaic thường được tắt ở vài epoch cuối (`close_mosaic`) để mô hình làm quen lại với ảnh tự nhiên.
- **HSV**: thay đổi ngẫu nhiên sắc độ (hue), độ bão hoà (saturation) và độ sáng (value) trong các khoảng $\pm0.015$, $\pm0.7$, $\pm0.4$ (mặc định), giúp mô hình bền hơn với thay đổi ánh sáng.
- **Lật ngang** (`fliplr`): với xác suất $p$, ảnh và toạ độ box bị lật theo trục dọc. Ultralytics **không đổi mã lớp** khi lật. Với vật thể đối xứng như xe hay người, điều này không gây hại; nhưng với biển báo có hướng, ảnh lật của biển "Cấm rẽ trái" trông giống biển "Cấm rẽ phải" mà vẫn mang nhãn "Cấm rẽ trái". Ảnh hưởng của phép này được phân tích ở mục 4.6.
- **Biến đổi hình học**: dịch chuyển và co giãn ngẫu nhiên, giúp mô hình nhận được biển ở nhiều kích thước.

Ngoài ra Ultralytics có thể gọi thêm thư viện Albumentations [17] trong pipeline. Thực nghiệm 1 dùng đúng điểm móc này để chèn CLAHE.

## 2.9. Non-Maximum Suppression

Mô hình đưa ra hàng nghìn box ứng viên, nhiều box cùng bao một đối tượng. **NMS** [26] giữ lại box tốt nhất và bỏ các box trùng lặp theo các bước:

1. Bỏ các box có độ tin cậy nhỏ hơn ngưỡng `conf`.
2. Sắp xếp các box còn lại theo độ tin cậy giảm dần.
3. Lấy box có độ tin cậy cao nhất đưa vào kết quả; xoá mọi box **cùng lớp** có IoU với nó lớn hơn ngưỡng `iou`.
4. Lặp lại bước 3 cho tới khi hết box.

Hai ngưỡng này ảnh hưởng trực tiếp tới kết quả hiển thị. Ngưỡng `conf` cao làm giảm dự đoán sai nhưng dễ bỏ sót biển nhỏ; ngưỡng `iou` thấp loại box trùng mạnh hơn nhưng có thể xoá nhầm hai biển đặt sát nhau. Khi đánh giá mAP, Ultralytics dùng `conf = 0.001` để giữ gần như toàn bộ đường cong Precision–Recall; khi triển khai, hệ thống dùng `conf = 0.25` và `iou = 0.7` mặc định, người dùng có thể chỉnh trên giao diện.

Cần lưu ý rằng **độ tin cậy** của YOLO là điểm số của mô hình, không phải xác suất đã được hiệu chỉnh: một box có độ tin cậy 0.9 không có nghĩa là đúng 90% số lần. Các mạng nơ-ron hiện đại thường bị lệch hiệu chỉnh [28], nên giao diện chỉ dùng độ tin cậy để xếp hạng và tô màu box.

# Chương 3. Dữ liệu và phương pháp

## 3.1. Phát hiện leakage trong cách chia gốc

Nhóm kiểm tra cách chia gốc của Roboflow ở ba mức (Bảng [[t3_1]]). Ở mức frame, **1 517 trên 2 280** frame gốc có bản augment nằm ở nhiều split khác nhau. Nói cách khác, phần lớn ảnh valid/test có một "bản sao" gần như y hệt trong train. Vì vậy model đầu tiên của nhóm, train trên cách chia này, cho điểm đánh giá không đáng tin và **không được đưa vào ứng dụng**.

Table: [[t3_1]] Số nhóm ảnh xuất hiện ở nhiều hơn một split.

| Mức kiểm tra | Split gốc (Roboflow) | Cluster split (sau khi chia lại) |
|---|---:|---:|
| Nhóm DINOv2 | 1 534 / 2 069 | 0 / 2 069 |
| Frame gốc (các bản augment Roboflow) | 1 517 / 2 280 | 3 / 2 280 |
| Video (`IMG_xxxx-MOV`) | 209 / 216 | 169 / 216 |

## 3.2. Chia lại dữ liệu bằng DINOv2 và HDBSCAN

Quy trình gồm bốn bước:

1. **Trích đặc trưng:** đưa toàn bộ ảnh (resize và center crop 224, chuẩn hoá ImageNet) qua `dinov2-small`, lấy CLS token và chuẩn hoá L2. Kết quả là ma trận đặc trưng kích thước 9 635 × 384.
2. **Gom cụm:** chạy HDBSCAN với `min_cluster_size = 3`, `min_samples = 2`, khoảng cách Euclid trên đặc trưng đã chuẩn hoá. Kết quả có 1 835 cụm và 232–234 điểm nhiễu. Chạy lại trên máy cục bộ cho ARI = 0.995 so với kết quả gốc trên Colab. Mỗi cụm là một **nhóm**, mỗi ảnh nhiễu là một nhóm riêng, tổng cộng 2 069 nhóm.
3. **Phân bổ nhóm vào split:** toàn bộ ảnh của một nhóm phải nằm chung một split. Việc phân bổ dùng tìm kiếm ngẫu nhiên cục bộ (30 lần khởi tạo × 3 000 bước, seed 42). Mỗi bước di chuyển một nhóm hoặc hoán đổi hai nhóm, và chỉ được nhận nếu làm giảm hàm phạt:

   $$
   J = 20\sum_{s}(\rho_s-\tau_s)^2
    + 200\sum_{s}\Big[\max(0,\ell_s-\rho_s)^2+\max(0,\rho_s-u_s)^2\Big]
    + 10\sum_{s}\sum_{c}\Big(\frac{n_{s,c}}{n_c}-\tau_s\Big)^2
    + P_{cov}
   $$

   Trong đó $\tau = (0.7, 0.2, 0.1)$ là tỉ lệ mục tiêu của train/valid/test, $\rho_s$ là tỉ lệ ảnh thực tế của split $s$, $\left[ \ell_s, u_s \right]$ là khoảng cho phép, $n_{s,c}$ là số ảnh chứa lớp $c$ trong split $s$. $P_{cov}$ phạt các split thiếu lớp. Kết quả tốt nhất đạt $J = 7.113$, với tỉ lệ split đúng 0.70 / 0.20 / 0.10.

4. **Kiểm chứng:** đo lại leakage ở các mức như Bảng [[t3_1]].

![[[f3_1]] Không gian đặc trưng DINOv2 chiếu bằng UMAP.](figures/00_umap_dinov2.png){width=16cm}

**Hiệu quả và hạn chế.** Sau khi chia lại, số frame gốc vắt qua nhiều split giảm từ 1 517 xuống còn **3**. Tuy nhiên 96.6% cụm chỉ chứa các bản augment của **một** frame. Nghĩa là bước này chủ yếu gom đúng các bản sao augment, còn các **frame khác nhau của cùng một video** vẫn có thể rơi vào các split khác nhau: 169 trên 216 video vẫn có frame ở nhiều split (Hình [[f3_2]]). Đo bằng độ tương đồng cosine DINOv2, 22.9% ảnh valid/test có ảnh train với cosine ≥ 0.95, và chỉ 44.9% có cosine lớn nhất < 0.90 (Hình [[f3_3]]). Đây là **leakage còn lại** và được tính đến khi đọc kết quả ở Chương 4.

![[[f3_2]] Ví dụ các frame của cùng một video nằm ở nhiều split sau khi chia lại.](figures/00_same_video_across_splits.png){width=16cm}

![[[f3_3]] Phân bố cosine lớn nhất từ mỗi ảnh valid/test tới tập train.](figures/00_nearest_train_similarity.png){width=13cm}

Bốn lớp P-245a, W-235, W-219 và P-128 chỉ có 1–2 frame thật nên không có mặt trong tập test và không đánh giá được.

## 3.3. Lỗi nhãn của lớp W-235

Khi xem ảnh mẫu của từng lớp để kiểm tra tên tiếng Việt, nhóm phát hiện cả 5 box mang nhãn W-235 ("Đường đôi") đều là 5 bản augment của **một** frame (`IMG_4096-MOV_out0009`) và vùng được gán nhãn thực chất là biển **"Trẻ em" (W-225)**, phía dưới có biển phụ "Khu vực trường học" (Hình [[f3_4]]). Một frame khác của cùng video được gán đúng là W-225. Như vậy model không có mẫu nào của biển "Đường đôi" thật. Nhóm **không sửa dataset gốc**; ứng dụng hiển thị lớp W-235 với tên "Trẻ em" để người dùng không bị hiểu sai.

![[[f3_4]] Các box mang nhãn W-235 trong dataset (thực chất là biển "Trẻ em").](figures/00_w235_mislabel.png){width=13cm}

## 3.4. Cấu hình chung khi train

Cả bốn model đều là YOLOv8s, train 100 epoch, batch 16, ảnh 640×640, optimizer `auto` của Ultralytics với `lr0 = 0.01`, mosaic 1.0, augment màu HSV mặc định, tắt mosaic ở 10 epoch cuối. Các điểm khác nhau giữa các run được tóm tắt trong Bảng [[t3_2]].

Table: [[t3_2]] Khác biệt cấu hình giữa các run (đọc từ `args.yaml` của từng run).

| Run | Khởi tạo | `fliplr` | Seed | Dữ liệu train | Ghi chú |
|---|---|---:|---:|---|---|
| Baseline | Từ đầu (`yolov8s.yaml`) | 0.5 | 0 | Cluster split | |
| EXP1 – CLAHE | Pretrained COCO (`yolov8s.pt`) | 0.0 | 0 | Cluster split + CLAHE khi train | Train bị ngắt ở epoch 71 và chạy tiếp (resume) |
| EXP2 – Copy-Paste | Từ đầu | 0.5 | 0 | Cluster split + 1 627 ảnh Copy-Paste | |
| EXP3 – Kết hợp | Từ đầu | 0.5 | 42 | Như EXP2 + CLAHE khi train | Có resume |

Bảng [[t3_2]] cho thấy các thí nghiệm **không hoàn toàn công bằng**: EXP1 khác Baseline đồng thời ở ba yếu tố (CLAHE, pretrained COCO và `fliplr`), EXP3 khác seed. Vì vậy các so sánh ở Chương 4 chỉ cho biết tương quan, không chứng minh được quan hệ nhân quả của riêng từng kỹ thuật.

## 3.5. Thực nghiệm 1: tăng tương phản cục bộ bằng CLAHE

**Mục tiêu và giả thuyết.** Nhiều ảnh bị ngược sáng, thiếu sáng hoặc mờ. Tăng tương phản cục bộ có thể làm nổi viền đỏ, nền xanh và vàng của biển báo, giúp model phân biệt tốt hơn các lớp có hình dạng giống nhau.

**Cách làm.** Dùng `albumentations.CLAHE` với xác suất 1.0, `clip_limit` ngẫu nhiên trong khoảng [1, 4], lưới ô 8×8, chèn vào pipeline augmentation của Ultralytics. CLAHE chỉ chạy khi train. Khi đánh giá, nhóm thử cả hai biến thể: ảnh gốc và ảnh đã áp CLAHE với `clip_limit = 2.0` cố định, rồi chọn biến thể theo valid. Một chi tiết cài đặt cần ghi nhận: Ultralytics đưa ảnh vào Albumentations ở dạng BGR, nên kênh L được tính trên ảnh có kênh R và B bị hoán đổi.

![[[f3_5]] Ảnh valid tối trước và sau CLAHE.](figures/01_clahe_before_after.png){width=15cm}

![[[f3_6]] Histogram kênh độ sáng trước và sau CLAHE.](figures/01_clahe_histogram.png){width=12cm}

## 3.6. Thực nghiệm 2: Copy-Paste cho lớp hiếm

**Mục tiêu và giả thuyết.** 32 lớp có không quá 100 instance trong tập train. Dán thêm các lớp này vào nhiều bối cảnh nền khác nhau có thể tăng recall và AP của lớp hiếm mà không ảnh hưởng tới lớp phổ biến.

**Cách làm.** Các bước sinh dữ liệu như sau:

1. Lớp hiếm là lớp có ≤ 100 instance trong train; mục tiêu nâng mỗi lớp lên 100 instance.
2. Cắt nguyên hình chữ nhật bounding box của đối tượng lớp hiếm.
3. Chọn ảnh nền trong train, khác ảnh nguồn, ưu tiên ảnh ít đối tượng. Mỗi ảnh nền dùng tối đa 5 lần, mỗi đối tượng nguồn dùng tối đa 10 lần.
4. Đổi kích thước theo hệ số $s = \frac{H_{dst}}{H_{src}}\cdot u$ với $u \sim U(0.8, 1.2)$, giới hạn tối đa 25% kích thước ảnh.
5. Đặt vào vị trí ngẫu nhiên (tối đa 80 lần thử) sao cho phần chồng lấn với mọi box có sẵn không quá 2% diện tích box mới.
6. Trộn bằng feather blending (mục 2.6) với dải viền $B = 10$ pixel, lọc Gauss kernel 15, $\sigma = 5$.
7. Ghi nhãn YOLO cho box mới. Ảnh sinh ra **chỉ** nằm trong train nên valid/test không bị ảnh hưởng.

Với seed 42, quy trình sinh 1 627 ảnh. Chạy lại trên máy cục bộ cho đúng 1 627 ảnh và không có dòng nhãn nào lỗi.

Table: [[t3_cp]] Tham số của bước sinh dữ liệu Copy-Paste (từ file cấu hình của thực nghiệm).

| Tham số | Giá trị | Ý nghĩa |
|---|---|---|
| Ngưỡng lớp hiếm | 100 instance | Lớp có số instance trong train không vượt ngưỡng được bổ sung |
| Mục tiêu | 100 instance | Số instance cần đạt cho mỗi lớp hiếm |
| Số lần dùng lại một đối tượng nguồn | tối đa 10 | Hạn chế lặp lại cùng một biển quá nhiều |
| Số lần dùng lại một ảnh nền | tối đa 5 | Tăng đa dạng bối cảnh |
| Hệ số co giãn | 0.8–1.2 | Nhân với tỉ lệ chiều cao giữa ảnh đích và ảnh nguồn |
| Kích thước tối đa | 25% chiều rộng/cao ảnh | Tránh biển dán quá lớn |
| Chồng lấn tối đa | 2% | So với diện tích box mới |
| Feather blending | dải viền 10 px, Gauss kernel 15, $\sigma = 5$ | Làm mờ dần viền vùng dán |
| Làm mờ mép | kernel 3 | Trộn nhẹ crop với bản làm mờ |
| Seed | 42 | Đảm bảo tái lập |

Bảng [[t3_rare]] cho biết số instance của từng lớp hiếm trước và sau Copy-Paste. Tổng cộng 1 627 đối tượng được dán thêm, mỗi ảnh sinh ra chứa một đối tượng dán. 28 lớp đạt đúng mục tiêu 100 instance. Bốn lớp P-128, P-245a, W-219 và W-235 chỉ đạt 55 instance vì mỗi lớp chỉ có 5 đối tượng nguồn và mỗi nguồn được dùng tối đa 10 lần.

Table: [[t3_rare]] Số instance trong train của 32 lớp hiếm trước và sau Copy-Paste.

| Mã | Trước | Sau | Thêm |
|---|---:|---:|---:|
| P-128 | 5 | 55 | 50 |
| P-245a | 5 | 55 | 50 |
| W-219 | 5 | 55 | 50 |
| W-235 | 5 | 55 | 50 |
| W-205b | 10 | 100 | 90 |
| P-124c | 15 | 100 | 85 |
| P-124b | 20 | 100 | 80 |
| R-425 | 20 | 100 | 80 |
| P-123a | 25 | 100 | 75 |
| P-103b | 30 | 100 | 70 |
| P-112 | 35 | 100 | 65 |
| R-301e | 35 | 100 | 65 |
| P-115 | 40 | 100 | 60 |
| R-301d | 40 | 100 | 60 |
| W-209 | 40 | 100 | 60 |
| DP-135 | 45 | 100 | 55 |
| P-137 | 45 | 100 | 55 |
| W-203c | 45 | 100 | 55 |
| W-227 | 45 | 100 | 55 |
| P-107a | 50 | 100 | 50 |
| W-202b | 50 | 100 | 50 |
| W-208 | 50 | 100 | 50 |
| W-233 | 50 | 100 | 50 |
| R-301c | 60 | 100 | 40 |
| W-203b | 60 | 100 | 40 |
| R-302b | 65 | 100 | 35 |
| W-202a | 75 | 100 | 25 |
| W-210 | 75 | 100 | 25 |
| P-104 | 84 | 100 | 16 |
| W-205d | 85 | 100 | 15 |
| R-409 | 89 | 100 | 11 |
| R-303 | 90 | 100 | 10 |


![[[f3_7]] Ví dụ ảnh sau Copy-Paste.](figures/02_copy_paste_examples.png){width=16cm}

![[[f3_8]] Số instance của các lớp hiếm trước và sau Copy-Paste.](figures/02_rare_class_before_after.png){width=16cm}

Một hạn chế quan trọng: chương trình đếm "đối tượng nguồn" theo **ảnh**, nên 5 bản augment của một frame được tính là 5 nguồn. Với các lớp P-245a, W-235, W-219, P-128, Copy-Paste thực chất chỉ nhân bản 1–2 biển báo thật.

## 3.7. Thực nghiệm 3: kết hợp Copy-Paste và CLAHE

**Mục tiêu.** Kiểm tra hai kỹ thuật có bổ trợ cho nhau không: Copy-Paste xử lý thiếu mẫu, CLAHE xử lý tương phản.

**Cách làm.** Bước Copy-Paste được làm một lần trước khi train, với mã nguồn giống hệt EXP2 (đã kiểm tra từng ký tự) và cùng seed, nên sinh ra đúng 1 627 ảnh như EXP2. Sau đó CLAHE được áp lên mọi ảnh train trong từng batch, kể cả ảnh đã dán. Cần lưu ý EXP3 train từ đầu với `fliplr = 0.5` như EXP2, trong khi EXP1 dùng pretrained COCO và `fliplr = 0`. Vì vậy EXP3 là "Copy-Paste + CLAHE trên cấu hình của EXP2", không phải phép cộng đầy đủ của EXP1 và EXP2.

![[[f3_9]] Ảnh đã Copy-Paste trước và sau CLAHE.](figures/03_combined_example.png){width=11cm}

## 3.8. Quy trình đánh giá thống nhất

Để so sánh công bằng, cả bốn model được đánh giá lại bằng cùng một quy trình:

- Dùng bộ đánh giá chính thức của Ultralytics (`model.val`, ảnh 640, `conf = 0.001`, `iou = 0.7`).
- Thống kê từng ảnh (TP, độ tin cậy, lớp dự đoán, lớp thật) được lấy trực tiếp từ bộ đánh giá đó, không tự cài lại cách ghép box. Từ đó tính được mAP trên tập con và bootstrap. Kết quả tính lại trên toàn bộ split khớp với số chính thức.
- **Chọn model và biến thể chỉ dựa trên valid.** Tập test chỉ dùng để báo cáo, không dùng để chọn hay tinh chỉnh.
- Bootstrap theo **frame gốc**: mọi bản augment của một frame được lấy cùng nhau, vì chúng không phải các mẫu độc lập. $B = 500$, seed 0, paired giữa các model.

## 3.9. Môi trường thực nghiệm

Việc train cả bốn model được thực hiện trên Google Colab, còn toàn bộ đánh giá lại, các thí nghiệm phân tích và hệ thống triển khai chạy trên máy cục bộ (Bảng [[t3_env]]). Thời gian train ghi trong bảng lấy từ log của các notebook gốc trên Colab.

Table: [[t3_env]] Môi trường thực nghiệm.

| Hạng mục | Train (Google Colab) | Đánh giá và triển khai (máy cục bộ) |
|---|---|---|
| GPU | NVIDIA Tesla T4 | NVIDIA GeForce RTX 3050 Laptop (4 GB) |
| Python | (môi trường Colab) | 3.10.11 |
| PyTorch | (môi trường Colab) | 2.6.0 + CUDA 12.4 |
| Ultralytics | 8.4.210–8.4.225 (theo log các notebook) | 8.4.225 |
| Albumentations | (môi trường Colab) | 2.0.8 |
| Thời gian train | EXP1 khoảng 3.6 giờ (71 epoch) + 1.5 giờ (resume); EXP2 khoảng 4.2 giờ; EXP3 khoảng 2.4 giờ | Không train |
| Web | – | FastAPI, Uvicorn, Streamlit |

Mọi kết quả nặng (đặc trưng DINOv2, thống kê đánh giá từng ảnh, bootstrap, thí nghiệm lật biển) được lưu lại trong thư mục `resources/results`, nên chạy lại các notebook không cần tính lại từ đầu.

# Chương 4. Thực nghiệm và đánh giá

## 4.1. Quá trình train

Hình [[f4_1]] là đường cong mAP50-95 và loss phân loại trên valid theo epoch của các run, đọc từ log train gốc. Epoch tốt nhất theo valid: EXP1 ở epoch 45 (0.775), EXP2 ở epoch 86 (0.768), EXP3 ở epoch 83 (0.759). EXP1 hội tụ nhanh hơn rõ rệt, phù hợp với việc khởi tạo từ weights pretrained COCO.

![[[f4_1]] mAP50-95 và loss phân loại trên valid theo epoch (từ `results.csv`).](figures/04_training_curves.png){width=16cm}

## 4.2. Chọn biến thể theo valid

EXP1 có hai lựa chọn weights: `best.pt` (epoch tốt nhất trong 71 epoch đầu) và `last.pt` (epoch 100 sau khi resume). EXP1 và EXP3 còn có thể dùng ảnh gốc hoặc ảnh CLAHE khi suy luận. Theo mAP50-95 trên valid (Bảng [[t4_1]]), nhóm chọn: EXP1 dùng `best.pt` với CLAHE khi suy luận (0.7769), EXP3 dùng ảnh gốc (0.7574). CLAHE khi suy luận chỉ giúp EXP1 thêm 0.002, nằm trong mức dao động.

Table: [[t4_1]] mAP50-95 trên valid của các biến thể (tiêu chí chọn).

| Run | Ảnh gốc | Ảnh CLAHE |
|---|---:|---:|
| Baseline | 0.7584 | – |
| EXP1 `best.pt` | 0.7750 | **0.7769** |
| EXP1 `last.pt` | 0.7638 | 0.7645 |
| EXP2 | 0.7675 | – |
| EXP3 | **0.7574** | 0.7524 |

## 4.3. Kết quả chính

Table: [[t4_2]] Kết quả của bốn model sau khi chọn biến thể (valid 1 931 ảnh, test 961 ảnh).

| Model | Valid mAP50 | Valid mAP50-95 | Test mAP50 | Test mAP50-95 |
|---|---:|---:|---:|---:|
| Baseline | 0.8799 | 0.7584 | 0.8926 | 0.7556 |
| EXP1 – CLAHE | 0.8809 | **0.7769** | 0.9052 | **0.7837** |
| EXP2 – Copy-Paste | 0.8774 | 0.7675 | 0.8893 | 0.7670 |
| EXP3 – Kết hợp | 0.8684 | 0.7574 | 0.8866 | 0.7694 |

Chênh lệch giữa các model chỉ khoảng 0.01–0.02 mAP50-95. Để biết chênh lệch nào có ý nghĩa, nhóm dùng bootstrap theo frame (Bảng [[t4_3]] và Hình [[f4_2]]).

Table: [[t4_3]] Hiệu số mAP50-95 so với Baseline và so với EXP2, khoảng tin cậy 95% bootstrap theo frame.

| So sánh | Valid Δ [CI 95%] | Test Δ [CI 95%] |
|---|---|---|
| EXP1 − Baseline | +0.021 [+0.005, +0.037] | +0.026 [+0.005, +0.048] |
| EXP2 − Baseline | +0.014 [−0.004, +0.031] | +0.011 [−0.006, +0.029] |
| EXP3 − Baseline | +0.005 [−0.014, +0.026] | +0.012 [−0.007, +0.033] |
| EXP1 − EXP2 | +0.007 [−0.011, +0.027] | +0.016 [−0.003, +0.033] |
| EXP3 − EXP2 | −0.009 [−0.027, +0.010] | +0.001 [−0.013, +0.015] |

![[[f4_2]] Phân bố bootstrap của hiệu số mAP50-95 so với Baseline.](figures/04_bootstrap_delta.png){width=16cm}

**Nhận xét.**

1. Chỉ EXP1 có khoảng tin cậy của hiệu số so với Baseline **không chứa 0** trên cả valid và test. EXP2 và EXP3 chưa khác biệt có ý nghĩa so với Baseline.
2. Tuy vậy, EXP1 khác Baseline ở ba yếu tố cùng lúc (CLAHE, pretrained COCO, `fliplr = 0`). Vì CLAHE khi suy luận gần như không thay đổi kết quả (mục 4.2), khả năng cao phần cải thiện đến từ việc khởi tạo pretrained hơn là từ CLAHE. Đồ án không có thí nghiệm tách riêng nên không khẳng định được điều này.
3. EXP1 so với EXP2: khoảng tin cậy chứa 0 trên cả valid và test, nên **chưa đủ bằng chứng** để nói EXP1 tốt hơn EXP2.
4. EXP3 **không** tốt hơn từng phương pháp riêng lẻ; không thấy tính bổ trợ giữa Copy-Paste và CLAHE trong cấu hình đã thử.

## 4.4. Kết quả trên tập con ít bị leakage

Do còn leakage theo video (mục 3.2), nhóm tính lại mAP50-95 trên hai tập con: **dedup** (mỗi frame gốc chỉ giữ một ảnh) và **low-sim** (chỉ giữ ảnh có cosine lớn nhất tới train < 0.90).

Table: [[t4_4]] mAP50-95 trên toàn bộ split và trên các tập con.

| Model | Valid full | Valid dedup | Valid low-sim | Test full | Test dedup | Test low-sim |
|---|---:|---:|---:|---:|---:|---:|
| Baseline | 0.7584 | 0.7605 | 0.7424 | 0.7556 | 0.7743 | 0.7797 |
| EXP1 | 0.7769 | 0.7841 | 0.7614 | 0.7837 | 0.7999 | 0.8065 |
| EXP2 | 0.7675 | 0.7676 | **0.7694** | 0.7670 | 0.7859 | 0.7854 |
| EXP3 | 0.7574 | 0.7633 | 0.7448 | 0.7694 | 0.7821 | 0.7828 |

Thứ tự Baseline thấp hơn EXP1 vẫn giữ nguyên trên các tập con. Riêng trên tập low-sim của valid, EXP2 (0.769) nhỉnh hơn EXP1 (0.761): EXP2 giữ điểm ổn định hơn trên những ảnh ít giống train nhất.

## 4.5. Hiệu năng trên lớp hiếm

AP của lớp hiếm trên valid thường chỉ dựa vào 1–3 frame thật (mỗi frame lặp 5 lần), nên dao động rất mạnh. Nhóm chỉ so sánh nhóm lớp có ít nhất 3 frame trong valid (Bảng [[t4_5]]).

Table: [[t4_5]] Macro mAP50-95 trên valid theo nhóm lớp.

| Nhóm lớp | Số lớp | Baseline | EXP1 | EXP2 | EXP3 |
|---|---:|---:|---:|---:|---:|
| Lớp hiếm, ≥ 3 frame valid | 15 | 0.715 | 0.724 | 0.712 | 0.726 |
| Lớp phổ biến, ≥ 3 frame valid | 24 | 0.818 | 0.838 | 0.831 | 0.823 |
| Lớp hiếm, 1–2 frame valid (không tin cậy) | 15 | 0.706 | 0.732 | 0.722 | 0.684 |

Trên lớp hiếm có đủ dữ liệu đánh giá, bốn model **không khác biệt rõ** (0.712–0.726). Vì vậy giả thuyết của EXP2 (Copy-Paste tăng AP của lớp hiếm) **chưa được chứng minh** trên dữ liệu hiện có. Một nguyên nhân có thể là Copy-Paste chỉ nhân bản rất ít biển thật (mục 3.6).

Bảng [[t4_rare]] liệt kê AP50-95 trên valid của từng lớp hiếm, sắp theo số frame thật trong valid. Hai lớp P-245a và W-235 không có trong valid nên không có số liệu.

Table: [[t4_rare]] AP50-95 trên valid của 32 lớp hiếm (instance trong train trước Copy-Paste, số frame thật trong valid).

| Lớp | Train | Frame valid | Baseline | EXP1 | EXP2 | EXP3 |
|---|---:|---:|---:|---:|---:|---:|
| P-245a | 5 | 0 | – | – | – | – |
| W-235 | 5 | 0 | – | – | – | – |
| P-124c | 15 | 1 | 0.946 | 0.918 | 0.903 | 0.917 |
| P-124b | 20 | 1 | 0.705 | 0.750 | 0.755 | 0.752 |
| W-205b | 10 | 1 | 0.017 | 0.183 | 0.058 | 0.248 |
| W-219 | 5 | 1 | 0.000 | 0.000 | 0.000 | 0.000 |
| R-425 | 20 | 1 | 0.976 | 0.980 | 0.604 | 0.302 |
| P-128 | 5 | 1 | 1.000 | 1.000 | 1.000 | 1.000 |
| R-301d | 40 | 2 | 0.880 | 0.895 | 0.923 | 0.915 |
| R-301e | 35 | 2 | 0.688 | 0.799 | 0.736 | 0.547 |
| P-137 | 45 | 2 | 0.990 | 0.972 | 0.980 | 0.952 |
| W-203c | 45 | 2 | 0.702 | 0.693 | 0.899 | 0.954 |
| P-123a | 25 | 2 | 0.514 | 0.488 | 0.742 | 0.480 |
| P-103b | 30 | 2 | 0.450 | 0.430 | 0.402 | 0.441 |
| P-112 | 35 | 2 | 0.846 | 0.947 | 0.915 | 0.838 |
| P-115 | 40 | 2 | 0.931 | 0.973 | 0.958 | 0.954 |
| W-209 | 40 | 2 | 0.950 | 0.957 | 0.957 | 0.964 |
| W-227 | 45 | 3 | 0.664 | 0.760 | 0.798 | 0.614 |
| P-107a | 50 | 3 | 0.623 | 0.590 | 0.597 | 0.614 |
| R-301c | 60 | 3 | 0.870 | 0.747 | 0.650 | 0.843 |
| DP-135 | 45 | 3 | 0.925 | 0.954 | 0.927 | 0.912 |
| W-233 | 50 | 3 | 0.702 | 0.813 | 0.739 | 0.803 |
| W-202b | 50 | 3 | 0.759 | 0.827 | 0.837 | 0.845 |
| W-203b | 60 | 3 | 0.839 | 0.864 | 0.823 | 0.804 |
| W-208 | 50 | 3 | 0.561 | 0.507 | 0.589 | 0.591 |
| R-302b | 65 | 4 | 0.726 | 0.749 | 0.729 | 0.712 |
| W-210 | 75 | 4 | 0.672 | 0.680 | 0.700 | 0.755 |
| W-202a | 75 | 4 | 0.565 | 0.683 | 0.568 | 0.599 |
| P-104 | 84 | 5 | 0.886 | 0.900 | 0.866 | 0.916 |
| R-303 | 90 | 5 | 0.717 | 0.725 | 0.729 | 0.766 |
| R-409 | 89 | 5 | 0.675 | 0.496 | 0.570 | 0.576 |
| W-205d | 85 | 5 | 0.537 | 0.559 | 0.561 | 0.533 |

Có thể rút ra vài nhận xét từ Bảng [[t4_rare]]:

- Với các lớp chỉ có 1–2 frame trong valid, AP thay đổi rất mạnh giữa các model, chẳng hạn R-425 giảm từ 0.976 (Baseline) xuống 0.604 (EXP2) và 0.302 (EXP3), còn W-203c tăng từ 0.702 lên 0.899 (EXP2). Vì mỗi giá trị chỉ dựa trên một hai biển thật, các dao động này không đủ để kết luận về phương pháp.
- Một số lớp gần như không phát hiện được với mọi model (W-219 có AP bằng 0, W-205b dưới 0.25). Đây là các lớp có rất ít mẫu train và hình dạng giống các lớp khác cùng nhóm, ví dụ W-205b giống các biển giao nhau W-205a và W-205d.
- P-123a ("Cấm rẽ trái") tăng từ 0.514 lên 0.742 với EXP2, nhưng EXP3 dùng cùng dữ liệu Copy-Paste lại chỉ đạt 0.480. Kết quả không nhất quán giữa hai run có cùng dữ liệu cho thấy phần lớn chênh lệch đến từ dao động giữa các lần train hơn là từ phương pháp.


## 4.6. Phân biệt cặp biển đối xứng trái/phải

Nhiều cặp biển chỉ khác nhau ở hướng, chẳng hạn P-123a "Cấm rẽ trái" và P-123b "Cấm rẽ phải" (Hình [[f4_3]]). Augmentation `fliplr = 0.5` lật ngang ảnh khi train nhưng **giữ nguyên nhãn**. Nhóm đã xác nhận điều này trong mã nguồn Ultralytics: khi lật, ảnh và toạ độ box bị lật nhưng mã lớp giữ nguyên. Như vậy một biển "Cấm rẽ trái" bị lật thành hình "Cấm rẽ phải" vẫn mang nhãn "Cấm rẽ trái".

![[[f4_3]] Các cặp biển đối xứng trái/phải trong dataset.](figures/04_mirror_pairs_crops.png){width=11cm}

Trên ảnh valid thật, tỉ lệ nhầm sang lớp đối xứng chỉ 0.7–1.5%. Để kiểm tra model có thực sự dùng hướng mũi tên không, nhóm làm thí nghiệm: chỉ lấy các biển thuộc cặp đối xứng mà model đã đoán đúng, **lật ngang riêng vùng box** của biển, giữ nguyên phần còn lại của ảnh, rồi dự đoán lại. Nhóm đối chứng gồm khoảng 950 biển thuộc các lớp không đối xứng, làm y hệt.

Table: [[t4_6]] Kết quả khi chỉ lật ngang vùng biển (valid).

| Model | `fliplr` khi train | Đổi sang lớp đối xứng | Giữ lớp cũ | Đối chứng vẫn đúng |
|---|---:|---:|---:|---:|
| Baseline | 0.5 | 0.0% | 100% | 99.6% |
| EXP1 | 0.0 | 22.2% | 74.8% | 92.9% |
| EXP2 | 0.5 | 0.2% | 99.4% | 99.3% |
| EXP3 | 0.5 | 0.2% | 99.4% | 99.8% |

Nhóm đối chứng vẫn đúng 92.9–99.8%, chứng tỏ việc lật một vùng ảnh không tự làm hỏng dự đoán. Với ba model train bằng `fliplr = 0.5`, gần như **mọi** biển vẫn giữ nhãn cũ sau khi lật: các model này **không dùng hướng mũi tên**. Tỉ lệ nhầm thấp trên valid/test là nhờ bối cảnh xung quanh biển, vốn rất giống train do leakage theo video, nên **đánh giá quá cao** khả năng phân biệt trái/phải trên dữ liệu mới. EXP1 (`fliplr = 0`) tốt hơn rõ (22.2% đổi đúng) nhưng vẫn giữ nhãn cũ 74.8%, nên `fliplr` là nguyên nhân chính nhưng không phải duy nhất.

Để đối chiếu, Bảng [[t4_mirror]] là kết quả trên ảnh valid gốc, không lật. Với mỗi ground-truth thuộc các lớp trong cặp đối xứng, nhóm lấy dự đoán có IoU lớn nhất (từ 0.5 trở lên, ở ngưỡng `conf = 0.25`) và xếp vào bốn trường hợp: đúng lớp, nhầm sang lớp đối xứng, nhầm sang lớp khác, hoặc bỏ sót.

Table: [[t4_mirror]] Kết quả trên 675 biển thuộc cặp đối xứng trong valid (ảnh gốc).

| Model | Đúng | Nhầm lớp đối xứng | Nhầm lớp khác | Bỏ sót | % đúng | % nhầm đối xứng |
|---|---:|---:|---:|---:|---:|---:|
| Baseline | 622 | 10 | 10 | 33 | 92.15 | 1.48 |
| EXP1 | 620 | 6 | 15 | 34 | 91.85 | 0.89 |
| EXP2 | 621 | 7 | 10 | 37 | 92.00 | 1.04 |
| EXP3 | 621 | 5 | 12 | 37 | 92.00 | 0.74 |

Các lỗi nhầm sang lớp đối xứng chỉ xuất hiện ở cặp W-202a/W-202b (chỗ ngoặt nguy hiểm liên tiếp, bắt đầu bên trái hoặc bên phải). Mọi cặp khác, kể cả P-123a/P-123b, không có lỗi nào trên valid. Kết hợp với Bảng [[t4_6]], có thể thấy sự "chính xác" trên ảnh gốc không đến từ việc đọc hướng mũi tên. Khi gặp ảnh có bối cảnh khác, chẳng hạn ảnh chụp từ Internet hay video ở thành phố khác, lỗi nhầm trái/phải có thể tăng mạnh.


## 4.7. Tốc độ suy luận

Đo trên RTX 3050 Laptop khi đánh giá (batch 8), thời gian suy luận mỗi ảnh là 14.4 ms với EXP2, 14.9 ms với EXP3 và 15.5 ms với EXP1, chưa tính tiền xử lý và hậu xử lý (NMS) khoảng 2.5–4 ms. Số đo của Baseline (31.6 ms) cao gấp đôi dù cùng kiến trúc; nhóm chưa xác định được nguyên nhân nên không dùng số này để so sánh. Do cả bốn model có cùng kiến trúc YOLOv8s, tốc độ suy luận về lý thuyết là như nhau. Khi gọi qua API với từng ảnh đơn lẻ, thời gian model khoảng 38–60 ms một ảnh (khoảng 17–26 FPS).

## 4.8. Chọn model triển khai

Nhóm chọn **EXP2** làm model mặc định của hệ thống. Lý do:

- Theo valid, EXP2 **không khác biệt có ý nghĩa thống kê** với EXP1, run có điểm valid cao nhất (Bảng [[t4_3]]).
- EXP2 không cần bước CLAHE khi suy luận, nên pipeline đơn giản hơn và bớt một bước xử lý mỗi khung hình. Điều này có ích cho chế độ video và nhận diện trực tiếp trên màn hình.
- EXP2 giữ điểm tốt nhất trên tập valid low-sim (Bảng [[t4_4]]).

Nhóm ghi nhận trung thực rằng **EXP1 có valid mAP50-95 cao nhất và là run duy nhất tốt hơn Baseline có ý nghĩa thống kê**, còn EXP2 thì chưa. Ứng dụng vẫn cho phép chọn cả bốn model để so sánh. Model train trên cách chia bị leakage bị loại khỏi ứng dụng.

# Chương 5. Xây dựng hệ thống và kết luận

## 5.1. Kiến trúc hệ thống

Hệ thống gồm hai thành phần độc lập, giao tiếp **chỉ qua HTTP**:

- **Backend (Project 1):** REST API viết bằng FastAPI [21]. Backend nạp model, nhận ảnh hoặc video, chạy suy luận và trả kết quả dạng JSON. Backend không có giao diện riêng.
- **Frontend (Project 2):** ứng dụng web viết bằng Streamlit [22]. Frontend gửi ảnh hoặc video tới backend, nhận JSON rồi vẽ kết quả. Frontend không nạp model và không gọi trực tiếp mã của backend.

Tách hai phần cho phép thay giao diện hoặc chuyển backend sang máy có GPU mạnh hơn mà không phải sửa phần còn lại. Địa chỉ backend được cấu hình bằng biến môi trường `BACKEND_URL`.

## 5.2. Backend (Project 1)

**Nạp model một lần.** Khi server khởi động, cả bốn model được nạp vào bộ nhớ và chạy thử (warm-up) hai lần trên một ảnh đen kích thước 640×640. Nhờ vậy request đầu tiên không phải chờ nạp model và thời gian đo được ổn định. Vì các model dùng chung một GPU, các request suy luận được xử lý tuần tự bằng khoá (lock).

Table: [[t5_1]] Các endpoint của API.

| Phương thức | Endpoint | Chức năng |
|---|---|---|
| GET | `/health` | Trạng thái server, thiết bị (GPU/CPU), danh sách model đã nạp |
| GET | `/model-info` | Kiến trúc, 56 lớp kèm tên tiếng Việt, model mặc định, chỉ số đánh giá của từng model |
| POST | `/predict` | Nhận diện trên một ảnh |
| POST | `/predict-video` | Nhận diện trên video theo từng frame (phụ trợ) |
| PUT | `/class-names-vi` | Cập nhật tên tiếng Việt của các lớp (phụ trợ, quản trị) |
| GET | `/docs` | Tài liệu API tự sinh (Swagger UI) |

`/predict` nhận các tham số `model` (mặc định `exp2`), `clahe` (mặc định bật với EXP1, tắt với các model khác), `conf` (ngưỡng tin cậy, mặc định 0.25) và `iou` (ngưỡng NMS, mặc định 0.7). Kết quả trả về gồm danh sách đối tượng (mã lớp, tên tiếng Việt, độ tin cậy, toạ độ box) và thời gian xử lý tách theo bước, kèm FPS tính phía server:

$$
\mathrm{FPS} = \frac{1000}{t_{clahe} + t_{model}} \quad (t \text{ tính bằng ms})
$$

Ảnh hoặc video không đọc được, hay tên model không tồn tại, trả mã lỗi HTTP 400 kèm thông báo.

Endpoint `PUT /class-names-vi` kiểm tra đủ 56 mã lớp và tên không rỗng, sao lưu file cũ (giữ 10 bản gần nhất), rồi ghi file mới theo kiểu nguyên tử (ghi ra file tạm rồi đổi tên). Tên mới có hiệu lực ngay cho các request sau mà không cần khởi động lại server.

Table: [[t5_params]] Tham số của `/predict` và `/predict-video`.

| Tham số | Kiểu | Mặc định | Giới hạn | Ý nghĩa |
|---|---|---|---|---|
| `file` | file | – | bắt buộc | Ảnh JPG/PNG hoặc video |
| `model` | chuỗi | `exp2` | `baseline`, `exp1`, `exp2`, `exp3` | Model dùng để suy luận |
| `clahe` | logic | theo model | – | Áp CLAHE trước khi suy luận |
| `conf` | số thực | 0.25 | 0.01–1.0 | Ngưỡng độ tin cậy |
| `iou` | số thực | 0.7 | 0.1–1.0 | Ngưỡng IoU của NMS |
| `frame_stride` | số nguyên | 1 | 1–30 | Chỉ cho video: xử lý 1 frame mỗi N frame |
| `max_frames` | số nguyên | 300 | 1–600 | Chỉ cho video: số frame tối đa được xử lý |

Một kết quả thật của `/predict` với model EXP2 trên ảnh ở Hình [[f5_3]] (rút gọn còn một đối tượng) có dạng:

```
{
  "model": "exp2", "model_name": "EXP2 - Copy-Paste lớp hiếm", "clahe": false,
  "image": {"width": 640, "height": 640}, "num_detections": 4,
  "detections": [
    {"class_id": 50, "class_name": "W-224",
     "class_name_vi": "Đường người đi bộ cắt ngang",
     "confidence": 0.9619, "bbox_xyxy": [...]}
  ],
  "timing": {"clahe_ms": 0.0, "model_ms": ..., "total_ms": ..., "fps": ...}
}
```

Mỗi đối tượng có mã lớp theo dataset (`class_name`), tên tiếng Việt (`class_name_vi`), độ tin cậy và toạ độ box theo pixel của ảnh gốc ở dạng $(x_1, y_1, x_2, y_2)$. Phía client chỉ cần các trường này để vẽ kết quả, không cần biết gì về model.


![[[f5_1]] Tài liệu API tự sinh tại `/docs`.](figures/05_swagger_docs.jpg){width=15cm}

## 5.3. Frontend (Project 2)

Thanh bên cho phép chọn model (mặc định EXP2), bật/tắt CLAHE, chỉnh ngưỡng tin cậy và chọn một trong bốn chế độ:

- **Ảnh:** tải ảnh lên, hiển thị box, tên biển tiếng Việt và độ tin cậy, thời gian xử lý và FPS. Có tuỳ chọn chạy cả bốn model trên cùng ảnh để so sánh.
- **Video:** gửi video tới backend, phát lại video đã vẽ kết quả, kèm bảng tổng hợp các biển xuất hiện.
- **Màn hình (live):** chỉ chạy trên Windows. Người dùng kéo chọn một vùng màn hình (ví dụ cửa sổ đang phát video hành trình); chương trình chụp liên tục vùng đó, gửi tới backend và vẽ box trực tiếp lên một lớp phủ trong suốt. Mặc định lớp phủ bị loại khỏi ảnh chụp màn hình nên không lọt ngược vào ảnh gửi đi. Khi người dùng muốn chia sẻ màn hình có lớp phủ, chương trình khôi phục các pixel bị lớp phủ che từ khung sạch trước đó, để tránh vòng lặp model nhận diện lại chính chữ mình vẽ.
- **Tên biển:** hiển thị ảnh mẫu của từng lớp cùng ô sửa tên tiếng Việt; nút "Lưu" gửi tên mới tới endpoint `PUT /class-names-vi`.

**Luồng hoạt động của chế độ live.** Chế độ này được thiết kế để thử model trên video bất kỳ đang phát trên máy (video hành trình, video trên mạng) mà không cần tải file lên:

1. Người dùng bấm "Bật nhận diện live" trên giao diện. Một chương trình riêng được khởi chạy và hiện ảnh chụp màn hình trong một cửa sổ chọn vùng; người dùng kéo chuột chọn vùng cần nhận diện rồi nhấn Enter (nhấn Enter ngay thì chọn cả màn hình).
2. Chương trình chụp vùng đã chọn liên tục bằng thư viện chụp màn hình, nén thành JPEG và gửi tới `POST /predict`.
3. Kết quả trả về được đưa qua bộ tracking (trình bày ở cuối mục này) rồi vẽ lên một cửa sổ trong suốt, luôn nằm trên cùng, cho phép click xuyên qua. Thanh trạng thái nhỏ ở góc hiển thị model đang dùng, trạng thái CLAHE và FPS.
4. Người dùng dừng bằng nút "Dừng" trên giao diện hoặc tổ hợp phím Ctrl+Shift+Q.

Chọn vùng nhỏ giúp biển báo chiếm nhiều pixel hơn sau khi ảnh được thu về kích thước 640×640, đồng thời giảm thời gian gửi ảnh nên FPS cao hơn.

![[[f5_names]] Chế độ "Tên biển": ảnh mẫu cắt từ dataset và ô sửa tên tiếng Việt của từng lớp.](figures/05_class_names_editor.jpg){width=15cm}


Màu box thể hiện độ tin cậy: từ 50% trở lên màu xanh lá, 25–50% màu cam, dưới 25% màu đỏ. Màu **không** thể hiện đúng hay sai, vì độ tin cậy của YOLO không phải là xác suất đã hiệu chỉnh.

![[[f5_2]] Giao diện Streamlit (chế độ Ảnh).](figures/05_streamlit_ui.jpg){width=15cm}

![[[f5_3]] Kết quả nhận diện của EXP2 trên một ảnh của tập test, vẽ bằng mã của frontend.](figures/05_predict_example.png){width=11cm}

**Làm mượt kết quả theo thời gian (tracking).** Ở chế độ video và live, dự đoán độc lập trên từng khung làm box rung và nhấp nháy. Frontend dùng một bộ theo dõi đơn giản ở phía client: mỗi box mới được ghép với đối tượng đang theo dõi có vị trí dự đoán gần nhất (khoảng cách tâm chia cho kích thước box), sau đó vị trí tâm được làm mượt bằng bộ lọc alpha-beta:

$$
\hat{x}_k^- = \hat{x}_{k-1} + \hat{v}_{k-1}, \qquad
r_k = z_k - \hat{x}_k^-, \qquad
\hat{x}_k = \hat{x}_k^- + \alpha\, r_k, \qquad
\hat{v}_k = \hat{v}_{k-1} + \beta\, r_k
$$

với $z_k$ là toạ độ box đo được ở khung $k$, $\alpha = 0.85$ và $\beta = 0.3$. Kích thước box được làm mượt bằng trung bình trượt mũ. Nhãn hiển thị là lớp có tổng độ tin cậy lớn nhất trong 8 khung gần nhất. Một box chỉ hiện sau khi xuất hiện ít nhất 2 khung và được giữ thêm tối đa 3 khung khi tạm mất. Đổi lại, box có thể trễ nhẹ so với biển thật.

## 5.4. Cấu trúc bài nộp và cách chạy

Bài nộp được tổ chức thành ba project theo yêu cầu, cùng thư mục tài nguyên và báo cáo:

- `Project_1_Backend/`: mã nguồn API, file cấu hình danh sách model (`models.json`), tên tiếng Việt của các lớp (`class_names_vi.json`), thư mục `weights/` chứa bốn file weights và file `requirements.txt`.
- `Project_2_Frontend/`: ứng dụng Streamlit, chương trình nhận diện trên màn hình, bộ tracking, hàm vẽ kết quả, font chữ tiếng Việt và ảnh mẫu của từng lớp.
- `Project_3_Model/`: năm notebook 00–04 (phân tích dữ liệu, ba thực nghiệm, đánh giá) và các notebook train gốc trên Colab.
- `resources/`: kết quả đã tính sẵn (đặc trưng DINOv2, thống kê đánh giá, log train) và vị trí đặt dataset.
- `report/`: báo cáo và các hình minh hoạ.

Hệ thống yêu cầu Python 3.10. Sau khi cài các thư viện trong `requirements.txt` của từng project, người dùng mở hai cửa sổ dòng lệnh: một cửa sổ chạy backend bằng Uvicorn ở cổng 8000, cửa sổ còn lại chạy frontend bằng lệnh `streamlit run app.py`, rồi mở trình duyệt tại cổng 8501. Backend và frontend không cần dataset; chỉ các notebook cần. Hướng dẫn chi tiết từng lệnh nằm trong file `README.md` của bài nộp.

## 5.5. Kiểm thử

Nhóm kiểm thử API bằng cách gửi request trực tiếp tới backend đang chạy trên máy cục bộ, gồm cả trường hợp hợp lệ và các trường hợp lỗi thường gặp. Kết quả được ghi trong Bảng [[t5_test]].

Table: [[t5_test]] Kết quả kiểm thử API.

| # | Trường hợp | Kỳ vọng | Kết quả thực tế |
|---:|---|---|---|
| 1 | `GET /health` | 200, có thông tin GPU và 4 model | 200, `cuda:0`, RTX 3050 Laptop, 4 model đã nạp |
| 2 | `GET /model-info` | 200 | 200 |
| 3 | `POST /predict` ảnh hợp lệ, `model=exp1` | 200, có danh sách đối tượng | 200 |
| 4 | `POST /predict` với `model=abc` | 400, báo model không hợp lệ | 400, liệt kê 4 model hợp lệ |
| 5 | `POST /predict` với file không phải ảnh | 400, báo không đọc được ảnh | 400, "Không đọc được ảnh. Hãy gửi file JPG hoặc PNG." |
| 6 | `POST /predict` không gửi file | Lỗi kiểm tra dữ liệu | 422, thiếu trường `file` |
| 7 | `POST /predict` với `conf=1.5` | Lỗi kiểm tra dữ liệu | 422, `conf` phải không lớn hơn 1 |
| 8 | `PUT /class-names-vi` thiếu mã lớp | 400, báo thiếu mã | 400, liệt kê các mã còn thiếu |
| 9 | `POST /predict-video` với file không phải video | 400 | 400, "Video không có frame nào đọc được." |

Ngoài ra, nhóm đã kiểm tra thủ công trên giao diện: tải ảnh và so sánh bốn model, xử lý video, lưu tên tiếng Việt mới rồi gọi lại `/predict` để xác nhận tên mới được dùng ngay, và chạy chế độ live trên ảnh tĩnh để kiểm tra box không còn nhấp nháy khi bật tracking.

## 5.6. Kết luận

Đồ án đã hoàn thành các mục tiêu đặt ra:

1. **Dữ liệu:** phát hiện cách chia gốc của dataset bị leakage nặng (1 517/2 280 frame có bản sao ở nhiều split). Sau khi chia lại bằng DINOv2 + HDBSCAN, con số này giảm còn 3/2 280. Nhóm cũng phát hiện lớp W-235 bị gán nhãn nhầm.
2. **Thực nghiệm:** ba thực nghiệm đều đạt mAP50-95 trên valid trong khoảng 0.757–0.777. Chỉ EXP1 tốt hơn Baseline có ý nghĩa thống kê, nhưng không tách được đóng góp riêng của CLAHE. Copy-Paste chưa cho thấy cải thiện rõ trên lớp hiếm, và kết hợp hai kỹ thuật không tốt hơn từng kỹ thuật riêng lẻ.
3. **Đánh giá:** quy trình đánh giá thống nhất, chọn model chỉ theo valid, có bootstrap theo frame và kiểm tra trên tập con ít leakage. Thí nghiệm lật vùng biển cho thấy các model train với `fliplr = 0.5` không phân biệt được cặp biển trái/phải bằng hướng mũi tên.
4. **Hệ thống:** REST API và giao diện Streamlit hoạt động, hỗ trợ ảnh, video và nhận diện trực tiếp trên màn hình; model mặc định là EXP2.

**Hạn chế.**

- Leakage theo video vẫn còn một phần, nên mAP trên valid/test có thể cao hơn hiệu năng trên dữ liệu hoàn toàn mới.
- Các thí nghiệm khác nhau ở nhiều yếu tố cùng lúc và mỗi thí nghiệm chỉ chạy một lần.
- Model không đáng tin khi phân biệt các cặp biển trái/phải.
- Một số lớp chỉ có 1–2 frame thật, không đánh giá được; lớp W-235 bị gán nhãn sai.

## 5.7. Hướng phát triển

1. Chia lại dữ liệu theo **video và chuỗi ảnh** thay vì theo cụm đặc trưng, rồi train lại, để loại phần leakage còn lại.
2. Train lại với `fliplr = 0`, hoặc lật kèm **đổi nhãn** sang lớp đối xứng, để model học được hướng mũi tên.
3. Thiết kế lại thí nghiệm cho công bằng: cùng khởi tạo, cùng `fliplr`, nhiều seed, và thêm một run chỉ khác Baseline ở việc dùng pretrained để tách đóng góp của CLAHE.
4. Thu thập thêm ảnh thật cho các lớp hiếm và sửa nhãn W-235; cải thiện Copy-Paste bằng cách đếm nguồn theo frame và đặt biển vào vị trí hợp lý (lề đường, cột biển).
5. Hiệu chỉnh độ tin cậy (calibration) để con số hiển thị gần với xác suất đúng thực tế.
6. Đóng gói backend thành container và hỗ trợ xử lý theo lô (batch) để phục vụ nhiều người dùng cùng lúc.

# TÀI LIỆU THAM KHẢO {.unnumbered}

[1] Bộ Giao thông vận tải, *QCVN 41:2024/BGTVT – Quy chuẩn kỹ thuật quốc gia về báo hiệu đường bộ*, ban hành kèm Thông tư số 51/2024/TT-BGTVT ngày 15/11/2024, hiệu lực từ 01/01/2025.

[2] G. Jocher, J. Qiu, A. Chaurasia, *Ultralytics YOLO* (phiên bản 8), phần mềm mã nguồn mở, 2023.

[3] J. Redmon, S. Divvala, R. Girshick, A. Farhadi, "You Only Look Once: Unified, Real-Time Object Detection," in *Proc. IEEE CVPR*, 2016, pp. 779–788.

[4] C. Feng, Y. Zhong, Y. Gao, M. R. Scott, W. Huang, "TOOD: Task-aligned One-stage Object Detection," in *Proc. IEEE/CVF ICCV*, 2021, pp. 3490–3499.

[5] X. Li, W. Wang, L. Wu, S. Chen, X. Hu, J. Li, J. Tang, J. Yang, "Generalized Focal Loss: Learning Qualified and Distributed Bounding Boxes for Dense Object Detection," in *Advances in NeurIPS*, vol. 33, 2020.

[6] Z. Zheng, P. Wang, W. Liu, J. Li, R. Ye, D. Ren, "Distance-IoU Loss: Faster and Better Learning for Bounding Box Regression," in *Proc. AAAI*, vol. 34, no. 07, 2020, pp. 12993–13000.

[7] T.-Y. Lin et al., "Microsoft COCO: Common Objects in Context," in *Proc. ECCV*, LNCS 8693, 2014, pp. 740–755.

[8] S. Kaufman, S. Rosset, C. Perlich, O. Stitelman, "Leakage in Data Mining: Formulation, Detection, and Avoidance," *ACM Transactions on Knowledge Discovery from Data*, vol. 6, no. 4, pp. 1–21, 2012.

[9] M. Oquab et al., "DINOv2: Learning Robust Visual Features without Supervision," *Transactions on Machine Learning Research*, 2024.

[10] A. Dosovitskiy et al., "An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale," in *Proc. ICLR*, 2021.

[11] R. J. G. B. Campello, D. Moulavi, J. Sander, "Density-Based Clustering Based on Hierarchical Density Estimates," in *Proc. PAKDD*, LNCS 7819, 2013, pp. 160–172.

[12] L. McInnes, J. Healy, S. Astels, "hdbscan: Hierarchical density based clustering," *Journal of Open Source Software*, vol. 2, no. 11, p. 205, 2017.

[13] L. McInnes, J. Healy, J. Melville, "UMAP: Uniform Manifold Approximation and Projection for Dimension Reduction," arXiv:1802.03426, 2018.

[14] L. Hubert, P. Arabie, "Comparing Partitions," *Journal of Classification*, vol. 2, pp. 193–218, 1985.

[15] S. M. Pizer et al., "Adaptive Histogram Equalization and Its Variations," *Computer Vision, Graphics, and Image Processing*, vol. 39, no. 3, pp. 355–368, 1987.

[16] K. Zuiderveld, "Contrast Limited Adaptive Histogram Equalization," in P. Heckbert (ed.), *Graphics Gems IV*, Academic Press, 1994, pp. 474–485.

[17] A. Buslaev, V. I. Iglovikov, E. Khvedchenya, A. Parinov, M. Druzhinin, A. A. Kalinin, "Albumentations: Fast and Flexible Image Augmentations," *Information*, vol. 11, no. 2, p. 125, 2020.

[18] D. Dwibedi, I. Misra, M. Hebert, "Cut, Paste and Learn: Surprisingly Easy Synthesis for Instance Detection," in *Proc. IEEE ICCV*, 2017, pp. 1310–1319.

[19] G. Ghiasi, Y. Cui, A. Srinivas, R. Qian, T.-Y. Lin, E. D. Cubuk, Q. V. Le, B. Zoph, "Simple Copy-Paste is a Strong Data Augmentation Method for Instance Segmentation," in *Proc. IEEE/CVF CVPR*, 2021, pp. 2917–2927.

[20] B. Efron, R. J. Tibshirani, *An Introduction to the Bootstrap*, Chapman & Hall/CRC, 1993.

[21] S. Ramírez, *FastAPI*, phần mềm mã nguồn mở.

[22] Streamlit Inc., *Streamlit*, phần mềm mã nguồn mở.

[23] S. Ren, K. He, R. Girshick, J. Sun, "Faster R-CNN: Towards Real-Time Object Detection with Region Proposal Networks," in *Advances in NeurIPS*, vol. 28, 2015, pp. 91–99.

[24] W. Liu et al., "SSD: Single Shot MultiBox Detector," in *Proc. ECCV*, LNCS 9905, 2016, pp. 21–37.

[25] A. Bochkovskiy, C.-Y. Wang, H.-Y. M. Liao, "YOLOv4: Optimal Speed and Accuracy of Object Detection," arXiv:2004.10934, 2020.

[26] A. Neubeck, L. Van Gool, "Efficient Non-Maximum Suppression," in *Proc. ICPR*, vol. 3, 2006, pp. 850–855.

[27] M. Caron et al., "Emerging Properties in Self-Supervised Vision Transformers," in *Proc. IEEE/CVF ICCV*, 2021, pp. 9630–9640.

[28] C. Guo, G. Pleiss, Y. Sun, K. Q. Weinberger, "On Calibration of Modern Neural Networks," in *Proc. ICML*, PMLR 70, 2017, pp. 1321–1330.

[29] T.-Y. Lin, P. Dollár, R. Girshick, K. He, B. Hariharan, S. Belongie, "Feature Pyramid Networks for Object Detection," in *Proc. IEEE CVPR*, 2017, pp. 936–944.
