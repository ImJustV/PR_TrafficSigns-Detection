from pathlib import Path
import nbformat
from nbbuild import build
from build_00 import CONFIG

HERE = Path(__file__).parent
ORIG_NB = HERE.parent / "original_colab_notebooks"

COMMON_IMPORTS = r'''
import os, time, cv2
import albumentations as A
RUNS = ORIG / "Colab Notebooks/result"
WORK = ROOT / "_work"; WORK.mkdir(exist_ok=True)

def show_history(files, title):
    """Đọc results.csv gốc (có thể gồm nhiều đoạn do resume) và vẽ mAP + loss theo epoch."""
    h = pd.concat([pd.read_csv(f) for f in files]); h.columns = h.columns.str.strip()
    best = h.loc[h["metrics/mAP50-95(B)"].idxmax()]
    print(f"Số epoch: {len(h)} | epoch tốt nhất (val mAP50-95): {int(best.epoch)} -> mAP50 = {best['metrics/mAP50(B)']:.4f}, "
          f"mAP50-95 = {best['metrics/mAP50-95(B)']:.4f} | epoch cuối: mAP50-95 = {h['metrics/mAP50-95(B)'].iloc[-1]:.4f}")
    fig, ax = plt.subplots(1, 2, figsize=(12, 3.5))
    ax[0].plot(h.epoch, h["metrics/mAP50(B)"], "k-", label="mAP50"); ax[0].plot(h.epoch, h["metrics/mAP50-95(B)"], "k--", label="mAP50-95")
    ax[1].plot(h.epoch, h["train/cls_loss"], "k-", label="train cls_loss"); ax[1].plot(h.epoch, h["val/cls_loss"], "k--", label="val cls_loss")
    for a in ax: a.set_xlabel("epoch"); a.legend()
    fig.suptitle(title); plt.tight_layout(); plt.show()
    return h

def show_args(path):
    a = yaml.safe_load(open(path))
    keys = ["model", "epochs", "batch", "imgsz", "optimizer", "lr0", "seed", "pretrained", "fliplr", "mosaic", "hsv_h", "hsv_s", "hsv_v", "close_mosaic", "resume"]
    return pd.Series({k: a.get(k) for k in keys}, name=Path(path).parent.name).to_frame()
'''

# ------------------------------------------------------------------ 01
nb01 = [
("md", r'''
# 01 — Experiment 1: Tăng cường tương phản cục bộ bằng CLAHE ("Localized Color Enhancement")

**Mục tiêu.** Làm nổi bật vùng biển báo (viền đỏ, nền xanh/vàng) trong ảnh ngược sáng, thiếu sáng hoặc mờ, để model phân biệt tốt hơn các lớp có hình dạng giống nhau.

**Giả thuyết.** Cân bằng histogram *cục bộ* (theo từng ô nhỏ) tăng độ tương phản của biển báo nhỏ, ở xa mà không làm cháy sáng toàn ảnh như cân bằng histogram toàn cục → tăng mAP, nhất là với lớp khó.

**Phương pháp thực tế đã cài đặt (kiểm chứng từ code).**
- Dùng `albumentations.CLAHE` (tham số mặc định: `clip_limit` ngẫu nhiên trong [1, 4], `tile_grid_size = 8×8`), `p = 1.0`, chèn vào pipeline augmentation của Ultralytics bằng cách thay hàm khởi tạo lớp `Albumentations` (monkey-patch).
- CLAHE của Albumentations với ảnh 3 kênh: đổi sang không gian **LAB**, chỉ cân bằng kênh **L (độ sáng)**, giữ nguyên a, b rồi đổi ngược lại. Vì vậy phương pháp thực chất là **tăng tương phản độ sáng cục bộ**, không trực tiếp biến đổi màu.
- Pipeline Ultralytics đưa ảnh ở dạng **BGR** vào Albumentations (không đổi kênh), nên kênh L được tính trên ảnh đã hoán đổi R↔B — chi tiết cài đặt cần ghi nhận.
- Albumentations của Ultralytics **chỉ chạy khi train**; ảnh validation/test/inference **không** được CLAHE (xem notebook 04 để so sánh có/không CLAHE lúc inference).
- Khác Baseline: khởi tạo từ **`yolov8s.pt` (pretrained COCO)** và **`fliplr = 0.0`** → kết quả bị trộn lẫn (confound) nhiều yếu tố.

**Công thức CLAHE (cho mỗi ô $t$ của kênh L, $L$ mức xám, $N_t$ pixel).**
1. Histogram $h_t(k)$, giới hạn: $\beta = \text{clip\_limit}\cdot\frac{N_t}{L}$, phần vượt $E=\sum_k \max(0,h_t(k)-\beta)$ được chia đều: $\tilde h_t(k)=\min(h_t(k),\beta)+E/L$.
2. Hàm ánh xạ: $T_t(v)=\left\lfloor (L-1)\sum_{k=0}^{v}\tilde h_t(k)/N_t \right\rfloor$.
3. Giá trị pixel cuối cùng = **nội suy song tuyến tính** giữa ánh xạ của 4 ô lân cận (tránh hiện tượng "đường ranh giới ô").
'''),
("code", CONFIG),
("code", COMMON_IMPORTS),
("md", "## 1. Minh hoạ trước / sau CLAHE (ảnh valid tối nhất)"),
("code", r'''
clahe = A.CLAHE(clip_limit=(2.0, 2.0), tile_grid_size=(8, 8), p=1.0)   # cố định 2.0 để minh hoạ / inference
cands = []
for lf in sorted((DATA / "valid/labels").glob("*.txt"))[::5]:            # 1 ảnh / frame (bản Roboflow lặp 5 lần)
    rows = [l.split() for l in lf.read_text().splitlines() if l.strip()]
    if rows:
        im = cv2.imread(str(DATA / "valid/images" / (lf.stem + ".jpg")))
        cands.append((im.mean(), lf.stem, rows))
cands.sort()
fig, axes = plt.subplots(3, 4, figsize=(16, 10))
for r, (_, stem_, rows) in enumerate(cands[:3]):
    bgr = cv2.imread(str(DATA / "valid/images" / (stem_ + ".jpg"))); H, W = bgr.shape[:2]
    out = clahe(image=bgr)["image"]                                      # giống lúc train: đưa thẳng ảnh BGR
    c, x, y, w, h = map(float, max(rows, key=lambda q: float(q[3]) * float(q[4])))
    pad = 0.3
    x1, y1 = int(max(0, (x - w / 2 - pad * w) * W)), int(max(0, (y - h / 2 - pad * h) * H))
    x2, y2 = int(min(W, (x + w / 2 + pad * w) * W)), int(min(H, (y + h / 2 + pad * h) * H))
    for k, (img, t) in enumerate([(bgr, "gốc"), (out, "CLAHE")]):
        rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        axes[r, k].imshow(rgb); axes[r, k].set_title(f"{t} — {names[int(c)]}"); axes[r, k].axis("off")
        axes[r, 2 + k].imshow(rgb[y1:y2, x1:x2]); axes[r, 2 + k].set_title(f"crop biển báo — {t}"); axes[r, 2 + k].axis("off")
plt.tight_layout(); plt.savefig(FIG / "01_clahe_before_after.png", dpi=200); plt.show()
'''),
("code", r'''
# Histogram kênh L trước / sau (ảnh đầu tiên ở trên)
bgr = cv2.imread(str(DATA / "valid/images" / (cands[0][1] + ".jpg")))
L0 = cv2.cvtColor(bgr, cv2.COLOR_RGB2LAB)[:, :, 0]                       # cùng phép đổi màu Albumentations đã dùng
L1 = cv2.cvtColor(clahe(image=bgr)["image"], cv2.COLOR_RGB2LAB)[:, :, 0]
plt.figure(figsize=(7, 3))
plt.hist(L0.ravel(), bins=64, color="0.6", label="gốc"); plt.hist(L1.ravel(), bins=64, histtype="step", color="black", lw=1.5, label="CLAHE")
plt.xlabel("giá trị kênh L"); plt.ylabel("số pixel"); plt.legend(); plt.title("Phân bố độ sáng trước/sau CLAHE")
plt.tight_layout(); plt.savefig(FIG / "01_clahe_histogram.png", dpi=200); plt.show()
'''),
("md", r'''
## 2. Cấu hình train (đã chạy trên Colab — Tesla T4)

⚠️ **Cell train không chạy lại** (`RUN_TRAIN = False`): ~3.6 giờ trên T4 cho 71 epoch đầu + ~1.5 giờ resume, cần GPU ≥ 10 GB với `batch = 16`.
Code dưới đây là nguyên văn cấu hình đã dùng; output gốc ở `original_colab_notebooks/F_EXP1_CLAHE_run1.ipynb` và `G_EXP1_CLAHE_resume.ipynb`.
'''),
("code", r'''
RUN_TRAIN = False
if RUN_TRAIN:
    from ultralytics import YOLO
    from ultralytics.data.augment import Albumentations
    if not hasattr(Albumentations, "_original_init"):
        Albumentations._original_init = Albumentations.__init__

    def modified_init(self, p=1.0, transforms=None, flip_idx=None):
        if transforms is None:                       # chỉ thay danh sách transform mặc định của Ultralytics
            transforms = [A.Blur(p=0.01), A.MedianBlur(p=0.01), A.ToGray(p=0.01),
                          A.CLAHE(p=1.0),            # CLAHE luôn được áp khi train
                          A.RandomBrightnessContrast(p=0.0), A.RandomGamma(p=0.0),
                          A.ImageCompression(quality_range=(75, 100), p=0.0)]
        Albumentations._original_init(self, p=p, transforms=transforms, flip_idx=flip_idx)

    Albumentations.__init__ = modified_init
    YOLO("yolov8s.pt").train(data=str(DATA / "data.yaml"), imgsz=640, epochs=100, batch=16, fliplr=0.0, workers=8)

show_args(RUNS / "CLAHE_ColorEnhancerEXP1.1/args.yaml")
'''),
("md", "## 3. Kết quả train gốc (từ `results.csv`)"),
("code", r'''
h1 = show_history([RUNS / "CLAHE_ColorEnhancerEXP1.1/results.csv",
                   RUNS / "CLAHE_ColorEnhancerEXP1.1/CLAHE_Resume_Train/train-6/results.csv"],
                  "EXP1 — CLAHE (run 1: epoch 1–71, resume: epoch 72–100)")
'''),
("md", r'''
## 4. Nhận xét

- Đánh giá thống nhất (val/test, có/không CLAHE lúc inference, bootstrap CI) nằm ở **`04_Evaluation.ipynb`**.
- **Hạn chế:** (1) khác Baseline đồng thời ở 3 yếu tố (CLAHE, pretrained COCO, fliplr=0) nên không tách được đóng góp riêng của CLAHE; (2) CLAHE chỉ áp lúc train; (3) chỉ 1 lần chạy (1 seed); (4) run bị ngắt ở epoch 71 và resume — `best.pt` của run 1 chưa được strip optimizer (67 MB).
'''),
]

# ------------------------------------------------------------------ 02
src = nbformat.read(ORIG_NB / "H_EXP2_CopyPaste.ipynb", 4).cells[5].source
reps = [
    ('DATASET_ROOT = Path(\n    "/content/Data/Original_TrafficSign_ClusterSplit"\n)',
     'DATASET_ROOT = DATA   # Colab: /content/Data/Original_TrafficSign_ClusterSplit (chỉ đọc)'),
    ('OUTPUT_ROOT = Path(\n    "/content/Data/Rare_CopyPaste_Augmentation"\n)',
     'OUTPUT_ROOT = WORK / "Rare_CopyPaste_Augmentation"   # Colab: /content/Data/Rare_CopyPaste_Augmentation'),
    ('    shutil.copy2(\n        image_path,\n        OUTPUT_IMAGES / image_path.name\n    )',
     '    os.link(image_path, OUTPUT_IMAGES / image_path.name)   # bản local: hard-link thay vì copy (không tốn dung lượng)'),
]
for old, new in reps:
    assert src.count(old) == 1, old
    src = src.replace(old, new)

nb02 = [
("md", r'''
# 02 — Experiment 2: Copy-Paste Augmentation cho lớp hiếm (Feather Blending)

**Mục tiêu.** Giảm mất cân bằng lớp: tăng số instance của các lớp hiếm trong **tập train**.

**Giả thuyết.** Cho model thấy lớp hiếm ở nhiều bối cảnh nền khác nhau → tăng recall/AP của lớp hiếm mà không ảnh hưởng lớp phổ biến.

**Phương pháp (đúng như code đã chạy).**
1. Đếm instance theo lớp trong train; **lớp hiếm** = lớp có ≤ 100 instance (`RARE_THRESHOLD`), mục tiêu nâng lên 100 (`TARGET_COUNT`).
2. Cắt **nguyên hình chữ nhật bounding box** của lớp hiếm (không dùng mask phân đoạn).
3. Chọn ảnh nền trong train (khác ảnh nguồn), ưu tiên ảnh **ít annotation** (sắp theo số object hiếm, số object); mỗi nền dùng tối đa 5 lần, mỗi object nguồn tối đa 10 lần.
4. Đổi kích thước: hệ số $s=\frac{H_{dst}}{H_{src}}\cdot u,\; u\sim U(0.8,1.2)$, giới hạn tối đa 25% chiều rộng/cao ảnh.
5. Đặt ngẫu nhiên (tối đa 80 lần thử) sao cho phần giao với mọi box có sẵn ≤ 2% diện tích box mới.
6. **Feather Blending:** mặt nạ alpha giảm tuyến tính trong dải viền $B=10$ px rồi làm mượt Gaussian (kernel 15, σ = 5); crop được trộn nhẹ với bản blur 3×3 (85% / 15%).
7. Thêm nhãn YOLO mới cho box vừa dán; ảnh sinh ra **chỉ** nằm trong train → valid/test không bị ảnh hưởng.

**Công thức trộn.** Với $d$ là khoảng cách (pixel) tới mép gần nhất của vùng dán:
$$\alpha_0(d)=\min\!\Big(1,\frac{d+1}{B+1}\Big),\qquad \alpha=G_{15,\sigma=5}*\alpha_0,\qquad I_{out}=\alpha\, I_{obj}+(1-\alpha)\, I_{bg}.$$
'''),
("code", CONFIG),
("code", COMMON_IMPORTS),
("md", r'''
## 1. Sinh dữ liệu Copy-Paste (tái hiện trên máy local, chỉ CPU)

Code dưới là **nguyên văn** cell của notebook Colab, chỉ thay 3 chỗ: đường dẫn dataset (chỉ đọc), thư mục output (`_work/`, không nộp), và **hard-link** ảnh train gốc thay vì copy.
Seed = 42 → nếu tái hiện đúng, số ảnh sinh ra phải là **1627** như trên Colab.
'''),
("code", src),
("md", "## 2. Kiểm tra chất lượng dữ liệu sinh ra"),
("code", r'''
log = pd.read_csv(OUTPUT_ROOT / "copy_paste_log.csv")
print("Ảnh sinh ra (local):", len(log), "| Colab: 1627 ->", "KHỚP" if len(log) == 1627 else "KHÁC")

# 1) Nhãn hợp lệ: toạ độ trong [0, 1], box không rỗng
bad = 0
for f in (OUTPUT_ROOT / "train/labels").glob("cp_*.txt"):
    for line in f.read_text().splitlines():
        v = np.array(line.split()[1:], float)
        bad += int(not ((v >= 0).all() and (v <= 1).all() and v[2] > 0 and v[3] > 0))
print("Dòng nhãn không hợp lệ trong ảnh sinh:", bad)

# 2) Nguồn thật sự đa dạng tới đâu? Đếm FRAME gốc (bỏ hậu tố Roboflow) của object nguồn
log["src_frame"] = log["source_image"].str.split(".rf.").str[0]
div = log.groupby("class_id").agg(generated=("output_image", "size"), source_images=("source_image", "nunique"),
                                  source_frames=("src_frame", "nunique"))
div.index = [names[i] for i in div.index]
div.sort_values("source_frames").head(12)
'''),
("code", r'''
dist = pd.read_csv(OUTPUT_ROOT / "class_distribution.csv")
rare = dist[dist["Rare"]].sort_values("Original")
x = np.arange(len(rare))
fig, ax = plt.subplots(figsize=(14, 4))
ax.bar(x - 0.2, rare["Original"], 0.4, color="0.75", edgecolor="black", label="trước")
ax.bar(x + 0.2, rare["Final"], 0.4, color="white", edgecolor="black", hatch="//", label="sau Copy-Paste")
ax.axhline(100, ls="--", color="black", lw=1)
ax.set_xticks(x); ax.set_xticklabels(rare["Class"], rotation=90); ax.set_ylabel("số instance (train)")
ax.set_title("Lớp hiếm trước / sau Copy-Paste"); ax.legend()
plt.tight_layout(); plt.savefig(FIG / "02_rare_class_before_after.png", dpi=200); plt.show()
'''),
("code", r'''
# Ví dụ ảnh sinh: khung toàn ảnh + phóng to vùng dán để thấy Feather Blending
ex = log.groupby("class_id").head(1).head(4)
fig, axes = plt.subplots(2, 4, figsize=(16, 7))
for k, (_, r) in enumerate(ex.iterrows()):
    im = cv2.cvtColor(cv2.imread(str(OUTPUT_ROOT / "train/images" / r.output_image)), cv2.COLOR_BGR2RGB); H, W = im.shape[:2]
    xc, yc, bw, bh = eval(r.pasted_bbox) if isinstance(r.pasted_bbox, str) else r.pasted_bbox
    x1, y1, x2, y2 = int((xc - bw / 2) * W), int((yc - bh / 2) * H), int((xc + bw / 2) * W), int((yc + bh / 2) * H)
    full = im.copy(); cv2.rectangle(full, (x1, y1), (x2, y2), (255, 255, 255), 3); cv2.rectangle(full, (x1, y1), (x2, y2), (0, 0, 0), 1)
    axes[0, k].imshow(full); axes[0, k].set_title(f"dán {names[int(r.class_id)]}"); axes[0, k].axis("off")
    m = max(x2 - x1, y2 - y1)
    axes[1, k].imshow(im[max(0, y1 - m):y2 + m, max(0, x1 - m):x2 + m]); axes[1, k].set_title("phóng to vùng dán"); axes[1, k].axis("off")
plt.tight_layout(); plt.savefig(FIG / "02_copy_paste_examples.png", dpi=200); plt.show()
'''),
("md", r'''
## 3. Cấu hình train (đã chạy trên Colab — Tesla T4)

⚠️ **Không chạy lại** (`RUN_TRAIN = False`, ~4.2 giờ trên T4). Train **từ scratch** (`yolov8s.yaml`), cấu hình mặc định khác giống Baseline (fliplr = 0.5, seed 0).
'''),
("code", r'''
RUN_TRAIN = False
if RUN_TRAIN:
    from ultralytics import YOLO
    YOLO("yolov8s.yaml").train(data=str(OUTPUT_ROOT / "data.yaml"), epochs=100, imgsz=640, batch=16)
show_args(RUNS / "RareClasses_OversamplingEXP1.2/train/args.yaml")
'''),
("code", r'''
h2 = show_history([RUNS / "RareClasses_OversamplingEXP1.2/train/results.csv"], "EXP2 — Copy-Paste lớp hiếm")
'''),
("md", r'''
## 4. Nhận xét

- Đánh giá thống nhất và theo từng lớp hiếm: **`04_Evaluation.ipynb`**.
- **Hạn chế:** (1) dán nguyên hình chữ nhật bbox (kèm nền của ảnh nguồn), vị trí ngẫu nhiên — có thể không thực tế (biển ở giữa đường, trên trời); (2) "số object nguồn" bị đếm theo **ảnh** nên 5 bản Roboflow của **một** frame được coi là 5 nguồn — các lớp P-245a, W-235, W-219, P-128 thực chất chỉ nhân bản 1–2 biển báo thật; (3) không đổi góc nhìn/ánh sáng của object dán; (4) chỉ 1 lần chạy.
'''),
]

# ------------------------------------------------------------------ 03
nb03 = [
("md", r'''
# 03 — Experiment 3: Kết hợp Copy-Paste (EXP2) + CLAHE (EXP1)

**Mục tiêu.** Kiểm tra hai kỹ thuật có **bổ trợ** nhau không: Copy-Paste xử lý thiếu mẫu lớp hiếm, CLAHE xử lý tương phản.

**Thứ tự thực hiện (theo code).**
1. **Offline – một lần:** sinh dữ liệu Copy-Paste — code **giống hệt từng ký tự** với EXP2 (đã kiểm tra ở cell dưới), seed 42 → cùng 1627 ảnh sinh.
2. **Online – mỗi batch khi train:** CLAHE (`p = 1.0`) trong pipeline augmentation của Ultralytics, áp lên **mọi** ảnh train, kể cả ảnh đã dán.

**Lưu ý về tính "kết hợp".** EXP3 train **từ scratch** với `fliplr = 0.5` và `seed = 42`, trong khi EXP1 dùng pretrained COCO và `fliplr = 0`. Vì vậy EXP3 là *Copy-Paste + CLAHE trên cấu hình của EXP2*, không phải phép cộng đúng nghĩa của toàn bộ cấu hình EXP1 và EXP2.
'''),
("code", CONFIG),
("code", COMMON_IMPORTS),
("code", r'''
import nbformat
o = ROOT / "Project_3_Model/original_colab_notebooks"
cp2 = nbformat.read(o / "H_EXP2_CopyPaste.ipynb", 4).cells[5].source
cp3 = nbformat.read(o / "I_EXP3_Combined_autoresume.ipynb", 4).cells[5].source
print("Code Copy-Paste EXP3 giống hệt EXP2:", cp2 == cp3)
'''),
("md", "## 1. Minh hoạ: ảnh đã Copy-Paste trước / sau CLAHE"),
("code", r'''
cp_dir = WORK / "Rare_CopyPaste_Augmentation/train/images"
if cp_dir.exists():
    clahe = A.CLAHE(clip_limit=(2.0, 2.0), tile_grid_size=(8, 8), p=1.0)
    files = sorted(cp_dir.glob("cp_*.jpg"))[:3]
    fig, axes = plt.subplots(len(files), 2, figsize=(10, 4 * len(files)))
    for r, f in enumerate(files):
        bgr = cv2.imread(str(f))
        axes[r, 0].imshow(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)); axes[r, 0].set_title("Copy-Paste"); axes[r, 0].axis("off")
        axes[r, 1].imshow(cv2.cvtColor(clahe(image=bgr)["image"], cv2.COLOR_BGR2RGB)); axes[r, 1].set_title("Copy-Paste + CLAHE"); axes[r, 1].axis("off")
    plt.tight_layout(); plt.savefig(FIG / "03_combined_example.png", dpi=200); plt.show()
else:
    print("Chạy notebook 02 trước để sinh dữ liệu Copy-Paste trong _work/.")
'''),
("md", r'''
## 2. Cấu hình train (đã chạy trên Colab — Tesla T4)

⚠️ **Không chạy lại** (`RUN_TRAIN = False`, ~2.4 giờ trên T4, có tự động resume khi Colab ngắt phiên). Output gốc: `original_colab_notebooks/I_EXP3_Combined_autoresume.ipynb`.
'''),
("code", r'''
RUN_TRAIN = False
if RUN_TRAIN:
    from ultralytics import YOLO
    from ultralytics.data.augment import Albumentations
    if not hasattr(Albumentations, "_original_init"):
        Albumentations._original_init = Albumentations.__init__

    def modified_init(self, p=1.0, transforms=None, flip_idx=None):
        if transforms is None:
            transforms = [A.Blur(p=0.01), A.MedianBlur(p=0.01), A.ToGray(p=0.01), A.CLAHE(p=1.0),
                          A.RandomBrightnessContrast(p=0.0), A.RandomGamma(p=0.0),
                          A.ImageCompression(quality_range=(75, 100), p=0.0)]
        Albumentations._original_init(self, p=p, transforms=transforms, flip_idx=flip_idx)

    Albumentations.__init__ = modified_init
    YOLO("yolov8s.yaml").train(data=str(WORK / "Rare_CopyPaste_Augmentation/data.yaml"),
                               epochs=100, imgsz=640, batch=16, seed=42)
show_args(RUNS / "CLAHE&RareClassesAugementationEXP2.0/train/args.yaml")
'''),
("code", r'''
h3 = show_history([RUNS / "CLAHE&RareClassesAugementationEXP2.0/train/results.csv"], "EXP3 — Copy-Paste + CLAHE")
'''),
("md", r'''
## 3. Nhận xét

- So sánh với EXP1/EXP2/Baseline và kiểm định bootstrap: **`04_Evaluation.ipynb`**.
- **Hạn chế:** khác seed (42 so với 0), không dùng pretrained như EXP1; CLAHE chỉ lúc train; `best.pt` chưa strip optimizer (67 MB, do resume); 1 lần chạy.
'''),
]

if __name__ == "__main__":
    build(HERE.parent / "01_Localized_Color_CLAHE.ipynb", nb01)
    build(HERE.parent / "02_Copy_Paste_RareClass.ipynb", nb02)
    build(HERE.parent / "03_Combined.ipynb", nb03)
