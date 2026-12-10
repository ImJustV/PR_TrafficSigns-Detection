from nbbuild import build

CONFIG = r'''
import ast, json, warnings
from pathlib import Path
import numpy as np, pandas as pd, matplotlib.pyplot as plt, yaml
warnings.filterwarnings("ignore")

ROOT = Path.cwd().parent                               # thư mục nộp bài (chứa Project_3_Model)
ORIG = ROOT.parent / "PR_TrafficSigns-Detection"       # workspace gốc, chỉ đọc
DATA = next(p for p in [ROOT / "resources/dataset/Original_TrafficSign_ClusterSplit",
                        ORIG / "Datasets/Original_TrafficSign_ClusterSplit/Original_TrafficSign_ClusterSplit"]
            if (p / "data.yaml").exists())
RES = ROOT / "resources/results"
FIG = ROOT / "report/figures"; FIG.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({"figure.dpi": 110, "axes.grid": True, "grid.alpha": 0.3})
names = yaml.safe_load(open(DATA / "data.yaml", encoding="utf-8"))["names"]
print("DATA =", DATA, "| số lớp =", len(names))
'''

cells = [
("md", r'''
# 00 — Phân tích dữ liệu & Preprocessing bằng DINOv2 (chống Data Leakage)

**Mục tiêu**
1. Thống kê dataset biển báo giao thông Việt Nam (56 lớp, định dạng YOLO).
2. Làm rõ cấu trúc thật của dữ liệu: ảnh là **frame trích từ video** và mỗi frame có **5 bản augment của Roboflow**.
3. Trình bày bước preprocessing: trích **DINOv2 embedding → HDBSCAN clustering → chia split theo group** để giảm Data Leakage.
4. Kiểm chứng mức độ leakage còn lại (theo frame và theo video).

> Bước DINOv2 + chia split **đã chạy trên Google Colab (T4)**, notebook gốc có output nằm ở `original_colab_notebooks/B_DINOv2_ClusterSplit.ipynb`.
> Notebook này **dùng lại embedding đã lưu** (`resources/results/dinov2/original_dataset_embeds.npy`) và file chia split `splits.csv`, không chạy lại DINOv2 trừ khi đặt `RUN_DINO = True`.
'''),
("code", CONFIG),
("md", "## 1. Tổng quan dataset sau khi chia lại (cluster split)"),
("code", r'''
df = pd.read_csv(RES / "dinov2/splits.csv")
df["class_ids"] = df["class_ids"].apply(ast.literal_eval)
df["fname"] = df["image_path"].str.split("/").str[-1]
df["frame"] = df["fname"].str.split(".rf.").str[0]            # tên frame gốc trước hậu tố Roboflow
df["video"] = df["frame"].str.extract(r"^(.*?)_out\d+", expand=False).fillna(df["frame"])

# Đếm annotation thực tế trong thư mục label của từng split mới
rows = []
for split in ["train", "valid", "test"]:
    for f in (DATA / split / "labels").glob("*.txt"):
        for line in f.read_text().splitlines():
            if line.strip():
                rows.append((split, int(line.split()[0])))
ann = pd.DataFrame(rows, columns=["split", "cls"])
counts = ann.pivot_table(index="cls", columns="split", aggfunc="size", fill_value=0)[["train", "valid", "test"]]
counts.index = [names[i] for i in counts.index]
counts = counts.reindex(names).fillna(0).astype(int)
counts["total"] = counts.sum(axis=1)

print("Số ảnh theo split:", df["split_new"].value_counts().to_dict())
print("Tổng annotation:", int(counts["total"].sum()), "| ảnh không có object:", int((df["class_ids"].str.len() == 0).sum()))
counts.sort_values("total")
'''),
("code", r'''
c = counts.sort_values("total", ascending=False)
fig, ax = plt.subplots(figsize=(14, 4.5))
ax.bar(c.index, c["total"], color="0.35", edgecolor="black")
ax.axhline(100, ls="--", color="black", lw=1, label="ngưỡng 100 instance")
ax.set_yscale("log"); ax.set_ylabel("Số annotation (log)"); ax.set_title("Phân bố lớp (toàn bộ dataset)")
ax.tick_params(axis="x", rotation=90, labelsize=8); ax.legend()
plt.tight_layout(); plt.savefig(FIG / "00_class_distribution.png", dpi=200); plt.show()
print("Số lớp < 100 annotation:", int((counts["total"] < 100).sum()))
'''),
("md", r'''
## 2. Cấu trúc thật của dữ liệu: Roboflow augmentation và frame video

Tên file có dạng `IMG_4113-MOV_out0002_png_jpg.rf.<hash>.jpg`:
- `IMG_4113-MOV` → video gốc, `out0002` → số thứ tự frame trích ra;
- `.rf.<hash>` → hậu tố Roboflow; các ảnh có **cùng tiền tố** là các bản augment của **cùng một frame**.

Vì vậy số ảnh (9635) không phản ánh số mẫu **độc lập**.
'''),
("code", r'''
copies = df.groupby("frame").size()
print("Ảnh:", len(df), "| frame gốc:", df["frame"].nunique(), "| video/nguồn:", df["video"].nunique())
print("Số bản sao mỗi frame:", copies.value_counts().sort_index().to_dict())
print("Số frame mỗi video (median / max):", df.groupby("video")["frame"].nunique().median(), "/",
      df.groupby("video")["frame"].nunique().max())

uniq = []
for cid, cname in enumerate(names):
    sub = df[df["class_ids"].apply(lambda ids: cid in ids)]
    row = {"class": cname, "images": len(sub), "frames": sub["frame"].nunique(), "videos": sub["video"].nunique()}
    for s in ["train", "valid", "test"]:
        row[f"frames_{s}"] = sub.loc[sub["split_new"] == s, "frame"].nunique()
    uniq.append(row)
uniq = pd.DataFrame(uniq).sort_values("frames")
uniq.to_csv(RES / "dinov2/class_unique_frames.csv", index=False)
uniq.head(15)
'''),
("md", r'''
## 3. Trích đặc trưng bằng DINOv2

- Model: `facebook/dinov2-small` (ViT-S/14, self-supervised), **chỉ dùng làm feature extractor**, không train.
- Đầu vào: **toàn bộ ảnh** (không crop), qua `AutoImageProcessor` (resize + center crop 224, chuẩn hoá ImageNet).
- Đặc trưng: vector **CLS token** của lớp cuối, $\mathbf{z}\in\mathbb{R}^{384}$, chuẩn hoá L2: $\hat{\mathbf{z}} = \mathbf{z}/\lVert\mathbf{z}\rVert_2$.
- Khi đã chuẩn hoá, cosine similarity chính là tích vô hướng, và khoảng cách Euclid liên hệ trực tiếp:
  $\lVert\hat{\mathbf{z}}_i-\hat{\mathbf{z}}_j\rVert_2^2 = 2\,(1-\cos(\mathbf{z}_i,\mathbf{z}_j))$.

⚠️ Cell dưới **mặc định không chạy DINOv2** (`RUN_DINO = False`): khoảng 3 phút trên T4, cần tải model từ Hugging Face.
'''),
("code", r'''
RUN_DINO = False
EMB_PATH = RES / "dinov2/original_dataset_embeds.npy"

if RUN_DINO:
    import torch
    from PIL import Image
    from transformers import AutoImageProcessor, AutoModel
    device = "cuda" if torch.cuda.is_available() else "cpu"
    processor = AutoImageProcessor.from_pretrained("facebook/dinov2-small")
    dino = AutoModel.from_pretrained("facebook/dinov2-small").to(device).eval()
    feats = []
    with torch.no_grad():
        for i in range(0, len(df), 8):
            imgs = [Image.open(DATA / s / "images" / f).convert("RGB")
                    for s, f in zip(df["split_new"][i:i + 8], df["fname"][i:i + 8])]
            out = dino(**processor(images=imgs, return_tensors="pt").to(device))
            feats.append(torch.nn.functional.normalize(out.last_hidden_state[:, 0], dim=1).cpu().numpy())
    emb = np.concatenate(feats)
else:
    emb = np.load(EMB_PATH)

print("Embedding:", emb.shape, "| chuẩn L2 (5 dòng đầu):", np.linalg.norm(emb[:5], axis=1).round(4))
'''),
("md", r'''
## 4. Gom cụm HDBSCAN (tái hiện đúng tham số của notebook gốc)

`HDBSCAN(min_cluster_size=3, min_samples=2, metric="euclidean", cluster_selection_method="eom")` trên embedding đã chuẩn hoá.
HDBSCAN không cần chọn trước số cụm; điểm không thuộc cụm nào được gán nhãn `-1` (noise).
Ở notebook gốc **không có ngưỡng similarity tường minh** — mức "giống nhau" do mật độ (density) của HDBSCAN quyết định.
'''),
("code", r'''
import hdbscan
from sklearn.metrics import adjusted_rand_score

labels = hdbscan.HDBSCAN(min_cluster_size=3, min_samples=2, metric="euclidean",
                         cluster_selection_method="eom").fit_predict(emb)
print("Chạy lại  -> cụm:", len(set(labels) - {-1}), "| noise:", int((labels == -1).sum()))
print("Colab gốc -> cụm:", df.loc[df.cluster_id >= 0, "cluster_id"].nunique(), "| noise:", int((df.cluster_id == -1).sum()))
print("Adjusted Rand Index (chạy lại vs gốc):", round(adjusted_rand_score(df["cluster_id"], labels), 4))

# Từ đây dùng nhãn cụm GỐC (đã dùng để chia split)
cl = df[df.cluster_id >= 0].groupby("cluster_id")
purity = pd.DataFrame({"size": cl.size(), "n_frames": cl["frame"].nunique(), "n_videos": cl["video"].nunique()})
print("\nKích thước cụm phổ biến:", purity["size"].value_counts().head(5).to_dict())
print("Tỉ lệ cụm chỉ chứa 1 frame gốc (= các bản Roboflow của cùng frame):", round((purity.n_frames == 1).mean(), 3))
print("Tỉ lệ cụm chỉ chứa 1 video:", round((purity.n_videos == 1).mean(), 3))
'''),
("md", r'''
## 5. Trực quan hoá bằng UMAP

> Notebook gốc vẽ hai chiều đầu tiên của embedding nhưng ghi nhãn trục là "UMAP 1/2" (chưa thực sự chạy UMAP). Ở đây chạy **UMAP thật** (metric cosine).
'''),
("code", r'''
import umap
xy = umap.UMAP(n_neighbors=15, min_dist=0.1, metric="cosine", random_state=42).fit_transform(emb)

fig, axes = plt.subplots(1, 2, figsize=(14, 6))
noise = df["cluster_id"].values == -1
axes[0].scatter(xy[~noise, 0], xy[~noise, 1], s=3, c="0.6", label="thuộc cụm")
axes[0].scatter(xy[noise, 0], xy[noise, 1], s=14, marker="x", c="black", label="noise (-1)")
axes[0].set_title("DINOv2 + UMAP: cụm HDBSCAN và noise"); axes[0].legend()
for s, m, col in [("train", ".", "0.75"), ("valid", "^", "0.35"), ("test", "s", "black")]:
    k = df["split_new"].values == s
    axes[1].scatter(xy[k, 0], xy[k, 1], s=5 if s == "train" else 9, marker=m, c=col, label=s)
axes[1].set_title("DINOv2 + UMAP: phân bố theo split mới"); axes[1].legend()
for a in axes: a.set_xlabel("UMAP 1"); a.set_ylabel("UMAP 2")
plt.tight_layout(); plt.savefig(FIG / "00_umap_dinov2.png", dpi=200); plt.show()
'''),
("md", r'''
## 6. Chia split theo group (đã thực hiện trên Colab)

Mỗi cụm HDBSCAN là một **group**; mỗi ảnh noise là một group riêng (tổng 2069 group). Toàn bộ ảnh trong một group phải nằm chung một split.
Phân bổ group vào train/valid/test bằng **tìm kiếm ngẫu nhiên cục bộ** (30 lần khởi tạo × 3000 bước, seed 42; mỗi bước di chuyển 1 group hoặc hoán đổi 2 group, chỉ nhận nếu điểm phạt giảm). Hàm mục tiêu:

$$
J = \underbrace{20\sum_{s}(\rho_s-\tau_s)^2}_{\text{tỉ lệ split}}
 + \underbrace{200\sum_{s}\big[\max(0,\ell_s-\rho_s)^2+\max(0,\rho_s-u_s)^2\big]}_{\text{vượt khoảng cho phép}}
 + \underbrace{10\sum_{s}\sum_{c}\Big(\tfrac{n_{s,c}}{n_c}-\tau_s\Big)^2}_{\text{cân bằng lớp}}
 + \underbrace{P_{\text{coverage}}}_{\text{lớp thiếu ở split}}
$$

với $\tau=(0.7,0.2,0.1)$, $\rho_s$ là tỉ lệ ảnh của split $s$, $[\ell_s,u_s]$ = (0.65–0.75, 0.15–0.25, 0.08–0.15), $n_{s,c}$ là số ảnh chứa lớp $c$ trong split $s$.
$P_{\text{coverage}}$ phạt 30 điểm cho mỗi split thiếu lớp (với lớp có ≥3 group), và 40 điểm nếu lớp không có trong train.
Kết quả tốt nhất $J=7.113$ (xem notebook gốc). Ở đây chỉ nạp lại kết quả từ `splits.csv`.
'''),
("code", r'''
print("Tỉ lệ split mới:", df["split_new"].value_counts(normalize=True).round(3).to_dict())
miss = uniq[(uniq.frames_valid == 0) | (uniq.frames_test == 0)][["class", "frames", "frames_train", "frames_valid", "frames_test"]]
print("Các lớp thiếu ở valid hoặc test:")
miss
'''),
("md", "## 7. Kiểm chứng Data Leakage: split gốc của Roboflow và cluster split"),
("code", r'''
df["video_only"] = df["frame"].str.extract(r"^(.*?)_out\d+", expand=False)   # NaN với ảnh image_xxx

def overlap(col, key):
    g = df.dropna(subset=[key]).groupby(key)[col].nunique()
    return int((g > 1).sum()), len(g)

tab = pd.DataFrame([
    {"mức kiểm tra": lvl, "split gốc": "%d / %d" % overlap("split", key), "cluster split": "%d / %d" % overlap("split_new", key)}
    for lvl, key in [("group DINOv2", "group_id"), ("frame gốc (bản Roboflow)", "frame"), ("video (IMG_xxxx-MOV)", "video_only")]
])
print("Số group/frame/video xuất hiện ở > 1 split:")
tab
'''),
("code", r'''
# Nhóm ảnh 'image_xxx' (không có tên video): kiểm tra xem các số thứ tự liền kề có phải ảnh chụp liên tiếp không
df["is_video"] = df["frame"].str.contains(r"_out\d+", regex=True)
img = df[~df.is_video].drop_duplicates("frame").copy()
img["num"] = img["frame"].str.extract(r"image_(\d+)", expand=False).astype(float)
img = img.dropna(subset=["num"]).sort_values("num")
E = emb[img.index.values]
adj = (E[:-1] * E[1:]).sum(1)[np.diff(img["num"].values) == 1]          # cặp số liền kề n, n+1
rnd = (E[np.random.default_rng(0).permutation(len(E))] * E).sum(1)     # cặp ngẫu nhiên
print(f"Nhóm image_xxx: {img.frame.nunique()} frame | cosine cặp liền kề (median) = {np.median(adj):.3f} "
      f"| cặp ngẫu nhiên (median) = {np.median(rnd):.3f}")
print("Số frame image_xxx theo split:", img["split_new"].value_counts().to_dict())

# Độ tương đồng lớn nhất giữa mỗi ảnh valid/test với tập train (cosine trên DINOv2)
tr = df["split_new"].values == "train"
train_videos = set(df.loc[tr & df.is_video.values, "video"])
res = []
for s in ["valid", "test"]:
    k = df["split_new"].values == s
    sim = (emb[k] @ emb[tr].T).max(axis=1)
    sub = df.loc[k]
    kind = np.where(~sub.is_video, "chuỗi ảnh image_xxx",
                    np.where(sub.video.isin(train_videos), "frame của video đã có trong train", "frame của video chưa có trong train"))
    res.append(pd.DataFrame({"split": s, "max_sim": sim, "nhóm": kind}))
res = pd.concat(res)
print(res.groupby(["nhóm"])["max_sim"].describe()[["count", "mean", "50%", "min"]].round(3))
print("\nTỉ lệ ảnh valid/test có ảnh train với cosine ≥ 0.95:", round((res.max_sim >= 0.95).mean(), 3))
print("Tỉ lệ ảnh valid/test có cosine lớn nhất < 0.90 (tập con 'ít tương đồng' dùng ở notebook 04):",
      round((res.max_sim < 0.90).mean(), 3))
res.assign(fname=pd.concat([df.loc[df.split_new == s, "fname"] for s in ["valid", "test"]]).values) \
   .to_csv(RES / "dinov2/valtest_max_train_similarity.csv", index=False)

fig, ax = plt.subplots(figsize=(8, 4))
bins = np.linspace(res.max_sim.min(), 1, 40)
for (g, sty) in zip(["frame của video đã có trong train", "chuỗi ảnh image_xxx", "frame của video chưa có trong train"],
                    [dict(color="0.6", edgecolor="black"), dict(histtype="step", color="black", lw=1.5, hatch="//"),
                     dict(histtype="step", color="black", lw=2.5, ls="--")]):
    ax.hist(res.loc[res["nhóm"] == g, "max_sim"], bins=bins, label=g, **sty)
ax.axvline(0.90, color="black", lw=1, ls=":")
ax.set_xlabel("Cosine similarity lớn nhất tới ảnh train"); ax.set_ylabel("Số ảnh valid + test"); ax.legend(fontsize=8)
ax.set_title("Mức gần trùng giữa valid/test và train (DINOv2, toàn ảnh)")
plt.tight_layout(); plt.savefig(FIG / "00_nearest_train_similarity.png", dpi=200); plt.show()
'''),
("code", r'''
# Ví dụ trực quan: 3 frame của cùng 1 video nằm ở 3 split khác nhau
from PIL import Image
ex = df[df["video"] == "IMG_4017-MOV"].drop_duplicates("frame")
picks = [ex[ex.split_new == s].iloc[0] for s in ["train", "valid", "test"]]
fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
for a, p in zip(axes, picks):
    a.imshow(Image.open(DATA / p.split_new / "images" / p.fname)); a.axis("off")
    a.set_title(f"{p.split_new}: {p.frame.replace('_png_jpg', '')}", fontsize=10)
plt.tight_layout(); plt.savefig(FIG / "00_same_video_across_splits.png", dpi=200); plt.show()
'''),
("md", "## 8. Kết luận\n\n_(điền sau khi chạy)_"),
]

if __name__ == "__main__":
    build("../00_Preprocessing_DINOv2.ipynb", cells)
