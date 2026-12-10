# -*- coding: utf-8 -*-
"""
Build 03_PowerPoint_13_Scenes.pptx — 13 editable cinematic 16:9 slides
for "CNN – HÀNH TRÌNH DẠY MÁY TÍNH BIẾT NHÌN" (Đại học Thăng Long).
- 70% visuals (cinematic scenes + verified diagrams/charts), 30% concise academic text
- Fully editable titles, cards, tables, code snippets, and captions
- Full character dialogue in Speaker Notes (not cluttered on slide)
- Smooth Fade transitions on every slide
- Zero fabricated experimental numbers
"""
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls

BASE = Path(r"C:\Users\dlhch\.gemini\antigravity\scratch\CNN_CINEMATIC_PROJECT")
SCENE_DIR = BASE / "assets" / "scenes"
DIAG_DIR = BASE / "assets" / "diagrams"
CHART_DIR = BASE / "assets" / "charts"

# Color Palette (exact spec)
DEEP_OCEAN = RGBColor(0x08, 0x14, 0x26)
MIDNIGHT   = RGBColor(0x14, 0x23, 0x3B)
CARD_DARK  = RGBColor(0x0E, 0x1B, 0x30)
ROYAL      = RGBColor(0x25, 0x63, 0xEB)
CYAN       = RGBColor(0x22, 0xD3, 0xEE)
EMERALD    = RGBColor(0x34, 0xD3, 0x99)
AMBER      = RGBColor(0xFB, 0xBF, 0x24)
CORAL      = RGBColor(0xF8, 0x71, 0x71)
WHITE      = RGBColor(0xF8, 0xFA, 0xFC)
SLATE      = RGBColor(0x94, 0xA3, 0xB8)
BORDER_COL = RGBColor(0x1E, 0x3A, 0x5F)

FONT_MAIN = "Segoe UI"
FONT_MONO = "Consolas"


def add_fade_transition(slide):
    trans = parse_xml(f'<p:transition {nsdecls("p")} spd="med"><p:fade/></p:transition>')
    slide._element.append(trans)


def set_bg(slide, color=DEEP_OCEAN):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, x, y, w, h, fill_rgb=MIDNIGHT, border_rgb=BORDER_COL, border_pt=1.0, rounded=True):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    sh = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill_rgb
    if border_rgb is not None:
        sh.line.color.rgb = border_rgb
        sh.line.width = Pt(border_pt)
    else:
        sh.line.fill.background()
    if rounded and len(sh.adjustments) > 0:
        sh.adjustments[0] = 0.05
    return sh


def add_textbox(slide, x, y, w, h, text, size=14, bold=False, color=WHITE, font=FONT_MAIN, align=PP_ALIGN.LEFT, line_spacing=1.2):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    tf.margin_top = Inches(0.03)
    tf.margin_bottom = Inches(0.03)
    for i, line in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = line_spacing
        r = p.add_run()
        r.text = line
        r.font.name = font
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.color.rgb = color
    return tb


def add_bullets(slide, x, y, w, h, items, size=12.5, color=WHITE, accent=CYAN, space_after=6):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.06)
    tf.margin_right = Inches(0.06)
    tf.margin_top = Inches(0.04)
    tf.margin_bottom = Inches(0.04)
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = 1.18
        if isinstance(item, tuple):
            lead, body = item
            r0 = p.add_run()
            r0.text = "▸ "
            r0.font.name = FONT_MAIN
            r0.font.size = Pt(size)
            r0.font.bold = True
            r0.font.color.rgb = accent
            r1 = p.add_run()
            r1.text = lead + " "
            r1.font.name = FONT_MAIN
            r1.font.size = Pt(size)
            r1.font.bold = True
            r1.font.color.rgb = WHITE
            r2 = p.add_run()
            r2.text = body
            r2.font.name = FONT_MAIN
            r2.font.size = Pt(size)
            r2.font.color.rgb = SLATE
        else:
            r0 = p.add_run()
            r0.text = "▸ " + item
            r0.font.name = FONT_MAIN
            r0.font.size = Pt(size)
            r0.font.color.rgb = color
    return tb


def add_header(slide, scene_num, title, subtitle, accent=CYAN):
    # Top slim accent bar
    add_rect(slide, 0, 0, 13.333, 0.07, fill_rgb=accent, border_rgb=None, rounded=False)
    # Scene badge
    badge = add_rect(slide, 0.45, 0.24, 1.55, 0.34, fill_rgb=RGBColor(0x0E, 0x2A, 0x47), border_rgb=accent, border_pt=1.2)
    add_textbox(slide, 0.45, 0.26, 1.55, 0.30, f"CẢNH {scene_num:02d} / 13", size=10.5, bold=True, color=accent, align=PP_ALIGN.CENTER)
    # Main Title
    add_textbox(slide, 2.15, 0.18, 9.6, 0.46, title, size=22, bold=True, color=WHITE)
    # Subtitle
    add_textbox(slide, 2.15, 0.62, 9.8, 0.30, subtitle, size=11, color=SLATE)
    # Right brand pill
    add_textbox(slide, 10.75, 0.24, 2.15, 0.34, "ĐH THĂNG LONG • HỌC SÂU", size=9.5, bold=True, color=SLATE, align=PP_ALIGN.RIGHT)


def add_footer(slide, tech_note, slide_num):
    add_rect(slide, 0.45, 7.04, 12.43, 0.32, fill_rgb=CARD_DARK, border_rgb=BORDER_COL, border_pt=0.8)
    add_textbox(slide, 0.60, 7.06, 10.6, 0.28, tech_note, size=9.2, color=SLATE)
    add_textbox(slide, 11.4, 7.06, 1.35, 0.28, f"Slide {slide_num:02d} / 13", size=9.2, bold=True, color=CYAN, align=PP_ALIGN.RIGHT)


def add_notes(slide, notes_text):
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    tf.text = notes_text


def add_framed_picture(slide, img_path, x, y, w, h, border_rgb=BORDER_COL, caption=None):
    # Frame background
    add_rect(slide, x - 0.04, y - 0.04, w + 0.08, h + 0.08, fill_rgb=CARD_DARK, border_rgb=border_rgb, border_pt=1.3)
    slide.shapes.add_picture(str(img_path), Inches(x), Inches(y), width=Inches(w), height=Inches(h))
    if caption:
        add_rect(slide, x, y + h - 0.30, w, 0.30, fill_rgb=RGBColor(0x08, 0x14, 0x26), border_rgb=None, rounded=False)
        add_textbox(slide, x + 0.08, y + h - 0.29, w - 0.16, 0.26, caption, size=8.8, color=CYAN, align=PP_ALIGN.LEFT)


def style_table_cell(cell, text, size=10, bold=False, color=WHITE, bg=MIDNIGHT, align=PP_ALIGN.CENTER, font=FONT_MAIN):
    cell.fill.solid()
    cell.fill.fore_color.rgb = bg
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf = cell.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.06)
    tf.margin_right = Inches(0.06)
    tf.margin_top = Inches(0.04)
    tf.margin_bottom = Inches(0.04)
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.name = font
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color


def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # =========================================================================
    # SLIDE 01 — CẢNH 01: KHỞI ĐẦU HÀNH TRÌNH (POSTER MỞ ĐẦU PHIM)
    # =========================================================================
    s = prs.slides.add_slide(blank)
    set_bg(s, DEEP_OCEAN)
    add_fade_transition(s)
    # Full cinematic poster backdrop right + dark scrim left
    s.shapes.add_picture(str(SCENE_DIR / "scene_01.png"), Inches(0), Inches(0), width=Inches(13.333), height=Inches(7.5))
    # Translucent dark poster info panel on left (editable!)
    panel = add_rect(s, 0.45, 0.55, 6.25, 6.35, fill_rgb=RGBColor(0x08, 0x14, 0x26), border_rgb=CYAN, border_pt=1.6)
    # Make panel slightly transparent via alpha XML
    srgb = panel._element.xpath(".//a:solidFill/a:srgbClr")[0]
    srgb.append(parse_xml(f'<a:alpha {nsdecls("a")} val="88000"/>'))

    add_rect(s, 0.72, 0.84, 3.15, 0.34, fill_rgb=RGBColor(0x16, 0x31, 0x56), border_rgb=AMBER, border_pt=1.0)
    add_textbox(s, 0.72, 0.86, 3.15, 0.30, "CẢNH 01  •  PHƯƠNG ÁN 6  •  HỌC SÂU", size=9.8, bold=True, color=AMBER, align=PP_ALIGN.CENTER)

    add_textbox(s, 0.72, 1.38, 5.75, 1.15, "CNN – HÀNH TRÌNH\nDẠY MÁY TÍNH BIẾT NHÌN", size=30, bold=True, color=WHITE, line_spacing=1.08)
    add_textbox(s, 0.72, 2.55, 5.7, 0.38, "CNN – Teaching Machines to See", size=14.5, bold=True, color=CYAN)

    add_rect(s, 0.72, 3.04, 5.70, 1.32, fill_rgb=MIDNIGHT, border_rgb=BORDER_COL, border_pt=1.0)
    add_textbox(
        s, 0.88, 3.14, 5.40, 1.15,
        "XÂY DỰNG VÀ ĐÁNH GIÁ MẠNG NƠ-RON TÍCH CHẬP (CNN)\nCHO BÀI TOÁN PHÂN LOẠI CẢNH VẬT TỰ NHIÊN\nTRÊN BỘ DỮ LIỆU INTEL IMAGE CLASSIFICATION",
        size=11.8, bold=True, color=WHITE, line_spacing=1.28
    )

    add_textbox(s, 0.72, 4.52, 5.7, 0.62, "“Từ những điểm ảnh vô tri, một mạng nơ-ron\ncó thể học cách nhận biết thế giới.”", size=12, color=AMBER, line_spacing=1.25)

    # Editable metadata card
    add_rect(s, 0.72, 5.32, 5.70, 1.30, fill_rgb=CARD_DARK, border_rgb=ROYAL, border_pt=1.0)
    add_textbox(
        s, 0.88, 5.42, 5.40, 1.12,
        "Đơn vị:  Đại học Thăng Long  |  Học phần: Học sâu\n"
        "Sinh viên thực hiện:  [Điền Họ tên & Mã SV]\n"
        "Giảng viên hướng dẫn:  [Điền Họ tên Giảng viên / GS. K]\n"
        "Kiến trúc:  Custom CNN 4 khối — Trained From Scratch",
        size=10.5, color=SLATE, line_spacing=1.35
    )

    add_notes(s,
        "CẢNH 01 – KHỞI ĐẦU HÀNH TRÌNH (55 giây)\n"
        "[Bối cảnh] Minh đứng trước cửa kính phòng thí nghiệm AI nhìn ra núi, biển, rừng, thành phố; NEO bay bên cạnh.\n"
        "VO: Mỗi ngày mắt người nhận diện thế giới chỉ trong tích tắc, nhưng với máy tính một bức ảnh chỉ là ma trận con số vô tri.\n"
        "MINH: Con người có thể nhận ra cảnh vật chỉ trong vài giây. Liệu máy tính có thể học được khả năng đó không?\n"
        "NEO: Chúng ta sẽ tự xây dựng một mạng CNN để tìm câu trả lời."
    )

    # =========================================================================
    # SLIDE 02 — CẢNH 02: NHIỆM VỤ ĐƯỢC GIAO
    # =========================================================================
    s = prs.slides.add_slide(blank)
    set_bg(s)
    add_fade_transition(s)
    add_header(s, 2, "NHIỆM VỤ ĐƯỢC GIAO", "Bối cảnh Thị giác Máy tính, lý do chọn CNN và mục tiêu nghiên cứu", CYAN)

    add_framed_picture(s, SCENE_DIR / "scene_02.png", 0.48, 1.12, 8.25, 4.64, CYAN,
                       "Cảnh 02: GS. K giao nhiệm vụ cho Minh & NEO trước bàn hologram 6 lớp cảnh vật")

    # Right 30% concise academic cards
    add_rect(s, 8.95, 1.12, 3.92, 5.72, fill_rgb=MIDNIGHT, border_rgb=BORDER_COL, border_pt=1.2)
    add_textbox(s, 9.15, 1.26, 3.55, 0.35, "MỤC TIÊU NGHIÊN CỨU", size=13, bold=True, color=CYAN)
    add_bullets(s, 9.12, 1.68, 3.60, 3.85, [
        ("Bài toán:", "Phân loại 6 lớp cảnh vật tự nhiên & đô thị (Intel Dataset)."),
        ("Lý do chọn CNN:", "Tự học đặc trưng không gian phân cấp (cạnh → kết cấu → cảnh vật), vượt trội trích xuất thủ công."),
        ("Tự thiết kế từ đầu:", "Xây Custom CNN 4 khối bằng TensorFlow/Keras; KHÔNG dùng pretrained model làm lõi."),
        ("Đối chứng khoa học:", "So sánh Baseline vs Augmentation trên cùng SEED=42 và tập seg_test độc lập."),
    ], size=11.5, accent=CYAN, space_after=9)

    add_rect(s, 9.12, 5.58, 3.58, 1.08, fill_rgb=CARD_DARK, border_rgb=AMBER, border_pt=1.2)
    add_textbox(s, 9.24, 5.66, 3.35, 0.94, "GS. K: “Em không chỉ cần phân loại được ảnh. Em phải tự thiết kế mạng và chứng minh hiệu quả bằng thực nghiệm.”", size=10, color=AMBER, line_spacing=1.22)

    # Bottom mini KPI strip under scene
    kpis2 = [("6 LỚP", "Cảnh vật tự nhiên", CYAN), ("100% SCRATCH", "Không Pretrained", EMERALD),
             ("1.24M PARAMS", "Gọn nhẹ, minh bạch", AMBER), ("ABLATION", "Đối chứng 2 hệ thống", ROYAL)]
    for i, (k, v, col) in enumerate(kpis2):
        kx = 0.48 + i * 2.09
        add_rect(s, kx, 5.92, 1.98, 0.92, fill_rgb=CARD_DARK, border_rgb=col, border_pt=1.0)
        add_textbox(s, kx, 6.02, 1.98, 0.36, k, size=12, bold=True, color=col, align=PP_ALIGN.CENTER)
        add_textbox(s, kx, 6.40, 1.98, 0.34, v, size=9.5, color=SLATE, align=PP_ALIGN.CENTER)

    add_footer(s, "Nguồn: 01_Custom_CNN.ipynb | Học phần Học sâu — Đại học Thăng Long | Phương án 6", 2)
    add_notes(s,
        "CẢNH 02 – NHIỆM VỤ ĐƯỢC GIAO (60 giây)\n"
        "VO: Phân loại ảnh là nền tảng của Thị giác Máy tính. CNN có khả năng tự học cấu trúc không gian từ dữ liệu ảnh.\n"
        "GS. K: Em không chỉ cần phân loại được ảnh. Em phải tự thiết kế mạng và chứng minh hiệu quả bằng thực nghiệm.\n"
        "MINH: Em sẽ tự xây dựng Custom CNN từ đầu bằng TensorFlow/Keras, không dùng pretrained model, và làm thí nghiệm đối chứng.\n"
        "NEO: Nhiệm vụ đã khóa! 6 lớp cảnh vật — 100% huấn luyện từ đầu."
    )

    # =========================================================================
    # SLIDE 03 — CẢNH 03: THẾ GIỚI CỦA SÁU CẢNH VẬT
    # =========================================================================
    s = prs.slides.add_slide(blank)
    set_bg(s)
    add_fade_transition(s)
    add_header(s, 3, "THẾ GIỚI CỦA SÁU CẢNH VẬT", "Bộ dữ liệu Intel Image Classification (Kaggle) & cơ chế chia tập không rò rỉ", EMERALD)

    # Left: Scene + Verified Dataset Structure Diagram (70% visual area)
    add_framed_picture(s, SCENE_DIR / "scene_03.png", 0.48, 1.10, 5.45, 3.06, CYAN,
                       "Cảnh 03 (Bối cảnh 3D): Minh & NEO khám phá 6 miền cảnh vật")
    add_framed_picture(s, DIAG_DIR / "diag_01_dataset_structure.png", 0.48, 4.30, 5.45, 2.58, EMERALD)

    # Right: Editable Dataset Table + Real-Image Slot Notice
    add_rect(s, 6.12, 1.10, 6.76, 5.78, fill_rgb=MIDNIGHT, border_rgb=BORDER_COL, border_pt=1.2)
    add_textbox(s, 6.32, 1.24, 6.35, 0.34, "CẤU TRÚC & CHIA TẬP TRONG 01_Custom_CNN.ipynb", size=12.5, bold=True, color=CYAN)

    # Editable Table of 6 classes + Split rules
    tbl_shape = s.shapes.add_table(7, 4, Inches(6.32), Inches(1.66), Inches(6.36), Inches(2.55))
    tbl = tbl_shape.table
    headers = ["ID", "Tên lớp (classes)", "Mô tả cảnh vật", "Số mẫu (Train / Val / Test)"]
    col_widths = [0.60, 1.45, 2.25, 2.06]
    for ci, (h, cw) in enumerate(zip(headers, col_widths)):
        tbl.columns[ci].width = Inches(cw)
        style_table_cell(tbl.cell(0, ci), h, size=9.8, bold=True, color=DEEP_OCEAN, bg=CYAN)
    rows3 = [
        ("0", "buildings", "Công trình, tòa nhà đô thị", "Chờ chạy scan()"),
        ("1", "forest", "Rừng cây tự nhiên", "Chờ chạy scan()"),
        ("2", "glacier", "Sông băng, địa hình tuyết", "Chờ chạy scan()"),
        ("3", "mountain", "Núi đồi, đỉnh đá", "Chờ chạy scan()"),
        ("4", "sea", "Biển, bờ biển, đại dương", "Chờ chạy scan()"),
        ("5", "street", "Đường phố, giao thông đô thị", "Chờ chạy scan()"),
    ]
    for ri, row in enumerate(rows3, 1):
        bg_r = CARD_DARK if ri % 2 == 1 else MIDNIGHT
        for ci, val in enumerate(row):
            style_table_cell(tbl.cell(ri, ci), val, size=9.5,
                             bold=(ci == 1), color=WHITE if ci < 3 else AMBER,
                             bg=bg_r, font=FONT_MONO if ci in (0, 1) else FONT_MAIN)

    # Real image note + Split rules
    add_rect(s, 6.32, 4.38, 6.36, 1.22, fill_rgb=CARD_DARK, border_rgb=EMERALD, border_pt=1.1)
    add_bullets(s, 6.44, 4.44, 6.12, 1.12, [
        ("seg_train → 80/20 Stratified (SEED=42):", "Tạo tập Train (xa, ya) & Validation (xv, yv)."),
        ("seg_test độc lập & assert giao rỗng:", "Chặn tuyệt đối rò rỉ dữ liệu giữa 3 tập."),
        ("seg_pred (không nhãn):", "Có trong dataset gốc Kaggle; notebook chỉ quét seg_train & seg_test."),
    ], size=10.2, accent=EMERALD, space_after=4)

    add_rect(s, 6.32, 5.74, 6.36, 0.96, fill_rgb=RGBColor(0x2B, 0x1D, 0x0E), border_rgb=AMBER, border_pt=1.2)
    add_textbox(
        s, 6.46, 5.82, 6.10, 0.82,
        "LƯU Ý ẢNH DỮ LIỆU THỰC TẾ: Không thay ảnh dataset bằng hình hoạt hình.\nSau khi chạy cell 2 của 01_Custom_CNN.ipynb trên Colab, chèn trực tiếp ảnh mẫu thật (2×3) và biểu đồ class_counts.png vào khung này.",
        size=9.5, color=AMBER, line_spacing=1.25
    )

    add_footer(s, "Nguồn dataset: kagglehub.dataset_download('puneet6060/intel-image-classification') | SEED=42", 3)
    add_notes(s,
        "CẢNH 03 – THẾ GIỚI CỦA SÁU CẢNH VẬT (65 giây)\n"
        "VO: Intel Image Classification gồm 6 lớp cảnh vật và cấu trúc seg_train, seg_test, seg_pred.\n"
        "NEO: Hàm scan() đọc seg_train và seg_test, chia phân tầng 80/20 với SEED=42 và giữ seg_test độc lập hoàn toàn.\n"
        "MINH: Câu lệnh assert kiểm tra giao rỗng giữa 3 tập. Ảnh mẫu thực tế và số lượng chính xác sẽ xuất hiện ngay khi chạy notebook."
    )

    # =========================================================================
    # SLIDE 04 — CẢNH 04: NHÀ MÁY XỬ LÝ DỮ LIỆU
    # =========================================================================
    s = prs.slides.add_slide(blank)
    set_bg(s)
    add_fade_transition(s)
    add_header(s, 4, "NHÀ MÁY XỬ LÝ DỮ LIỆU", "Chuẩn hóa đầu vào 150×150×3, tf.data.Dataset và vị trí Rescaling trong mô hình", CYAN)

    # Top-left scene + Right large pipeline diagram (70% visual)
    add_framed_picture(s, SCENE_DIR / "scene_04.png", 0.48, 1.10, 4.75, 2.67, CYAN,
                       "Cảnh 04: NEO dẫn Minh qua dây chuyền xử lý ảnh")
    add_framed_picture(s, DIAG_DIR / "diag_02_preprocessing_pipeline.png", 5.42, 1.10, 7.46, 4.20, ROYAL)

    # Bottom-left editable parameter table
    add_rect(s, 0.48, 3.92, 4.75, 2.95, fill_rgb=MIDNIGHT, border_rgb=BORDER_COL, border_pt=1.2)
    add_textbox(s, 0.66, 4.04, 4.40, 0.32, "THÔNG SỐ PIPELINE CHÍNH XÁC", size=11.5, bold=True, color=CYAN)
    tbl4 = s.shapes.add_table(5, 2, Inches(0.64), Inches(4.42), Inches(4.42), Inches(2.26)).table
    tbl4.columns[0].width = Inches(1.85)
    tbl4.columns[1].width = Inches(2.57)
    p4 = [
        ("Kích thước ảnh", "150 × 150 × 3 (RGB)"),
        ("Batch size", "32 ảnh / batch"),
        ("Tỷ lệ chia", "Train 80% / Val 20% (Stratified)"),
        ("Tập Test", "seg_test hoàn toàn độc lập"),
        ("Chuẩn hóa & Aug", "Đặt BÊN TRONG mô hình Keras"),
    ]
    for ri, (k, v) in enumerate(p4):
        style_table_cell(tbl4.cell(ri, 0), k, size=9.8, bold=True, color=CYAN, bg=CARD_DARK, align=PP_ALIGN.LEFT)
        style_table_cell(tbl4.cell(ri, 1), v, size=9.8, color=WHITE, bg=MIDNIGHT, align=PP_ALIGN.LEFT)

    # Bottom-right key insight bar
    add_rect(s, 5.42, 5.45, 7.46, 1.42, fill_rgb=CARD_DARK, border_rgb=AMBER, border_pt=1.2)
    add_textbox(s, 5.60, 5.56, 7.10, 0.30, "VÌ SAO ĐẶT RESCALING(1/255) & AUGMENTATION BÊN TRONG MÔ HÌNH?", size=10.8, bold=True, color=AMBER)
    add_bullets(s, 5.58, 5.90, 7.12, 0.90, [
        ("Đồng bộ suy luận:", "File .keras tự động chuẩn hóa pixel [0, 255] → [0, 1] khi dự đoán ảnh mới ở bước Demo."),
        ("Tối ưu GPU & an toàn:", "Augmentation chạy trên GPU khi training=True và tự tắt khi Validation/Test."),
    ], size=10.2, accent=AMBER, space_after=4)

    add_footer(s, "Code đối chiếu: decode(path, label), dataset(x, y, train=False) & L.Rescaling(1/255) trong 01_Custom_CNN.ipynb", 4)
    add_notes(s,
        "CẢNH 04 – NHÀ MÁY XỬ LÝ DỮ LIỆU (65 giây)\n"
        "VO: Pipeline tf.data giải mã RGB, resize 150×150, ensure_shape, shuffle(SEED=42) cho train, batch 32 và prefetch AUTOTUNE.\n"
        "NEO: Lớp Rescaling(1/255) và khối Augmentation được đặt ngay bên trong mô hình Keras!\n"
        "MINH: Nhờ vậy khi lưu .keras để dự đoán ảnh mới, bước chuẩn hóa pixel luôn đồng bộ, tránh sai lệch."
    )

    # =========================================================================
    # SLIDE 05 — CẢNH 05: PHÒNG THÍ NGHIỆM BIẾN ĐỔI
    # =========================================================================
    s = prs.slides.add_slide(blank)
    set_bg(s)
    add_fade_transition(s)
    add_header(s, 5, "PHÒNG THÍ NGHIỆM BIẾN ĐỔI", "Data Augmentation động trong Keras giúp tăng đa dạng dữ liệu & hạn chế Overfitting", AMBER)

    add_framed_picture(s, SCENE_DIR / "scene_05.png", 0.48, 1.10, 5.20, 2.93, AMBER,
                       "Cảnh 05: Minh & NEO quan sát các phép biến đổi quang học")
    add_framed_picture(s, DIAG_DIR / "diag_03_augmentation_ops.png", 5.86, 1.10, 7.02, 3.95, AMBER)

    # Bottom-left concise parameters
    add_rect(s, 0.48, 4.18, 5.20, 2.68, fill_rgb=MIDNIGHT, border_rgb=AMBER, border_pt=1.2)
    add_textbox(s, 0.66, 4.30, 4.85, 0.34, "3 PHÉP BIẾN ĐỔI CHÍNH XÁC TỪ CODE", size=11.8, bold=True, color=AMBER)
    add_bullets(s, 0.64, 4.70, 4.88, 2.05, [
        ('RandomFlip("horizontal", seed=42):', "Lật ngang trái-phải, bảo toàn ngữ nghĩa cảnh vật (không lật dọc trời/đất)."),
        ("RandomRotation(0.08, seed=43):", "Xoay nhẹ trong khoảng ±28.8° mô phỏng góc chụp nghiêng."),
        ("RandomZoom(0.10, seed=44):", "Thu phóng ±10% giúp CNN học đặc trưng đa tỷ lệ."),
    ], size=10.8, accent=AMBER, space_after=7)

    # Bottom-right note on real augmented preview
    add_rect(s, 5.86, 5.20, 7.02, 1.66, fill_rgb=CARD_DARK, border_rgb=EMERALD, border_pt=1.2)
    add_textbox(s, 6.04, 5.32, 6.66, 0.30, "MỤC ĐÍCH KHOA HỌC & ẢNH BIẾN ĐỔI THỰC TẾ", size=11, bold=True, color=EMERALD)
    add_bullets(s, 6.02, 5.66, 6.70, 1.12, [
        ("Hạn chế Overfitting:", "Mỗi epoch mô hình nhìn thấy biến thể mới mà không làm tăng dung lượng đĩa."),
        ("Chế độ an toàn:", "Chỉ kích hoạt khi training=True; tắt hoàn toàn khi đánh giá Validation & Test."),
        ("Cập nhật ảnh thực tế:", "Sau khi chạy cell 3 của notebook, có thể thay khung minh họa bằng ảnh 1×4 (Original + 3 Augmented) thật."),
    ], size=10.0, accent=EMERALD, space_after=4)

    add_footer(s, "Hàm augmentation(): Sequential([RandomFlip('horizontal'), RandomRotation(0.08), RandomZoom(0.1)])", 5)
    add_notes(s,
        "CẢNH 05 – PHÒNG THÍ NGHIỆM BIẾN ĐỔI (60 giây)\n"
        "VO: Data Augmentation giúp mô hình thấy nhiều góc nhìn khác nhau của cùng một cảnh vật để giảm Overfitting.\n"
        "NEO: Ba phép biến đổi trong code: RandomFlip horizontal, RandomRotation 0.08 (±28.8°) và RandomZoom 0.10 (±10%).\n"
        "MINH: Không lật dọc vì bầu trời không thể ở dưới đất! Và Augmentation chỉ chạy khi training=True."
    )

    # =========================================================================
    # SLIDE 06 — CẢNH 06: BƯỚC VÀO BÊN TRONG CNN
    # =========================================================================
    s = prs.slides.add_slide(blank)
    set_bg(s)
    add_fade_transition(s)
    add_header(s, 6, "BƯỚC VÀO BÊN TRONG CNN", "Nguyên lý toán học: Convolution 3×3, Feature Map, ReLU & MaxPooling 2×2", CYAN)

    add_framed_picture(s, SCENE_DIR / "scene_06.png", 0.48, 1.10, 5.10, 2.87, AMBER,
                       "Cảnh 06: Minh & NEO bước vào ma trận điểm ảnh quan sát Kernel 3×3")
    add_framed_picture(s, DIAG_DIR / "diag_04_cnn_math_internals.png", 5.76, 1.10, 7.12, 4.00, CYAN)

    add_rect(s, 0.48, 4.12, 5.10, 2.74, fill_rgb=MIDNIGHT, border_rgb=BORDER_COL, border_pt=1.2)
    add_textbox(s, 0.66, 4.24, 4.75, 0.32, "CƠ CHẾ HỌC ĐẶC TRƯNG PHÂN CẤP", size=11.5, bold=True, color=CYAN)
    add_bullets(s, 0.64, 4.62, 4.78, 2.15, [
        ("Convolution 3×3 (padding='same'):", "Trượt bộ lọc trích xuất đặc trưng cục bộ, giữ nguyên H×W."),
        ("ReLU(z) = max(0, z):", "Loại bỏ giá trị âm, đưa tính phi tuyến vào mạng."),
        ("MaxPooling2D(2×2):", "Giữ tín hiệu mạnh nhất, nén kích thước theo floor(H/2)."),
        ("Từ đơn giản → phức tạp:", "Cạnh & màu sắc → Kết cấu lá/sóng → Hình khối → Toàn cảnh."),
    ], size=10.5, accent=CYAN, space_after=6)

    # Bottom-right verified math formula bar
    add_rect(s, 5.76, 5.26, 7.12, 1.60, fill_rgb=CARD_DARK, border_rgb=EMERALD, border_pt=1.2)
    add_textbox(s, 5.94, 5.36, 6.75, 0.30, "KIỂM CHỨNG CÔNG THỨC KÍCH THƯỚC TENSOR", size=10.8, bold=True, color=EMERALD)
    add_textbox(
        s, 5.94, 5.72, 6.75, 1.04,
        "• Conv2D(kernel=3, stride=1, padding='same'):   H_out = H_in ,  W_out = W_in\n"
        "• MaxPooling2D(pool_size=2, stride=2):          H_out = floor(H_in / 2)\n"
        "• Chuỗi kích thước thực tế qua 4 khối:          150  →  75  →  37  →  18  →  9",
        size=10.5, bold=True, color=WHITE, font=FONT_MONO, line_spacing=1.35
    )

    add_footer(s, "Nguyên lý toán học chuẩn xác 100% — Không để yếu tố điện ảnh làm sai lệch bản chất thuật toán", 6)
    add_notes(s,
        "CẢNH 06 – BƯỚC VÀO BÊN TRONG CNN (70 giây)\n"
        "VO: Phép tích chập trượt bộ lọc 3×3 với padding='same' để trích đặc trưng cục bộ.\n"
        "NEO: ReLU(z) = max(0, z) tạo tính phi tuyến; MaxPooling 2×2 giảm một nửa kích thước theo floor(H/2): 150 → 75 → 37 → 18 → 9.\n"
        "MINH: Các khối đầu học cạnh và màu sắc, các khối sâu ghép nối thành tán rừng, tòa nhà hay đỉnh núi."
    )

    # =========================================================================
    # SLIDE 07 — CẢNH 07: XÂY DỰNG BỘ NÃO NHÂN TẠO (CAO TRÀO KỸ THUẬT)
    # =========================================================================
    s = prs.slides.add_slide(blank)
    set_bg(s)
    add_fade_transition(s)
    add_header(s, 7, "XÂY DỰNG BỘ NÃO NHÂN TẠO", "CUSTOM CNN – TRAINED FROM SCRATCH (Không dùng VGG / ResNet / MobileNet)", AMBER)

    # Top hero: Cinematic scene left + Full verified architecture diagram right
    add_framed_picture(s, SCENE_DIR / "scene_07.png", 0.48, 1.08, 4.95, 2.78, AMBER,
                       "Cảnh 07 (Cao trào): Minh lắp ráp 4 khối Custom CNN")
    add_framed_picture(s, DIAG_DIR / "diag_05_custom_cnn_architecture.png", 5.60, 1.08, 7.28, 4.10, CYAN)

    # Bottom-left badge + summary metrics
    add_rect(s, 0.48, 3.98, 4.95, 0.56, fill_rgb=RGBColor(0x0B, 0x33, 0x2A), border_rgb=EMERALD, border_pt=1.5)
    add_textbox(s, 0.48, 4.04, 4.95, 0.42, "CUSTOM CNN — TRAINED FROM SCRATCH (1,242,470 PARAMS)", size=11, bold=True, color=EMERALD, align=PP_ALIGN.CENTER)

    # Editable Layer-by-Layer Tensor Table (Bottom wide)
    tbl7 = s.shapes.add_table(7, 5, Inches(0.48), Inches(4.66), Inches(4.95), Inches(2.24)).table
    w7 = [1.05, 1.15, 0.95, 0.72, 1.08]
    h7 = ["Giai đoạn", "Filters / Head", "Output", "Drop", "Tham số"]
    for ci, (hh, ww) in enumerate(zip(h7, w7)):
        tbl7.columns[ci].width = Inches(ww)
        style_table_cell(tbl7.cell(0, ci), hh, size=8.6, bold=True, color=DEEP_OCEAN, bg=CYAN)
    r7 = [
        ("Block 1", "2×Conv 32+BN", "75×75×32", "0.10", "10,336"),
        ("Block 2", "2×Conv 64+BN", "37×37×64", "0.15", "55,808"),
        ("Block 3", "2×Conv 128+BN", "18×18×128", "0.20", "222,208"),
        ("Block 4", "2×Conv 256+BN", "9×9×256", "0.25", "886,784"),
        ("GAP→Dense", "GAP + D256", "256", "0.40", "65,792"),
        ("Output", "Dense 6 Softmax", "6 lớp", "—", "1,542"),
    ]
    for ri, row in enumerate(r7, 1):
        bg_r = CARD_DARK if ri % 2 == 1 else MIDNIGHT
        for ci, val in enumerate(row):
            style_table_cell(tbl7.cell(ri, ci), val, size=8.4, bold=(ci in (0, 2)),
                             color=EMERALD if ci == 2 else (AMBER if ci == 4 else WHITE),
                             bg=bg_r, font=FONT_MONO if ci >= 2 else FONT_MAIN)

    # Bottom-right tensor reduction chart
    add_framed_picture(s, CHART_DIR / "chart_02_tensor_spatial_reduction.png", 5.60, 5.30, 7.28, 1.60, BORDER_COL)

    add_footer(s, "Khớp 100% build(use_aug): Trainable = 1,240,550 | Non-trainable (BatchNorm) = 1,920 | Total = 1,242,470", 7)
    add_notes(s,
        "CẢNH 07 – XÂY DỰNG BỘ NÃO NHÂN TẠO (80 giây — Cao trào kỹ thuật)\n"
        "VO: Không dùng VGG, ResNet hay MobileNet. Mô hình tự thiết kế từ đầu với đúng 1,242,470 tham số.\n"
        "MINH: Bốn khối Conv Block tăng dần 32, 64, 128, 256 filters; mỗi khối 2 lượt Conv2D 3×3 → BatchNorm → ReLU, MaxPool(2) và Dropout tăng từ 0.10 đến 0.25.\n"
        "NEO: Không gian nén 150 → 75 → 37 → 18 → 9, rồi GlobalAveragePooling2D gom về 256 trước Dense(256) và Dense(6, Softmax)!"
    )

    # =========================================================================
    # SLIDE 08 — CẢNH 08: BÍ MẬT CỦA TỪNG KHỐI
    # =========================================================================
    s = prs.slides.add_slide(blank)
    set_bg(s)
    add_fade_transition(s)
    add_header(s, 8, "BÍ MẬT CỦA TỪNG KHỐI", "Vai trò từng lớp, lý do chọn 4 blocks + GAP và phân biệt thiết kế vs kết luận", CYAN)

    add_framed_picture(s, SCENE_DIR / "scene_08.png", 0.48, 1.10, 4.90, 2.76, CYAN,
                       "Cảnh 08: NEO tách lớp hologram giải thích từng thành phần conv_block")
    add_framed_picture(s, CHART_DIR / "chart_01_params_and_gap_comparison.png", 5.56, 1.10, 7.32, 3.88, EMERALD)

    # Bottom-left editable design rationale list
    add_rect(s, 0.48, 4.02, 4.90, 2.86, fill_rgb=MIDNIGHT, border_rgb=BORDER_COL, border_pt=1.2)
    add_textbox(s, 0.66, 4.14, 4.55, 0.30, "VAI TRÒ CÁC LỚP TRONG KIẾN TRÚC", size=11.2, bold=True, color=CYAN)
    add_bullets(s, 0.64, 4.48, 4.58, 2.34, [
        ("Conv2D(3×3, use_bias=False):", "Bỏ bias vì BatchNorm ngay sau đã có tham số β."),
        ("BatchNorm + ReLU:", "Ổn định phân phối kích hoạt, tăng tốc hội tụ."),
        ("2×Conv 3×3:", "Trường nhìn tương đương 5×5 nhưng ít tham số hơn 28%."),
        ("Dropout + GAP + Softmax:", "Điều chuẩn chống overfit, nén 9×9×256 → 256, xuất xác suất 6 lớp."),
    ], size=10.1, accent=CYAN, space_after=5)

    # Bottom-right academic rigor callout
    add_rect(s, 5.56, 5.14, 7.32, 1.74, fill_rgb=CARD_DARK, border_rgb=AMBER, border_pt=1.3)
    add_textbox(s, 5.74, 5.24, 6.95, 0.30, "PHÂN BIỆT LỰA CHỌN THIẾT KẾ vs KẾT LUẬN THỰC NGHIỆM", size=11, bold=True, color=AMBER)
    add_bullets(s, 5.72, 5.58, 6.98, 1.22, [
        ("Lựa chọn thiết kế (Design Rationale):", "4 khối (32→256), kernel 3×3 và GAP (giảm 80.7× tham số đầu phân loại so với Flatten) là lựa chọn kỹ thuật chuẩn dựa trên các lớp Keras phổ biến."),
        ("Giới hạn tuyên bố:", "KHÔNG tuyên bố kiến trúc mới trong nghiên cứu; hiệu quả thực sự của thiết kế chỉ được xác nhận sau khi chạy thực nghiệm đối chứng."),
    ], size=10.2, accent=AMBER, space_after=5)

    add_footer(s, "Đối chiếu toán học: Flatten(20,736)→Dense(256) = 5,308,672 params vs GAP(256)→Dense(256) = 65,792 params (giảm 80.7×)", 8)
    add_notes(s,
        "CẢNH 08 – BÍ MẬT CỦA TỪNG KHỐI (65 giây)\n"
        "NEO: Conv2D dùng use_bias=False vì ngay sau là BatchNorm. Dùng GAP thay Flatten giúp giảm 80.7 lần số tham số tại lớp Dense(256)!\n"
        "MINH: Đây là lựa chọn thiết kế dựa trên các khối Keras chuẩn, không tuyên bố phát minh mới; hiệu quả cuối cùng cần thực nghiệm chứng minh."
    )

    # =========================================================================
    # SLIDE 09 — CẢNH 09: TỪ Ý TƯỞNG ĐẾN CODE
    # =========================================================================
    s = prs.slides.add_slide(blank)
    set_bg(s)
    add_fade_transition(s)
    add_header(s, 9, "TỪ Ý TƯỞNG ĐẾN CODE", "Trích đoạn mã nguồn thực tế từ 01_Custom_CNN.ipynb (TensorFlow / Keras)", ROYAL)

    # Left: Scene 09 (visual) + Key Architecture Summary Card
    add_framed_picture(s, SCENE_DIR / "scene_09.png", 0.48, 1.10, 5.10, 2.87, ROYAL,
                       "Cảnh 09: Minh trực tiếp lập trình Custom CNN bằng TensorFlow/Keras")

    add_rect(s, 0.48, 4.12, 5.10, 2.74, fill_rgb=MIDNIGHT, border_rgb=EMERALD, border_pt=1.2)
    add_textbox(s, 0.66, 4.24, 4.75, 0.32, "MODEL SUMMARY (XÁC MINH TỪ CODE)", size=11.5, bold=True, color=EMERALD)
    add_textbox(
        s, 0.66, 4.62, 4.75, 2.15,
        "Model: functional  (build(True).summary())\n"
        "───────────────────────────────────────────\n"
        "InputLayer       (None, 150, 150, 3)      0\n"
        "Aug + Rescaling  (None, 150, 150, 3)      0\n"
        "Conv Block 1–4   → (None, 9, 9, 256) 1,175,136\n"
        "GlobalAvgPool2D  (None, 256)              0\n"
        "Dense(256)+Drop  (None, 256)         65,792\n"
        "Dense(6,softmax) (None, 6)            1,542\n"
        "───────────────────────────────────────────\n"
        "Total: 1,242,470 | Trainable: 1,240,550",
        size=9.3, color=WHITE, font=FONT_MONO, line_spacing=1.22
    )

    # Right: 100% EDITABLE Real Code Panel from 01_Custom_CNN.ipynb!
    add_rect(s, 5.76, 1.10, 7.12, 5.76, fill_rgb=RGBColor(0x0B, 0x15, 0x26), border_rgb=CYAN, border_pt=1.4)
    add_rect(s, 5.76, 1.10, 7.12, 0.42, fill_rgb=MIDNIGHT, border_rgb=None, rounded=False)
    add_textbox(s, 5.95, 1.16, 6.75, 0.30, "01_Custom_CNN.ipynb  —  Hàm conv_block() & build(use_aug)", size=10.5, bold=True, color=CYAN, font=FONT_MONO)

    real_code = (
        "def conv_block(x, f, d):\n"
        "    for _ in range(2):\n"
        '        x = L.Conv2D(f, 3, padding="same", use_bias=False)(x)\n'
        "        x = L.BatchNormalization()(x)\n"
        "        x = L.ReLU()(x)\n"
        "    return L.Dropout(d)(L.MaxPooling2D(2)(x))\n\n"
        "def build(use_aug):\n"
        "    inp = tf.keras.Input((*SIZE, 3)); x = inp\n"
        "    if use_aug: x = augmentation()(x)\n"
        "    x = L.Rescaling(1/255)(x)\n"
        "    for f, d in zip([32, 64, 128, 256], [.1, .15, .2, .25]):\n"
        "        x = conv_block(x, f, d)\n"
        "    x = L.GlobalAveragePooling2D()(x)\n"
        '    x = L.Dense(256, activation="relu")(x)\n'
        "    x = L.Dropout(.4)(x)\n"
        '    return tf.keras.Model(inp, L.Dense(6, activation="softmax")(x))\n\n'
        "build(True).summary()"
    )
    add_textbox(s, 5.95, 1.66, 6.76, 4.15, real_code, size=10.6, color=WHITE, font=FONT_MONO, line_spacing=1.28)

    add_rect(s, 5.95, 5.96, 6.74, 0.72, fill_rgb=CARD_DARK, border_rgb=AMBER, border_pt=1.0)
    add_textbox(s, 6.08, 6.04, 6.50, 0.56, "100% mã nguồn thực tế — Sinh viên tự thiết kế bằng Keras Functional API.\nChỉ một cờ use_aug tạo ra 2 hệ thống đối chứng có kiến trúc xương sống đồng nhất.", size=9.8, color=AMBER, line_spacing=1.25)

    add_footer(s, "Trích nguyên văn cell 4 của 01_Custom_CNN.ipynb — Không sử dụng code giả hay thư viện pretrained", 9)
    add_notes(s,
        "CẢNH 09 – TỪ Ý TƯỞNG ĐẾN CODE (60 giây)\n"
        "VO: Toàn bộ kiến trúc Custom CNN gói gọn trong chưa đầy 20 dòng Keras Functional API sạch và dễ tái lập.\n"
        "MINH: Hàm conv_block(x, f, d) mô-đun hóa từng khối tích chập; hàm build(use_aug) bật tắt Augmentation chỉ qua một tham số.\n"
        "NEO: Toàn bộ kiến trúc minh bạch, sinh viên tự viết từ đầu và kiểm chứng qua build(True).summary()."
    )

    # =========================================================================
    # SLIDE 10 — CẢNH 10: QUÁ TRÌNH HUẤN LUYỆN
    # =========================================================================
    s = prs.slides.add_slide(blank)
    set_bg(s)
    add_fade_transition(s)
    add_header(s, 10, "QUÁ TRÌNH HUẤN LUYỆN", "Forward/Backpropagation, bộ tối ưu Adam & 3 Callback giám sát val_loss", CYAN)

    add_framed_picture(s, SCENE_DIR / "scene_10.png", 0.48, 1.10, 5.05, 2.84, CYAN,
                       "Cảnh 10: Luồng ánh sáng Forward (Cyan) & Backpropagation (Amber)")
    add_framed_picture(s, DIAG_DIR / "diag_07_training_loop.png", 5.72, 1.10, 7.16, 4.02, AMBER)

    # Bottom-left editable hyperparameter table
    add_rect(s, 0.48, 4.08, 5.05, 2.78, fill_rgb=MIDNIGHT, border_rgb=BORDER_COL, border_pt=1.2)
    add_textbox(s, 0.66, 4.18, 4.70, 0.30, "CẤU HÌNH HUẤN LUYỆN CHÍNH XÁC", size=11.5, bold=True, color=CYAN)
    tbl10 = s.shapes.add_table(5, 2, Inches(0.64), Inches(4.54), Inches(4.72), Inches(2.18)).table
    tbl10.columns[0].width = Inches(1.82)
    tbl10.columns[1].width = Inches(2.90)
    rows10 = [
        ("Optimizer", "Adam (learning_rate = 0.001)"),
        ("Hàm mất mát", "Sparse Categorical Crossentropy"),
        ("Batch / Epochs", "Batch size 32 | Tối đa 30 epochs"),
        ("Monitor Metric", "val_loss trên tập Validation"),
        ("SEED cố định", "SEED = 42 (tf.keras.utils.set_random_seed)"),
    ]
    for ri, (k, v) in enumerate(rows10):
        style_table_cell(tbl10.cell(ri, 0), k, size=9.6, bold=True, color=CYAN, bg=CARD_DARK, align=PP_ALIGN.LEFT)
        style_table_cell(tbl10.cell(ri, 1), v, size=9.5, color=WHITE, bg=MIDNIGHT, align=PP_ALIGN.LEFT)

    # Bottom-right callbacks summary
    add_rect(s, 5.72, 5.26, 7.16, 1.60, fill_rgb=CARD_DARK, border_rgb=EMERALD, border_pt=1.2)
    add_textbox(s, 5.90, 5.36, 6.80, 0.28, "3 CALLBACK BẢO VỆ QUÁ TRÌNH TỐI ƯU HÓA", size=10.8, bold=True, color=EMERALD)
    add_bullets(s, 5.88, 5.68, 6.84, 1.12, [
        ("ModelCheckpoint:", "Lưu tự động tệp .keras có val_loss thấp nhất (save_best_only=True)."),
        ("ReduceLROnPlateau:", "Giảm 50% learning rate sau 3 epoch val_loss đi ngang (min_lr=1e-6)."),
        ("EarlyStopping:", "Dừng sớm sau 6 epoch không cải thiện và khôi phục trọng số tốt nhất."),
    ], size=9.8, accent=EMERALD, space_after=3)

    add_footer(s, "Nguyên tắc khoa học: Chọn checkpoint và dừng sớm theo tập Validation — Tuyệt đối không dùng tập Test", 10)
    add_notes(s,
        "CẢNH 10 – QUÁ TRÌNH HUẤN LUYỆN (60 giây)\n"
        "VO: Forward Pass tính xác suất 6 lớp và Sparse Categorical Crossentropy; Backpropagation cập nhật 1.24 triệu trọng số bằng Adam(0.001).\n"
        "NEO: Ba callback bảo vệ theo val_loss: ModelCheckpoint, ReduceLROnPlateau (patience=3, factor=0.5) và EarlyStopping (patience=6).\n"
        "MINH: Không dùng tập Test để chọn checkpoint hay siêu tham số."
    )

    # =========================================================================
    # SLIDE 11 — CẢNH 11: CUỘC THỬ NGHIỆM (ĐỐI CHỨNG TRUNG THỰC)
    # =========================================================================
    s = prs.slides.add_slide(blank)
    set_bg(s)
    add_fade_transition(s)
    add_header(s, 11, "CUỘC THỬ NGHIỆM ĐỐI CHỨNG", "Hệ thống A (Không Augmentation) vs Hệ thống B (Có Augmentation)", AMBER)

    add_framed_picture(s, SCENE_DIR / "scene_11.png", 0.48, 1.10, 5.05, 2.84, ROYAL,
                       "Cảnh 11: Thiết kế đối chứng song song Hệ thống A vs Hệ thống B")
    add_framed_picture(s, CHART_DIR / "chart_03_ablation_status_board.png", 5.72, 1.10, 7.16, 4.02, AMBER)

    # Bottom-left editable comparison table (HONEST PENDING STATUS!)
    add_rect(s, 0.48, 4.08, 5.05, 2.78, fill_rgb=MIDNIGHT, border_rgb=AMBER, border_pt=1.3)
    add_textbox(s, 0.66, 4.18, 4.70, 0.30, "BẢNG ĐỐI CHỨNG THỰC NGHIỆM (CHỈNH SỬA ĐƯỢC)", size=10.5, bold=True, color=AMBER)
    tbl11 = s.shapes.add_table(5, 3, Inches(0.62), Inches(4.54), Inches(4.76), Inches(2.18)).table
    tbl11.columns[0].width = Inches(1.56)
    tbl11.columns[1].width = Inches(1.60)
    tbl11.columns[2].width = Inches(1.60)
    style_table_cell(tbl11.cell(0, 0), "Tiêu chí", size=9.2, bold=True, color=DEEP_OCEAN, bg=AMBER)
    style_table_cell(tbl11.cell(0, 1), "Hệ thống A (Base)", size=9.2, bold=True, color=WHITE, bg=ROYAL)
    style_table_cell(tbl11.cell(0, 2), "Hệ thống B (Aug)", size=9.2, bold=True, color=DEEP_OCEAN, bg=EMERALD)
    rows11 = [
        ("Augmentation", "TẮT (False)", "BẬT (Flip/Rot/Zoom)"),
        ("Best Val Loss", "Chưa chạy", "Chưa chạy"),
        ("Best Val Acc", "Chưa chạy", "Chưa chạy"),
        ("Thời gian (s)", "Chưa chạy", "Chưa chạy"),
    ]
    for ri, row in enumerate(rows11, 1):
        bg_r = CARD_DARK if ri % 2 == 1 else MIDNIGHT
        for ci, val in enumerate(row):
            style_table_cell(tbl11.cell(ri, ci), val, size=9.2, bold=(ci == 0),
                             color=AMBER if val == "Chưa chạy" else WHITE, bg=bg_r)

    # Bottom-right scientific honesty banner
    add_rect(s, 5.72, 5.26, 7.16, 1.60, fill_rgb=RGBColor(0x2B, 0x1D, 0x0E), border_rgb=AMBER, border_pt=1.5)
    add_textbox(s, 5.90, 5.36, 6.80, 0.32, "TRẠNG THÁI: CHƯA CÓ KẾT QUẢ THỰC NGHIỆM", size=11.8, bold=True, color=AMBER)
    add_bullets(s, 5.88, 5.72, 6.84, 1.08, [
        ("Trung thực khoa học:", "01_Custom_CNN.ipynb chưa chạy fit() — Không dựng biểu đồ giả, chưa tuyên bố mô hình nào thắng."),
        ("Lưu ý kỹ thuật Keras 3:", "Kiểm tra tương thích model.set_weights(initial) khi chạy Colab (đã ghi rõ trong CHANGELOG.md)."),
    ], size=10.0, accent=AMBER, space_after=4)

    add_footer(s, "Sau khi chạy Colab GPU: thay khung trên bằng baseline_curves.png & augmentation_curves.png thực tế", 11)
    add_notes(s,
        "CẢNH 11 – CUỘC THỬ NGHIỆM (60 giây)\n"
        "VO: Hai hệ thống A (không Augmentation) và B (có Augmentation) giữ điều kiện tương đương về SEED=42, dữ liệu và siêu tham số.\n"
        "MINH: Hiện notebook chưa chạy huấn luyện nên ghi rõ CHƯA CÓ KẾT QUẢ THỰC NGHIỆM. Tuyệt đối không vẽ đường cong giả hay tuyên bố B thắng A.\n"
        "NEO: Khi chạy xong trên Colab, biểu đồ thật từ history.csv sẽ điền trực tiếp vào slide này."
    )

    # =========================================================================
    # SLIDE 12 — CẢNH 12: THỬ THÁCH CUỐI CÙNG
    # =========================================================================
    s = prs.slides.add_slide(blank)
    set_bg(s)
    add_fade_transition(s)
    add_header(s, 12, "THỬ THÁCH CUỐI CÙNG", "Đánh giá trên tập kiểm thử độc lập seg_test & phản biện khoa học từ GS. K", CORAL)

    add_framed_picture(s, SCENE_DIR / "scene_12.png", 0.48, 1.10, 4.95, 2.78, CYAN,
                       "Cảnh 12: GS. K đặt câu hỏi phản biện trước Ma trận nhầm lẫn seg_test")
    add_framed_picture(s, CHART_DIR / "chart_04_evaluation_protocol_board.png", 5.62, 1.10, 7.26, 4.08, CORAL)

    # Bottom-left editable test metrics table (honest pending status)
    add_rect(s, 0.48, 4.02, 4.95, 2.84, fill_rgb=MIDNIGHT, border_rgb=CYAN, border_pt=1.2)
    add_textbox(s, 0.66, 4.12, 4.60, 0.30, "CHỈ SỐ ĐÁNH GIÁ seg_test (CHỈNH SỬA ĐƯỢC)", size=10.5, bold=True, color=CYAN)
    tbl12 = s.shapes.add_table(5, 3, Inches(0.62), Inches(4.48), Inches(4.66), Inches(2.24)).table
    tbl12.columns[0].width = Inches(1.66)
    tbl12.columns[1].width = Inches(1.50)
    tbl12.columns[2].width = Inches(1.50)
    style_table_cell(tbl12.cell(0, 0), "Chỉ số (seg_test)", size=9.2, bold=True, color=DEEP_OCEAN, bg=CYAN)
    style_table_cell(tbl12.cell(0, 1), "Baseline", size=9.2, bold=True, color=WHITE, bg=ROYAL)
    style_table_cell(tbl12.cell(0, 2), "Augmentation", size=9.2, bold=True, color=DEEP_OCEAN, bg=EMERALD)
    for ri, metric in enumerate(["Test Accuracy", "Macro Precision", "Macro Recall", "Macro F1-score"], 1):
        bg_r = CARD_DARK if ri % 2 == 1 else MIDNIGHT
        style_table_cell(tbl12.cell(ri, 0), metric, size=9.2, bold=True, color=WHITE, bg=bg_r, align=PP_ALIGN.LEFT)
        style_table_cell(tbl12.cell(ri, 1), "Chưa chạy", size=9.2, color=AMBER, bg=bg_r)
        style_table_cell(tbl12.cell(ri, 2), "Chưa chạy", size=9.2, color=AMBER, bg=bg_r)

    # Bottom-right GS. K critical reflection box
    add_rect(s, 5.62, 5.30, 7.26, 1.56, fill_rgb=RGBColor(0x1E, 0x16, 0x2B), border_rgb=CORAL, border_pt=1.3)
    add_textbox(s, 5.80, 5.38, 6.90, 0.30, "CÂU HỎI PHẢN BIỆN CỦA GS. K & GIẢ THUYẾT LỖI", size=10.8, bold=True, color=CORAL)
    add_bullets(s, 5.78, 5.72, 6.94, 1.08, [
        ("Cặp lớp có thể dễ nhầm (giả thuyết chờ ảnh lỗi thật):", "glacier ↔ mountain (tuyết/đá), buildings ↔ street (mặt tiền nhà phố), sea ↔ glacier."),
        ("Phản biện tổng quát hóa:", "Một seed (SEED=42) chưa đủ chứng minh ưu thế tổng quát; mô hình cuối phải chọn theo val_loss."),
    ], size=9.8, accent=CORAL, space_after=4)

    add_footer(s, "Đầu ra notebook: comparison.csv, *_report.csv, *_matrix.png và *_errors.png (6 mẫu dự đoán sai)", 12)
    add_notes(s,
        "CẢNH 12 – THỬ THÁCH CUỐI CÙNG (60 giây)\n"
        "GS. K: Làm sao em chắc chắn mô hình tổng quát hóa tốt chứ không chỉ ăn may với một seed cố định, và cặp lớp nào dễ nhầm nhất?\n"
        "MINH: Em đánh giá bằng Accuracy, Macro Precision/Recall/F1, Ma trận nhầm lẫn và trực quan hóa 6 ảnh lỗi thật từ seg_test. Các cặp glacier-mountain hay buildings-street có nét tương đồng thị giác, nhưng chỉ kết luận sau khi có ảnh lỗi thật.\n"
        "NEO: Một seed chưa đủ kết luận tổng quát — cần kiểm thử đa seed ở hướng phát triển."
    )

    # =========================================================================
    # SLIDE 13 — CẢNH 13: HÀNH TRÌNH TIẾP TỤC (KẾT THÚC ĐIỆN ẢNH)
    # =========================================================================
    s = prs.slides.add_slide(blank)
    set_bg(s)
    add_fade_transition(s)
    # Full cinematic twilight vista background
    s.shapes.add_picture(str(SCENE_DIR / "scene_13.png"), Inches(0), Inches(0), width=Inches(13.333), height=Inches(7.5))

    # Top sleek translucent summary overlay
    top_box = add_rect(s, 0.45, 0.38, 12.43, 2.72, fill_rgb=DEEP_OCEAN, border_rgb=AMBER, border_pt=1.5)
    top_box._element.xpath(".//a:solidFill/a:srgbClr")[0].append(parse_xml(f'<a:alpha {nsdecls("a")} val="86000"/>'))

    add_rect(s, 0.70, 0.56, 1.85, 0.32, fill_rgb=RGBColor(0x2B, 0x1D, 0x0E), border_rgb=AMBER, border_pt=1.0)
    add_textbox(s, 0.70, 0.58, 1.85, 0.28, "CẢNH 13 / 13 • TỔNG KẾT", size=9.5, bold=True, color=AMBER, align=PP_ALIGN.CENTER)
    add_textbox(s, 2.72, 0.52, 9.8, 0.42, "HÀNH TRÌNH TIẾP TỤC — TỔNG KẾT & HƯỚNG PHÁT TRIỂN", size=20, bold=True, color=WHITE)

    # 4 editable summary columns
    cols13 = [
        ("1. DỮ LIỆU SẠCH", "Khảo sát 6 lớp Intel,\nchia phân tầng 80/20,\nassert chống rò rỉ.", CYAN),
        ("2. CUSTOM CNN", "4 khối tự thiết kế từ đầu\n(1,242,470 tham số),\nGAP giảm 80.7× head.", EMERALD),
        ("3. THỰC NGHIỆM", "Adam + 3 Callbacks,\nđối chứng A vs B minh bạch\n(chờ chạy GPU thực tế).", AMBER),
        ("4. HƯỚNG PHÁT TRIỂN", "Chạy đa seed thống kê,\nGrad-CAM diễn giải lỗi,\nđối chiếu Transfer Learning.", ROYAL),
    ]
    for i, (ct, cb, col) in enumerate(cols13):
        cx = 0.70 + i * 3.02
        add_rect(s, cx, 1.08, 2.86, 1.80, fill_rgb=MIDNIGHT, border_rgb=col, border_pt=1.2)
        add_textbox(s, cx + 0.12, 1.18, 2.62, 0.32, ct, size=10.8, bold=True, color=col)
        add_textbox(s, cx + 0.12, 1.54, 2.62, 1.24, cb, size=9.8, color=WHITE, line_spacing=1.32)

    # Bottom movie quote + End Title Card
    bot_box = add_rect(s, 0.45, 5.28, 12.43, 1.86, fill_rgb=DEEP_OCEAN, border_rgb=CYAN, border_pt=1.5)
    bot_box._element.xpath(".//a:solidFill/a:srgbClr")[0].append(parse_xml(f'<a:alpha {nsdecls("a")} val="88000"/>'))

    add_textbox(
        s, 0.75, 5.42, 11.83, 0.62,
        "MINH: “Điều quan trọng không chỉ là máy tính nhận ra một bức ảnh, mà còn là hiểu cách chúng ta đã dạy nó học.”",
        size=13.5, bold=True, color=AMBER, align=PP_ALIGN.CENTER
    )
    add_textbox(s, 0.75, 6.08, 11.83, 0.50, "THANK YOU FOR WATCHING", size=24, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_textbox(s, 0.75, 6.62, 11.83, 0.36, "ĐẠI HỌC THĂNG LONG – DEEP LEARNING PROJECT  |  CNN – TEACHING MACHINES TO SEE", size=11, bold=True, color=CYAN, align=PP_ALIGN.CENTER)

    add_notes(s,
        "CẢNH 13 – HÀNH TRÌNH TIẾP TỤC (50 giây)\n"
        "VO: Đồ án đã hoàn thiện quy trình khảo sát dữ liệu, thiết kế Custom CNN từ đầu, huấn luyện kiểm soát và khung đánh giá minh bạch.\n"
        "MINH: Điều quan trọng không chỉ là máy tính nhận ra một bức ảnh, mà còn là hiểu cách chúng ta đã dạy nó học.\n"
        "[End Card] THANK YOU FOR WATCHING — ĐẠI HỌC THĂNG LONG – DEEP LEARNING PROJECT."
    )

    out_path = BASE / "03_PowerPoint_13_Scenes.pptx"
    prs.save(out_path)
    print(f"PPTX_GENERATED_OK: {len(prs.slides)} slides -> {out_path}")


if __name__ == "__main__":
    build_presentation()
