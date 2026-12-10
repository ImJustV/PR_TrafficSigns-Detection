# Nhận diện biển báo giao thông Việt Nam (YOLOv8s, 56 lớp)

Hệ thống nhận diện 56 loại biển báo giao thông Việt Nam, gồm ba phần:

| Phần | Thư mục | Nội dung |
|---|---|---|
| Project 1 | `Project_1_Backend/` | REST API (FastAPI): nạp model, nhận ảnh/video, trả kết quả JSON |
| Project 2 | `Project_2_Frontend/` | Giao diện Streamlit, **chỉ** giao tiếp với backend qua HTTP |
| Project 3 | `Project_3_Model/` | Notebook: phân tích dữ liệu, 3 thực nghiệm, đánh giá và chọn model |

**Thành viên:**

Mai Thanh Duy

Nguyễn Tuấn Đạt

Châu Hải Đăng

Trần Đại Thắng

---

## 1. Cấu trúc thư mục

```
├── Project_1_Backend/
│   ├── main.py                  # FastAPI app
│   ├── models.json              # danh sách model, model mặc định, chỉ số đánh giá
│   ├── class_names_vi.json      # tên tiếng Việt của 56 lớp
│   ├── weights/                 # baseline.pt, exp1_clahe.pt, exp2_copypaste.pt, exp3_combined.pt
│   └── requirements.txt
├── Project_2_Frontend/
│   ├── app.py                   # Streamlit app
│   ├── screen_live.py           # nhận diện trực tiếp trên màn hình (Windows)
│   ├── tracker.py, viz.py       # làm mượt box, vẽ kết quả
│   ├── fonts/                   # DejaVuSans (vẽ chữ tiếng Việt)
│   ├── samples/signs/           # ảnh mẫu của từng lớp (chế độ "Tên biển")
│   └── requirements.txt
├── Project_3_Model/
│   ├── 00_Preprocessing_DINOv2.ipynb
│   ├── 01_Localized_Color_CLAHE.ipynb      # Thực nghiệm 1
│   ├── 02_Copy_Paste_RareClass.ipynb       # Thực nghiệm 2
│   ├── 03_Combined.ipynb                   # Thực nghiệm 3
│   ├── 04_Evaluation.ipynb                 # đánh giá thống nhất, chọn model
│   ├── original_colab_notebooks/           # notebook train gốc trên Colab
│   └── requirements.txt
├── resources/
│   ├── dataset/                 # hai bộ dataset (xem mục 2)
│   │   ├── Original_TrafficSign_ClusterSplit/   # đã chia lại, notebook dùng bộ này
│   │   └── traffic-sign-detection-vietnam/      # bộ dữ liệu khác từ repo cũ, bài nộp không dùng
│   ├── results/                 # kết quả đã tính sẵn (DINOv2, đánh giá, log train)
│   └── weights/                 # exp1_clahe_best.pt: weights phụ của EXP1
├── report/
│   ├── BaoCao.docx              # báo cáo
│   ├── ThuyetTrinh.pptx         # slide thuyết trình
│   └── figures/                 # hình dùng trong báo cáo
├── Colab Notebooks/             # notebook, kết quả và weights train gốc trên Colab (giữ nguyên từ repo cũ)
└── .gitignore
```

## 2. Dataset

**Link dataset:** [PlaceHolder]

- **Clone từ GitHub:** dataset đã có sẵn trong repo, không cần tải thêm.
- **Bản ZIP nộp bài:** dataset lớn hơn 20 MB nên không đính kèm. Tải từ link trên và đặt vào `resources/dataset/`.

Repo có hai bộ dataset:

| Thư mục | Nội dung |
|---|---|
| `Original_TrafficSign_ClusterSplit/` | Dataset gốc (Roboflow, 56 lớp, định dạng YOLO) **đã chia lại train/valid/test bằng DINOv2 + HDBSCAN** để giảm data leakage (xem `00_Preprocessing_DINOv2.ipynb`). Train 6 743, valid 1 931, test 961 ảnh. **Notebook dùng bộ này.** |
| `traffic-sign-detection-vietnam/` | Một bộ dữ liệu biển báo khác, giữ lại từ repo cũ: 10 157 ảnh (train 8 125, val 1 016, test 1 016), kèm bảng mã lớp `classid.xlsx`. Bài nộp **không dùng** bộ này. |

Cấu trúc bộ notebook dùng:

```
resources/dataset/Original_TrafficSign_ClusterSplit/
├── data.yaml
├── train/images, train/labels
├── valid/images, valid/labels
└── test/images,  test/labels
```

Backend và frontend **không cần** dataset; chỉ notebook cần.

## 3. Cài đặt

Yêu cầu: Python 3.10 (đã kiểm tra với 3.10.11). GPU NVIDIA không bắt buộc (không có GPU thì chạy trên CPU, chậm hơn).

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r Project_1_Backend\requirements.txt
pip install -r Project_2_Frontend\requirements.txt
pip install -r Project_3_Model\requirements.txt      # chỉ khi cần chạy notebook
```

Muốn dùng GPU: cài PyTorch bản CUDA theo hướng dẫn tại https://pytorch.org/get-started/locally/ trước khi cài các gói trên
(đã kiểm tra với `torch 2.6.0+cu124`).

## 4. Chạy hệ thống

Mở **hai** cửa sổ terminal (đã kích hoạt `.venv`).

**Terminal 1 – Backend**

```powershell
cd Project_1_Backend
uvicorn main:app --host 127.0.0.1 --port 8000
```

Model được nạp **một lần** khi khởi động. Đợi dòng `Application startup complete`.
Tài liệu API: http://127.0.0.1:8000/docs

**Terminal 2 – Frontend**

```powershell
cd Project_2_Frontend
streamlit run app.py
```

Trình duyệt mở http://localhost:8501. Nếu backend chạy ở địa chỉ khác, đặt biến môi trường `BACKEND_URL` trước khi chạy
(ví dụ `$env:BACKEND_URL = "http://127.0.0.1:9000"`).

**Lỗi thường gặp:** `error while attempting to bind on address ('127.0.0.1', 8000)` nghĩa là đã có backend khác đang chạy ở cổng 8000.
Dùng luôn backend đó, hoặc tắt nó:

```powershell
Get-NetTCPConnection -LocalPort 8000 -State Listen | ForEach-Object { Stop-Process -Id $_.OwningProcess -Force }
```

## 5. API (Project 1)

| Phương thức | Endpoint | Mô tả |
|---|---|---|
| GET | `/health` | Trạng thái server, thiết bị (GPU/CPU), các model đã nạp |
| GET | `/model-info` | Kiến trúc, 56 lớp (kèm tên tiếng Việt), model mặc định, chỉ số đánh giá từng model |
| POST | `/predict` | Nhận diện trên **một ảnh** |
| POST | `/predict-video` | Nhận diện trên **video** (theo từng frame) |
| PUT | `/class-names-vi` | _(phụ, quản trị)_ Cập nhật tên tiếng Việt của các lớp; tự sao lưu file cũ |
| GET | `/docs` | Tài liệu API tự sinh (Swagger UI) |

Tham số query của `/predict` và `/predict-video`:

| Tham số | Mặc định | Ý nghĩa |
|---|---|---|
| `model` | `exp2` | `baseline` \| `exp1` \| `exp2` \| `exp3` |
| `clahe` | theo model | Bật/tắt CLAHE trước khi suy luận (mặc định: bật với `exp1`, tắt với model khác) |
| `conf` | `0.25` | Ngưỡng confidence |
| `iou` | `0.7` | Ngưỡng IoU của NMS |
| `frame_stride`, `max_frames` | `1`, `300` | Chỉ cho video: xử lý 1 frame mỗi N frame, tối đa bao nhiêu frame (≤ 600) |

Ví dụ:

```powershell
curl.exe -X POST "http://127.0.0.1:8000/predict?model=exp2&conf=0.25" -F "file=@anh.jpg"
```

Kết quả thật trên một ảnh của tập test (RTX 3050 Laptop; giữ 1 trong 3 biển phát hiện được):

```json
{
  "model": "exp2", "model_name": "EXP2 - Copy-Paste lớp hiếm", "clahe": false,
  "image": {"width": 640, "height": 640}, "num_detections": 3,
  "detections": [{"class_id": 45, "class_name": "W-207c", "class_name_vi": "Giao nhau với đường không ưu tiên",
                  "confidence": 0.9324, "bbox_xyxy": [324.7, 288.5, 337.6, 306.8]}],
  "timing": {"clahe_ms": 0.0, "model_ms": 38.17, "total_ms": 38.17, "fps": 26.2}
}
```

`fps = 1000 / (clahe_ms + model_ms)`, đo phía server, không gồm thời gian upload và giải mã ảnh.
Lần gọi đầu sau khi GPU nghỉ có thể chậm hơn nhiều.
Ảnh hoặc video không đọc được, hay tên model sai → HTTP 400 kèm thông báo.

## 6. Giao diện (Project 2)

Thanh bên: chọn **model** (mặc định EXP2), bật/tắt **CLAHE**, **ngưỡng confidence**, **chế độ**, và **tracking**.

| Chế độ | Chức năng |
|---|---|
| Ảnh | Nhận diện một ảnh; tuỳ chọn so sánh cả 4 model trên cùng ảnh. Hiện thời gian xử lý và FPS |
| Video | Gửi video tới backend, phát lại video đã vẽ box và tên biển, bảng tổng hợp các biển xuất hiện |
| Màn hình (live) | _(chỉ Windows)_ Chụp liên tục một vùng màn hình, vẽ box và tên biển **trực tiếp lên màn hình** |
| Tên biển | Xem ảnh mẫu và sửa tên tiếng Việt của 56 lớp; bấm **Lưu** để ghi vào backend |

Màu box thể hiện **độ tin cậy** (≥ 50% xanh lá, 25–50% cam, < 25% đỏ), **không** phải đúng/sai.

**Chế độ live:**
- Bấm **Bật nhận diện live**, kéo chuột chọn vùng video rồi nhấn **Enter** (Enter ngay = cả màn hình). Chọn vùng nhỏ thì biển to hơn khi đưa vào model và FPS cao hơn.
- Thoát: nút **Dừng** trên app hoặc **Ctrl+Shift+Q**.
- Mặc định lớp phủ bị ẩn khỏi ảnh chụp màn hình, nên Discord/OBS cũng không thấy. Muốn livestream thì bật **"Hiện overlay khi chia sẻ màn hình"** và chia sẻ **toàn màn hình**.
- **Tracking** (mặc định bật cho video và live) nối kết quả giữa các khung để box bớt giật. Box có thể trễ nhẹ và còn hiện thêm khoảng 3 khung sau khi biển biến mất.

## 7. Model và kết quả

Bốn model YOLOv8s, đánh giá lại thống nhất (`model.val`, imgsz 640) trên cluster split: valid 1 931 ảnh, test 961 ảnh.

| Model | Thực nghiệm | CLAHE lúc suy luận | Valid mAP50 / mAP50-95 | Test mAP50 / mAP50-95 |
|---|---|---|---|---|
| `baseline` | Baseline (split đã sửa leakage) | không | 0.8799 / 0.7584 | 0.8926 / 0.7556 |
| `exp1` | EXP1: Localized Color (CLAHE) | có | 0.8809 / 0.7769 | 0.9052 / 0.7837 |
| **`exp2`** | **EXP2: Copy-Paste lớp hiếm (model mặc định)** | không | 0.8774 / 0.7675 | 0.8893 / 0.7670 |
| `exp3` | EXP3: Kết hợp CLAHE + Copy-Paste | không | 0.8684 / 0.7574 | 0.8866 / 0.7694 |

- Chọn model chỉ dựa trên **valid**; test chỉ để báo cáo.
- EXP1 có điểm valid cao nhất. Theo bootstrap theo frame, EXP1 và EXP2 **không khác biệt có ý nghĩa thống kê** (Δ valid mAP50-95 = +0.007, CI 95% [−0.011, +0.027]). Nhóm chọn EXP2 vì không cần bước CLAHE. Chi tiết: `04_Evaluation.ipynb`, mục 6–8.
- Model bị data leakage (train trên split gốc của Roboflow) **không** được đưa vào ứng dụng.

## 8. Notebook (Project 3)

Chạy Jupyter **từ thư mục `Project_3_Model`** (notebook dùng đường dẫn tương đối tới thư mục cha):

```powershell
cd Project_3_Model
jupyter notebook
```

| Notebook | Nội dung |
|---|---|
| `00_Preprocessing_DINOv2` | Thống kê dữ liệu, phát hiện leakage của split gốc, chia lại bằng DINOv2 + HDBSCAN, lỗi nhãn W-235 |
| `01_Localized_Color_CLAHE` | Thực nghiệm 1: tăng cường màu cục bộ bằng CLAHE |
| `02_Copy_Paste_RareClass` | Thực nghiệm 2: copy-paste bổ sung lớp hiếm |
| `03_Combined` | Thực nghiệm 3: kết hợp hai phương pháp |
| `04_Evaluation` | Đánh giá thống nhất, bootstrap CI, phân tích cặp biển trái/phải, chọn model |

- Không train lại: cờ `RUN_TRAIN = False`; quá trình train gốc nằm trong `original_colab_notebooks/` và log train trong `resources/results/training_logs/`.
- Các kết quả tính lâu (embedding DINOv2, `model.val`, bootstrap…) đã lưu sẵn trong `resources/results/`, nên chạy lại không phải tính lại.
- Cần dataset ở `resources/dataset/` (mục 2).

## 9. Hạn chế đã biết

- **Cặp biển trái/phải** (ví dụ Cấm rẽ trái / Cấm rẽ phải): Baseline, EXP2, EXP3 được train với lật ngang ảnh (`fliplr = 0.5`) nên không dùng hướng mũi tên. Khi chỉ lật vùng biển, 99–100% dự đoán giữ nguyên tên cũ. Kết quả đúng trên tập test chủ yếu nhờ bối cảnh xung quanh.
- **Lớp W-235 ("Đường đôi") bị gán nhãn nhầm** trong dataset gốc: cả 5 mẫu thực chất là biển "Trẻ em" (W-225). Ứng dụng hiển thị W-235 là "Trẻ em".
- Một số mã lớp của dataset khác mã QCVN 41:2024: P-245a = W.245a, R-407a = I.407a, R-409 = I.409, R-425 = I.425, R-434 = I.434a.
- Leakage theo video vẫn còn một phần sau khi chia lại, nên mAP trên valid/test có thể cao hơn hiệu năng trên dữ liệu hoàn toàn mới.
- Tên tiếng Việt dựa trên QCVN 41:2024/BGTVT, một số tên được rút gọn (xem `_source` trong `class_names_vi.json`).
