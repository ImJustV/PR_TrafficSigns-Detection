# -*- coding: utf-8 -*-
"""Tạo slide bảo vệ đồ án từ số liệu đã có trong báo cáo (không bịa số mới)."""
import sys
from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION

ROOT = Path(r"E:\4nd\PR_TrafficSigns_Submission")
FIG = ROOT / "report" / "figures"
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "report" / "ThuyetTrinh.pptx"

NAVY = RGBColor(0x14, 0x21, 0x3D)
RED = RGBColor(0xC8, 0x1D, 0x25)
AMBER = RGBColor(0xF2, 0xA9, 0x00)
BLUE = RGBColor(0x1F, 0x5F, 0xAD)
GREEN = RGBColor(0x2E, 0x8B, 0x57)
INK = RGBColor(0x1E, 0x23, 0x2D)
MUTED = RGBColor(0x5B, 0x64, 0x73)
CARD = RGBColor(0xF1, 0xF4, 0xF8)
LINE = RGBColor(0xD5, 0xDB, 0xE3)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
HEAD, BODY = "Cambria", "Calibri"

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]
W, H = 13.333, 7.5
state = {"n": 0}


# ---------- helpers ----------
def rect(s, x, y, w, h, fill, shape=MSO_SHAPE.RECTANGLE, line=None, name=None):
    sh = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid(); sh.fill.fore_color.rgb = fill
    if line is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line; sh.line.width = Pt(1)
    sh.shadow.inherit = False
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        sh.adjustments[0] = 0.08
    if name: sh.name = name
    return sh


def text(s, x, y, w, h, runs, size=16, color=INK, font=BODY, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, italic=False, spacing=None):
    """runs: str | list of paragraphs; paragraph = str | list[(text, {opts})]"""
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.04); tf.margin_top = tf.margin_bottom = Inches(0.02)
    tf.vertical_anchor = anchor
    paras = runs if isinstance(runs, list) else [runs]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        if spacing: p.space_after = Pt(spacing)
        segs = para if isinstance(para, list) else [(para, {})]
        for t, o in segs:
            r = p.add_run(); r.text = t
            f = r.font; f.name = o.get("font", font); f.size = Pt(o.get("size", size))
            f.bold = o.get("bold", bold); f.italic = o.get("italic", italic)
            f.color.rgb = o.get("color", color)
    return tb


def bullets(s, x, y, w, h, items, size=17, color=INK, gap=8):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.04)
    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(gap)
        segs = it if isinstance(it, list) else [(it, {})]
        r = p.add_run(); r.text = "▸  "; r.font.color.rgb = RED; r.font.size = Pt(size); r.font.name = BODY; r.font.bold = True
        for t, o in segs:
            r = p.add_run(); r.text = t
            r.font.name = BODY; r.font.size = Pt(o.get("size", size)); r.font.bold = o.get("bold", False)
            r.font.color.rgb = o.get("color", color)
    return tb


def sign_badge(s, x, y, d, label, ring=RED, fill=WHITE, fg=INK, size=None):
    """Huy hiệu tròn viền đỏ như biển báo cấm: motif lặp lại của deck."""
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(d), Inches(d))
    c.fill.solid(); c.fill.fore_color.rgb = fill
    c.line.color.rgb = ring; c.line.width = Pt(max(2.5, d * 6))
    c.shadow.inherit = False
    tf = c.text_frame; tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = label
    r.font.name = HEAD; r.font.bold = True; r.font.size = Pt(size or d * 26); r.font.color.rgb = fg
    return c


def image(s, path, x, y, w, h, align="center"):
    iw, ih = Image.open(path).size
    sc = min(w / iw, h / ih); pw, ph = iw * sc, ih * sc
    px = x + (w - pw) / 2 if align == "center" else x
    py = y + (h - ph) / 2
    pic = s.shapes.add_picture(str(path), Inches(px), Inches(py), Inches(pw), Inches(ph))
    pic.line.color.rgb = LINE; pic.line.width = Pt(0.75)
    return pic


def table(s, x, y, w, rows, col_w, size=14, header_fill=NAVY, row_h=0.42, bold_rows=(), hi_rows=(), align_right_from=1):
    nr, nc = len(rows), len(rows[0])
    gt = s.shapes.add_table(nr, nc, Inches(x), Inches(y), Inches(w), Inches(row_h * nr))
    t = gt.table
    tot = sum(col_w)
    for j, cw in enumerate(col_w):
        t.columns[j].width = Inches(w * cw / tot)
    for i in range(nr):
        t.rows[i].height = Inches(row_h)
        for j in range(nc):
            c = t.cell(i, j); c.text = ""
            c.margin_left = c.margin_right = Inches(0.08); c.margin_top = c.margin_bottom = Inches(0.03)
            c.vertical_anchor = MSO_ANCHOR.MIDDLE
            c.fill.solid()
            if i == 0: c.fill.fore_color.rgb = header_fill
            elif i in hi_rows: c.fill.fore_color.rgb = RGBColor(0xFD, 0xEB, 0xEC)
            else: c.fill.fore_color.rgb = WHITE if i % 2 else CARD
            p = c.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.RIGHT if (j >= align_right_from and i > 0) else (PP_ALIGN.CENTER if i == 0 and j >= align_right_from else PP_ALIGN.LEFT)
            r = p.add_run(); r.text = str(rows[i][j])
            r.font.name = BODY; r.font.size = Pt(size)
            r.font.bold = (i == 0) or (i in bold_rows)
            r.font.color.rgb = WHITE if i == 0 else INK
    return t


def new_slide(title=None, section=None, dark=False):
    s = prs.slides.add_slide(BLANK)
    state["n"] += 1
    bg = s.background.fill; bg.solid(); bg.fore_color.rgb = NAVY if dark else WHITE
    if title:
        x0 = 0.6
        if section:
            sign_badge(s, 0.6, 0.42, 0.62, section, size=20)
            x0 = 1.42
        text(s, x0, 0.36, W - x0 - 0.6, 0.75, title, size=32, font=HEAD, bold=True,
             color=WHITE if dark else NAVY, anchor=MSO_ANCHOR.MIDDLE)
    if state["n"] > 1:
        text(s, W - 1.3, H - 0.45, 0.8, 0.3, str(state["n"]), size=11,
             color=RGBColor(0xB8, 0xC2, 0xD3) if dark else MUTED, align=PP_ALIGN.RIGHT)
    return s


def notes(s, t):
    s.notes_slide.notes_text_frame.text = t


def stat(s, x, y, w, big, label, color=NAVY, big_size=48, label_size=14, fill=CARD):
    rect(s, x, y, w, 1.75, fill, MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, x + 0.2, y + 0.12, w - 0.4, 0.95, big, size=big_size, font=HEAD, bold=True, color=color, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x + 0.2, y + 1.08, w - 0.4, 0.6, label, size=label_size, color=MUTED)


# ================= SLIDES =================
# 1. Tiêu đề
s = new_slide(dark=True)
sign_badge(s, 0.75, 0.8, 1.0, "56", fg=NAVY, size=30)
text(s, 0.75, 2.05, 7.6, 2.0, "Nhận diện biển báo giao thông Việt Nam bằng YOLOv8",
     size=40, font=HEAD, bold=True, color=WHITE)
text(s, 0.75, 4.1, 7.4, 0.9, "Phát hiện leakage, ba thử nghiệm cải thiện model và hệ thống nhận diện qua REST API + web",
     size=18, color=RGBColor(0xC9, 0xD3, 0xE3))
text(s, 0.75, 5.35, 7.4, 1.4, [
    [("Thành viên: ", {"bold": True, "color": AMBER}), ("(bổ sung họ tên – MSSV)", {"color": WHITE})],
    [("Giảng viên hướng dẫn: ", {"bold": True, "color": AMBER}), ("(bổ sung)", {"color": WHITE})],
], size=16, spacing=6)
image(s, FIG / "05_predict_example.png", 8.75, 0.75, 3.9, 6.0)
notes(s, "Chào thầy cô. Nhóm trình bày đồ án nhận diện biển báo giao thông Việt Nam bằng YOLOv8, "
         "gồm phần xử lý dữ liệu, ba thử nghiệm và hệ thống demo. Ảnh bên phải là kết quả thật của model EXP2 trên một ảnh test.")

# 2. Nội dung
s = new_slide("Nội dung trình bày")
items = [("1", "Phát biểu bài toán"), ("2", "Thiết kế giải pháp"), ("3", "Ba thử nghiệm và chọn model"),
         ("4", "Sản phẩm: API và giao diện web"), ("5", "Hạn chế và hướng phát triển")]
for i, (n, t) in enumerate(items):
    x = 0.6 + i * 2.45
    sign_badge(s, x + 0.55, 2.3, 1.2, n, size=36)
    text(s, x, 3.75, 2.3, 1.2, t, size=18, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
text(s, 0.6, 5.6, 12.1, 0.8, "Mạch chính: phát hiện dữ liệu bị leakage → làm lại cách chia và cách đánh giá → so sánh ba thử nghiệm một cách trung thực.",
     size=17, italic=True, color=MUTED)
notes(s, "Bài trình bày theo năm phần như yêu cầu của báo cáo. Điểm nhóm muốn nhấn mạnh là phần dữ liệu: "
         "phát hiện leakage và làm lại cách đánh giá trước khi so sánh các thử nghiệm.")

# 3. Bài toán
s = new_slide("Bài toán: tìm và gọi tên biển báo trong ảnh", "1")
rect(s, 0.6, 1.55, 6.3, 1.25, CARD, MSO_SHAPE.ROUNDED_RECTANGLE)
text(s, 0.85, 1.65, 5.9, 1.1, [
    [("Đầu vào: ", {"bold": True, "color": RED}), ("ảnh, video hoặc màn hình (video hành trình, camera)", {})],
    [("Đầu ra: ", {"bold": True, "color": RED}), ("vị trí box + mã lớp + tên tiếng Việt + độ tin cậy", {})],
], size=17, spacing=6)
bullets(s, 0.6, 3.1, 6.3, 3.6, [
    [("56 lớp", {"bold": True}), (" biển cấm, nguy hiểm, hiệu lệnh, chỉ dẫn, đối chiếu QCVN 41:2024", {})],
    [("Bài toán object detection", {"bold": True}), (": vừa định vị vừa phân loại trong cùng một lần chạy", {})],
    [("Yêu cầu chạy gần thời gian thực", {"bold": True}), (" để dùng cho video và màn hình trực tiếp", {})],
    [("Ứng dụng", {"bold": True}), (": hỗ trợ lái xe, phân tích video hành trình, kiểm kê biển báo", {})],
], size=17)
image(s, FIG / "05_predict_example.png", 7.4, 1.45, 5.3, 5.4)
text(s, 7.4, 6.88, 5.3, 0.35, "Kết quả thật của EXP2 trên một ảnh tập test", size=12, color=MUTED, align=PP_ALIGN.CENTER, italic=True)
notes(s, "Bài toán là object detection: với mỗi ảnh, model phải chỉ ra vị trí từng biển và nó thuộc lớp nào trong 56 lớp. "
         "Tên lớp được đối chiếu với QCVN 41:2024 để hiển thị tiếng Việt.")

# 4. Thách thức
s = new_slide("Dữ liệu nhiều thách thức", "1")
stat(s, 0.6, 1.5, 2.9, "9 635", "ảnh, nhưng chỉ đến từ 2 280 frame gốc (5 bản augment)")
stat(s, 3.7, 1.5, 2.9, "56", "lớp biển báo, nhãn định dạng YOLO", color=NAVY)
stat(s, 0.6, 3.45, 2.9, "26", "lớp có dưới 100 annotation", color=RED)
stat(s, 3.7, 3.45, 2.9, "3 994", "annotation của lớp nhiều nhất (P-127)", color=AMBER)
bullets(s, 0.6, 5.45, 6.1, 1.7, [
    "Ngược sáng, thiếu sáng, biển nhỏ ở xa",
    "Cặp biển chỉ khác hướng: cấm rẽ trái / cấm rẽ phải",
], size=16, gap=4)
image(s, FIG / "00_class_distribution.png", 6.95, 1.6, 5.8, 4.2)
text(s, 6.95, 5.85, 5.8, 0.4, "Phân bố annotation theo lớp (thang log), đường đỏ: ngưỡng 100", size=12, color=MUTED, italic=True, align=PP_ALIGN.CENTER)
notes(s, "Dataset có 9 635 ảnh nhưng thực chất chỉ có 2 280 frame gốc, vì Roboflow tạo 5 bản augment cho mỗi frame. "
         "Phân bố lớp rất lệch: lớp nhiều nhất gần 4 000 annotation, 26 lớp dưới 100. Ngoài ra còn điều kiện ánh sáng khó và các cặp biển đối xứng.")

# 5. Leakage
s = new_slide("Phát hiện quan trọng: dữ liệu bị leakage", "2")
text(s, 0.6, 1.45, 12.1, 0.8, "Các bản augment của cùng một frame nằm rải rác ở train, valid và test → model được \"xem trước\" đề thi.",
     size=18, color=INK)
stat(s, 0.6, 2.3, 4.3, "1 517 / 2 280", "frame gốc nằm ở nhiều split (cách chia gốc của Roboflow)", color=RED, big_size=38)
arrow = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(5.1), Inches(2.9), Inches(0.8), Inches(0.55))
arrow.fill.solid(); arrow.fill.fore_color.rgb = NAVY; arrow.line.fill.background()
stat(s, 6.1, 2.3, 3.0, "3 / 2 280", "frame sau khi nhóm chia lại", color=GREEN, big_size=38)
stat(s, 9.4, 2.3, 3.35, "169 / 216", "video vẫn có frame ở nhiều split: leakage còn sót", color=AMBER, big_size=38)
table(s, 0.6, 4.45, 6.3, [
    ["Mức kiểm tra", "Split gốc", "Sau khi chia lại"],
    ["Nhóm ảnh gần trùng (DINOv2)", "1 534 / 2 069", "0 / 2 069"],
    ["Frame gốc", "1 517 / 2 280", "3 / 2 280"],
    ["Video", "209 / 216", "169 / 216"],
], [2.9, 1.7, 1.7], size=14, row_h=0.5)
image(s, FIG / "00_same_video_across_splits.png", 7.2, 4.35, 5.55, 2.3)
text(s, 7.2, 6.7, 5.55, 0.35, "Frame của cùng một video nằm ở cả train, valid và test", size=12, italic=True, color=MUTED, align=PP_ALIGN.CENTER)
notes(s, "Đây là phát hiện quan trọng nhất. Ở cách chia gốc, 1 517 trên 2 280 frame có bản sao nằm ở nhiều split, "
         "nên điểm valid/test bị thổi phồng. Model đầu tiên train trên cách chia này bị loại khỏi ứng dụng. "
         "Sau khi chia lại chỉ còn 3 frame. Nhóm cũng nói rõ: theo mức video vẫn còn 169/216 video có frame ở nhiều split, đây là leakage còn sót lại.")

# 6. Chia lại dữ liệu
s = new_slide("Chia lại dữ liệu bằng DINOv2 + HDBSCAN", "2")
steps = [("1", "Trích đặc trưng", "DINOv2 ViT-S/14, vector 384 chiều cho mỗi ảnh"),
         ("2", "Gom cụm", "HDBSCAN gom các ảnh gần trùng vào cùng một cụm"),
         ("3", "Chia theo cụm", "Cả cụm vào một split, giữ tỉ lệ 70/20/10 và đủ lớp"),
         ("4", "Kiểm chứng", "Đo lại leakage ở mức nhóm, frame và video")]
for i, (n, t, d) in enumerate(steps):
    y = 1.55 + i * 1.3
    sign_badge(s, 0.6, y + 0.1, 0.75, n, size=22)
    text(s, 1.55, y, 4.9, 0.45, t, size=19, bold=True, color=NAVY)
    text(s, 1.55, y + 0.45, 4.9, 0.75, d, size=15, color=MUTED)
image(s, FIG / "00_umap_dinov2.png", 6.6, 1.55, 6.15, 4.4)
text(s, 6.6, 6.0, 6.15, 0.8, "Kết quả: train 6 743 · valid 1 931 · test 961 ảnh (tỉ lệ ảnh 0.70 / 0.20 / 0.10)",
     size=15, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
notes(s, "Nhóm dùng DINOv2 để biểu diễn mỗi ảnh thành vector, HDBSCAN gom các ảnh gần trùng, rồi chia theo cụm bằng một bài toán tối ưu "
         "giữ tỉ lệ 70/20/10 và giữ đủ lớp ở mỗi split. Đây là bước tiền xử lý dữ liệu, không phải thử nghiệm 3. "
         "Hình UMAP: bên trái là cụm và điểm nhiễu, bên phải là phân bố theo split mới.")

# 7. Kiến trúc & công nghệ
s = new_slide("Kiến trúc hệ thống và công nghệ", "2")
boxes = [(0.6, "Người dùng", "Trình duyệt web", MUTED),
         (3.55, "Frontend – Project 2", "Streamlit: ảnh, video, màn hình live, sửa tên biển", BLUE),
         (6.85, "Backend – Project 1", "FastAPI + Uvicorn: REST API, đo thời gian, FPS", NAVY),
         (10.15, "Model", "4 × YOLOv8s nạp sẵn trên GPU (mặc định EXP2)", RED)]
for x, t, d, col in boxes:
    rect(s, x, 1.7, 2.6, 2.0, col, MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, x + 0.15, 1.8, 2.3, 0.55, t, size=17, bold=True, color=WHITE)
    text(s, x + 0.15, 2.4, 2.3, 1.25, d, size=14, color=WHITE)
for x, lab in [(3.2, ""), (6.15, "HTTP / JSON"), (9.45, "")]:
    a = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x), Inches(2.5), Inches(0.38 if not lab else 0.68), Inches(0.38))
    a.fill.solid(); a.fill.fore_color.rgb = AMBER; a.line.fill.background()
    if lab: text(s, 5.75, 3.75, 1.5, 0.35, lab, size=12, bold=True, color=MUTED, align=PP_ALIGN.CENTER)
text(s, 0.6, 4.3, 12.1, 0.45, "Công nghệ sử dụng", size=20, bold=True, color=NAVY, font=HEAD)
chips = ["Python 3.10", "Ultralytics 8.4.225", "PyTorch + CUDA", "FastAPI", "Streamlit", "OpenCV",
         "Albumentations (CLAHE)", "DINOv2", "HDBSCAN", "UMAP", "Google Colab (train)", "RTX 3050 Laptop (chạy)"]
x, y = 0.6, 4.95
for c in chips:
    w = 0.3 + len(c) * 0.115
    if x + w > W - 0.6: x, y = 0.6, y + 0.65
    rect(s, x, y, w, 0.48, CARD, MSO_SHAPE.ROUNDED_RECTANGLE, line=LINE)
    text(s, x, y, w, 0.48, c, size=14, color=INK, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    x += w + 0.2
notes(s, "Hệ thống tách hai phần độc lập: frontend Streamlit chỉ gọi backend qua HTTP, không tự nạp model. "
         "Backend FastAPI nạp sẵn bốn model YOLOv8s trên GPU, mặc định dùng EXP2. Train trên Colab, chạy ứng dụng trên laptop RTX 3050.")

# 8. Ba thử nghiệm
s = new_slide("Baseline và ba thử nghiệm", "3")
table(s, 0.6, 1.5, 12.1, [
    ["Run", "Ý tưởng", "Cách làm", "Khởi tạo", "fliplr"],
    ["Baseline", "Mốc so sánh", "YOLOv8s trên cluster split", "Từ đầu", "0.5"],
    ["EXP1 – CLAHE", "Tăng tương phản cục bộ cho ảnh ngược sáng, tối", "CLAHE clip_limit ∈ [1, 4], lưới 8×8, khi train", "Pretrained COCO", "0.0"],
    ["EXP2 – Copy-Paste", "Bổ sung mẫu cho 32 lớp hiếm (≤ 100 instance)", "Dán biển vào nền khác, feather blending, +1 627 ảnh", "Từ đầu", "0.5"],
    ["EXP3 – Kết hợp", "Xem hai kỹ thuật có bổ trợ nhau không", "Dữ liệu của EXP2 + CLAHE khi train", "Từ đầu", "0.5"],
], [2.1, 3.6, 4.2, 1.6, 0.8], size=14, row_h=0.72, align_right_from=4)
text(s, 0.6, 5.35, 12.1, 0.5, "Chung: YOLOv8s · 100 epoch · batch 16 · ảnh 640×640 · chọn biến thể chỉ theo tập valid",
     size=16, color=INK)
rect(s, 0.6, 6.0, 12.1, 0.85, RGBColor(0xFD, 0xF3, 0xDC), MSO_SHAPE.ROUNDED_RECTANGLE)
text(s, 0.85, 6.05, 11.6, 0.75, [[("Lưu ý: ", {"bold": True, "color": RED}),
     ("các run khác nhau nhiều hơn một yếu tố (EXP1 khác cả khởi tạo và fliplr), nên chỉ kết luận được tương quan, không phải nhân quả.", {})]],
     size=15, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "Ba thử nghiệm: EXP1 dùng CLAHE để tăng tương phản, EXP2 dùng Copy-Paste cho 32 lớp hiếm, EXP3 kết hợp cả hai. "
         "Nhóm ghi nhận các thí nghiệm không hoàn toàn công bằng: EXP1 còn khác ở pretrained COCO và fliplr = 0, EXP3 khác seed.")

# 9. Kết quả
s = new_slide("Kết quả: bốn model chênh nhau rất ít", "3")
cd = CategoryChartData()
cd.categories = ["Baseline", "EXP1 – CLAHE", "EXP2 – Copy-Paste", "EXP3 – Kết hợp"]
cd.add_series("Valid mAP50-95", (0.7584, 0.7769, 0.7675, 0.7574))
cd.add_series("Test mAP50-95", (0.7556, 0.7837, 0.7670, 0.7694))
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.6), Inches(1.45), Inches(7.6), Inches(5.6), cd)
ch = gf.chart
ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.TOP; ch.legend.include_in_layout = False
ch.legend.font.size = Pt(14); ch.legend.font.name = BODY
va = ch.value_axis; va.minimum_scale = 0.70; va.maximum_scale = 0.80; va.major_unit = 0.02
va.has_major_gridlines = True; va.major_gridlines.format.line.color.rgb = LINE
va.tick_labels.font.size = Pt(12); va.tick_labels.font.color.rgb = MUTED; va.format.line.fill.background()
va.tick_labels.number_format = "0.00"; va.tick_labels.number_format_is_linked = False
ca = ch.category_axis; ca.tick_labels.font.size = Pt(13); ca.tick_labels.font.color.rgb = INK
for ser, col in zip(ch.plots[0].series, [NAVY, AMBER]):
    ser.format.fill.solid(); ser.format.fill.fore_color.rgb = col
ch.plots[0].gap_width = 60; ch.plots[0].overlap = -5
pl = ch.plots[0]; pl.has_data_labels = True
dl = pl.data_labels; dl.number_format = "0.000"; dl.number_format_is_linked = False
dl.position = XL_LABEL_POSITION.OUTSIDE_END; dl.font.size = Pt(11); dl.font.color.rgb = INK
text(s, 0.6, 7.0, 7.6, 0.35, "Trục dọc bắt đầu từ 0.70 để thấy rõ chênh lệch", size=11, italic=True, color=MUTED)
stat(s, 8.6, 1.6, 4.1, "0.757–0.777", "mAP50-95 trên valid của cả bốn model: chênh nhau chỉ khoảng 0.02", color=NAVY, big_size=34)
bullets(s, 8.6, 3.65, 4.1, 3.3, [
    [("EXP1", {"bold": True}), (" cao nhất trên cả valid và test", {})],
    [("EXP2", {"bold": True}), (" đứng thứ hai trên valid", {})],
    [("EXP3", {"bold": True}), (" không tốt hơn từng kỹ thuật riêng lẻ", {})],
    "Chênh lệch nhỏ như vậy cần kiểm định thống kê",
], size=16)
notes(s, "Kết quả trên valid và test của bốn model. Các model chênh nhau chỉ khoảng 0.01 đến 0.02 mAP50-95. "
         "EXP1 cao nhất, nhưng với chênh lệch nhỏ như vậy cần kiểm tra xem có phải do ngẫu nhiên không, đó là slide tiếp theo.")

# 10. Bootstrap
s = new_slide("Khác biệt có ý nghĩa thống kê không?", "3")
text(s, 0.6, 1.45, 12.1, 0.8, "Bootstrap theo frame (lấy mẫu lại có hoàn lại, ghép cặp hai model trên cùng mẫu), khoảng tin cậy 95%. "
     "Khoảng chứa 0 → chưa đủ bằng chứng.", size=16, color=INK)
table(s, 0.6, 2.4, 12.1, [
    ["So sánh mAP50-95", "Valid Δ [CI 95%]", "Test Δ [CI 95%]"],
    ["EXP1 − Baseline", "+0.021 [+0.005, +0.037]", "+0.026 [+0.005, +0.048]"],
    ["EXP2 − Baseline", "+0.014 [−0.004, +0.031]", "+0.011 [−0.006, +0.029]"],
    ["EXP3 − Baseline", "+0.005 [−0.014, +0.026]", "+0.012 [−0.007, +0.033]"],
    ["EXP1 − EXP2", "+0.007 [−0.011, +0.027]", "+0.016 [−0.003, +0.033]"],
    ["EXP3 − EXP2", "−0.009 [−0.027, +0.010]", "+0.001 [−0.013, +0.015]"],
], [3, 3, 3], size=16, row_h=0.55, bold_rows=(1,), hi_rows=(1,))
rect(s, 0.6, 5.95, 12.1, 1.0, CARD, MSO_SHAPE.ROUNDED_RECTANGLE)
text(s, 0.8, 6.0, 11.7, 0.9, [[("Chỉ EXP1", {"bold": True, "color": RED}),
     (" tốt hơn Baseline có ý nghĩa trên cả valid và test. EXP1 và EXP2 không khác nhau có ý nghĩa.", {})]], size=18, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "Nhóm bootstrap theo frame gốc vì mỗi frame có 5 bản augment, lấy mẫu theo ảnh sẽ làm khoảng tin cậy hẹp giả. "
         "Chỉ EXP1 tốt hơn Baseline có ý nghĩa trên cả valid và test. EXP2 so với Baseline, và EXP1 so với EXP2, khoảng tin cậy đều chứa 0.")

# 11. Lớp hiếm & trái/phải
s = new_slide("Lớp hiếm và cặp biển trái / phải", "3")
text(s, 0.6, 1.45, 5.9, 0.5, "Copy-Paste chưa giúp rõ lớp hiếm", size=20, bold=True, color=NAVY, font=HEAD)
table(s, 0.6, 2.05, 5.9, [
    ["Macro mAP50-95 (valid)", "Base", "EXP1", "EXP2", "EXP3"],
    ["15 lớp hiếm, ≥ 3 frame", "0.715", "0.724", "0.712", "0.726"],
    ["24 lớp phổ biến", "0.818", "0.838", "0.831", "0.823"],
], [2.5, 0.85, 0.85, 0.85, 0.85], size=14, row_h=0.5)
bullets(s, 0.6, 3.75, 5.9, 3.2, [
    "Bốn model gần như bằng nhau trên lớp hiếm",
    "Copy-Paste chỉ nhân bản 1–2 biển thật cho một số lớp",
    "Lớp chỉ có 1–2 frame valid: AP dao động mạnh, không kết luận được",
], size=15)
text(s, 6.9, 1.45, 5.85, 0.5, "Lật riêng vùng biển rồi dự đoán lại", size=20, bold=True, color=NAVY, font=HEAD)
table(s, 6.9, 2.05, 5.85, [
    ["Model", "fliplr", "Đổi sang lớp đối xứng", "Giữ lớp cũ"],
    ["Baseline", "0.5", "0.0%", "100%"],
    ["EXP1", "0.0", "22.2%", "74.8%"],
    ["EXP2", "0.5", "0.2%", "99.4%"],
    ["EXP3", "0.5", "0.2%", "99.4%"],
], [1.4, 0.9, 2.05, 1.5], size=14, row_h=0.5, hi_rows=(2,))
rect(s, 6.9, 4.8, 5.85, 2.1, CARD, MSO_SHAPE.ROUNDED_RECTANGLE)
text(s, 7.1, 4.9, 5.45, 1.9, [
    [("Model train với fliplr = 0.5 không đọc hướng mũi tên.", {"bold": True, "color": RED})],
    [("Trên valid chỉ nhầm 0.7–1.5% vì bối cảnh quanh biển giống train. Ảnh lạ có thể nhầm trái/phải nhiều hơn.", {})],
], size=15, spacing=6)
notes(s, "Trên 15 lớp hiếm có đủ dữ liệu, bốn model gần như bằng nhau, nên giả thuyết của Copy-Paste chưa được chứng minh. "
         "Thí nghiệm lật vùng biển: model train với fliplr = 0.5 giữ nguyên nhãn cũ gần như 100%, tức là không dùng hướng mũi tên. "
         "Nguyên nhân là fliplr lật ảnh nhưng giữ nhãn. EXP1 không lật nên tốt hơn, nhưng vẫn chưa tốt.")

# 12. Chọn model
s = new_slide("Chọn EXP2 làm model triển khai", "3")
cards = [("Không thua có ý nghĩa", "So với EXP1 (valid cao nhất), khoảng tin cậy của hiệu số chứa 0"),
         ("Pipeline đơn giản hơn", "Không cần CLAHE khi suy luận: bớt một bước cho mỗi khung hình video và live"),
         ("Ổn định trên ảnh lạ", "Cao nhất trên tập valid ít giống train (low-sim): 0.769 so với EXP1 0.761")]
for i, (t, d) in enumerate(cards):
    x = 0.6 + i * 4.1
    rect(s, x, 1.6, 3.8, 3.0, CARD, MSO_SHAPE.ROUNDED_RECTANGLE)
    sign_badge(s, x + 0.25, 1.85, 0.7, str(i + 1), size=20)
    text(s, x + 0.25, 2.7, 3.3, 0.55, t, size=18, bold=True, color=NAVY)
    text(s, x + 0.25, 3.3, 3.3, 1.25, d, size=15, color=INK)
rect(s, 0.6, 5.0, 12.1, 1.3, RGBColor(0xFD, 0xF3, 0xDC), MSO_SHAPE.ROUNDED_RECTANGLE)
text(s, 0.85, 5.05, 11.6, 1.2, [[("Ghi nhận trung thực: ", {"bold": True, "color": RED}),
     ("EXP1 có valid mAP50-95 cao nhất và là run duy nhất tốt hơn Baseline có ý nghĩa thống kê. "
      "Ứng dụng vẫn cho chọn cả bốn model để so sánh.", {})]], size=16, anchor=MSO_ANCHOR.MIDDLE)
text(s, 0.6, 6.5, 12.1, 0.5, "Tốc độ: 14.4 ms/ảnh (EXP2, đo khi đánh giá) · qua API 38–60 ms/ảnh, khoảng 17–26 FPS",
     size=15, color=MUTED)
notes(s, "Lý do chọn EXP2: không thua EXP1 có ý nghĩa thống kê, không cần CLAHE khi suy luận nên đơn giản và nhẹ hơn cho video, "
         "và giữ điểm tốt nhất trên tập ảnh ít giống train. Nhóm nói rõ EXP1 mới là run có điểm valid cao nhất. "
         "Việc chọn chỉ dựa trên valid, không dùng test để chọn.")

# 13. Endpoint
s = new_slide("REST API: các endpoint chính", "4")
table(s, 0.6, 1.5, 7.3, [
    ["Phương thức", "Endpoint", "Chức năng"],
    ["GET", "/health", "Trạng thái server, GPU/CPU, model đã nạp"],
    ["GET", "/model-info", "56 lớp + tên tiếng Việt, model mặc định, chỉ số đánh giá"],
    ["POST", "/predict", "Nhận diện trên một ảnh"],
    ["POST", "/predict-video", "Nhận diện theo từng frame của video"],
    ["PUT", "/class-names-vi", "Sửa tên tiếng Việt (có sao lưu, áp dụng ngay)"],
], [1.3, 1.9, 4.1], size=14, row_h=0.62, align_right_from=9)
text(s, 0.6, 5.4, 7.3, 1.6, [
    [("Tham số: ", {"bold": True, "color": NAVY}), ("model (baseline / exp1 / exp2 / exp3), clahe, conf = 0.25, iou = 0.7", {})],
    [("Kết quả: ", {"bold": True, "color": NAVY}), ("mã lớp, tên tiếng Việt, độ tin cậy, toạ độ box, thời gian và FPS", {})],
    [("Lỗi: ", {"bold": True, "color": NAVY}), ("ảnh/video hỏng hoặc model sai → 400; tham số ngoài khoảng → 422", {})],
], size=15, spacing=6)
image(s, FIG / "05_swagger_docs.jpg", 8.2, 1.5, 4.55, 5.5)
notes(s, "Backend có năm endpoint. Quan trọng nhất là /predict cho ảnh và /predict-video cho video. "
         "Có thể chọn model và bật tắt CLAHE qua tham số. Tài liệu API tự sinh ở /docs. Nhóm đã kiểm thử 9 trường hợp, kể cả các trường hợp lỗi.")

# 14. Giao diện
s = new_slide("Giao diện web (Streamlit)", "4")
image(s, FIG / "05_streamlit_ui.jpg", 0.6, 1.45, 7.6, 5.6)
modes = [("Ảnh", "tải ảnh lên, so sánh bốn model trên cùng ảnh"),
         ("Video", "phát lại video đã vẽ kết quả, bảng tổng hợp"),
         ("Màn hình (live)", "chọn vùng màn hình, vẽ box trực tiếp lên lớp phủ"),
         ("Tên biển", "xem ảnh mẫu từng lớp, sửa tên tiếng Việt")]
for i, (t, d) in enumerate(modes):
    y = 1.5 + i * 1.05
    sign_badge(s, 8.55, y + 0.08, 0.55, str(i + 1), size=16)
    text(s, 9.3, y, 3.45, 0.4, t, size=17, bold=True, color=NAVY)
    text(s, 9.3, y + 0.4, 3.45, 0.6, d, size=14, color=INK)
text(s, 8.55, 5.85, 4.2, 0.35, "Màu box theo độ tin cậy", size=14, bold=True, color=NAVY)
for i, (col, lab) in enumerate([(GREEN, "≥ 50%"), (AMBER, "25–50%"), (RED, "< 25%")]):
    x = 8.55 + i * 1.4
    rect(s, x, 6.3, 0.32, 0.32, col)
    text(s, x + 0.38, 6.25, 1.0, 0.4, lab, size=14, color=INK, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "Giao diện có bốn chế độ. Chế độ màn hình live chạy trên Windows: chọn vùng màn hình, ví dụ cửa sổ phát video hành trình, "
         "chương trình chụp liên tục, gửi tới backend và vẽ box lên một lớp phủ trong suốt. Màu box thể hiện độ tin cậy, không phải đúng hay sai.")

# 15. Demo
s = new_slide("Demo", "4", dark=True)
steps = ["Mở giao diện, kiểm tra trạng thái backend và GPU",
         "Chế độ Ảnh: nhận diện một ảnh test, so sánh bốn model",
         "Chế độ Màn hình: bật nhận diện live trên video hành trình",
         "Mở /docs và gọi thử POST /predict"]
for i, t in enumerate(steps):
    y = 1.7 + i * 1.15
    sign_badge(s, 0.8, y, 0.75, str(i + 1), fg=NAVY, size=22)
    text(s, 1.85, y, 10.5, 0.75, t, size=22, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)
text(s, 0.8, 6.45, 11.7, 0.5, "Dự phòng: video quay sẵn phần demo nếu máy hoặc mạng gặp sự cố.",
     size=16, italic=True, color=RGBColor(0xC9, 0xD3, 0xE3))
notes(s, "Phần demo trực tiếp. Trước buổi bảo vệ: khởi động backend (uvicorn, cổng 8000) và frontend (streamlit, cổng 8501), "
         "gọi thử một ảnh để làm nóng GPU, chuẩn bị sẵn video hành trình. Nên có video quay màn hình dự phòng.")

# 16. Hạn chế & hướng phát triển
s = new_slide("Hạn chế và hướng phát triển", "5")
rect(s, 0.6, 1.4, 5.9, 5.5, RGBColor(0xFD, 0xEB, 0xEC), MSO_SHAPE.ROUNDED_RECTANGLE)
rect(s, 6.85, 1.4, 5.9, 5.5, RGBColor(0xE8, 0xF4, 0xEC), MSO_SHAPE.ROUNDED_RECTANGLE)
text(s, 0.9, 1.6, 5.4, 0.5, "Hạn chế", size=22, bold=True, color=RED, font=HEAD)
bullets(s, 0.9, 2.3, 5.4, 4.5, [
    "Leakage theo video còn một phần: mAP có thể cao hơn trên dữ liệu thật",
    "Thí nghiệm khác nhau nhiều yếu tố, mỗi run chỉ chạy một lần",
    "Chưa phân biệt được cặp biển trái/phải bằng hướng mũi tên",
    "Một số lớp chỉ có 1–2 frame thật; nhãn W-235 bị gán nhầm",
], size=18, gap=14)
text(s, 7.15, 1.6, 5.4, 0.5, "Hướng phát triển", size=22, bold=True, color=GREEN, font=HEAD)
bullets(s, 7.15, 2.3, 5.4, 4.5, [
    "Chia dữ liệu theo video và chuỗi ảnh, rồi train lại",
    "Train với fliplr = 0 hoặc lật kèm đổi nhãn sang lớp đối xứng",
    "Thí nghiệm công bằng: cùng khởi tạo, nhiều seed",
    "Thu thêm ảnh thật cho lớp hiếm, sửa nhãn W-235",
    "Hiệu chỉnh độ tin cậy, đóng gói backend thành container",
], size=18, gap=14)
notes(s, "Hạn chế lớn nhất là leakage theo video vẫn còn và các thí nghiệm chưa hoàn toàn công bằng. "
         "Hướng phát triển trực tiếp xử lý từng hạn chế: chia theo video, train lại với fliplr phù hợp, thiết kế thí nghiệm công bằng và thu thêm dữ liệu.")

# 17. Cảm ơn
s = new_slide(dark=True)
sign_badge(s, W / 2 - 0.6, 1.6, 1.2, "?", fg=NAVY, size=44)
text(s, 0.6, 3.1, W - 1.2, 1.0, "Cảm ơn thầy cô đã lắng nghe", size=40, bold=True, font=HEAD, color=WHITE, align=PP_ALIGN.CENTER)
text(s, 0.6, 4.2, W - 1.2, 0.6, "Rất mong nhận được câu hỏi và góp ý", size=20, color=RGBColor(0xC9, 0xD3, 0xE3), align=PP_ALIGN.CENTER)
notes(s, "Cảm ơn và mời hỏi đáp. Các slide dự phòng phía sau chỉ mở khi được hỏi.")

# ---------- Dự phòng ----------
s = new_slide("Dự phòng: cấu hình train của từng run")
table(s, 0.6, 1.5, 12.1, [
    ["Run", "Khởi tạo", "fliplr", "Seed", "Dữ liệu train", "Ghi chú"],
    ["Baseline", "Từ đầu (yolov8s.yaml)", "0.5", "0", "Cluster split", ""],
    ["EXP1 – CLAHE", "Pretrained COCO (yolov8s.pt)", "0.0", "0", "Cluster split + CLAHE khi train", "Ngắt ở epoch 71, resume"],
    ["EXP2 – Copy-Paste", "Từ đầu", "0.5", "0", "Cluster split + 1 627 ảnh Copy-Paste", ""],
    ["EXP3 – Kết hợp", "Từ đầu", "0.5", "42", "Như EXP2 + CLAHE khi train", "Có resume"],
], [1.9, 2.7, 0.8, 0.7, 3.5, 2.5], size=14, row_h=0.62, align_right_from=9)
text(s, 0.6, 5.0, 12.1, 0.9, "Chung: YOLOv8s, 100 epoch, batch 16, ảnh 640×640, optimizer auto (lr0 = 0.01), mosaic 1.0, tắt mosaic 10 epoch cuối.",
     size=16)
notes(s, "Slide dự phòng khi được hỏi về cấu hình train.")

s = new_slide("Dự phòng: kết quả trên tập con ít leakage")
table(s, 0.6, 1.5, 12.1, [
    ["Model", "Valid full", "Valid dedup", "Valid low-sim", "Test full", "Test dedup", "Test low-sim"],
    ["Baseline", "0.7584", "0.7605", "0.7424", "0.7556", "0.7743", "0.7797"],
    ["EXP1", "0.7769", "0.7841", "0.7614", "0.7837", "0.7999", "0.8065"],
    ["EXP2", "0.7675", "0.7676", "0.7694", "0.7670", "0.7859", "0.7854"],
    ["EXP3", "0.7574", "0.7633", "0.7448", "0.7694", "0.7821", "0.7828"],
], [1.6, 1.5, 1.5, 1.6, 1.5, 1.5, 1.6], size=15, row_h=0.6)
text(s, 0.6, 4.9, 12.1, 1.0, "dedup: mỗi frame gốc giữ một ảnh · low-sim: ảnh có cosine DINOv2 lớn nhất tới train < 0.90",
     size=15, color=MUTED)
notes(s, "Slide dự phòng: điểm trên các tập con ít bị leakage.")

s = new_slide("Dự phòng: lỗi nhãn W-235 và đường cong train")
image(s, FIG / "00_w235_mislabel.png", 0.6, 1.8, 5.2, 3.2)
image(s, FIG / "04_training_curves.png", 6.1, 1.8, 6.65, 3.2)
text(s, 0.6, 5.1, 5.2, 0.4, "5 box W-235 thực chất là biển \"Trẻ em\" (W-225)", size=13, color=MUTED, italic=True, align=PP_ALIGN.CENTER)
text(s, 6.1, 5.1, 6.65, 0.4, "mAP50-95 và loss phân loại trên valid theo epoch", size=13, color=MUTED, italic=True, align=PP_ALIGN.CENTER)
notes(s, "Slide dự phòng: lỗi nhãn W-235 và đường cong huấn luyện của bốn run.")

prs.save(OUT)
print("saved", OUT, "slides", len(prs.slides))
