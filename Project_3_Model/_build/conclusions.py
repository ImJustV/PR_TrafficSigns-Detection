import nbformat
C00 = r'''## 8. Kết luận

**Đã kiểm chứng**
- 9 635 ảnh thực chất đến từ **2 280 frame gốc** (1 791 frame có 5 bản Roboflow), thuộc 397 video `IMG_xxxx-MOV` và một chuỗi 181 ảnh `image_xxx`.
- Split gốc của Roboflow bị leakage nặng: **1 517/2 280** frame có bản sao nằm ở nhiều split.
- DINOv2 (CLS token, L2) + HDBSCAN tái hiện được kết quả gốc (1 835 cụm, ARI = 0.995). **96.6%** cụm chỉ chứa các bản Roboflow của **một** frame → bước này chủ yếu gom đúng các bản sao augment. Sau khi chia theo group, chỉ còn **3/2 280** frame vắt qua nhiều split.

**Leakage còn lại (hạn chế)**
- **169/397** video có frame ở nhiều split; chuỗi `image_xxx` cũng là ảnh chụp liên tiếp (cosine cặp liền kề median **0.981**, cặp ngẫu nhiên 0.601) nhưng bị chia ra cả train/valid/test.
- **22.9%** ảnh valid/test có ảnh train với cosine ≥ 0.95; chỉ **44.9%** có cosine lớn nhất < 0.90.
- Do đó mAP trên valid/test có thể **cao hơn** hiệu năng trên dữ liệu thật sự mới. Cách khắc phục đúng là chia split theo **video/chuỗi ảnh** và train lại (đã ghi vào hướng phát triển — không thực hiện theo phương án đã chọn).
- 4 lớp (P-245a, W-235, W-219, P-128) chỉ có 1–2 frame thật, không có trong test → **không đánh giá được**.
'''
C04 = r'''## 8. Tổng hợp & đề xuất model

**Kết quả chính (mAP50-95, đánh giá lại thống nhất trên RTX 3050).**

| Run | Valid | Test | Δ valid so với Baseline (CI 95%) |
|---|---|---|---|
| Baseline | 0.7584 | 0.7556 | — |
| **EXP1 – CLAHE** (`best.pt` run 1, CLAHE lúc inference) | **0.7769** | **0.7837** | +0.021 [+0.005, +0.037] |
| EXP2 – Copy-Paste | 0.7675 | 0.7670 | +0.014 [−0.004, +0.031] |
| EXP3 – Kết hợp | 0.7574 | 0.7694 | +0.005 [−0.014, +0.026] |

**Nhận xét**
1. Chỉ EXP1 có khoảng tin cậy bootstrap của Δ **không chứa 0** (cả valid và test). EXP2, EXP3 chưa khác biệt có ý nghĩa so với Baseline.
2. EXP1 khác Baseline ở **3 yếu tố** (CLAHE, pretrained COCO, fliplr = 0) → không thể khẳng định cải thiện là do CLAHE. CLAHE lúc inference chỉ hơn ảnh gốc 0.002 trên valid (trong vùng nhiễu); vẫn dùng CLAHE để **nhất quán với lúc train**.
3. Giả thuyết `fliplr` gây nhầm cặp đối xứng **chỉ được hỗ trợ yếu**: tỉ lệ nhầm sang lớp đối xứng 1.48% (Baseline) so với 0.74–1.04% ở các run khác, trên 675 ground-truth.
4. Lớp hiếm (≥ 3 frame valid, 15 lớp): macro mAP50-95 0.712–0.726, **không có khác biệt rõ** — Copy-Paste chưa chứng minh được hiệu quả với lớp hiếm.
5. Kết quả trên tập dedup và low-sim giữ nguyên thứ tự Baseline < EXP1; riêng low-sim valid, EXP2 (0.769) nhỉnh hơn EXP1 (0.761).
6. EXP3 (kết hợp) **không** tốt hơn từng phương pháp riêng lẻ — không thấy tính bổ trợ.

**Đề xuất:** triển khai **EXP1** — `CLAHE_ColorEnhancerEXP1.1/weights/best.pt`, ảnh đầu vào được áp CLAHE (clip 2.0, lưới 8×8) trước khi suy luận. Tiêu chí: valid mAP50-95 cao nhất và là run duy nhất cải thiện có ý nghĩa thống kê; cùng kiến trúc YOLOv8s nên tốc độ tương đương các run khác (~15 ms/ảnh trên RTX 3050; số 31.6 ms của Baseline bao gồm thời gian khởi động GPU ở lượt chạy đầu).
'''
for f, txt in [("00_Preprocessing_DINOv2.ipynb", C00), ("04_Evaluation.ipynb", C04)]:
    nb = nbformat.read(f, 4)
    i = max(k for k, c in enumerate(nb.cells) if c.cell_type == "markdown" and "điền sau khi chạy" in c.source)
    nb.cells[i].source = txt.strip()
    nbformat.write(nb, f); print("updated", f, "cell", i)
