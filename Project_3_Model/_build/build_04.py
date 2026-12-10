from nbbuild import build
from build_00 import CONFIG

cells = [
("md", r'''
# 04 — Đánh giá thống nhất, so sánh thực nghiệm và chọn model

**Phạm vi (phương án b — không train lại):** dùng lại weights đã train trên Colab, đánh giá lại **cùng một cách** cho mọi run.

| Run | Weights | Ghi chú cấu hình train (từ `args.yaml`) |
|---|---|---|
| Baseline | `Baseline_Leakage_Fix/weights/best.pt` | YOLOv8s từ scratch, fliplr=0.5, seed 0 |
| EXP1 — CLAHE | `CLAHE_ColorEnhancerEXP1.1/weights/best.pt` (run 1, ep ≤71) và `.../CLAHE_Resume_Train/train-6/weights/last.pt` (ep 100) | **COCO-pretrained**, **fliplr=0.0**, seed 0, có resume |
| EXP2 — Copy-Paste | `RareClasses_OversamplingEXP1.2/train/weights/best.pt` | scratch, fliplr=0.5, seed 0 |
| EXP3 — Kết hợp | `CLAHE&RareClassesAugementationEXP2.0/train/weights/best.pt` | scratch, fliplr=0.5, **seed 42**, có resume |

**Nguyên tắc:** chọn model/biến thể **chỉ dựa trên Validation**; Test chỉ dùng để báo cáo cuối.
Các thí nghiệm **không hoàn toàn công bằng** (khác khởi tạo, fliplr, seed) — mọi kết luận ở đây là tương quan, không phải nhân quả.

Nội dung: (1) mAP chính thức trên val/test · (2) CLAHE lúc inference · (3) tập con dedup / low-sim · (4) lớp hiếm theo số frame thật · (5) nhầm lẫn cặp biển đối xứng (fliplr) · (6) Bootstrap CI theo frame · (7) tốc độ & chọn model.
'''),
("code", CONFIG),
("code", r'''
import os, re, pickle, time, cv2
import albumentations as A
from ultralytics import YOLO
from ultralytics.utils.metrics import DetMetrics, ap_per_class

RUNS = ORIG / "Colab Notebooks/result"
WEIGHTS = {
    "Baseline":  RUNS / "Baseline_Leakage_Fix/weights/best.pt",
    "EXP1_best": RUNS / "CLAHE_ColorEnhancerEXP1.1/weights/best.pt",
    "EXP1_last": RUNS / "CLAHE_ColorEnhancerEXP1.1/CLAHE_Resume_Train/train-6/weights/last.pt",
    "EXP2":      RUNS / "RareClasses_OversamplingEXP1.2/train/weights/best.pt",
    "EXP3":      RUNS / "CLAHE&RareClassesAugementationEXP2.0/train/weights/best.pt",
}
CLAHE_RUNS = ["EXP1_best", "EXP1_last", "EXP3"]          # các model được train với CLAHE
WORK = ROOT / "_work"                                    # thư mục tạm, KHÔNG nộp
STATS = RES / "eval_v2/stats"; STATS.mkdir(parents=True, exist_ok=True)
OUT = RES / "eval_v2"
for k, w in WEIGHTS.items():
    print(f"{k:10s}", w.exists(), f"{w.stat().st_size / 1e6:.1f} MB")
'''),
("md", r'''
## 0. Chuẩn bị "view" dữ liệu đánh giá

Ultralytics ghi file `labels.cache` cạnh thư mục label. Để **không ghi gì vào dataset gốc**, tạo bản view bằng **hard-link** (không tốn dung lượng) trong `_work/`.
Bản view thứ hai áp **CLAHE** lên ảnh valid/test, lưu PNG (không nén mất mát), dùng đúng `A.CLAHE` như lúc train nhưng **cố định `clip_limit = 2.0`**, `tile_grid_size = 8×8`.
Ảnh được đọc ở dạng BGR giống pipeline Ultralytics lúc train.
'''),
("code", r'''
CLAHE = A.CLAHE(clip_limit=(2.0, 2.0), tile_grid_size=(8, 8), p=1.0)

def link_or_copy(src, dst):
    try:
        os.link(src, dst)
    except OSError:
        import shutil; shutil.copy2(src, dst)

def make_view(dst, clahe=False):
    for s in ["valid", "test"]:
        (dst / s / "images").mkdir(parents=True, exist_ok=True); (dst / s / "labels").mkdir(parents=True, exist_ok=True)
        for lf in (DATA / s / "labels").glob("*.txt"):
            if not (dst / s / "labels" / lf.name).exists():
                link_or_copy(lf, dst / s / "labels" / lf.name)
        for im in (DATA / s / "images").glob("*.jpg"):
            t = dst / s / "images" / (im.stem + (".png" if clahe else ".jpg"))
            if t.exists():
                continue
            if clahe:
                cv2.imwrite(str(t), CLAHE(image=cv2.imread(str(im)))["image"])
            else:
                link_or_copy(im, t)
    yaml.safe_dump({"path": str(dst), "train": "valid/images", "val": "valid/images", "test": "test/images",
                    "names": dict(enumerate(names))}, open(dst / "data.yaml", "w"), sort_keys=False)
    return dst

t0 = time.time()
VIEWS = {"orig": make_view(WORK / "dataset_view"), "clahe": make_view(WORK / "dataset_clahe", clahe=True)}
print({k: len(list((v / "valid/images").iterdir())) for k, v in VIEWS.items()}, f"{time.time() - t0:.0f}s")
'''),
("md", r'''
## 1. Đánh giá chính thức bằng `model.val()`

Cấu hình chung: `imgsz=640, conf=0.001, iou=0.7, batch=8` (mặc định của Ultralytics khi val).
Để tính được mAP trên **tập con** và **bootstrap**, ta "nghe lén" thống kê từng ảnh (`tp`, `conf`, `pred_cls`, `target_cls`) ngay trong validator chính thức (không tự cài lại cách match).
Kết quả được cache trong `resources/results/eval_v2/stats/*.pkl`; nếu cache đã có thì không chạy lại.

⚠️ Lần chạy đầu mất khoảng 30–40 phút trên RTX 3050 Laptop (4 GB).
'''),
("code", r'''
_CAP = []
if not hasattr(DetMetrics, "_orig_update_stats"):
    DetMetrics._orig_update_stats = DetMetrics.update_stats

def _capture(self, stat):
    _CAP.append({k: stat[k] for k in ("tp", "conf", "pred_cls", "target_cls", "im_name")})
    return DetMetrics._orig_update_stats(self, stat)

DetMetrics.update_stats = _capture

def run_val(run, variant, split):
    f = STATS / f"{run}_{variant}_{split}.pkl"
    if f.exists():
        return pickle.load(open(f, "rb"))
    _CAP.clear()
    m = YOLO(str(WEIGHTS[run])).val(data=str(VIEWS[variant] / "data.yaml"), split="val" if split == "valid" else "test",
                                   imgsz=640, batch=8, workers=0, plots=False, verbose=False,
                                   project=str(WORK / "val_runs"), name=f"{run}_{variant}_{split}", exist_ok=True)
    out = {"summary": dict(m.results_dict), "speed": dict(m.speed), "per_image": list(_CAP)}
    pickle.dump(out, open(f, "wb"))
    return out

JOBS = [(r, "orig", s) for r in WEIGHTS for s in ["valid", "test"]] + [(r, "clahe", s) for r in CLAHE_RUNS for s in ["valid", "test"]]
R = {}
for job in JOBS:
    t0 = time.time(); R[job] = run_val(*job)
    print(job, {k.split("/")[-1]: round(v, 4) for k, v in R[job]["summary"].items() if "mAP" in k}, f"{time.time() - t0:.0f}s")
'''),
("code", r'''
def table(variant_of):
    rows = []
    for run, var in variant_of.items():
        for s in ["valid", "test"]:
            d = R[(run, var, s)]["summary"]
            rows.append({"run": run, "input": var, "split": s, "P": d["metrics/precision(B)"], "R": d["metrics/recall(B)"],
                         "mAP50": d["metrics/mAP50(B)"], "mAP50-95": d["metrics/mAP50-95(B)"]})
    return pd.DataFrame(rows).pivot_table(index=["run", "input"], columns="split", values=["mAP50", "mAP50-95", "P", "R"]).round(4)

all_variants = pd.concat([table({r: "orig" for r in WEIGHTS}), table({r: "clahe" for r in CLAHE_RUNS})]).sort_index()
all_variants.to_csv(OUT / "official_all_variants.csv")
all_variants
'''),
("md", r'''
## 2. Chọn biến thể theo Validation

- **EXP1:** chọn giữa `best.pt` (run 1, epoch tốt nhất ≤ 71) và `last.pt` (epoch 100 sau resume).
- **EXP1, EXP3:** chọn ảnh đầu vào gốc hay có CLAHE lúc inference.

Tiêu chí: **mAP50-95 trên valid** (cột test chỉ để tham khảo, không dùng để chọn).
'''),
("code", r'''
val_score = {(r, v): R[(r, v, "valid")]["summary"]["metrics/mAP50-95(B)"] for (r, v, s) in R if s == "valid"}
for k, v in sorted(val_score.items()):
    print(f"{k[0]:10s} {k[1]:6s} val mAP50-95 = {v:.4f}")

exp1_choice = max([("EXP1_best", "orig"), ("EXP1_best", "clahe"), ("EXP1_last", "orig"), ("EXP1_last", "clahe")], key=val_score.get)
exp3_choice = max([("EXP3", "orig"), ("EXP3", "clahe")], key=val_score.get)
SELECTED = {"Baseline": ("Baseline", "orig"), "EXP1": exp1_choice, "EXP2": ("EXP2", "orig"), "EXP3": exp3_choice}
print("\nBiến thể được chọn theo valid:", SELECTED)
'''),
("md", r'''
## 3. Tập con ít bị leakage

Tính lại mAP từ thống kê từng ảnh (cùng hàm `ap_per_class` của Ultralytics):
- **full**: toàn bộ split — kiểm tra khớp với số chính thức;
- **dedup**: mỗi frame gốc chỉ giữ **1** ảnh (bỏ 4 bản augment Roboflow còn lại);
- **low-sim**: chỉ giữ ảnh có **cosine DINOv2 lớn nhất tới tập train < 0.90** (ít giống train nhất; tính ở notebook 00).

> Ban đầu dự định dùng tập "video chưa có trong train", nhưng notebook 00 cho thấy nhóm ảnh `image_xxx` cũng là chuỗi ảnh liên tiếp và gần trùng với train, tập đó chỉ còn ~11 ảnh thực sự sạch → thay bằng tiêu chí độ tương đồng.
'''),
("code", r'''
sp = pd.read_csv(RES / "dinov2/splits.csv")
sp["stem"] = sp["image_path"].str.split("/").str[-1].str.rsplit(".", n=1).str[0]
sp["frame"] = sp["stem"].str.split(".rf.").str[0]
sp["video"] = sp["frame"].str.extract(r"^(.*?)_out\d+", expand=False).fillna(sp["frame"])
FRAME = dict(zip(sp.stem, sp.frame))
ms = pd.read_csv(RES / "dinov2/valtest_max_train_similarity.csv")
MAXSIM = dict(zip(ms["fname"].str.rsplit(".", n=1).str[0], ms["max_sim"]))

def stem(name):
    return Path(name).stem

def mean_ap(recs):
    tp = np.concatenate([r["tp"] for r in recs]); conf = np.concatenate([r["conf"] for r in recs])
    pc = np.concatenate([r["pred_cls"] for r in recs]); tc = np.concatenate([r["target_cls"] for r in recs])
    out = ap_per_class(tp, conf, pc, tc)
    p, r, ap, ucls = out[2], out[3], out[5], out[6]
    return {"P": p.mean(), "R": r.mean(), "mAP50": ap[:, 0].mean(), "mAP50-95": ap.mean()}, dict(zip(ucls, ap.mean(1))), dict(zip(ucls, ap[:, 0]))

def subset(recs, kind):
    if kind == "full":
        return recs
    if kind == "dedup":
        seen, keep = set(), []
        for r in sorted(recs, key=lambda r: stem(r["im_name"])):
            if FRAME[stem(r["im_name"])] not in seen:
                seen.add(FRAME[stem(r["im_name"])]); keep.append(r)
        return keep
    if kind == "low-sim":
        return [r for r in recs if MAXSIM[stem(r["im_name"])] < 0.90]

rows = []
for name, (run, var) in SELECTED.items():
    for s in ["valid", "test"]:
        recs = R[(run, var, s)]["per_image"]
        for kind in ["full", "dedup", "low-sim"]:
            sub = subset(recs, kind)
            m, _, _ = mean_ap(sub)
            rows.append({"run": name, "split": s, "subset": kind, "n_images": len(sub), **{k: round(v, 4) for k, v in m.items()}})
subsets = pd.DataFrame(rows)
subsets.to_csv(OUT / "subsets.csv", index=False)
subsets.pivot_table(index=["run"], columns=["split", "subset"], values="mAP50-95").round(4)
'''),
("code", r'''
# Kiểm tra: mAP tính lại trên 'full' phải khớp số chính thức
chk = subsets[subsets.subset == "full"].copy()
chk["official"] = [R[(*SELECTED[r], s)]["summary"]["metrics/mAP50-95(B)"] for r, s in zip(chk.run, chk.split)]
chk[["run", "split", "n_images", "mAP50-95", "official"]]
'''),
("md", r'''
## 4. Hiệu năng theo lớp — chú ý số frame thật

AP của lớp hiếm trên valid/test thường chỉ dựa vào **1–3 frame thật** (mỗi frame lặp 5 lần), nên dao động rất mạnh.
Bảng dưới thêm cột số frame thật; **macro mAP50-95** được tính cho (a) mọi lớp có trong valid, (b) chỉ các lớp có ≥ 3 frame trong valid, tách lớp hiếm (≤ 100 instance trong train — đúng định nghĩa của EXP2) và lớp phổ biến.
'''),
("code", r'''
uf = pd.read_csv(RES / "dinov2/class_unique_frames.csv").set_index("class")
train_inst = {}
for lf in (DATA / "train/labels").glob("*.txt"):
    for line in lf.read_text().splitlines():
        if line.strip():
            c = int(line.split()[0]); train_inst[c] = train_inst.get(c, 0) + 1

pc = pd.DataFrame({"class": names})
pc["train_inst"] = [train_inst.get(i, 0) for i in range(len(names))]
pc["rare"] = pc["train_inst"] <= 100
pc["frames_valid"] = pc["class"].map(uf["frames_valid"]).fillna(0).astype(int)
pc["frames_test"] = pc["class"].map(uf["frames_test"]).fillna(0).astype(int)
for name, (run, var) in SELECTED.items():
    _, ap5095, _ = mean_ap(R[(run, var, "valid")]["per_image"])
    pc[name] = [ap5095.get(i, np.nan) for i in range(len(names))]
pc.to_csv(OUT / "per_class_valid.csv", index=False)

groups = {"tất cả lớp có trong valid": pc.frames_valid > 0,
          "lớp hiếm, ≥3 frame valid": pc.rare & (pc.frames_valid >= 3),
          "lớp phổ biến, ≥3 frame valid": ~pc.rare & (pc.frames_valid >= 3),
          "lớp hiếm, 1–2 frame valid (không tin cậy)": pc.rare & pc.frames_valid.between(1, 2)}
macro = pd.DataFrame({g: pc.loc[m, list(SELECTED)].mean() for g, m in groups.items()}).T
macro.insert(0, "số lớp", [int(m.sum()) for m in groups.values()])
macro.round(4)
'''),
("code", r'''
print("Lớp KHÔNG có trong valid và/hoặc test (không đánh giá được):")
print(pc.loc[(pc.frames_valid == 0) | (pc.frames_test == 0), ["class", "train_inst", "frames_valid", "frames_test"]].to_string(index=False))
pc[pc.rare].sort_values("frames_valid")[["class", "train_inst", "frames_valid"] + list(SELECTED)].round(3)
'''),
("md", r'''
## 5. Ảnh hưởng của `fliplr` — nhầm lẫn giữa cặp biển đối xứng trái/phải

`fliplr=0.5` lật ngang ảnh khi train nhưng **giữ nguyên nhãn**, nên ví dụ biển *cấm rẽ trái* (P-123a) bị lật thành hình *cấm rẽ phải* mà nhãn vẫn là P-123a.
Các cặp đối xứng dưới đây được **xác nhận bằng cách xem ảnh crop** trong dataset (hình `04_mirror_pairs_crops.png`).

Cách đo (ở ngưỡng triển khai `conf = 0.25`, NMS mặc định của `predict`): với mỗi ground-truth thuộc các lớp trong cặp, lấy prediction có IoU lớn nhất (≥ 0.5) và xem nó được gán **đúng lớp**, **lớp đối xứng**, hay lớp khác/không phát hiện.
'''),
("code", r'''
PAIRS = [("P-103b", "P-103c"), ("P-123a", "P-123b"), ("R-301d", "R-301e"), ("R-302a", "R-302b"),
         ("W-201a", "W-201b"), ("W-202a", "W-202b"), ("W-203b", "W-203c"), ("W-207b", "W-207c")]
idx = {n: i for i, n in enumerate(names)}
MIRROR = {}
for a, b in PAIRS:
    MIRROR[idx[a]] = idx[b]; MIRROR[idx[b]] = idx[a]

# Hình minh hoạ cặp đối xứng (3 crop mỗi lớp từ valid)
crops = {}
for lf in sorted((DATA / "valid/labels").glob("*.txt")):
    for line in lf.read_text().splitlines():
        c, x, y, w, h = line.split(); c = int(c)
        if c in MIRROR and len(crops.get(c, [])) < 3:
            im = cv2.imread(str(DATA / "valid/images" / (lf.stem + ".jpg"))); H, W = im.shape[:2]
            x, y, w, h = float(x) * W, float(y) * H, float(w) * W, float(h) * H
            if w >= 20:
                crops.setdefault(c, []).append(cv2.cvtColor(im[int(y - h / 2):int(y + h / 2), int(x - w / 2):int(x + w / 2)], cv2.COLOR_BGR2RGB))
fig, axes = plt.subplots(len(PAIRS), 6, figsize=(9, 1.6 * len(PAIRS)))
for r, (a, b) in enumerate(PAIRS):
    for j, cname in enumerate([a, b]):
        for k in range(3):
            ax = axes[r, j * 3 + k]; ax.axis("off")
            lst = crops.get(idx[cname], [])
            if k < len(lst):
                ax.imshow(cv2.resize(lst[k], (80, 80)))
            if k == 0:
                ax.set_title(cname, fontsize=9, loc="left")
plt.tight_layout(); plt.savefig(FIG / "04_mirror_pairs_crops.png", dpi=200); plt.show()
'''),
("code", r'''
def box_iou(a, b):
    tl = np.maximum(a[:, None, :2], b[None, :, :2]); br = np.minimum(a[:, None, 2:], b[None, :, 2:])
    inter = np.clip(br - tl, 0, None).prod(2)
    return inter / ((a[:, 2:] - a[:, :2]).prod(1)[:, None] + (b[:, 2:] - b[:, :2]).prod(1)[None] - inter + 1e-9)

def mirror_confusion(run, var, split="valid", conf=0.25):
    f = STATS / f"mirror_{run}_{var}_{split}.csv"
    if f.exists():
        return pd.read_csv(f)
    model = YOLO(str(WEIGHTS[run])); folder = VIEWS[var] / split
    label_files = [lf for lf in sorted((folder / "labels").glob("*.txt"))
                   if any(int(l.split()[0]) in MIRROR for l in lf.read_text().splitlines() if l.strip())]
    rows = []
    for lf in label_files:
        img_path = next((folder / "images").glob(lf.stem + ".*"))
        im = cv2.imread(str(img_path)); H, W = im.shape[:2]
        r = model.predict(im, imgsz=640, conf=conf, verbose=False)[0]
        pb, pcls = r.boxes.xyxy.cpu().numpy(), r.boxes.cls.cpu().numpy().astype(int)
        for line in lf.read_text().splitlines():
            c, x, y, w, h = line.split(); c = int(c)
            if c not in MIRROR:
                continue
            x, y, w, h = float(x) * W, float(y) * H, float(w) * W, float(h) * H
            g = np.array([[x - w / 2, y - h / 2, x + w / 2, y + h / 2]])
            pred = "missed"
            if len(pb):
                iou = box_iou(g, pb)[0]; j = iou.argmax()
                if iou[j] >= 0.5:
                    pred = "correct" if pcls[j] == c else ("mirror" if pcls[j] == MIRROR[c] else "other")
            rows.append({"class": names[c], "outcome": pred})
    out = pd.DataFrame(rows); out.to_csv(f, index=False)
    return out

mir = []
for name, (run, var) in SELECTED.items():
    d = mirror_confusion(run, var); d["run"] = name; mir.append(d)
mir = pd.concat(mir)
mirror_tab = (mir.groupby(["run", "outcome"]).size().unstack(fill_value=0)
              .reindex(columns=["correct", "mirror", "other", "missed"], fill_value=0))
mirror_tab["n_gt"] = mirror_tab.sum(axis=1)
mirror_tab["% mirror"] = (100 * mirror_tab["mirror"] / mirror_tab["n_gt"]).round(2)
mirror_tab["% correct"] = (100 * mirror_tab["correct"] / mirror_tab["n_gt"]).round(2)
mirror_tab.to_csv(OUT / "mirror_confusion_valid.csv")
mirror_tab
'''),
("code", r'''
# Chi tiết theo lớp: số lần bị dự đoán thành lớp đối xứng
mir.pivot_table(index="class", columns="run", values="outcome", aggfunc=lambda s: int((s == "mirror").sum())).fillna(0).astype(int)
'''),
("md", r'''
## 6. Bootstrap Confidence Interval theo frame (paired)

Mỗi lượt bootstrap: lấy mẫu **có hoàn lại** các *frame gốc* của split (mọi bản Roboflow của frame đi cùng nhau), tính mAP50-95 cho **tất cả các run trên cùng mẫu** (paired).
Từ đó có khoảng tin cậy 95% (percentile 2.5–97.5) cho từng run và cho **hiệu số so với Baseline**.
Nếu khoảng tin cậy của hiệu số chứa 0 → chưa đủ bằng chứng để nói run đó tốt hơn Baseline.

Số lượt: `B = 500`, `seed = 0`. ⚠️ Khoảng 10–20 phút CPU.
'''),
("code", r'''
B, rng = 500, np.random.default_rng(0)

def bootstrap(split):
    f = STATS / f"bootstrap_{split}_B{B}.csv"
    if f.exists():
        return pd.read_csv(f)
    per_run = {name: R[(run, var, split)]["per_image"] for name, (run, var) in SELECTED.items()}
    first = next(iter(per_run.values()))
    frames = sorted({FRAME[stem(r["im_name"])] for r in first})
    # chỉ số ảnh theo frame (thứ tự ảnh giống nhau giữa các run? -> tra theo tên cho chắc)
    pos = {name: {stem(r["im_name"]): i for i, r in enumerate(recs)} for name, recs in per_run.items()}
    frame_imgs = {}
    for r in first:
        frame_imgs.setdefault(FRAME[stem(r["im_name"])], []).append(stem(r["im_name"]))
    rows = []
    for b in range(B):
        sample = rng.choice(len(frames), size=len(frames), replace=True)
        stems = [s for k in sample for s in frame_imgs[frames[k]]]
        row = {}
        for name, recs in per_run.items():
            row[name] = mean_ap([recs[pos[name][s]] for s in stems])[0]["mAP50-95"]
        rows.append(row)
    out = pd.DataFrame(rows); out.to_csv(f, index=False)
    return out

t0 = time.time()
BS = {s: bootstrap(s) for s in ["valid", "test"]}
print(f"{time.time() - t0:.0f}s")

def summarize(bs):
    rows = []
    for c in bs.columns:
        d = bs[c] - bs["Baseline"]
        rows.append({"run": c, "mean": bs[c].mean(), "CI95_low": bs[c].quantile(.025), "CI95_high": bs[c].quantile(.975),
                     "Δ vs Baseline": d.mean(), "Δ CI95_low": d.quantile(.025), "Δ CI95_high": d.quantile(.975),
                     "P(Δ>0)": (d > 0).mean()})
    return pd.DataFrame(rows).set_index("run").round(4)

boot = pd.concat({s: summarize(BS[s]) for s in BS})
boot.to_csv(OUT / "bootstrap_summary.csv")
boot
'''),
("code", r'''
fig, axes = plt.subplots(1, 2, figsize=(12, 4), sharey=True)
order = list(SELECTED)
for ax, s in zip(axes, ["valid", "test"]):
    d = boot.loc[s].loc[order]
    y = np.arange(len(order))
    ax.errorbar(d["Δ vs Baseline"], y, xerr=[d["Δ vs Baseline"] - d["Δ CI95_low"], d["Δ CI95_high"] - d["Δ vs Baseline"]],
                fmt="o", color="black", capsize=4)
    ax.axvline(0, ls="--", color="0.4"); ax.set_yticks(y); ax.set_yticklabels(order)
    ax.set_title(f"{s}: Δ mAP50-95 so với Baseline (CI 95%, B={B})"); ax.set_xlabel("Δ mAP50-95")
plt.tight_layout(); plt.savefig(FIG / "04_bootstrap_delta.png", dpi=200); plt.show()
'''),
("md", "## 7. Quá trình train (từ `results.csv` gốc) và tốc độ inference"),
("code", r'''
curves = {
    "Baseline": [RUNS / "Baseline_Leakage_Fix/results.csv"],
    "EXP1": [RUNS / "CLAHE_ColorEnhancerEXP1.1/results.csv", RUNS / "CLAHE_ColorEnhancerEXP1.1/CLAHE_Resume_Train/train-6/results.csv"],
    "EXP2": [RUNS / "RareClasses_OversamplingEXP1.2/train/results.csv"],
    "EXP3": [RUNS / "CLAHE&RareClassesAugementationEXP2.0/train/results.csv"],
}
styles = {"Baseline": ("-", "black"), "EXP1": ("--", "black"), "EXP2": (":", "black"), "EXP3": ("-.", "0.45")}
fig, axes = plt.subplots(1, 2, figsize=(13, 4))
for name, files in curves.items():
    h = pd.concat([pd.read_csv(f) for f in files]); h.columns = h.columns.str.strip()
    ls, col = styles[name]
    axes[0].plot(h["epoch"], h["metrics/mAP50-95(B)"], ls=ls, color=col, label=name)
    axes[1].plot(h["epoch"], h["val/cls_loss"], ls=ls, color=col, label=name)
axes[0].set_title("Val mAP50-95 theo epoch"); axes[1].set_title("Val cls_loss theo epoch")
for a in axes: a.set_xlabel("epoch"); a.legend()
plt.tight_layout(); plt.savefig(FIG / "04_training_curves.png", dpi=200); plt.show()
'''),
("code", r'''
import torch
print("GPU:", torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU")
spd = pd.DataFrame({name: R[(run, var, "valid")]["speed"] for name, (run, var) in SELECTED.items()}).T.round(2)
spd.columns = [c + " (ms/ảnh)" for c in spd.columns]
spd
'''),
("md", r'''
## 8. Tổng hợp & đề xuất model

_(điền sau khi chạy)_
'''),
("code", r'''
final = []
for name, (run, var) in SELECTED.items():
    v = R[(run, var, "valid")]["summary"]; t = R[(run, var, "test")]["summary"]
    final.append({"run": name, "weights": WEIGHTS[run].relative_to(ORIG).as_posix(), "input": var,
                  "val mAP50": v["metrics/mAP50(B)"], "val mAP50-95": v["metrics/mAP50-95(B)"],
                  "test mAP50": t["metrics/mAP50(B)"], "test mAP50-95": t["metrics/mAP50-95(B)"],
                  "% mirror (val)": mirror_tab.loc[name, "% mirror"],
                  "macro rare ≥3 frames (val)": macro.loc["lớp hiếm, ≥3 frame valid", name]})
final = pd.DataFrame(final).set_index("run").round(4)
final.to_csv(OUT / "final_comparison.csv")
final
'''),
]

build("../04_Evaluation.ipynb", cells)
