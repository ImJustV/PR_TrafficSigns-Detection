"""Xuất BaoCao.md -> BaoCao.docx (Times New Roman, cỡ 14), đánh số hình/bảng tự động, render để kiểm tra."""
import os, re, subprocess
from PIL import Image
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

REP = r"E:\4nd\PR_TrafficSigns_Submission\report"
S = os.path.dirname(os.path.abspath(__file__))
FONT = "Times New Roman"
BODY, TABLE = 14, 14

# ---------- reference.docx ----------
d = Document(S + "/ref_default.docx")
names = [st.name for st in d.styles]


def font(st, size=None, bold=None, italic=None):
    f = st.font
    f.name = FONT
    rpr = st.element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts"); rpr.append(rf)
    for a in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
        if rf.get(qn(a)) is not None:
            del rf.attrib[qn(a)]
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rf.set(qn(a), FONT)
    if size: f.size = Pt(size)
    if bold is not None: f.bold = bold
    if italic is not None: f.italic = italic
    f.color.rgb = RGBColor(0, 0, 0)


for st in d.styles:
    if st.type in (WD_STYLE_TYPE.PARAGRAPH, WD_STYLE_TYPE.CHARACTER):
        try: font(st)
        except Exception: pass
# document defaults
rpr_default = d.styles.element.find(qn("w:docDefaults")).find(qn("w:rPrDefault")).find(qn("w:rPr"))
rf = rpr_default.find(qn("w:rFonts"))
if rf is None:
    rf = OxmlElement("w:rFonts"); rpr_default.append(rf)
for a in list(rf.attrib): del rf.attrib[a]
for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"): rf.set(qn(a), FONT)

for n in ["Normal", "Body Text", "First Paragraph"]:
    st = d.styles[n]; font(st, BODY)
    pf = st.paragraph_format; pf.line_spacing = 1.5; pf.space_after = Pt(6); pf.space_before = Pt(0)
    if n != "Normal":
        pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY; pf.first_line_indent = Cm(1)
c = d.styles["Compact"]; font(c, BODY)
c.paragraph_format.first_line_indent = Cm(0); c.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
c.paragraph_format.line_spacing = 1.5; c.paragraph_format.space_after = Pt(0)
for n, sz in [("Heading 1", 16), ("Heading 2", 14), ("Heading 3", 14)]:
    st = d.styles[n]; font(st, sz, bold=True, italic=(n == "Heading 3"))
    pf = st.paragraph_format; pf.space_before = Pt(18 if n == "Heading 1" else 12); pf.space_after = Pt(8)
    pf.keep_with_next = True; pf.line_spacing = 1.2
    if n == "Heading 1": pf.page_break_before = True; pf.alignment = WD_ALIGN_PARAGRAPH.CENTER
for n in ["Title", "Subtitle"]:
    st = d.styles[n]; font(st, 22 if n == "Title" else 18, bold=True, italic=False)
    st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    st.paragraph_format.space_before = Pt(120 if n == "Title" else 18)
    st.paragraph_format.space_after = Pt(60 if n == "Subtitle" else 6)
for n in ["Caption", "Image Caption", "Table Caption"]:
    st = d.styles[n]; font(st, TABLE, italic=True, bold=False)
    st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER; st.paragraph_format.space_after = Pt(10)
    st.paragraph_format.first_line_indent = Cm(0); st.paragraph_format.keep_with_next = (n == "Table Caption")
for n in ["Figure", "Captioned Figure"]:
    d.styles[n].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    d.styles[n].paragraph_format.keep_with_next = True
for n in ["Source Code", "Verbatim Char"]:
    if n in names: font(d.styles[n], TABLE if n == "Source Code" else BODY)
cs = d.styles.add_style("Center", WD_STYLE_TYPE.PARAGRAPH); cs.base_style = d.styles["Normal"]
font(cs, BODY, bold=True); cs.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER; cs.paragraph_format.space_after = Pt(10)
# table borders
ts = d.styles["Table"]; tpr = ts.element.find(qn("w:tblPr"))
if tpr is None: tpr = OxmlElement("w:tblPr"); ts.element.append(tpr)
old = tpr.find(qn("w:tblBorders"))
if old is not None: tpr.remove(old)
b = OxmlElement("w:tblBorders")
for e in ("top", "left", "bottom", "right", "insideH", "insideV"):
    x = OxmlElement("w:" + e); x.set(qn("w:val"), "single"); x.set(qn("w:sz"), "4"); x.set(qn("w:color"), "000000"); b.append(x)
tpr.append(b)
sec = d.sections[0]; sec.page_width = Cm(21); sec.page_height = Cm(29.7)
sec.left_margin = Cm(3); sec.right_margin = Cm(2); sec.top_margin = Cm(2); sec.bottom_margin = Cm(2)
p = sec.footer.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run(); r.font.name = FONT; r.font.size = Pt(13)
for t, txt in (("begin", None), (None, " PAGE "), ("end", None)):
    if t: e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), t)
    else: e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = txt
    r._r.append(e)
d.save(S + "/reference.docx")

# ---------- images ----------
os.makedirs(S + "/figures", exist_ok=True)
for f in os.listdir(REP + "/figures"):
    im = Image.open(REP + "/figures/" + f); im.thumbnail((1800, 1800))
    if f.endswith(".png"): im.save(S + "/figures/" + f, optimize=True)
    else: im.convert("RGB").save(S + "/figures/" + f, quality=90)

# ---------- markdown -> numbered markdown ----------
s = open(REP + "/BaoCao.md", encoding="utf-8").read()
s = s.replace('```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n\n', "")
s = s.replace('\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```', "\n```")
ch = fig = tab = 0; num = {}; figlist = []; tablist = []
for line in s.split("\n"):
    m = re.match(r"# Chương (\d+)", line)
    if m: ch = int(m.group(1)); fig = tab = 0
    m = re.match(r"!\[\[\[(\w+)\]\] (.*?)\]\(", line)
    if m: fig += 1; num[m.group(1)] = f"{ch}.{fig}"; figlist.append((num[m.group(1)], m.group(2)))
    m = re.match(r"Table: \[\[(\w+)\]\] (.*)", line)
    if m: tab += 1; num[m.group(1)] = f"{ch}.{tab}"; tablist.append((num[m.group(1)], m.group(2)))
s = re.sub(r"!\[\[\[(\w+)\]\] ", lambda m: f"![Hình {num[m.group(1)]}. ", s)
s = re.sub(r"Table: \[\[(\w+)\]\] ", lambda m: f"Table: Bảng {num[m.group(1)]}. ", s)
s = re.sub(r"\[\[(\w+)\]\]", lambda m: num[m.group(1)], s)
clean = lambda t: re.sub(r"[`*]", "", t)
s = s.replace("<<LIST_FIG>>", "| Số hiệu | Tên hình |\n|---|---|\n" + "\n".join(f"| Hình {n} | {clean(c)} |" for n, c in figlist))
s = s.replace("<<LIST_TAB>>", "| Số hiệu | Tên bảng |\n|---|---|\n" + "\n".join(f"| Bảng {n} | {clean(c)} |" for n, c in tablist))
assert "[[" not in s and "<<LIST" not in s
open(S + "/BaoCao_build.md", "w", encoding="utf-8").write(s)
subprocess.run(["pandoc", S + "/BaoCao_build.md", "-f", "markdown", "-t", "docx", "--reference-doc=" + S + "/reference.docx",
                "--resource-path=" + S, "-o", REP + "/BaoCao.docx"], check=True)

# ---------- post-process tables ----------
d = Document(REP + "/BaoCao.docx")
W = 9070  # 16 cm
for t in d.tables:
    pr = t._tbl.tblPr
    w = pr.find(qn("w:tblW"))
    if w is None: w = OxmlElement("w:tblW"); pr.append(w)
    w.set(qn("w:type"), "pct"); w.set(qn("w:w"), "5000")
    ncol = len(t.columns); L = [0] * ncol
    for row in t.rows:
        for i, cell in enumerate(row.cells[:ncol]): L[i] = max(L[i], min(len(cell.text), 32))
    L = [max(x, 6) + (10 if x <= 8 else 3) for x in L]
    tot = sum(L)
    for i, gc in enumerate(t._tbl.tblGrid.findall(qn("w:gridCol"))): gc.set(qn("w:w"), str(int(W * L[i] / tot)))
    for row in t.rows:
        for i, cell in enumerate(row.cells[:ncol]):
            tcPr = cell._tc.get_or_add_tcPr(); tw = tcPr.find(qn("w:tcW"))
            if tw is None: tw = OxmlElement("w:tcW"); tcPr.append(tw)
            tw.set(qn("w:type"), "dxa"); tw.set(qn("w:w"), str(int(W * L[i] / tot)))
    # repeat header row on each page
    trPr = t.rows[0]._tr.get_or_add_trPr(); h = OxmlElement("w:tblHeader"); h.set(qn("w:val"), "true"); trPr.append(h)
    for row in t.rows:
        for cell in row.cells:
            for p in cell.paragraphs:
                p.paragraph_format.line_spacing = 1.15; p.paragraph_format.space_after = Pt(2)
                for r in p.runs: r.font.size = Pt(TABLE)
    for cell in t.rows[0].cells:
        for p in cell.paragraphs:
            for r in p.runs: r.bold = True
d.save(REP + "/BaoCao.docx")

# ---------- render ----------
subprocess.run(["C:/Program Files/LibreOffice/program/soffice.exe", "--headless", "--convert-to", "pdf", "--outdir", S, REP + "/BaoCao.docx"], capture_output=True)
import pymupdf
doc = pymupdf.open(S + "/BaoCao.pdf"); n = len(doc)
for f in os.listdir(S):
    if f.startswith("sheet"): os.remove(S + "/" + f)
pages = []
for pg in doc:
    pm = pg.get_pixmap(dpi=55); pages.append(Image.frombytes("RGB", (pm.width, pm.height), pm.samples))
w, h = pages[0].size
for k in range(0, n, 10):
    c = Image.new("RGB", (w * 5, h * 2), "white")
    for i, im in enumerate(pages[k:k + 10]): c.paste(im, ((i % 5) * w, (i // 5) * h))
    c.save(f"{S}/sheet{k // 10}.png")
print("figs", len(figlist), "tabs", len(tablist), "pages", n, "MB", round(os.path.getsize(REP + "/BaoCao.docx") / 1e6, 1))
