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

Chương 2 trình bày cơ sở lý thuyết. Chương 3 mô tả cách xử lý dữ liệu và ba thực nghiệm. Chương 4 trình bày kết quả đánh giá và lý do chọn model. Chương 5 mô tả hệ thống đã xây dựng, kết luận và hướng phát triển. Chương 6 diễn giải kết quả theo tập đánh giá và theo cặp checkpoint. Các phụ lục trình bày dữ liệu theo lớp, log train, lỗi đối xứng và nguồn để kiểm chứng.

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
| EXP01 Scratch – CLAHE | Từ đầu (`yolov8s.yaml`) | 0.5 | 42 | Cluster split + CLAHE khi train | 100 epoch, có resume |
| EXP2 – Copy-Paste | Từ đầu | 0.5 | 0 | Cluster split + 1 627 ảnh Copy-Paste | |
| EXP3 – Kết hợp | Từ đầu | 0.5 | 42 | Như EXP2 + CLAHE khi train | Có resume |

Bảng [[t3_2]] cho thấy cả bốn cấu hình đều khởi tạo YOLOv8s từ đầu và dùng `fliplr=0.5`. EXP01 Scratch và EXP3 dùng seed 42, còn Baseline và EXP2 dùng seed 0. Khác biệt về seed giới hạn việc quy hiệu năng cho riêng từng phép xử lý ảnh.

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

**Cách làm.** EXP3 sinh 1 627 ảnh bằng cùng mã Copy-Paste và seed sinh ảnh của EXP2. CLAHE được áp dụng trong pipeline huấn luyện. EXP3 và EXP01 Scratch cùng dùng seed train 42 và `fliplr=0.5`.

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
| Thời gian train | EXP01 Scratch đủ 100 epoch qua hai phiên Colab. EXP2 khoảng 4.2 giờ và EXP3 khoảng 2.4 giờ. | Không train |
| Web | – | FastAPI, Uvicorn, Streamlit |

Mọi kết quả nặng (đặc trưng DINOv2, thống kê đánh giá từng ảnh, bootstrap, thí nghiệm lật biển) được lưu lại trong thư mục `resources/results`, nên chạy lại các notebook không cần tính lại từ đầu.

# Chương 4. Thực nghiệm và đánh giá

## 4.1. Quá trình train

Hình [[f4_1]] trình bày đường cong mAP50–95 và loss phân loại trên validation theo epoch. EXP01 Scratch đạt mAP50–95 cao nhất 0.75901 ở epoch 61 và hoàn tất 100 epoch.

![[[f4_1]] mAP50-95 và loss phân loại trên valid theo epoch (từ `results.csv`).](figures/04_training_curves.png){width=16cm}

## 4.2. Chọn biến thể theo valid

Nhóm so sánh ảnh gốc và ảnh có CLAHE tại thời điểm suy luận, dùng `best.pt` của mỗi run. Với EXP01 Scratch, validation mAP50–95 đạt 0.7590 trên ảnh gốc và 0.7584 trên ảnh CLAHE. Nhóm chọn ảnh gốc cho EXP01 Scratch và EXP3 theo Bảng [[t4_1]].

Table: [[t4_1]] mAP50-95 trên valid của các biến thể (tiêu chí chọn).

| Run | Ảnh gốc | Ảnh CLAHE |
|---|---:|---:|
| Baseline | 0.7584 | – |
| EXP01 Scratch `best.pt` | **0.7590** | 0.7584 |
| EXP2 | 0.7675 | – |
| EXP3 | **0.7574** | 0.7524 |

## 4.3. Kết quả chính

Table: [[t4_2]] Kết quả của bốn model sau khi chọn biến thể (valid 1 931 ảnh, test 961 ảnh).

| Model | Valid mAP50 | Valid mAP50-95 | Test mAP50 | Test mAP50-95 |
|---|---:|---:|---:|---:|
| Baseline | 0.8799 | 0.7584 | 0.8926 | 0.7556 |
| EXP01 Scratch – CLAHE | 0.8831 | 0.7590 | 0.8926 | 0.7533 |
| EXP2 – Copy-Paste | 0.8774 | **0.7675** | 0.8893 | 0.7670 |
| EXP3 – Kết hợp | 0.8684 | 0.7574 | 0.8866 | **0.7694** |

Chênh lệch giữa các model chỉ khoảng 0.01–0.02 mAP50-95. Để biết chênh lệch nào có ý nghĩa, nhóm dùng bootstrap theo frame (Bảng [[t4_3]] và Hình [[f4_2]]).

Table: [[t4_3]] Hiệu số mAP50-95 so với Baseline và so với EXP2, khoảng tin cậy 95% bootstrap theo frame.

| So sánh | Valid Δ [CI 95%] | Test Δ [CI 95%] |
|---|---|---|
| EXP01 Scratch − Baseline | +0.003 [−0.014, +0.022] | −0.002 [−0.022, +0.022] |
| EXP2 − Baseline | +0.014 [−0.004, +0.031] | +0.011 [−0.006, +0.029] |
| EXP3 − Baseline | +0.005 [−0.014, +0.026] | +0.012 [−0.007, +0.033] |
| EXP01 Scratch − EXP2 | −0.011 [−0.029, +0.008] | −0.012 [−0.029, +0.007] |
| EXP3 − EXP2 | −0.009 [−0.027, +0.010] | +0.001 [−0.013, +0.015] |

![[[f4_2]] Phân bố bootstrap của hiệu số mAP50-95 so với Baseline.](figures/04_bootstrap_delta.png){width=16cm}

**Nhận xét.**

1. Khoảng tin cậy của hiệu số EXP01 Scratch so với Baseline chứa 0 trên cả validation và test.
2. EXP01 Scratch và Baseline dùng seed khác nhau. Kết quả hiện có mô tả hiệu năng của từng cấu hình.
3. Hiệu số EXP01 Scratch − EXP2 có khoảng tin cậy −0.011 [−0.029, +0.008] trên validation và −0.012 [−0.029, +0.007] trên test.
4. EXP2 có điểm validation cao nhất. EXP3 có điểm test cao nhất trong các cấu hình này.

## 4.4. Kết quả trên tập con ít bị leakage

Do còn leakage theo video (mục 3.2), nhóm tính lại mAP50-95 trên hai tập con: **dedup** (mỗi frame gốc chỉ giữ một ảnh) và **low-sim** (chỉ giữ ảnh có cosine lớn nhất tới train < 0.90).

Table: [[t4_4]] mAP50-95 trên toàn bộ split và trên các tập con.

| Model | Valid full | Valid dedup | Valid low-sim | Test full | Test dedup | Test low-sim |
|---|---:|---:|---:|---:|---:|---:|
| Baseline | 0.7584 | 0.7605 | 0.7424 | 0.7556 | 0.7743 | 0.7797 |
| EXP01 Scratch | 0.7590 | 0.7595 | 0.7300 | 0.7533 | 0.7660 | 0.7757 |
| EXP2 | 0.7675 | 0.7676 | **0.7694** | 0.7670 | 0.7859 | 0.7854 |
| EXP3 | 0.7574 | 0.7633 | 0.7448 | 0.7694 | 0.7821 | 0.7828 |

EXP2 cao nhất trên validation low-sim (0.7694). EXP01 Scratch đạt 0.7300 trên validation low-sim và 0.7757 trên test low-sim.

## 4.5. Hiệu năng trên lớp hiếm

AP của lớp hiếm trên valid thường chỉ dựa vào 1–3 frame thật (mỗi frame lặp 5 lần), nên dao động rất mạnh. Nhóm chỉ so sánh nhóm lớp có ít nhất 3 frame trong valid (Bảng [[t4_5]]).

Table: [[t4_5]] Macro mAP50-95 trên valid theo nhóm lớp.

| Nhóm lớp | Số lớp | Baseline | EXP1 | EXP2 | EXP3 |
|---|---:|---:|---:|---:|---:|
| Lớp hiếm, ≥ 3 frame valid | 15 | 0.715 | 0.704 | 0.712 | 0.726 |
| Lớp phổ biến, ≥ 3 frame valid | 24 | 0.818 | 0.813 | 0.831 | 0.823 |
| Lớp hiếm, 1–2 frame valid (không tin cậy) | 15 | 0.706 | 0.727 | 0.722 | 0.684 |

Trên 15 lớp hiếm có ít nhất ba frame validation, điểm macro nằm gần nhau. Mỗi lớp vẫn có ít frame độc lập, nên kết quả chưa xác lập được lợi ích của Copy-Paste riêng trên lớp hiếm.

Bảng [[t4_rare]] liệt kê AP50-95 trên valid của từng lớp hiếm, sắp theo số frame thật trong valid. Hai lớp P-245a và W-235 không có trong valid nên không có số liệu.

Table: [[t4_rare]] AP50-95 trên valid của 32 lớp hiếm (instance trong train trước Copy-Paste, số frame thật trong valid).

| Lớp | Train | Frame valid | Baseline | EXP1 | EXP2 | EXP3 |
|---|---:|---:|---:|---:|---:|---:|
| P-245a | 5 | 0 | – | – | – | – |
| W-235 | 5 | 0 | – | – | – | – |
| P-124c | 15 | 1 | 0.946 | 0.952 | 0.903 | 0.917 |
| P-124b | 20 | 1 | 0.705 | 0.700 | 0.755 | 0.752 |
| W-205b | 10 | 1 | 0.017 | 0.294 | 0.058 | 0.248 |
| W-219 | 5 | 1 | 0.000 | 0.000 | 0.000 | 0.000 |
| R-425 | 20 | 1 | 0.976 | 0.758 | 0.604 | 0.302 |
| P-128 | 5 | 1 | 1.000 | 0.980 | 1.000 | 1.000 |
| R-301d | 40 | 2 | 0.880 | 0.927 | 0.923 | 0.915 |
| R-301e | 35 | 2 | 0.688 | 0.786 | 0.736 | 0.547 |
| P-137 | 45 | 2 | 0.990 | 0.934 | 0.980 | 0.952 |
| W-203c | 45 | 2 | 0.702 | 0.837 | 0.899 | 0.954 |
| P-123a | 25 | 2 | 0.514 | 0.575 | 0.742 | 0.480 |
| P-103b | 30 | 2 | 0.450 | 0.388 | 0.402 | 0.441 |
| P-112 | 35 | 2 | 0.846 | 0.890 | 0.915 | 0.838 |
| P-115 | 40 | 2 | 0.931 | 0.949 | 0.958 | 0.954 |
| W-209 | 40 | 2 | 0.950 | 0.938 | 0.957 | 0.964 |
| W-227 | 45 | 3 | 0.664 | 0.688 | 0.798 | 0.614 |
| P-107a | 50 | 3 | 0.623 | 0.616 | 0.597 | 0.614 |
| R-301c | 60 | 3 | 0.870 | 0.845 | 0.650 | 0.843 |
| DP-135 | 45 | 3 | 0.925 | 0.909 | 0.927 | 0.912 |
| W-233 | 50 | 3 | 0.702 | 0.652 | 0.739 | 0.803 |
| W-202b | 50 | 3 | 0.759 | 0.813 | 0.837 | 0.845 |
| W-203b | 60 | 3 | 0.839 | 0.859 | 0.823 | 0.804 |
| W-208 | 50 | 3 | 0.561 | 0.615 | 0.589 | 0.591 |
| R-302b | 65 | 4 | 0.726 | 0.723 | 0.729 | 0.712 |
| W-210 | 75 | 4 | 0.672 | 0.638 | 0.700 | 0.755 |
| W-202a | 75 | 4 | 0.565 | 0.575 | 0.568 | 0.599 |
| P-104 | 84 | 5 | 0.886 | 0.870 | 0.866 | 0.916 |
| R-303 | 90 | 5 | 0.717 | 0.722 | 0.729 | 0.766 |
| R-409 | 89 | 5 | 0.675 | 0.506 | 0.570 | 0.576 |
| W-205d | 85 | 5 | 0.537 | 0.529 | 0.561 | 0.533 |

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
| EXP01 Scratch | 0.5 | 0.2% | 99.2% | 99.3% |
| EXP2 | 0.5 | 0.2% | 99.4% | 99.3% |
| EXP3 | 0.5 | 0.2% | 99.4% | 99.8% |

Trong phép thử lật riêng vùng biển, nhóm đối chiếu tỷ lệ đổi sang lớp đối xứng với tỷ lệ giữ nhãn cũ và kết quả đối chứng. Đây là phép thử độ nhạy đối với hướng trong bối cảnh giữ nguyên.

Để đối chiếu, Bảng [[t4_mirror]] là kết quả trên ảnh valid gốc, không lật. Với mỗi ground-truth thuộc các lớp trong cặp đối xứng, nhóm lấy dự đoán có IoU lớn nhất (từ 0.5 trở lên, ở ngưỡng `conf = 0.25`) và xếp vào bốn trường hợp: đúng lớp, nhầm sang lớp đối xứng, nhầm sang lớp khác, hoặc bỏ sót.

Table: [[t4_mirror]] Kết quả trên 675 biển thuộc cặp đối xứng trong valid (ảnh gốc).

| Model | Đúng | Nhầm lớp đối xứng | Nhầm lớp khác | Bỏ sót | % đúng | % nhầm đối xứng |
|---|---:|---:|---:|---:|---:|---:|
| Baseline | 622 | 10 | 10 | 33 | 92.15 | 1.48 |
| EXP01 Scratch | 622 | 7 | 14 | 32 | 92.15 | 1.04 |
| EXP2 | 621 | 7 | 10 | 37 | 92.00 | 1.04 |
| EXP3 | 621 | 5 | 12 | 37 | 92.00 | 0.74 |

### 4.6.1. EXP02 theo giả thuyết và kết quả thực nghiệm

Lật ngang có thể biến hình một biển phụ thuộc hướng thành hình của lớp đối xứng trong khi nhãn vẫn giữ nguyên. Nhóm giả thuyết rằng tắt lật ngang sẽ giảm nhầm trái/phải. EXP02 Final dùng fliplr=0 và giữ YOLOv8s khởi tạo từ đầu, seed 0, bộ dữ liệu Copy-Paste, ảnh 640, batch 16 và 100 epoch như EXP02 cũ.

Table: [[t4_exp2_flip]] So sánh hai lần huấn luyện EXP02.

| Model | fliplr | Val mAP50–95 | Test mAP50–95 | Nhầm đối xứng | Bỏ sót |
|---|---:|---:|---:|---:|---:|
| EXP02 cũ | 0.5 | 0.7675 | 0.767 | 7/675 (1.04%) | 37 |
| EXP02 Final | 0.0 | 0.7582 | 0.7636 | 13/675 (1.93%) | 50 |

Bảng dùng số chấm lại best.pt của cả hai bản theo cùng quy trình trên ảnh gốc (Ultralytics 8.4.225, RTX 3050, imgsz=640, batch=8, confidence=0.001 và IoU NMS=0.70). Với EXP02 Final, 0.7587 là mAP50–95 validation cao nhất trong log huấn luyện ở epoch 97 và 98, còn 0.7640 là kết quả test trên Colab T4. Kết quả đánh giá thống nhất của best.pt epoch 98 là 0.7582 trên validation và 0.7636 trên test.

Phép đo nhầm đối xứng dùng confidence 25% và IoU ghép tối thiểu 0.50. Cả 7 ca nhầm của EXP02 cũ đều lặp lại ở bản Final. Sáu ca tăng thêm thuộc cặp W-201a/W-201b và W-202a/W-202b. Cả hai bản có 0 ca nhầm trên 70 biển P-123a/P-123b. Kết quả trên tập validation này chưa ủng hộ giả thuyết ban đầu. Cần lặp qua nhiều seed để đánh giá độ ổn định của hiệu ứng.

Hai lượt Màn hình Live cùng clip khoảng 30 giây, bật Tracking và đặt confidence 65%, đều hiện đủ 6 loại với cả hai model. EXP02 cũ giữ nhãn P-130 liên tục 3.30–3.37 giây, còn EXP02 Final giữ khoảng 0.47 giây. Nhóm chọn EXP02 cũ cho clip demo.


## 4.7. Tốc độ suy luận

Các cấu hình dùng cùng kiến trúc YOLOv8s. Thời gian xử lý phụ thuộc thiết bị, kích thước batch và kiểu đầu vào. Backend trả riêng thời gian tiền xử lý và suy luận để thuận tiện theo dõi trong demo.

## 4.8. Chọn model triển khai

Nhóm chọn **EXP2** làm model mặc định của hệ thống. Lý do:

- EXP2 dẫn đầu mAP50–95 trên validation đầy đủ (0.7675).
- EXP2 không cần bước CLAHE khi suy luận, nên pipeline đơn giản hơn và bớt một bước xử lý mỗi khung hình. Điều này có ích cho chế độ video và nhận diện trực tiếp trên màn hình.
- EXP2 giữ điểm tốt nhất trên tập valid low-sim (Bảng [[t4_4]]).

Ứng dụng cho phép chọn năm model, gồm EXP02 cũ và EXP02 Final. Bản EXP2 cũ là model mặc định của demo Màn hình Live.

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

`/predict` nhận `model` (mặc định `exp2`), `clahe` (mặc định tắt), `conf` (mặc định 0.25) và `iou` (mặc định 0.7). API trả về mã lớp, tên tiếng Việt, độ tin cậy, tọa độ hộp và thời gian xử lý.

$$
\mathrm{FPS} = \frac{1000}{t_{clahe} + t_{model}} \quad (t \text{ tính bằng ms})
$$

Ảnh hoặc video không đọc được, hay tên model không tồn tại, trả mã lỗi HTTP 400 kèm thông báo.

Endpoint `PUT /class-names-vi` kiểm tra đủ 56 mã lớp và tên không rỗng, sao lưu file cũ (giữ 10 bản gần nhất), rồi ghi file mới theo kiểu nguyên tử (ghi ra file tạm rồi đổi tên). Tên mới có hiệu lực ngay cho các request sau mà không cần khởi động lại server.

Table: [[t5_params]] Tham số của `/predict` và `/predict-video`.

| Tham số | Kiểu | Mặc định | Giới hạn | Ý nghĩa |
|---|---|---|---|---|
| `file` | file | – | bắt buộc | Ảnh JPG/PNG hoặc video |
| `model` | chuỗi | `exp2` | `baseline`, `exp1`, `exp2`, `exp2_fliplr0`, `exp3` | Model dùng để suy luận |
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
| 1 | `GET /health` | 200, có thông tin GPU và 5 model | 200, `cuda:0`, RTX 3050 Laptop, 5 model đã nạp |
| 2 | `GET /model-info` | 200 | 200 |
| 3 | `POST /predict` ảnh hợp lệ, `model=exp1` | 200, có danh sách đối tượng | 200 |
| 4 | `POST /predict` với `model=abc` | 400, báo model không hợp lệ | 400, liệt kê 5 model hợp lệ |
| 5 | `POST /predict` với file không phải ảnh | 400, báo không đọc được ảnh | 400, "Không đọc được ảnh. Hãy gửi file JPG hoặc PNG." |
| 6 | `POST /predict` không gửi file | Lỗi kiểm tra dữ liệu | 422, thiếu trường `file` |
| 7 | `POST /predict` với `conf=1.5` | Lỗi kiểm tra dữ liệu | 422, `conf` phải không lớn hơn 1 |
| 8 | `PUT /class-names-vi` thiếu mã lớp | 400, báo thiếu mã | 400, liệt kê các mã còn thiếu |
| 9 | `POST /predict-video` với file không phải video | 400 | 400, "Video không có frame nào đọc được." |

Ngoài ra, nhóm đã kiểm tra thủ công trên giao diện: tải ảnh và so sánh bốn model, xử lý video, lưu tên tiếng Việt mới rồi gọi lại `/predict` để xác nhận tên mới được dùng ngay, và chạy chế độ live trên ảnh tĩnh để kiểm tra box không còn nhấp nháy khi bật tracking.

## 5.6. Kết luận

Đồ án đã hoàn thành các mục tiêu đặt ra:

1. **Dữ liệu:** phát hiện cách chia gốc của dataset bị leakage nặng (1 517/2 280 frame có bản sao ở nhiều split). Sau khi chia lại bằng DINOv2 + HDBSCAN, con số này giảm còn 3/2 280. Nhóm cũng phát hiện lớp W-235 bị gán nhãn nhầm.
2. **Thực nghiệm.** EXP2 dẫn đầu validation, EXP3 dẫn đầu test. EXP01 Scratch đạt 0.7590 mAP50–95 trên validation và 0.7533 trên test. Kết quả theo lớp hiếm và các cặp đối xứng được trình bày ở Chương 4.
3. **Đánh giá:** quy trình đánh giá thống nhất, chọn model chỉ theo valid, có bootstrap theo frame và kiểm tra trên tập con ít leakage. Thí nghiệm lật vùng biển cho thấy các model train với `fliplr = 0.5` không phân biệt được cặp biển trái/phải bằng hướng mũi tên.
4. **Hệ thống:** REST API và giao diện Streamlit hoạt động, hỗ trợ ảnh, video và nhận diện trực tiếp trên màn hình; model mặc định là EXP2.

**Hạn chế.**

- Leakage theo video vẫn còn một phần, nên mAP trên valid/test có thể cao hơn hiệu năng trên dữ liệu hoàn toàn mới.
- Các thí nghiệm khác nhau ở nhiều yếu tố cùng lúc và mỗi thí nghiệm chỉ chạy một lần.
- Model không đáng tin khi phân biệt các cặp biển trái/phải.
- Một số lớp chỉ có 1–2 frame thật, không đánh giá được; lớp W-235 bị gán nhãn sai.

## 5.7. Hướng phát triển

1. Chia lại dữ liệu theo **video và chuỗi ảnh** thay vì theo cụm đặc trưng, rồi train lại, để loại phần leakage còn lại.
2. Đánh giá phép lật ngang kèm đổi nhãn sang lớp đối xứng và lặp lại thực nghiệm EXP2 với nhiều seed.
3. Dùng cùng cấu hình khởi tạo, cùng seed và thiết kế đối chứng riêng cho CLAHE và Copy-Paste.
4. Thu thập thêm ảnh thật cho các lớp hiếm và sửa nhãn W-235; cải thiện Copy-Paste bằng cách đếm nguồn theo frame và đặt biển vào vị trí hợp lý (lề đường, cột biển).
5. Hiệu chỉnh độ tin cậy (calibration) để con số hiển thị gần với xác suất đúng thực tế.
6. Đóng gói backend thành container và hỗ trợ xử lý theo lô (batch) để phục vụ nhiều người dùng cùng lúc.

# Chương 6. Diễn giải và kiểm chứng kết quả

Chương này đối chiếu các kết luận ở Chương 4 theo ba đơn vị quan sát: ảnh, frame gốc và loại biển. Mục tiêu là giải thích vì sao một kết quả tốt ở một thước đo có thể đi kèm với kết quả thấp hơn ở thước đo khác, và xác định bằng chứng nào phù hợp để chọn model cho clip trình diễn. Các bảng chi tiết có thể tra ở phụ lục.

## 6.1. Chọn nguồn số liệu cho từng câu hỏi

Bảng 6.1. Ba nhóm kết quả và thiết lập dùng để đọc chúng

| Câu hỏi | Dữ liệu và thiết lập | Đơn vị dùng để kết luận |
| --- | --- | --- |
| Model hội tụ ra sao? | Log results.csv khi train trên Colab, ghi validation theo epoch. | mAP50–95 từng epoch và mốc checkpoint. |
| Hai checkpoint khác nhau thế nào? | Ultralytics 8.4.225 trên RTX 3050, ảnh gốc, imgsz 640, batch 8, conf 0,001, IoU NMS 0,70. | mAP50 và mAP50–95 trên validation/test. |
| Hai model có nhầm biển đối xứng? | Ảnh validation gốc, conf 0,25, chọn hộp dự đoán có IoU lớn nhất và IoU tối thiểu 0,50. | Ca nhầm trên 675 biển thuộc 8 cặp. |
| Nhãn có đủ rõ để demo? | Hai lượt Màn hình Live cùng clip, Tracking, conf 65%, CLAHE tắt. | Số loại hiện và đoạn hiển thị liên tục. |

EXP02 Final có mAP50–95 validation 0,75870 ở đỉnh của log Colab và điểm test 0,76400 khi chấm trên T4. Khi dùng checkpoint đó trong quy trình chấm lại của đồ án, hai điểm tương ứng là 0,7582 và 0,7636. Các điểm chuẩn hóa được dùng trong cùng bảng với EXP02 cũ. Đường cong huấn luyện vẫn dùng số ghi trong log tại thời điểm train.

Ngưỡng 0,70 trong cột mAP là ngưỡng dùng khi loại các hộp chồng lấn bằng NMS. Ngưỡng 0,50 trong phép đo đối xứng là điều kiện ghép một dự đoán với hộp nhãn. Việc ghi rõ tên hai ngưỡng giúp tránh nhầm cấu hình đánh giá với ngưỡng tìm hộp khi minh họa trên màn hình.

*Nguồn dữ liệu.* Notebook 04_Evaluation, hai notebook Phan_tich trong Project_3_Model và hồ sơ Colab EXP02 Final.

## 6.2. Bốn cấu hình chính và một checkpoint đối chứng

Bảng 6.2. Năm checkpoint theo hai chỉ số mAP trên cả hai tập

| Model | Val mAP50 | Val mAP50–95 | Test mAP50 | Test mAP50–95 |
| --- | --- | --- | --- | --- |
| Baseline | 0,8799 | 0,7584 | 0,8926 | 0,7556 |
| EXP01 Scratch | 0,8831 | 0,7590 | 0,8926 | 0,7533 |
| EXP02 0.5 | 0,8774 | 0,7675 | 0,8893 | 0,7670 |
| EXP02 0.0 | 0,8686 | 0,7582 | 0,9011 | 0,7636 |
| EXP03 | 0,8684 | 0,7574 | 0,8866 | 0,7694 |

Theo mAP50–95 trên validation, EXP02 0,5 đạt 0,7675 và là cấu hình đứng đầu trong nhóm đo. EXP03 đạt 0,7694 trên test. So với EXP02 0,5, điểm test của EXP03 tăng xấp xỉ 0,24 điểm phần trăm. Thứ hạng validation và test trả lời hai câu hỏi riêng. Thiết lập trình diễn được quyết định từ validation và phép thử có tiêu chí theo dõi nhãn.

EXP01 Scratch đạt 0,7590 trên validation và 0,7533 trên test theo mAP50–95. So với Baseline, chênh lệch trên validation chỉ khoảng +0,06 điểm phần trăm và trên test khoảng −0,24 điểm. Ước lượng bootstrap theo frame ở Chương 4 cũng có khoảng tin cậy chứa 0. Trong số liệu hiện có, CLAHE tạo được thay đổi quan sát được trên ảnh minh họa nhưng chưa xác lập được cải thiện mAP ổn định so với Baseline.

Trên validation, EXP01 Scratch dùng ảnh gốc đạt 0,7590 mAP50–95, còn ảnh áp CLAHE khi suy luận đạt 0,7584. Mức chênh khoảng 0,06 điểm phần trăm này phù hợp với việc chọn ảnh gốc theo quy tắc đã đặt. CLAHE lúc train và CLAHE lúc suy luận là hai bước khác nhau trong pipeline. Lựa chọn ảnh lúc suy luận được thực hiện riêng theo validation.

## 6.3. Độ bền của thứ hạng trên các tập con

Bảng 6.3. Cùng năm checkpoint trên validation và test ít tương đồng

| Model | Val dedup | Val low-sim | Test dedup | Test low-sim |
| --- | --- | --- | --- | --- |
| Baseline | 0,7605 | 0,7424 | 0,7743 | 0,7797 |
| EXP01 Scratch | 0,7595 | 0,7300 | 0,7660 | 0,7757 |
| EXP02 0.5 | 0,7676 | 0,7694 | 0,7859 | 0,7854 |
| EXP02 0.0 | 0,7653 | 0,7478 | 0,7730 | 0,7690 |
| EXP03 | 0,7633 | 0,7448 | 0,7821 | 0,7828 |

Tập con validation dedup giữ 438 ảnh từ 1.931 ảnh ban đầu. Tập validation low-sim giữ 792 ảnh có cosine lớn nhất tới train dưới 0,90. Hai nhánh có thể chứa cùng một số ảnh và có phân bố lớp khác nhau. Chênh lệch giữa cột full và low-sim cần được hiểu cùng với thay đổi về tập ảnh.

EXP02 0,5 đạt 0,7694 ở validation low-sim, hơn EXP02 0,0 khoảng 2,16 điểm phần trăm trên tập con này. Trên test dedup, hai bản lần lượt đạt 0,7859 và 0,7730. Những kết quả này bổ sung cho bảng full vì chúng cho biết hướng chênh lệch quan sát được sau khi thay đổi cách lấy mẫu.

Trong dữ liệu gốc, nhiều ảnh Roboflow được tạo từ cùng một frame. Khi một nhóm ảnh cùng được đánh giá, một tình huống khó có thể ảnh hưởng tới nhiều hộp nhãn. Phụ lục A ghi số frame, số hộp và tỷ lệ theo tập để đọc đúng độ rộng của bằng chứng.

## 6.4. Ý nghĩa của mức tăng mAP50 test ở EXP02 0,0

![Hình 6.1. Chênh lệch EXP02 0,0 so với EXP02 0,5 trên cùng tập, tính bằng điểm phần trăm.](figures/appendix_deltas.png){width=15.4cm}

Bản 0,0 tăng xấp xỉ 1,18 điểm phần trăm mAP50 trên test và giảm xấp xỉ 0,35 điểm phần trăm mAP50–95. Cặp kết quả cho thấy thứ hạng thay đổi khi tiêu chí IoU được siết qua nhiều ngưỡng. Từ hai giá trị gộp này chưa thể quy chênh lệch cho một nguyên nhân cụ thể như kích thước biển, hộp định vị hay lỗi phân loại.

Cần đọc thêm chỉ số theo lớp để tìm các tình huống phù hợp với lời giải thích. Ví dụ, số frame hỗ trợ quyết định mức tin cậy của một AP theo lớp. Phụ lục D giữ cả mAP50 và AP50–95 theo lớp kèm số hộp và frame ở đúng tập. Giá trị thiếu được ghi bằng dấu gạch dài, còn AP bằng 0 được hiển thị là 0,0000.

## 6.5. Lật ngang và nhầm lớp đối xứng

Khi một ảnh biển cấm rẽ trái được lật ngang mà mã lớp giữ nguyên, hình của biển có thể giống lớp cấm rẽ phải. Vì vậy tắt lật ngang loại bỏ một nguồn nhãn mâu thuẫn đối với các lớp phụ thuộc hướng. Phép đo thực tế được thực hiện trên ảnh validation gốc, với hai checkpoint đã huấn luyện độc lập.

EXP02 0,5 có 7 ca nhầm sang lớp đối xứng, còn EXP02 0,0 có 13 ca. Bảy trường hợp nhầm của bản 0,5 đều lặp lại ở bản 0,0. Trong sáu ca tăng thêm, bốn ca ban đầu được nhận đúng và hai ca ban đầu bị bỏ sót. Hộp của cặp P-123a/P-123b có 70 mẫu và không có ca nhầm đối xứng trong cả hai bản.

Chi tiết theo mã frame cho thấy sáu ca tăng thêm gồm ba ảnh biến thể của IMG_4052-MOV_out0030 và ba ảnh biến thể của IMG_4197-MOV_out0006. Đây là hai frame gốc. Do dữ liệu theo frame phụ thuộc lẫn nhau, mức tăng từ 1,04% lên 1,93% nên được diễn giải là kết quả quan sát của cặp lần chạy này. Phụ lục E trình bày bảng chuyển đổi theo từng loại kết quả và các cặp biển.

## 6.6. Chuyển từ kết quả validation sang quyết định demo

Một nhãn xuất hiện ít nhất một lần và một nhãn nằm yên đủ lâu để đọc là hai tiêu chí khác nhau. Trong hai lượt Màn hình Live của clip Trần Duy Hưng, hai bản đều hiển thị đủ sáu loại khi dùng Tracking và confidence 65%. EXP02 0,5 giữ nhãn P-130 liên tục 3,30–3,37 giây, còn EXP02 0,0 giữ khoảng 0,47 giây.

Nhóm chọn EXP02 0,5 cho clip này để người xem kịp đọc nhãn ở đoạn cuối. Điểm 6/6 là số loại mục tiêu hiển thị trên clip đã chọn, với đúng cấu hình và vùng chụp đã thử. Để đo đầy đủ độ chính xác của Live cần một bộ video có nhãn theo frame và quy tắc tính lỗi khi mất ID hoặc đổi nhãn.

Số mAP được báo cáo riêng với các phép thử Live. Khi trình bày, thứ tự phù hợp là giới thiệu model mặc định, phát clip giữ nguyên thông số, sau đó dùng bảng EXP02 để giải thích vì sao bản tắt lật ngang được giữ lại làm đối chứng.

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

# Phụ lục A. Dữ liệu, số frame và mức hỗ trợ của từng lớp

Phụ lục này lưu các mẫu số dùng để kiểm chứng bảng đánh giá. Số ảnh tính theo tên file; số frame gốc lấy từ tiền tố trước hậu tố Roboflow; số hộp được đếm từ từng dòng nhãn YOLO. Một lớp có thể xuất hiện nhiều lần trong một ảnh. Vì vậy số hộp lớp đó có thể vượt số ảnh chứa lớp đó.

## A.1. Quy mô từng tập sau cluster split

Bảng A.1. Ảnh, frame, video có mã và số hộp theo tập

| Tập | Ảnh | Frame gốc | Video có mã | Hộp nhãn | Ảnh rỗng | Hộp/ảnh |
| --- | --- | --- | --- | --- | --- | --- |
| train | 6.743 | 1.612 | 213 | 12.883 | 347 | 1,91 |
| valid | 1.931 | 438 | 150 | 3.724 | 66 | 1,93 |
| test | 961 | 233 | 110 | 1.879 | 57 | 1,96 |

![Hình A.1. So sánh số ảnh với số frame gốc sau khi chia lại.](figures/appendix_split.png){width=15.4cm}

Các dòng video ở Bảng A.1 chỉ đếm nguồn có dạng tên video nhận diện được. Trong toàn bộ dữ liệu có 216 video có mã và 181 frame tên image_xxx được tính riêng. Cách đếm này giải thích vì sao tổng 397 nguồn trong mô tả dataset có thể đi cùng số 216 video dùng để tính leakage theo video.

## A.2. Ma trận chuyển từ split cũ sang split mới

Bảng A.2. Số ảnh theo vị trí trước và sau khi chia lại

| Split cũ | Train mới | Validation mới | Test mới | Tổng |
| --- | --- | --- | --- | --- |
| train | 4.709 | 1.379 | 662 | 6.750 |
| valid | 1.372 | 358 | 192 | 1.922 |
| test | 662 | 194 | 107 | 963 |

Bảng A.3. Nhóm xuất hiện ở nhiều hơn một split

| Đơn vị | Cách chia | Số nhóm | Nhóm vắt tập | Tỷ lệ (%) |
| --- | --- | --- | --- | --- |
| Frame gốc | Cũ | 2.280 | 1.517 | 66,54 |
| Frame gốc | Mới | 2.280 | 3 | 0,13 |
| Video có mã | Cũ | 216 | 209 | 96,76 |
| Video có mã | Mới | 216 | 169 | 78,24 |

Cluster split giữ 4.709 ảnh train cũ trong train mới, đồng thời chuyển một phần ảnh giữa ba tập. Số frame gốc xuất hiện ở nhiều tập giảm 1.514 nhóm, từ 1.517 xuống 3. Việc gom biến thể của cùng frame hiệu quả hơn việc tách trọn vẹn các đoạn cùng video. Trong 216 video có mã, 169 video vẫn có mặt ở nhiều tập sau khi chia lại.

## A.3. Ngưỡng cosine và thành phần các tập con

Bảng A.4. Phân vị cosine lớn nhất tới train và số ảnh qua hai ngưỡng

| Tập | N ảnh | Min | Q1 | Trung vị | Q3 | < 0,90 | ≥ 0,95 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| valid | 1.931 | 0,456 | 0,854 | 0,914 | 0,948 | 792 | 446 |
| test | 961 | 0,476 | 0,832 | 0,897 | 0,946 | 506 | 216 |

![Hình A.2. Phân bố cosine lớn nhất tới train theo tỷ lệ trong mỗi tập.](figures/appendix_similarity.png){width=15.4cm}

792/1.931 ảnh validation và 506/961 ảnh test có cosine lớn nhất dưới 0,90, tương ứng khoảng 41,0% và 52,7%. Kết quả này cho biết thành phần của tập low-sim. Median xấp xỉ 0,914 ở validation và 0,897 ở test.

Ở phía có tương đồng cao, validation có 446 ảnh và test có 216 ảnh đạt cosine ít nhất 0,95. Các ngưỡng này phản ánh độ gần qua embedding DINOv2. Chúng hỗ trợ phân tích độ nhạy, còn việc độc lập theo video cần kiểm tra mã nguồn video và quy trình chia tập.

## A.4. Bao phủ của 56 lớp theo số frame

![Hình A.3. Số lớp theo từng khoảng số frame gốc trong validation và test.](figures/appendix_support.png){width=15.4cm}

Bảng A.5. Mức hỗ trợ nhóm mã P

| Mã lớp | Frame train | Frame valid | Frame test | Hộp train | Hộp valid | Hộp test |
| --- | --- | --- | --- | --- | --- | --- |
| P-102 | 114 | 32 | 16 | 588 | 160 | 85 |
| P-103a | 24 | 7 | 3 | 120 | 35 | 15 |
| P-103b | 6 | 2 | 1 | 30 | 10 | 5 |
| P-103c | 31 | 9 | 4 | 190 | 50 | 25 |
| P-104 | 17 | 5 | 2 | 84 | 24 | 10 |
| P-106a | 38 | 11 | 5 | 195 | 55 | 25 |
| P-106b | 38 | 11 | 5 | 265 | 90 | 35 |
| P-107a | 10 | 3 | 2 | 50 | 15 | 10 |
| P-112 | 7 | 2 | 1 | 35 | 10 | 5 |
| P-115 | 8 | 2 | 1 | 40 | 10 | 5 |
| P-117 | 52 | 15 | 7 | 330 | 100 | 45 |
| P-123a | 5 | 2 | 1 | 25 | 10 | 5 |
| P-123b | 42 | 12 | 6 | 220 | 60 | 35 |
| P-124a | 28 | 8 | 3 | 155 | 45 | 20 |
| P-124b | 4 | 1 | 1 | 20 | 5 | 5 |
| P-124c | 3 | 1 | 1 | 15 | 5 | 5 |
| P-127 | 286 | 82 | 41 | 2.755 | 825 | 414 |
| P-128 | 1 | 1 | 0 | 5 | 5 | 0 |
| P-130 | 308 | 89 | 45 | 1.849 | 526 | 255 |
| P-131a | 284 | 83 | 39 | 1.495 | 425 | 210 |
| P-137 | 9 | 2 | 1 | 45 | 10 | 5 |
| P-245a | 1 | 0 | 0 | 5 | 0 | 0 |

Bảng A.6. Mức hỗ trợ nhóm mã R

| Mã lớp | Frame train | Frame valid | Frame test | Hộp train | Hộp valid | Hộp test |
| --- | --- | --- | --- | --- | --- | --- |
| R-301c | 12 | 3 | 2 | 60 | 15 | 10 |
| R-301d | 8 | 2 | 2 | 40 | 10 | 10 |
| R-301e | 7 | 2 | 1 | 35 | 10 | 5 |
| R-302a | 106 | 30 | 16 | 528 | 150 | 80 |
| R-302b | 13 | 4 | 2 | 65 | 20 | 10 |
| R-303 | 17 | 5 | 2 | 90 | 30 | 10 |
| R-407a | 26 | 8 | 3 | 130 | 40 | 15 |
| R-409 | 18 | 5 | 3 | 89 | 24 | 15 |
| R-425 | 4 | 1 | 1 | 20 | 5 | 5 |
| R-434 | 40 | 12 | 5 | 200 | 60 | 30 |

Bảng A.7. Mức hỗ trợ nhóm mã W

| Mã lớp | Frame train | Frame valid | Frame test | Hộp train | Hộp valid | Hộp test |
| --- | --- | --- | --- | --- | --- | --- |
| W-201a | 40 | 11 | 6 | 210 | 65 | 30 |
| W-201b | 36 | 10 | 5 | 190 | 50 | 25 |
| W-202a | 15 | 4 | 2 | 75 | 20 | 10 |
| W-202b | 10 | 3 | 2 | 50 | 15 | 10 |
| W-203b | 12 | 3 | 2 | 60 | 15 | 10 |
| W-203c | 9 | 2 | 2 | 45 | 10 | 10 |
| W-205a | 22 | 6 | 3 | 110 | 30 | 15 |
| W-205b | 2 | 1 | 1 | 10 | 5 | 5 |
| W-205d | 17 | 5 | 2 | 85 | 25 | 10 |
| W-207a | 23 | 7 | 3 | 115 | 35 | 15 |
| W-207b | 100 | 28 | 15 | 510 | 145 | 75 |
| W-207c | 25 | 7 | 4 | 125 | 35 | 20 |
| W-208 | 10 | 3 | 2 | 50 | 15 | 10 |
| W-209 | 8 | 2 | 2 | 40 | 10 | 10 |
| W-210 | 14 | 4 | 2 | 75 | 20 | 15 |
| W-219 | 1 | 1 | 0 | 5 | 5 | 0 |
| W-224 | 107 | 31 | 15 | 535 | 155 | 75 |
| W-225 | 30 | 8 | 4 | 150 | 40 | 20 |
| W-227 | 9 | 3 | 1 | 45 | 15 | 5 |
| W-233 | 10 | 3 | 2 | 50 | 15 | 10 |
| W-235 | 1 | 0 | 0 | 5 | 0 | 0 |
| W-245a | 70 | 19 | 11 | 355 | 95 | 60 |

Bảng A.8. Mức hỗ trợ nhóm mã DP và S

| Mã lớp | Frame train | Frame valid | Frame test | Hộp train | Hộp valid | Hộp test |
| --- | --- | --- | --- | --- | --- | --- |
| DP-135 | 9 | 3 | 1 | 45 | 15 | 5 |
| S-509a | 34 | 10 | 5 | 170 | 50 | 25 |

Số frame được tính riêng theo lớp. Một frame có thể đóng góp cho nhiều lớp, vì vậy cộng cột frame của các lớp sẽ đếm lặp khi có nhiều biển trong một frame. Những lớp test không có hộp được giữ trong bảng để người đọc biết giới hạn bao phủ.

*Nguồn dữ liệu.* resources/results/dinov2/splits.csv, class_unique_frames.csv, valtest_max_train_similarity.csv và các file labels của Original_TrafficSign_ClusterSplit.

# Phụ lục B. Kiểm tra dữ liệu tăng cường Copy-Paste

Nhật ký Copy-Paste ghi mỗi ảnh sinh cùng ảnh nguồn, ảnh nền, lớp và tọa độ hộp dán. Các cột ảnh nguồn và frame nguồn cho phép đọc độ đa dạng của phép tăng cường. Một frame có thể tạo nhiều ảnh nguồn sau khi qua Roboflow. Chênh lệch giữa hai cột cho biết số ảnh tăng thêm có đang tập trung ở một số frame hay không.

## B.1. Tăng mẫu theo lớp và số frame nguồn

Bảng B.1. Số hộp trước/sau và độ đa dạng của nguồn dán

| Lớp | Trước | Sau | Ảnh sinh | Ảnh nguồn | Frame nguồn | Frame nền |
| --- | --- | --- | --- | --- | --- | --- |
| DP-135 | 45 | 100 | 55 | 34 | 9 | 31 |
| P-103b | 30 | 100 | 70 | 28 | 6 | 39 |
| P-104 | 84 | 100 | 16 | 13 | 9 | 13 |
| P-107a | 50 | 100 | 50 | 32 | 10 | 27 |
| P-112 | 35 | 100 | 65 | 27 | 7 | 35 |
| P-115 | 40 | 100 | 60 | 28 | 8 | 33 |
| P-123a | 25 | 100 | 75 | 24 | 5 | 40 |
| P-124b | 20 | 100 | 80 | 20 | 4 | 37 |
| P-124c | 15 | 100 | 85 | 14 | 3 | 35 |
| P-128 | 5 | 55 | 50 | 5 | 1 | 23 |
| P-137 | 45 | 100 | 55 | 32 | 9 | 34 |
| P-245a | 5 | 55 | 50 | 5 | 1 | 26 |
| R-301c | 60 | 100 | 40 | 30 | 11 | 28 |
| R-301d | 40 | 100 | 60 | 32 | 8 | 32 |
| R-301e | 35 | 100 | 65 | 29 | 7 | 34 |
| R-302b | 65 | 100 | 35 | 28 | 11 | 24 |
| R-303 | 90 | 100 | 10 | 9 | 7 | 10 |
| R-409 | 89 | 100 | 11 | 10 | 8 | 10 |
| R-425 | 20 | 100 | 80 | 20 | 4 | 40 |
| W-202a | 75 | 100 | 25 | 23 | 13 | 20 |
| W-202b | 50 | 100 | 50 | 33 | 10 | 26 |
| W-203b | 60 | 100 | 40 | 30 | 12 | 26 |
| W-203c | 45 | 100 | 55 | 34 | 9 | 31 |
| W-205b | 10 | 100 | 90 | 10 | 2 | 42 |
| W-205d | 85 | 100 | 15 | 15 | 10 | 14 |
| W-208 | 50 | 100 | 50 | 31 | 9 | 30 |
| W-209 | 40 | 100 | 60 | 30 | 8 | 39 |
| W-210 | 75 | 100 | 25 | 19 | 12 | 16 |
| W-219 | 5 | 55 | 50 | 5 | 1 | 30 |
| W-227 | 45 | 100 | 55 | 33 | 9 | 33 |
| W-233 | 50 | 100 | 50 | 34 | 10 | 27 |
| W-235 | 5 | 55 | 50 | 5 | 1 | 31 |

![Hình B.1. Số mẫu sinh theo số frame nguồn của từng lớp hiếm.](figures/appendix_aug.png){width=15.4cm}

Trong bảng, cột Trước/Sau ghi số hộp của lớp trong train. Ảnh sinh đếm lần dán cho lớp đó. Mỗi ảnh sinh dùng một ảnh nền và có thể giữ lại các biển sẵn có của ảnh nền. Do đó, khi kiểm tra tổng số hộp train, cần tính cả các hộp hiện diện trong nền và hộp mới dán.

## B.2. Tập trung nguồn và kích thước vùng dán

Bảng B.2. Các lớp có ít frame nguồn nhất trong nhật ký sinh ảnh

| Lớp | Ảnh sinh | Frame nguồn | Ảnh sinh/frame | Diện tích hộp trung vị (%) | Frame nền |
| --- | --- | --- | --- | --- | --- |
| P-128 | 50 | 1 | 50,0 | 3,71 | 23 |
| P-245a | 50 | 1 | 50,0 | 0,27 | 26 |
| W-219 | 50 | 1 | 50,0 | 0,03 | 30 |
| W-235 | 50 | 1 | 50,0 | 3,35 | 31 |
| W-205b | 90 | 2 | 45,0 | 3,91 | 42 |
| P-124c | 85 | 3 | 28,3 | 1,29 | 35 |
| P-124b | 80 | 4 | 20,0 | 0,79 | 37 |
| R-425 | 80 | 4 | 20,0 | 2,26 | 40 |
| P-123a | 75 | 5 | 15,0 | 3,40 | 40 |
| P-103b | 70 | 6 | 11,7 | 2,19 | 39 |
| P-112 | 65 | 7 | 9,3 | 1,28 | 35 |
| R-301e | 65 | 7 | 9,3 | 1,34 | 34 |

Diện tích hộp được tính bằng chiều rộng nhân chiều cao trong tọa độ chuẩn hóa. Đại lượng này dùng để mô tả vị trí và cỡ vùng dán, không thay cho phép đo kích thước biển thật khi chạy trên video. Tỷ số ảnh sinh/frame cao báo hiệu một số nguồn được dùng lại nhiều lần. Để đánh giá có cải thiện hay không, cần đối chiếu với AP trên frame validation và test.

## B.3. Đọc tác động cùng với dữ liệu lớp hiếm

Bảng B.3. Một số lớp hiếm và mức hỗ trợ đánh giá tương ứng

| Lớp | Hộp train trước | Ảnh sinh thêm | Frame nguồn | Frame valid | Frame test |
| --- | --- | --- | --- | --- | --- |
| P-123a | 25 | 75 | 5 | 2 | 1 |
| P-128 | 5 | 50 | 1 | 1 | 0 |
| P-245a | 5 | 50 | 1 | 0 | 0 |
| W-219 | 5 | 50 | 1 | 1 | 0 |
| W-227 | 45 | 55 | 9 | 3 | 1 |
| W-235 | 5 | 50 | 1 | 0 | 0 |

Bảng cho phép tách độ đa dạng của train với độ bao phủ của tập chấm. Trường hợp P-245a và W-235 thiếu mẫu validation/test, vì vậy không thể dùng kết quả trên hai tập đó để kiểm chứng riêng hai lớp này. Ngoài số lượng, W-235 còn có vấn đề nhãn đã nêu ở Chương 3.

Số lượng tăng cường là bằng chứng pipeline tạo được mẫu. Một cải thiện mAP lớp hiếm cần thêm kiểm tra trên nhiều frame gốc, đặc biệt với các lớp chỉ xuất hiện trong một hoặc hai frame validation. Ở phụ lục D, bảng macro lớp hiếm chỉ dùng các lớp có ít nhất ba frame để hạn chế việc một ảnh có nhiều biến thể chi phối số liệu.

*Nguồn dữ liệu.* copy_paste_log.csv và class_distribution.csv trong bộ Rare_CopyPaste_Augmentation đã tạo. Mã lớp đối chiếu theo thứ tự YOLO trong project.

# Phụ lục C. Hồ sơ huấn luyện của năm checkpoint

Mỗi bảng ghi giá trị mAP50–95 trong từng khoảng 10 epoch của results.csv. Cột đỉnh trong khoảng giữ mức tốt nhất đã quan sát, còn cột cuối khoảng cho thấy điểm tại mốc cuối. Dữ liệu này phục vụ phân tích quá trình huấn luyện. So sánh đồng nhất checkpoint dùng kết quả trong Chương 6.

## C.1. Cấu hình chung và mốc checkpoint

Bảng C.1. Thiết lập và kết quả đỉnh theo log Colab

| Model | Seed | fliplr | Batch | Ảnh | Epoch đạt đỉnh | Đỉnh mAP50–95 |
| --- | --- | --- | --- | --- | --- | --- |
| Baseline | 0 | 0,5 | 16 | 640 | 66 | 0,75870 |
| EXP01 Scratch | 42 | 0,5 | 16 | 640 | 61 | 0,75901 |
| EXP02 0.5 | 0 | 0,5 | 16 | 640 | 86 | 0,76813 |
| EXP02 0.0 | 0 | 0,0 | 16 | 640 | 97 | 0,75870 |
| EXP03 | 42 | 0,5 | 16 | 640 | 83 | 0,75927 |

EXP02 0,0 có hai epoch cùng đạt 0,75870 theo độ chính xác của CSV. Bảng giữ epoch xuất hiện đầu tiên là 97. Checkpoint best.pt dùng trong phép đánh giá lại là epoch 98 theo metadata của file. Vì vậy cần ghi đầy đủ tên checkpoint khi so với điểm test.

Tên optimizer trong args.yaml có thể là auto ở phiên đầu hoặc tên cụ thể sau khi đã khởi tạo. Giá trị trong file cấu hình phản ánh trạng thái được lưu. Khi cần mô tả chính xác runtime, ưu tiên dòng optimizer trong log Colab của phiên chạy tương ứng.

## C.2. Baseline

![Hình C.1. mAP50–95 validation và classification loss theo epoch của Baseline.](figures/appendix_train_1.png){width=15.4cm}

Bảng C.2. Tóm tắt từng khoảng 10 epoch của Baseline

| Khoảng | mAP đầu | mAP đỉnh | Epoch đỉnh | mAP cuối | Val cls loss cuối |
| --- | --- | --- | --- | --- | --- |
| 1–10 | 0,01027 | 0,55405 | 10 | 0,55405 | 0,8349 |
| 11–20 | 0,58857 | 0,68276 | 20 | 0,68276 | 0,6077 |
| 21–30 | 0,67271 | 0,71863 | 30 | 0,71863 | 0,5111 |
| 31–40 | 0,72088 | 0,74252 | 40 | 0,74252 | 0,4604 |
| 41–50 | 0,72660 | 0,74151 | 48 | 0,73469 | 0,4333 |
| 51–60 | 0,73254 | 0,75130 | 57 | 0,75042 | 0,4176 |
| 61–70 | 0,73603 | 0,75870 | 66 | 0,74725 | 0,4045 |
| 71–80 | 0,74098 | 0,75332 | 76 | 0,74871 | 0,4022 |
| 81–90 | 0,75238 | 0,75271 | 82 | 0,74980 | 0,4038 |
| 91–100 | 0,74938 | 0,75736 | 99 | 0,75588 | 0,3946 |

Baseline là mốc của dữ liệu đã chia lại. Dùng cùng log này để đối chiếu các thực nghiệm thay đổi cách xử lý ảnh. Điểm cao nhất trong log xuất hiện trước epoch cuối, nên checkpoint best.pt và last.pt phục vụ hai mục đích khác nhau.

## C.3. EXP01 Scratch

![Hình C.2. mAP50–95 validation và classification loss theo epoch của EXP01 Scratch.](figures/appendix_train_2.png){width=15.4cm}

Bảng C.3. Tóm tắt từng khoảng 10 epoch của EXP01 Scratch

| Khoảng | mAP đầu | mAP đỉnh | Epoch đỉnh | mAP cuối | Val cls loss cuối |
| --- | --- | --- | --- | --- | --- |
| 1–10 | 0,02185 | 0,54425 | 10 | 0,54425 | 0,8475 |
| 11–20 | 0,57475 | 0,69375 | 20 | 0,69375 | 0,5625 |
| 21–30 | 0,68623 | 0,71072 | 30 | 0,71072 | 0,5132 |
| 31–40 | 0,72729 | 0,73587 | 39 | 0,72041 | 0,4744 |
| 41–50 | 0,72568 | 0,74656 | 50 | 0,74656 | 0,4380 |
| 51–60 | 0,73676 | 0,75829 | 60 | 0,75829 | 0,4340 |
| 61–70 | 0,75901 | 0,75901 | 61 | 0,73978 | 0,4282 |
| 71–80 | 0,74648 | 0,75027 | 78 | 0,74348 | 0,4222 |
| 81–90 | 0,74328 | 0,75716 | 89 | 0,75622 | 0,4136 |
| 91–100 | 0,75540 | 0,75605 | 92 | 0,75430 | 0,4162 |

EXP01 Scratch train từ kiến trúc yolov8s.yaml và resume bằng checkpoint của chính run. Đỉnh 0,75901 tại epoch 61 thuộc log Colab. Giá trị mAP khi chấm checkpoint trên ảnh gốc bằng quy trình chung nằm ở Bảng 6.2.

## C.4. EXP02 0.5

![Hình C.3. mAP50–95 validation và classification loss theo epoch của EXP02 0.5.](figures/appendix_train_3.png){width=15.4cm}

Bảng C.4. Tóm tắt từng khoảng 10 epoch của EXP02 0.5

| Khoảng | mAP đầu | mAP đỉnh | Epoch đỉnh | mAP cuối | Val cls loss cuối |
| --- | --- | --- | --- | --- | --- |
| 1–10 | 0,02931 | 0,56755 | 10 | 0,56755 | 0,8301 |
| 11–20 | 0,57931 | 0,66152 | 17 | 0,65405 | 0,5970 |
| 21–30 | 0,68596 | 0,72162 | 28 | 0,71941 | 0,4934 |
| 31–40 | 0,71953 | 0,72831 | 35 | 0,72531 | 0,4555 |
| 41–50 | 0,72282 | 0,74384 | 49 | 0,73740 | 0,4307 |
| 51–60 | 0,74069 | 0,74620 | 57 | 0,74264 | 0,4170 |
| 61–70 | 0,73549 | 0,75145 | 70 | 0,75145 | 0,3995 |
| 71–80 | 0,75610 | 0,76325 | 73 | 0,75588 | 0,3949 |
| 81–90 | 0,75979 | 0,76813 | 86 | 0,75781 | 0,3894 |
| 91–100 | 0,75860 | 0,76185 | 92 | 0,75959 | 0,3855 |

EXP02 0,5 là run Copy-Paste được chọn làm mặc định. Bảng theo giai đoạn cho thấy điểm validation có dao động. Việc chọn best.pt dựa trên giá trị toàn bộ log thay vì lấy mốc cuối theo mặc định.

## C.5. EXP02 0.0

![Hình C.4. mAP50–95 validation và classification loss theo epoch của EXP02 0.0.](figures/appendix_train_4.png){width=15.4cm}

Bảng C.5. Tóm tắt từng khoảng 10 epoch của EXP02 0.0

| Khoảng | mAP đầu | mAP đỉnh | Epoch đỉnh | mAP cuối | Val cls loss cuối |
| --- | --- | --- | --- | --- | --- |
| 1–10 | 0,03177 | 0,61355 | 10 | 0,61355 | 0,7436 |
| 11–20 | 0,64206 | 0,69398 | 20 | 0,69398 | 0,5746 |
| 21–30 | 0,69135 | 0,71720 | 30 | 0,71720 | 0,5011 |
| 31–40 | 0,70946 | 0,73632 | 38 | 0,73613 | 0,4549 |
| 41–50 | 0,72799 | 0,75262 | 49 | 0,74861 | 0,4284 |
| 51–60 | 0,74691 | 0,75246 | 55 | 0,74029 | 0,4184 |
| 61–70 | 0,74430 | 0,75164 | 69 | 0,74472 | 0,4123 |
| 71–80 | 0,74607 | 0,75357 | 77 | 0,74721 | 0,4021 |
| 81–90 | 0,75324 | 0,75324 | 81 | 0,75178 | 0,4049 |
| 91–100 | 0,75172 | 0,75870 | 97 | 0,75748 | 0,3957 |

EXP02 0,0 tiếp tục từ epoch 66 ở phiên Colab thứ hai. Đường thẳng đứng trong hình đánh dấu mốc resume. Hai đỉnh có cùng giá trị đã làm tròn ở epoch 97 và 98. Bảng đối chứng trong Chương 4 dùng đúng checkpoint đã đánh giá lại.

## C.6. EXP03

![Hình C.5. mAP50–95 validation và classification loss theo epoch của EXP03.](figures/appendix_train_5.png){width=15.4cm}

Bảng C.6. Tóm tắt từng khoảng 10 epoch của EXP03

| Khoảng | mAP đầu | mAP đỉnh | Epoch đỉnh | mAP cuối | Val cls loss cuối |
| --- | --- | --- | --- | --- | --- |
| 1–10 | 0,02333 | 0,56234 | 10 | 0,56234 | 0,8086 |
| 11–20 | 0,57640 | 0,69363 | 20 | 0,69363 | 0,5907 |
| 21–30 | 0,68815 | 0,71947 | 25 | 0,71802 | 0,5033 |
| 31–40 | 0,72388 | 0,73032 | 40 | 0,73032 | 0,4624 |
| 41–50 | 0,72287 | 0,73972 | 49 | 0,73320 | 0,4412 |
| 51–60 | 0,74218 | 0,74830 | 59 | 0,74808 | 0,4192 |
| 61–70 | 0,74450 | 0,75303 | 65 | 0,75160 | 0,4157 |
| 71–80 | 0,75053 | 0,75795 | 80 | 0,75795 | 0,4069 |
| 81–90 | 0,75624 | 0,75927 | 83 | 0,75534 | 0,4004 |
| 91–100 | 0,75235 | 0,75609 | 97 | 0,75608 | 0,3936 |

EXP03 ghép Copy-Paste và CLAHE trong pipeline huấn luyện. Đường cong cho thấy giá trị validation theo từng epoch. Điểm cao nhất của run trên test trong phép chấm lại không phải là tiêu chí chọn checkpoint trong quá trình train.

*Nguồn dữ liệu.* resources/results/training_logs và EXP2_Final_fliplr0/train/results.csv xuất từ Colab. Phân tích dùng log đã lưu.

# Phụ lục D. Bảng AP đầy đủ theo lớp

Các bảng dưới lấy thống kê từng ảnh đã lưu của lần chấm chung trên RTX 3050 và áp cùng hàm ap_per_class của Ultralytics. Mỗi hàng là một lớp có thể tra cứu. Số hộp và frame của tập được nhắc lại để đặt các giá trị AP vào bối cảnh. Dấu gạch dài thể hiện lớp không có trong tập chấm. AP bằng 0 vẫn là một giá trị đo hợp lệ đối với lớp có nhãn.

## D.1. AP50–95 theo lớp trên validation

![Hình D.1. Phân bố AP50–95 theo lớp trên validation. Vạch ngang là trung vị theo lớp.](figures/appendix_ap_valid.png){width=15.4cm}

Bảng D.1. AP50–95 theo lớp trên validation

| Lớp | Hộp | Frame | Base | EXP01 | EXP02 0,5 | EXP02 0,0 | EXP03 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DP-135 | 15 | 3 | 0,9246 | 0,9094 | 0,9271 | 0,9360 | 0,9116 |
| P-102 | 160 | 32 | 0,7370 | 0,7313 | 0,7296 | 0,7232 | 0,7229 |
| P-103a | 35 | 7 | 0,8176 | 0,7814 | 0,7808 | 0,7995 | 0,8024 |
| P-103b | 10 | 2 | 0,4500 | 0,3881 | 0,4025 | 0,4198 | 0,4413 |
| P-103c | 50 | 9 | 0,9229 | 0,9000 | 0,9511 | 0,9092 | 0,8918 |
| P-104 | 24 | 5 | 0,8861 | 0,8699 | 0,8659 | 0,8744 | 0,9164 |
| P-106a | 55 | 11 | 0,8420 | 0,8518 | 0,8347 | 0,8538 | 0,8388 |
| P-106b | 90 | 11 | 0,8861 | 0,8920 | 0,8928 | 0,8990 | 0,9047 |
| P-107a | 15 | 3 | 0,6233 | 0,6164 | 0,5970 | 0,6152 | 0,6139 |
| P-112 | 10 | 2 | 0,8464 | 0,8901 | 0,9149 | 0,6925 | 0,8384 |
| P-115 | 10 | 2 | 0,9307 | 0,9488 | 0,9584 | 0,9456 | 0,9543 |
| P-117 | 100 | 15 | 0,8447 | 0,8309 | 0,8550 | 0,8355 | 0,8624 |
| P-123a | 10 | 2 | 0,5141 | 0,5750 | 0,7416 | 0,5062 | 0,4802 |
| P-123b | 60 | 12 | 0,7674 | 0,7783 | 0,8365 | 0,7713 | 0,8101 |
| P-124a | 45 | 8 | 0,9435 | 0,9553 | 0,9490 | 0,9712 | 0,9606 |
| P-124b | 5 | 1 | 0,7052 | 0,7000 | 0,7554 | 0,7208 | 0,7525 |
| P-124c | 5 | 1 | 0,9459 | 0,9525 | 0,9030 | 0,9069 | 0,9168 |
| P-127 | 825 | 82 | 0,8216 | 0,8303 | 0,8359 | 0,8319 | 0,8391 |
| P-128 | 5 | 1 | 1,0000 | 0,9802 | 1,0000 | 1,0000 | 1,0000 |
| P-130 | 526 | 89 | 0,8468 | 0,8385 | 0,8435 | 0,8249 | 0,8361 |
| P-131a | 425 | 83 | 0,9095 | 0,9132 | 0,9197 | 0,9103 | 0,9145 |
| P-137 | 10 | 2 | 0,9901 | 0,9337 | 0,9802 | 0,9710 | 0,9519 |
| P-245a | 0 | 0 | — | — | — | — | — |
| R-301c | 15 | 3 | 0,8702 | 0,8447 | 0,6498 | 0,8484 | 0,8427 |
| R-301d | 10 | 2 | 0,8797 | 0,9267 | 0,9233 | 0,9162 | 0,9150 |
| R-301e | 10 | 2 | 0,6877 | 0,7857 | 0,7361 | 0,8386 | 0,5473 |
| R-302a | 150 | 30 | 0,6147 | 0,6611 | 0,6672 | 0,6576 | 0,6610 |
| R-302b | 20 | 4 | 0,7263 | 0,7234 | 0,7288 | 0,7299 | 0,7125 |
| R-303 | 30 | 5 | 0,7174 | 0,7219 | 0,7291 | 0,7537 | 0,7658 |
| R-407a | 40 | 8 | 0,9099 | 0,8992 | 0,9053 | 0,9005 | 0,9140 |
| R-409 | 24 | 5 | 0,6751 | 0,5057 | 0,5700 | 0,5462 | 0,5756 |
| R-425 | 5 | 1 | 0,9762 | 0,7580 | 0,6040 | 0,4530 | 0,3019 |
| R-434 | 60 | 12 | 0,6349 | 0,6448 | 0,6281 | 0,6694 | 0,6658 |
| S-509a | 50 | 10 | 0,8254 | 0,8096 | 0,8269 | 0,7954 | 0,8042 |
| W-201a | 65 | 11 | 0,8802 | 0,8616 | 0,8870 | 0,8230 | 0,8979 |
| W-201b | 50 | 10 | 0,6253 | 0,5794 | 0,5538 | 0,5551 | 0,5599 |
| W-202a | 20 | 4 | 0,5652 | 0,5748 | 0,5679 | 0,6173 | 0,5991 |
| W-202b | 15 | 3 | 0,7595 | 0,8129 | 0,8372 | 0,7292 | 0,8447 |
| W-203b | 15 | 3 | 0,8389 | 0,8586 | 0,8228 | 0,8557 | 0,8045 |
| W-203c | 10 | 2 | 0,7020 | 0,8373 | 0,8987 | 0,9234 | 0,9541 |
| W-205a | 30 | 6 | 0,8895 | 0,8912 | 0,9140 | 0,8993 | 0,8979 |
| W-205b | 5 | 1 | 0,0174 | 0,2941 | 0,0582 | 0,1054 | 0,2477 |
| W-205d | 25 | 5 | 0,5365 | 0,5291 | 0,5612 | 0,5379 | 0,5331 |
| W-207a | 35 | 7 | 0,8523 | 0,7850 | 0,8884 | 0,8935 | 0,8323 |
| W-207b | 145 | 28 | 0,8132 | 0,8230 | 0,8208 | 0,8039 | 0,8205 |
| W-207c | 35 | 7 | 0,7509 | 0,7986 | 0,8502 | 0,8331 | 0,7879 |
| W-208 | 15 | 3 | 0,5607 | 0,6147 | 0,5892 | 0,6050 | 0,5911 |
| W-209 | 10 | 2 | 0,9505 | 0,9381 | 0,9573 | 0,9762 | 0,9645 |
| W-210 | 20 | 4 | 0,6719 | 0,6379 | 0,7002 | 0,6596 | 0,7551 |
| W-219 | 5 | 1 | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 0,0000 |
| W-224 | 155 | 31 | 0,8720 | 0,8676 | 0,9003 | 0,8763 | 0,8825 |
| W-225 | 40 | 8 | 0,8605 | 0,8560 | 0,8774 | 0,8718 | 0,8736 |
| W-227 | 15 | 3 | 0,6641 | 0,6875 | 0,7977 | 0,7911 | 0,6136 |
| W-233 | 15 | 3 | 0,7016 | 0,6515 | 0,7389 | 0,7779 | 0,8032 |
| W-235 | 0 | 0 | — | — | — | — | — |
| W-245a | 95 | 19 | 0,7684 | 0,7400 | 0,7831 | 0,7789 | 0,7705 |

Mỗi giá trị AP50–95 được tính riêng cho một lớp trên tập validation. Ảnh test chỉ phục vụ báo cáo. Xem đồng thời cột Frame để phân biệt lớp có nhiều biến thể của cùng một biển với lớp có nhiều nguồn quan sát.

## D.2. AP50 theo lớp trên validation

Bảng D.2. AP50 theo lớp trên validation

| Lớp | Hộp | Frame | Base | EXP01 | EXP02 0,5 | EXP02 0,0 | EXP03 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DP-135 | 15 | 3 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| P-102 | 160 | 32 | 0,9006 | 0,8989 | 0,8748 | 0,9003 | 0,8899 |
| P-103a | 35 | 7 | 0,8705 | 0,8515 | 0,8515 | 0,8618 | 0,8612 |
| P-103b | 10 | 2 | 0,5050 | 0,5050 | 0,4767 | 0,4719 | 0,5050 |
| P-103c | 50 | 9 | 0,9532 | 0,9335 | 0,9798 | 0,9333 | 0,9152 |
| P-104 | 24 | 5 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| P-106a | 55 | 11 | 0,9010 | 0,9010 | 0,8948 | 0,9010 | 0,9010 |
| P-106b | 90 | 11 | 0,9218 | 0,9343 | 0,9239 | 0,9338 | 0,9542 |
| P-107a | 15 | 3 | 0,6634 | 0,7015 | 0,6634 | 0,6872 | 0,6634 |
| P-112 | 10 | 2 | 0,9592 | 1,0000 | 1,0000 | 0,7712 | 0,9531 |
| P-115 | 10 | 2 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| P-117 | 100 | 15 | 0,9952 | 0,9843 | 0,9999 | 1,0000 | 1,0000 |
| P-123a | 10 | 2 | 0,5141 | 0,5845 | 0,7416 | 0,5062 | 0,4884 |
| P-123b | 60 | 12 | 0,9886 | 0,9960 | 0,9981 | 0,9768 | 0,9842 |
| P-124a | 45 | 8 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 0,9989 |
| P-124b | 5 | 1 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| P-124c | 5 | 1 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| P-127 | 825 | 82 | 0,9875 | 0,9886 | 0,9890 | 0,9898 | 0,9890 |
| P-128 | 5 | 1 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| P-130 | 526 | 89 | 0,9617 | 0,9525 | 0,9508 | 0,9406 | 0,9484 |
| P-131a | 425 | 83 | 0,9931 | 0,9950 | 0,9913 | 0,9927 | 0,9912 |
| P-137 | 10 | 2 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| P-245a | 0 | 0 | — | — | — | — | — |
| R-301c | 15 | 3 | 1,0000 | 1,0000 | 0,7500 | 1,0000 | 1,0000 |
| R-301d | 10 | 2 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| R-301e | 10 | 2 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 0,6284 |
| R-302a | 150 | 30 | 0,9076 | 0,9186 | 0,9080 | 0,8956 | 0,8733 |
| R-302b | 20 | 4 | 0,7742 | 0,8111 | 0,8396 | 0,7525 | 0,8243 |
| R-303 | 30 | 5 | 1,0000 | 0,9673 | 0,9613 | 0,9863 | 0,9761 |
| R-407a | 40 | 8 | 1,0000 | 0,9850 | 0,9967 | 1,0000 | 1,0000 |
| R-409 | 24 | 5 | 0,9852 | 0,8017 | 0,7921 | 0,7921 | 0,9549 |
| R-425 | 5 | 1 | 1,0000 | 0,7580 | 0,6040 | 0,5000 | 0,3333 |
| R-434 | 60 | 12 | 0,7624 | 0,7556 | 0,7244 | 0,7652 | 0,7761 |
| S-509a | 50 | 10 | 0,9748 | 1,0000 | 1,0000 | 0,9830 | 0,9910 |
| W-201a | 65 | 11 | 0,9845 | 0,9788 | 0,9856 | 0,9253 | 0,9990 |
| W-201b | 50 | 10 | 0,9263 | 0,8846 | 0,8584 | 0,9020 | 0,8680 |
| W-202a | 20 | 4 | 0,6657 | 0,7030 | 0,6400 | 0,7160 | 0,6773 |
| W-202b | 15 | 3 | 0,8580 | 0,9022 | 0,8924 | 0,7939 | 0,9295 |
| W-203b | 15 | 3 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| W-203c | 10 | 2 | 0,7671 | 0,8808 | 0,9490 | 0,9670 | 1,0000 |
| W-205a | 30 | 6 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| W-205b | 5 | 1 | 0,0239 | 0,3915 | 0,0647 | 0,1458 | 0,2841 |
| W-205d | 25 | 5 | 0,6752 | 0,6308 | 0,6990 | 0,6762 | 0,6584 |
| W-207a | 35 | 7 | 0,9784 | 0,9297 | 1,0000 | 1,0000 | 0,9689 |
| W-207b | 145 | 28 | 0,9969 | 0,9739 | 0,9874 | 0,9919 | 0,9742 |
| W-207c | 35 | 7 | 0,8609 | 0,9227 | 0,9547 | 0,9416 | 0,8794 |
| W-208 | 15 | 3 | 0,6634 | 0,6634 | 0,6634 | 0,6634 | 0,6634 |
| W-209 | 10 | 2 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| W-210 | 20 | 4 | 0,8020 | 0,8033 | 0,8415 | 0,7525 | 0,9055 |
| W-219 | 5 | 1 | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 0,0000 |
| W-224 | 155 | 31 | 1,0000 | 0,9989 | 0,9996 | 1,0000 | 0,9978 |
| W-225 | 40 | 8 | 1,0000 | 1,0000 | 1,0000 | 0,9897 | 0,9978 |
| W-227 | 15 | 3 | 0,8056 | 0,8168 | 0,9401 | 0,9046 | 0,6921 |
| W-233 | 15 | 3 | 1,0000 | 0,9918 | 1,0000 | 1,0000 | 1,0000 |
| W-235 | 0 | 0 | — | — | — | — | — |
| W-245a | 95 | 19 | 0,9895 | 0,9895 | 0,9915 | 0,9957 | 0,9971 |

Mỗi giá trị AP50 được tính riêng cho một lớp trên tập validation. Ảnh test chỉ phục vụ báo cáo. Xem đồng thời cột Frame để phân biệt lớp có nhiều biến thể của cùng một biển với lớp có nhiều nguồn quan sát.

## D.3. AP50–95 theo lớp trên test

![Hình D.2. Phân bố AP50–95 theo lớp trên test. Vạch ngang là trung vị theo lớp.](figures/appendix_ap_test.png){width=15.4cm}

Bảng D.3. AP50–95 theo lớp trên test

| Lớp | Hộp | Frame | Base | EXP01 | EXP02 0,5 | EXP02 0,0 | EXP03 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DP-135 | 5 | 1 | 0,8500 | 0,7752 | 0,8114 | 0,8162 | 0,8142 |
| P-102 | 85 | 16 | 0,7015 | 0,6596 | 0,6971 | 0,7051 | 0,6792 |
| P-103a | 15 | 3 | 0,6085 | 0,5189 | 0,5694 | 0,6442 | 0,5949 |
| P-103b | 5 | 1 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| P-103c | 25 | 4 | 0,6636 | 0,6543 | 0,6217 | 0,6152 | 0,5650 |
| P-104 | 10 | 2 | 0,9901 | 0,9891 | 0,9891 | 0,9901 | 0,9802 |
| P-106a | 25 | 5 | 0,8125 | 0,8278 | 0,8463 | 0,8404 | 0,8494 |
| P-106b | 35 | 5 | 0,8471 | 0,8313 | 0,8532 | 0,8414 | 0,8054 |
| P-107a | 10 | 2 | 0,6084 | 0,7599 | 0,6279 | 0,6678 | 0,6428 |
| P-112 | 5 | 1 | 0,9802 | 1,0000 | 0,9642 | 1,0000 | 1,0000 |
| P-115 | 5 | 1 | 1,0000 | 1,0000 | 0,9802 | 0,9446 | 0,9802 |
| P-117 | 45 | 7 | 0,4631 | 0,4320 | 0,4666 | 0,4507 | 0,4831 |
| P-123a | 5 | 1 | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 0,0104 |
| P-123b | 35 | 6 | 0,8450 | 0,8465 | 0,8191 | 0,8237 | 0,8189 |
| P-124a | 20 | 3 | 0,9397 | 0,9309 | 0,9477 | 0,9439 | 0,9348 |
| P-124b | 5 | 1 | 0,8208 | 0,7525 | 0,7891 | 0,6673 | 0,7000 |
| P-124c | 5 | 1 | 0,2601 | 0,4356 | 0,4023 | 0,4402 | 0,4090 |
| P-127 | 414 | 41 | 0,8128 | 0,8073 | 0,8184 | 0,8181 | 0,8188 |
| P-128 | 0 | 0 | — | — | — | — | — |
| P-130 | 255 | 45 | 0,8123 | 0,8180 | 0,8196 | 0,8028 | 0,8271 |
| P-131a | 210 | 39 | 0,8600 | 0,8633 | 0,8885 | 0,8767 | 0,8960 |
| P-137 | 5 | 1 | 0,9802 | 0,9604 | 0,9525 | 0,9446 | 0,9525 |
| P-245a | 0 | 0 | — | — | — | — | — |
| R-301c | 10 | 2 | 0,8248 | 0,8257 | 0,7774 | 0,7568 | 0,8530 |
| R-301d | 10 | 2 | 0,9406 | 0,9426 | 0,9420 | 0,9000 | 0,9300 |
| R-301e | 5 | 1 | 0,8446 | 0,8307 | 0,8762 | 0,8802 | 0,9069 |
| R-302a | 80 | 16 | 0,6147 | 0,6127 | 0,6551 | 0,6264 | 0,6115 |
| R-302b | 10 | 2 | 0,8406 | 0,7478 | 0,7998 | 0,8257 | 0,8358 |
| R-303 | 10 | 2 | 0,8690 | 0,8643 | 0,9041 | 0,8967 | 0,9186 |
| R-407a | 15 | 3 | 0,8956 | 0,8693 | 0,8953 | 0,8998 | 0,8866 |
| R-409 | 15 | 3 | 0,8474 | 0,9074 | 0,8790 | 0,8708 | 0,8764 |
| R-425 | 5 | 1 | 0,9642 | 0,9762 | 1,0000 | 0,9271 | 0,9723 |
| R-434 | 30 | 5 | 0,2046 | 0,2585 | 0,1643 | 0,1349 | 0,1114 |
| S-509a | 25 | 5 | 0,7238 | 0,6931 | 0,6636 | 0,7309 | 0,7298 |
| W-201a | 30 | 6 | 0,8270 | 0,7749 | 0,8337 | 0,8559 | 0,8099 |
| W-201b | 25 | 5 | 0,7790 | 0,8090 | 0,7073 | 0,7616 | 0,7679 |
| W-202a | 10 | 2 | 0,0674 | 0,4545 | 0,4448 | 0,4446 | 0,4535 |
| W-202b | 10 | 2 | 0,7259 | 0,7912 | 0,7267 | 0,7200 | 0,8268 |
| W-203b | 10 | 2 | 0,9010 | 0,9168 | 0,8713 | 0,8965 | 0,8931 |
| W-203c | 10 | 2 | 0,3219 | 0,1032 | 0,2327 | 0,2702 | 0,3421 |
| W-205a | 15 | 3 | 0,7928 | 0,7375 | 0,7227 | 0,7471 | 0,6845 |
| W-205b | 5 | 1 | 0,6277 | 0,6459 | 0,9362 | 1,0000 | 1,0000 |
| W-205d | 10 | 2 | 0,8463 | 0,7402 | 0,8383 | 0,7954 | 0,8175 |
| W-207a | 15 | 3 | 0,7546 | 0,7368 | 0,7459 | 0,7474 | 0,6659 |
| W-207b | 75 | 15 | 0,7506 | 0,7024 | 0,7641 | 0,7341 | 0,7581 |
| W-207c | 20 | 4 | 0,7865 | 0,9567 | 0,9176 | 0,7857 | 0,9140 |
| W-208 | 10 | 2 | 1,0000 | 1,0000 | 0,9880 | 0,9790 | 0,9496 |
| W-209 | 10 | 2 | 0,8767 | 0,8604 | 0,8753 | 0,8502 | 0,8922 |
| W-210 | 15 | 2 | 0,8860 | 0,8469 | 0,8980 | 0,8689 | 0,8808 |
| W-219 | 0 | 0 | — | — | — | — | — |
| W-224 | 75 | 15 | 0,8642 | 0,8629 | 0,8889 | 0,8856 | 0,8919 |
| W-225 | 20 | 4 | 0,9576 | 0,9424 | 0,9630 | 0,9428 | 0,9656 |
| W-227 | 5 | 1 | 0,8267 | 0,7214 | 0,7822 | 0,7822 | 0,7231 |
| W-233 | 10 | 2 | 0,5447 | 0,4754 | 0,6401 | 0,6215 | 0,6556 |
| W-235 | 0 | 0 | — | — | — | — | — |
| W-245a | 60 | 11 | 0,7306 | 0,7004 | 0,6878 | 0,7345 | 0,7250 |

Mỗi giá trị AP50–95 được tính riêng cho một lớp trên tập test. Ảnh test chỉ phục vụ báo cáo. Xem đồng thời cột Frame để phân biệt lớp có nhiều biến thể của cùng một biển với lớp có nhiều nguồn quan sát.

## D.4. AP50 theo lớp trên test

Bảng D.4. AP50 theo lớp trên test

| Lớp | Hộp | Frame | Base | EXP01 | EXP02 0,5 | EXP02 0,0 | EXP03 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DP-135 | 5 | 1 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| P-102 | 85 | 16 | 0,9303 | 0,9112 | 0,9399 | 0,9626 | 0,9355 |
| P-103a | 15 | 3 | 0,9175 | 0,5680 | 0,6855 | 1,0000 | 0,6962 |
| P-103b | 5 | 1 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| P-103c | 25 | 4 | 0,8379 | 0,7705 | 0,7197 | 0,7265 | 0,6375 |
| P-104 | 10 | 2 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| P-106a | 25 | 5 | 0,9680 | 0,9787 | 0,9863 | 0,9615 | 0,9954 |
| P-106b | 35 | 5 | 0,9030 | 0,9051 | 0,9360 | 0,9244 | 0,8724 |
| P-107a | 10 | 2 | 0,6667 | 0,8350 | 0,6667 | 0,7360 | 0,6667 |
| P-112 | 5 | 1 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| P-115 | 5 | 1 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| P-117 | 45 | 7 | 0,6386 | 0,6392 | 0,6613 | 0,6928 | 0,6797 |
| P-123a | 5 | 1 | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 0,0104 |
| P-123b | 35 | 6 | 1,0000 | 0,9992 | 1,0000 | 0,9959 | 1,0000 |
| P-124a | 20 | 3 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| P-124b | 5 | 1 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| P-124c | 5 | 1 | 0,5000 | 0,5000 | 0,5000 | 0,5000 | 0,5000 |
| P-127 | 414 | 41 | 0,9959 | 0,9863 | 0,9960 | 0,9826 | 0,9728 |
| P-128 | 0 | 0 | — | — | — | — | — |
| P-130 | 255 | 45 | 0,9423 | 0,9426 | 0,9471 | 0,9304 | 0,9510 |
| P-131a | 210 | 39 | 0,9690 | 0,9934 | 0,9907 | 0,9907 | 0,9926 |
| P-137 | 5 | 1 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| P-245a | 0 | 0 | — | — | — | — | — |
| R-301c | 10 | 2 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| R-301d | 10 | 2 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| R-301e | 5 | 1 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| R-302a | 80 | 16 | 0,8651 | 0,8872 | 0,9090 | 0,8856 | 0,8928 |
| R-302b | 10 | 2 | 1,0000 | 1,0000 | 0,9057 | 0,9670 | 1,0000 |
| R-303 | 10 | 2 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| R-407a | 15 | 3 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| R-409 | 15 | 3 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| R-425 | 5 | 1 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| R-434 | 30 | 5 | 0,3684 | 0,4117 | 0,2847 | 0,2924 | 0,2311 |
| S-509a | 25 | 5 | 0,9340 | 0,8840 | 0,9577 | 0,9670 | 0,9444 |
| W-201a | 30 | 6 | 0,9896 | 0,9050 | 0,9874 | 1,0000 | 0,9154 |
| W-201b | 25 | 5 | 0,9344 | 1,0000 | 0,8644 | 0,8772 | 0,8909 |
| W-202a | 10 | 2 | 0,0765 | 0,5050 | 0,5050 | 0,5050 | 0,5050 |
| W-202b | 10 | 2 | 0,9422 | 0,8637 | 0,7893 | 0,8501 | 0,9550 |
| W-203b | 10 | 2 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| W-203c | 10 | 2 | 0,7525 | 0,5050 | 0,5842 | 0,8651 | 0,6623 |
| W-205a | 15 | 3 | 0,8228 | 0,7517 | 0,7514 | 0,7601 | 0,7140 |
| W-205b | 5 | 1 | 0,8246 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| W-205d | 10 | 2 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| W-207a | 15 | 3 | 0,9827 | 0,9957 | 0,9545 | 0,9300 | 0,8639 |
| W-207b | 75 | 15 | 0,9597 | 0,9560 | 0,9543 | 0,9429 | 0,9664 |
| W-207c | 20 | 4 | 0,8597 | 1,0000 | 1,0000 | 0,8478 | 0,9600 |
| W-208 | 10 | 2 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| W-209 | 10 | 2 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| W-210 | 15 | 2 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| W-219 | 0 | 0 | — | — | — | — | — |
| W-224 | 75 | 15 | 0,9853 | 0,9905 | 0,9915 | 0,9893 | 0,9909 |
| W-225 | 20 | 4 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| W-227 | 5 | 1 | 0,8515 | 0,7313 | 0,8020 | 0,8020 | 0,7231 |
| W-233 | 10 | 2 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| W-235 | 0 | 0 | — | — | — | — | — |
| W-245a | 60 | 11 | 0,9954 | 0,9974 | 0,9730 | 0,9737 | 0,9788 |

Mỗi giá trị AP50 được tính riêng cho một lớp trên tập test. Ảnh test chỉ phục vụ báo cáo. Xem đồng thời cột Frame để phân biệt lớp có nhiều biến thể của cùng một biển với lớp có nhiều nguồn quan sát.

## D.5. Các lớp có chênh lệch lớn giữa hai bản EXP02

Bảng D.5. Lớp có chênh lệch AP50–95 lớn trên validation, tối thiểu ba frame

| Nhóm | Lớp | Frame | EXP02 0,5 | EXP02 0,0 | Δ điểm % |
| --- | --- | --- | --- | --- | --- |
| Giảm | W-202b | 3 | 0,8372 | 0,7292 | −10,80 |
| Giảm | P-123b | 12 | 0,8365 | 0,7713 | −6,52 |
| Giảm | W-201a | 11 | 0,8870 | 0,8230 | −6,39 |
| Giảm | P-103c | 9 | 0,9511 | 0,9092 | −4,19 |
| Giảm | W-210 | 4 | 0,7002 | 0,6596 | −4,05 |
| Giảm | S-509a | 10 | 0,8269 | 0,7954 | −3,15 |
| Giảm | W-224 | 31 | 0,9003 | 0,8763 | −2,40 |
| Giảm | R-409 | 5 | 0,5700 | 0,5462 | −2,38 |
| Tăng | R-301c | 3 | 0,6498 | 0,8484 | +19,87 |
| Tăng | W-202a | 4 | 0,5679 | 0,6173 | +4,94 |
| Tăng | R-434 | 12 | 0,6281 | 0,6694 | +4,13 |
| Tăng | W-233 | 3 | 0,7389 | 0,7779 | +3,90 |
| Tăng | W-203b | 3 | 0,8228 | 0,8557 | +3,28 |
| Tăng | R-303 | 5 | 0,7291 | 0,7537 | +2,46 |
| Tăng | P-124a | 8 | 0,9490 | 0,9712 | +2,22 |
| Tăng | P-106a | 11 | 0,8347 | 0,8538 | +1,91 |

Bảng D.6. Lớp có chênh lệch AP50–95 lớn trên test, tối thiểu ba frame

| Nhóm | Lớp | Frame | EXP02 0,5 | EXP02 0,0 | Δ điểm % |
| --- | --- | --- | --- | --- | --- |
| Giảm | W-207c | 4 | 0,9176 | 0,7857 | −13,19 |
| Giảm | W-207b | 15 | 0,7641 | 0,7341 | −3,00 |
| Giảm | R-434 | 5 | 0,1643 | 0,1349 | −2,94 |
| Giảm | R-302a | 16 | 0,6551 | 0,6264 | −2,86 |
| Giảm | W-225 | 4 | 0,9630 | 0,9428 | −2,02 |
| Giảm | P-130 | 45 | 0,8196 | 0,8028 | −1,68 |
| Giảm | P-117 | 7 | 0,4666 | 0,4507 | −1,60 |
| Giảm | P-106b | 5 | 0,8532 | 0,8414 | −1,19 |
| Tăng | P-103a | 3 | 0,5694 | 0,6442 | +7,48 |
| Tăng | S-509a | 5 | 0,6636 | 0,7309 | +6,73 |
| Tăng | W-201b | 5 | 0,7073 | 0,7616 | +5,43 |
| Tăng | W-245a | 11 | 0,6878 | 0,7345 | +4,66 |
| Tăng | W-205a | 3 | 0,7227 | 0,7471 | +2,44 |
| Tăng | W-201a | 6 | 0,8337 | 0,8559 | +2,22 |
| Tăng | P-102 | 16 | 0,6971 | 0,7051 | +0,81 |
| Tăng | P-123b | 6 | 0,8191 | 0,8237 | +0,46 |

Bảng sắp xếp theo chênh lệch quan sát được nên các hàng đầu được chọn vì có độ chênh lớn. Đây là cách khoanh lớp để xem lại ảnh và nhãn. Việc chọn theo cực trị có thể làm chênh lệch quan sát trông lớn hơn mức phổ biến ở các lớp.

## D.6. Trung bình nhóm theo mức hỗ trợ

Bảng D.7. Macro AP50–95 validation theo nhóm lớp

| Nhóm | Số lớp | Base | EXP01 | EXP02 0,5 | EXP02 0,0 | EXP03 |
| --- | --- | --- | --- | --- | --- | --- |
| Hiếm, ≥3 frame valid | 15 | 0,7148 | 0,7039 | 0,7122 | 0,7252 | 0,7255 |
| Phổ biến, ≥3 frame valid | 24 | 0,8182 | 0,8133 | 0,8305 | 0,8203 | 0,8230 |
| Hiếm, 1–2 frame valid | 15 | 0,7064 | 0,7272 | 0,7222 | 0,6917 | 0,6844 |
| Có ít nhất 1 frame valid | 54 | 0,7584 | 0,7590 | 0,7675 | 0,7582 | 0,7574 |

Macro AP lấy trọng số bằng nhau cho mỗi lớp trong nhóm. Mỗi lớp vẫn có số hộp và frame khác nhau. Đối với nhóm 1–2 frame, chỉ số rất nhạy với từng trường hợp. Bảng được dùng để mô tả kết quả đã đo và hỗ trợ chọn lớp cần thêm dữ liệu.

*Nguồn dữ liệu.* resources/results/eval_v2/stats với các file *_orig_valid.pkl, *_orig_test.pkl và class_unique_frames.csv. Kết quả được tính lại từ thống kê đã lưu, không chạy lại model.

# Phụ lục E. Chi tiết phép đối chiếu EXP02 và demo

## E.1. Thiết kế cặp và các số lượng chính

Hai run dùng YOLOv8s khởi tạo từ đầu, seed 0, ảnh 640, batch 16, lịch 100 epoch và pipeline Copy-Paste 8.370 ảnh train. Tham số flip được đặt 0,5 hoặc 0,0. Bản 0,0 resume sau checkpoint epoch 65. Một cặp lần chạy cung cấp bằng chứng thực nghiệm cho báo cáo và là điểm khởi đầu để thiết kế lần kiểm tra lặp.

Bảng E.1. Chuyển loại kết quả từ EXP02 0,5 sang EXP02 0,0

| EXP02 0,5 | Đúng | Đối xứng | Lớp khác | Bỏ sót | Tổng |
| --- | --- | --- | --- | --- | --- |
| Đúng | 595 | 4 | 0 | 22 | 621 |
| Đối xứng | 0 | 7 | 0 | 0 | 7 |
| Lớp khác | 0 | 0 | 10 | 0 | 10 |
| Bỏ sót | 7 | 2 | 0 | 28 | 37 |
| Tổng | 602 | 13 | 10 | 50 | 675 |

Đọc ma trận theo hàng: trong 621 biển được EXP02 0,5 đoán đúng, 595 vẫn đúng, 22 thành bỏ sót và 4 chuyển thành nhầm đối xứng. Nhìn theo cột, tổng 13 lỗi nhầm đối xứng của EXP02 0,0 gồm 7 lỗi trùng với bản cũ, 4 biển từ nhóm đoán đúng và 2 biển từ nhóm bỏ sót. Ma trận này giữ cùng chỉ số biển thật giữa hai lần dự đoán.

*Nguồn dữ liệu.* exp2_fliplr_comparison.csv, notebook Phan_tich_EXP02_fliplr và nhật ký hai lượt Màn hình Live.

## E.2. Cặp biển và số nguồn frame

![Hình E.1. Số lần nhầm sang lớp đối xứng theo từng cặp.](figures/appendix_mirror.png){width=15.4cm}

Bảng E.2. Số biển, số frame gốc và lỗi theo từng cặp đối xứng

| Cặp biển | Số biển | Frame gốc | Nhầm bản 0,5 | Nhầm bản 0,0 |
| --- | --- | --- | --- | --- |
| W-201a / W-201b | 115 | 21 | 0 | 3 |
| R-302a / R-302b | 170 | 34 | 0 | 0 |
| W-207b / W-207c | 180 | 35 | 0 | 0 |
| R-301d / R-301e | 20 | 4 | 0 | 0 |
| P-123a / P-123b | 70 | 14 | 0 | 0 |
| W-203b / W-203c | 25 | 5 | 0 | 0 |
| W-202a / W-202b | 35 | 7 | 7 | 10 |
| P-103b / P-103c | 60 | 11 | 0 | 0 |

Bảng E.3. Các ảnh tăng lỗi nhầm đối xứng, gom theo frame gốc

| Frame gốc | Biển thật | Kết quả ở bản 0,5 | Số biển |
| --- | --- | --- | --- |
| IMG_4052-MOV_out0030 | W-201a | Bỏ sót | 2 |
| IMG_4052-MOV_out0030 | W-201a | Đúng | 1 |
| IMG_4197-MOV_out0006 | W-202b | Đúng | 3 |

Tất cả lỗi tăng thêm thuộc hai frame gốc ở hai video này. Vì các biến thể từ cùng frame gần nhau về nội dung, phép đếm số hộp và phép đếm nguồn frame cần được trình bày cùng nhau. Hai nhóm có thể kiểm tra trực quan bằng mã frame trước khi điều chỉnh mô hình hoặc dữ liệu.

## E.3. Lượt demo và định nghĩa độ ổn định

Clip Trần Duy Hưng có 905 frame ở 30 FPS. Hai lượt dùng cùng vùng chụp 1280×720 và cùng clip. Lượt hai đảo thứ tự thử hai model. Backend dùng confidence 0,65 và ảnh gốc. Tracker bên frontend yêu cầu hai lần thấy biển để hiện một track và giữ track thêm tối đa ba lần bỏ sót, theo cấu hình của dự án.

Bảng E.4. Kết quả demo theo tiêu chí đã lưu

| Checkpoint | Loại mục tiêu mỗi lượt | P-130 liên tục dài nhất | Thiết lập |
| --- | --- | --- | --- |
| EXP02 cũ | 6/6 | 3,30–3,37 giây | Tracking bật, conf 65%, CLAHE tắt |
| EXP02 Final | 6/6 | 0,47 giây | Tracking bật, conf 65%, CLAHE tắt |

Thời lượng được lấy từ đoạn liên tục dài nhất mà lớp mục tiêu xuất hiện trên overlay. Một lớp có thể xuất hiện ở nhiều đoạn. Chỉ số này được dùng để mô tả khả năng đọc nhãn của người xem trong kịch bản đã thử. Bảng theo từng loại và từng lượt có trong notebook Phan_tich_EXP02_fliplr.

Bảng E.5. Đoạn hiện nhãn liên tục dài nhất theo loại biển và lượt, tính bằng giây

| Loại biển | 0,5 · lượt 1 | 0,0 · lượt 1 | 0,5 · lượt 2 | 0,0 · lượt 2 |
| --- | --- | --- | --- | --- |
| P-102 | 2,57 | 2,33 | 2,57 | 2,30 |
| R-302a | 2,18 | 2,23 | 2,18 | 2,26 |
| P-117 | 2,46 | 2,60 | 2,50 | 2,66 |
| P-131a | 2,55 | 1,23 | 2,38 | 1,17 |
| P-130 | 3,30 | 0,47 | 3,37 | 0,47 |
| W-245a | 1,34 | 0,44 | 0,76 | 0,47 |

Dữ liệu gồm các mốc overlay lưu trong lúc phát clip. Các mẫu nhãn cách nhau quá 0,25 giây được tách thành hai đoạn để khoảng dừng ghi log không bị tính là thời gian hiển thị liên tục. Bảng dùng cùng quy tắc ở cả bốn lượt phát tương ứng hai checkpoint.

![Hình E.2. Các khoảng hiện sáu loại nhãn trên overlay, lượt thứ nhất.](figures/appendix_live_1.png){width=14.1cm}

![Hình E.3. Các khoảng hiện sáu loại nhãn trên overlay, lượt thứ hai.](figures/appendix_live_2.png){width=14.1cm}

Hai biểu đồ giữ trục thời gian clip để so trực tiếp các đoạn xuất hiện. Vùng trống nghĩa là overlay không chứa nhãn đó trong dữ liệu đã ghi. Độ dài trên bảng là đoạn liên tục dài nhất, nên không bằng tổng độ dài mọi đoạn trong biểu đồ.

## E.4. Giới hạn và phép kiểm tra lặp

Nếu lặp thực nghiệm, cần ghi rõ phiên bản thư viện, checkpoint, manifest tập ảnh và thứ tự chạy Live. Để kiểm tra riêng tác động của lật ngang, có thể giữ pipeline cố định và lặp nhiều seed cho mỗi cài đặt. Khung so sánh nên lấy video hoặc frame nguồn làm đơn vị để các bản Roboflow của cùng một frame đi cùng nhau.

Một phép thử bổ sung có thể lật ngang riêng vùng chứa biển rồi kiểm tra nhãn đối xứng trong cùng bối cảnh. Cách này hỗ trợ hỏi model có dùng hướng biển hay không. Đánh giá trên ảnh gốc và phép lật đối chứng trả lời hai câu hỏi khác nhau, nên kết quả ghi ở hai bảng riêng.

# Phụ lục F. Tra cứu nguồn và tái hiện kết quả

## F.1. Bảng xuất xứ của các chỉ số

Bảng F.1. Đường dẫn dữ liệu và nội dung có thể xác nhận

| Tệp hoặc thư mục | Nội dung | Cách đối chiếu |
| --- | --- | --- |
| resources/results/dinov2/splits.csv | Ảnh, split cũ, split mới, cụm, mã lớp. | Gom theo tiền tố frame và đếm số tập. |
| resources/results/dinov2/class_unique_frames.csv | Frame theo lớp và theo tập. | Đọc với bảng AP từng lớp. |
| resources/results/dinov2/valtest_max_train_similarity.csv | Cosine lớn nhất tới train cho validation/test. | Đếm các ảnh dưới 0,90 hoặc từ 0,95. |
| resources/results/eval_v2/final_comparison.csv | Kết quả chuẩn hóa bốn cấu hình chính. | Đối chiếu checkpoint và bộ chỉ số mAP. |
| resources/results/eval_v2/stats | Dự đoán đã ghép nhãn theo ảnh. | Tính lại AP, dedup và low-sim từ cache. |
| resources/results/eval_v2/bootstrap_vs_EXP2.csv | Hiệu số bootstrap theo frame. | Đọc mean, cận 2,5% và cận 97,5%. |
| resources/results/eval_v2/exp2_fliplr_comparison.csv | Cặp EXP02 và bảng lỗi đối xứng. | Ghép hình ở Chương 6 với Phụ lục E. |
| resources/results/training_logs | results.csv và args.yaml của các run chính. | Phân biệt mAP trong log với mAP chấm lại. |
| Project_1_Backend/models.json | Khóa chọn model, checkpoint, CLAHE mặc định. | Đối chiếu với model-info khi chạy demo. |

## F.2. Đường dẫn tới notebook theo mục tiêu

Bảng F.2. Notebook dùng khi kiểm tra một kết luận

| Notebook | Nội dung cần xem |
| --- | --- |
| 00_Preprocessing_DINOv2 | Kích cỡ dữ liệu, leakage theo video, nhãn W-235, UMAP. |
| 01_Localized_Color_CLAHE | Ảnh trước/sau CLAHE, cấu hình EXP01 Scratch và đường cong huấn luyện. |
| 02_Copy_Paste_RareClass | Bộ dữ liệu tăng cường, chất lượng nhãn và nguồn frame. |
| 03_Combined | Đối chiếu logic Copy-Paste EXP02/EXP03, minh họa CLAHE. |
| 04_Evaluation | Quy trình chấm, AP theo lớp, bootstrap, dedup và low-sim. |
| Phan_tich_ket_qua_huan_luyen | Biểu đồ so sánh năm checkpoint và nhận xét chọn model. |
| Phan_tich_EXP02_fliplr | Ma trận lỗi, chi tiết cặp biển và thời lượng Live mỗi lượt. |

## F.3. Giải thích cách dùng khóa model khi demo

Bảng F.3. Ánh xạ cấu hình app và tên hiển thị

| Khóa | Cấu hình | Vai trò |
| --- | --- | --- |
| baseline | Baseline trên cluster split. | Mốc đối chiếu. |
| exp1 | EXP01 Scratch · CLAHE khi train. | Quan sát ảnh hưởng của xử lý ảnh. |
| exp2 | EXP02 Copy-Paste · fliplr=0,5. | Model mặc định của demo đã chọn. |
| exp2_fliplr0 | EXP02 Copy-Paste · fliplr=0,0. | Checkpoint đối chứng hiện có trong app. |
| exp3 | EXP03 · Copy-Paste và CLAHE. | Cấu hình kết hợp. |

Khi kiểm tra lại, có thể xem model-info để xác nhận khóa và cấu hình mặc định, sau đó gửi cùng một ảnh cho hai khóa EXP02. Nếu trình diễn trên màn hình, chọn cùng cửa sổ phát clip, kiểm tra tên model, confidence và Tracking trước khi so giữa hai bản. So với kết quả validation, phép thử này tập trung vào khả năng hiển thị nhãn và tính nhất quán của cấu hình ứng dụng.
