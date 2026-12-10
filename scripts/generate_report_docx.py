# -*- coding: utf-8 -*-
"""
Build 02_Bao_cao_Cinematic.docx — A4 Visual Research Book Academic Report
for "XÂY DỰNG VÀ ĐÁNH GIÁ MẠNG NƠ-RON TÍCH CHẬP (CNN) CHO BÀI TOÁN PHÂN LOẠI
CẢNH VẬT TỰ NHIÊN TRÊN BỘ DỮ LIỆU INTEL IMAGE CLASSIFICATION" (Đại học Thăng Long).

Features:
- A4 print-ready layout (white background, Deep Navy #081426 text, Royal Blue #2563EB & Cyan accents)
- Complete academic structure: Cover, TOC, List of Figures, List of Tables, Chapters 1-8, References, Code Appendix
- Character narrator boxes (MINH & NEO) at chapter openings & concept callouts
- Embedded verified diagrams, charts, and character sheets
- Honest experimental status (CHƯA CÓ KẾT QUẢ THỰC NGHIỆM — zero fabricated metrics)
"""
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

BASE = Path(r"C:\Users\dlhch\.gemini\antigravity\scratch\CNN_CINEMATIC_PROJECT")
CHAR_DIR = BASE / "assets" / "characters"
SCENE_DIR = BASE / "assets" / "scenes"
DIAG_DIR = BASE / "assets" / "diagrams"
CHART_DIR = BASE / "assets" / "charts"

NAVY = RGBColor(0x08, 0x14, 0x26)
MIDNIGHT = RGBColor(0x14, 0x23, 0x3B)
ROYAL = RGBColor(0x25, 0x63, 0xEB)
CYAN_DARK = RGBColor(0x0E, 0x74, 0x90)
EMERALD_DARK = RGBColor(0x04, 0x78, 0x57)
AMBER_DARK = RGBColor(0xB4, 0x53, 0x09)
SLATE = RGBColor(0x47, 0x55, 0x69)
WHITE = RGBColor(0xF8, 0xFA, 0xFC)


def set_shading(cell, fill_hex):
    cell._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))


def set_margins(cell, top=90, bottom=90, left=140, right=140):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, v in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        el = OxmlElement(f"w:{m}")
        el.set(qn("w:w"), str(v))
        el.set(qn("w:type"), "dxa")
        tcMar.append(el)
    tcPr.append(tcMar)


def set_table_borders(table, color="CBD5E1"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="6" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="8" w:space="0" w:color="14233B"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="none"/><w:right w:val="none"/><w:insideV w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)


def add_page_number_footer(section):
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r1 = p.add_run("Đại học Thăng Long • Học phần Học sâu • Custom CNN (Phương án 6)   |   Trang ")
    r1.font.name = "Segoe UI"
    r1.font.size = Pt(8.5)
    r1.font.color.rgb = SLATE
    fld = parse_xml(r'<w:fldSimple %s w:instr="PAGE"/>' % nsdecls("w"))
    p._p.append(fld)


def add_chapter_heading(doc, num_str, title):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    r_tag = p.add_run(f"CHƯƠNG {num_str}  |  ")
    r_tag.bold = True
    r_tag.font.name = "Segoe UI"
    r_tag.font.size = Pt(13.5)
    r_tag.font.color.rgb = ROYAL
    r_t = p.add_run(title.upper())
    r_t.bold = True
    r_t.font.name = "Segoe UI"
    r_t.font.size = Pt(13.5)
    r_t.font.color.rgb = NAVY
    # Bottom accent border on chapter heading
    pPr = p._p.get_or_add_pPr()
    pPr.append(parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="12" w:space="4" w:color="2563EB"/></w:pBdr>'))


def add_section_heading(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.bold = True
    r.font.name = "Segoe UI"
    r.font.size = Pt(11.5)
    r.font.color.rgb = MIDNIGHT


def add_body(doc, text, bold_prefix=None, space_after=5):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.28
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.bold = True
        rb.font.name = "Segoe UI"
        rb.font.size = Pt(10.5)
        rb.font.color.rgb = NAVY
    r = p.add_run(text)
    r.font.name = "Segoe UI"
    r.font.size = Pt(10.5)
    r.font.color.rgb = NAVY
    return p


def add_bullet(doc, lead, body):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.25
    r1 = p.add_run(lead + " ")
    r1.bold = True
    r1.font.name = "Segoe UI"
    r1.font.size = Pt(10.2)
    r1.font.color.rgb = NAVY
    r2 = p.add_run(body)
    r2.font.name = "Segoe UI"
    r2.font.size = Pt(10.2)
    r2.font.color.rgb = NAVY


def add_narrator_box(doc, speaker, quote, bg="F0F9FF", border="0EA5E9", title_col=CYAN_DARK):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = tbl.cell(0, 0)
    set_shading(c, bg)
    set_margins(c, top=100, bottom=100, left=160, right=140)
    c._tc.get_or_add_tcPr().append(parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="{border}"/>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>'
        f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>'
        f'</w:tcBorders>'
    ))
    p = c.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    r0 = p.add_run(speaker)
    r0.bold = True
    r0.font.name = "Segoe UI"
    r0.font.size = Pt(9.8)
    r0.font.color.rgb = title_col
    p2 = c.add_paragraph()
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after = Pt(0)
    p2.paragraph_format.line_spacing = 1.22
    r1 = p2.add_run(quote)
    r1.italic = True
    r1.font.name = "Segoe UI"
    r1.font.size = Pt(9.8)
    r1.font.color.rgb = NAVY
    doc.add_paragraph().paragraph_format.space_after = Pt(3)


def add_figure(doc, img_path, caption, width_in=6.2):
    if not Path(img_path).exists():
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(img_path), width=Inches(width_in))
    pc = doc.add_paragraph()
    pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pc.paragraph_format.space_before = Pt(0)
    pc.paragraph_format.space_after = Pt(8)
    rc = pc.add_run(caption)
    rc.italic = True
    rc.font.name = "Segoe UI"
    rc.font.size = Pt(9.2)
    rc.font.color.rgb = SLATE


def add_styled_table(doc, headers, rows, col_widths_in, caption=None):
    if caption:
        pc = doc.add_paragraph()
        pc.paragraph_format.space_before = Pt(6)
        pc.paragraph_format.space_after = Pt(3)
        pc.paragraph_format.keep_with_next = True
        rc = pc.add_run(caption)
        rc.bold = True
        rc.font.name = "Segoe UI"
        rc.font.size = Pt(9.8)
        rc.font.color.rgb = MIDNIGHT

    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl)
    for ci, (h, w) in enumerate(zip(headers, col_widths_in)):
        cell = tbl.cell(0, ci)
        cell.width = Inches(w)
        set_shading(cell, "14233B")
        set_margins(cell, top=80, bottom=80, left=100, right=100)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        r.bold = True
        r.font.name = "Segoe UI"
        r.font.size = Pt(9.3)
        r.font.color.rgb = WHITE

    for ri, row in enumerate(rows, 1):
        bg = "F8FAFC" if ri % 2 == 1 else "FFFFFF"
        for ci, (val, w) in enumerate(zip(row, col_widths_in)):
            cell = tbl.cell(ri, ci)
            cell.width = Inches(w)
            set_shading(cell, bg)
            set_margins(cell, top=65, bottom=65, left=100, right=100)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if ci == 0 else WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val)
            r.font.name = "Segoe UI"
            r.font.size = Pt(9.2)
            r.font.color.rgb = AMBER_DARK if "Chưa" in val else NAVY
            if ci == 0:
                r.bold = True
    doc.add_paragraph().paragraph_format.space_after = Pt(4)


def add_code_block(doc, title, code_text):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = tbl.cell(0, 0)
    set_shading(c, "0F172A")
    set_margins(c, top=110, bottom=110, left=150, right=140)
    p0 = c.paragraphs[0]
    p0.paragraph_format.space_after = Pt(4)
    r0 = p0.add_run(title)
    r0.bold = True
    r0.font.name = "Consolas"
    r0.font.size = Pt(9.2)
    r0.font.color.rgb = RGBColor(0x22, 0xD3, 0xEE)
    p1 = c.add_paragraph()
    p1.paragraph_format.space_before = Pt(0)
    p1.paragraph_format.space_after = Pt(0)
    p1.paragraph_format.line_spacing = 1.15
    r1 = p1.add_run(code_text)
    r1.font.name = "Consolas"
    r1.font.size = Pt(8.6)
    r1.font.color.rgb = WHITE
    doc.add_paragraph().paragraph_format.space_after = Pt(6)


def build_report():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)     # A4
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.0)
    sec.bottom_margin = Cm(2.0)
    sec.left_margin = Cm(2.2)
    sec.right_margin = Cm(2.0)
    sec.different_first_page_header_footer = True
    add_page_number_footer(sec)

    normal = doc.styles["Normal"]
    normal.font.name = "Segoe UI"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = NAVY

    # =========================================================================
    # TRANG BÌA (VISUAL RESEARCH BOOK COVER — A4 PRINTABLE)
    # =========================================================================
    cover_top = doc.add_table(rows=1, cols=1)
    cover_top.alignment = WD_TABLE_ALIGNMENT.CENTER
    ct = cover_top.cell(0, 0)
    set_shading(ct, "081426")
    set_margins(ct, top=220, bottom=220, left=240, right=240)
    p = ct.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("TRƯỜNG ĐẠI HỌC THĂNG LONG\nKHOA CÔNG NGHỆ THÔNG TIN  •  HỌC PHẦN: HỌC SÂU")
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0x22, 0xD3, 0xEE)

    p2 = ct.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_before = Pt(14)
    r2 = p2.add_run("BÁO CÁO ĐỒ ÁN HỌC SÂU — PHƯƠNG ÁN 6")
    r2.bold = True
    r2.font.size = Pt(12)
    r2.font.color.rgb = RGBColor(0xFB, 0xBF, 0x24)

    p3 = ct.add_paragraph()
    p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p3.paragraph_format.space_before = Pt(10)
    r3 = p3.add_run(
        "XÂY DỰNG VÀ ĐÁNH GIÁ MẠNG NƠ-RON TÍCH CHẬP (CNN)\n"
        "CHO BÀI TOÁN PHÂN LOẠI CẢNH VẬT TỰ NHIÊN\n"
        "TRÊN BỘ DỮ LIỆU INTEL IMAGE CLASSIFICATION"
    )
    r3.bold = True
    r3.font.size = Pt(16.5)
    r3.font.color.rgb = WHITE

    p4 = ct.add_paragraph()
    p4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p4.paragraph_format.space_before = Pt(10)
    r4 = p4.add_run("Phiên bản Visual Research Book: CNN – Hành trình Dạy Máy Tính Biết Nhìn")
    r4.italic = True
    r4.font.size = Pt(11)
    r4.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)

    doc.add_paragraph().paragraph_format.space_after = Pt(6)
    add_figure(doc, SCENE_DIR / "scene_01.png", "Hình bìa: Khởi đầu hành trình dạy máy tính nhận biết thế giới từ điểm ảnh.", width_in=5.8)

    # Cover Metadata Box
    meta = doc.add_table(rows=5, cols=2)
    meta.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(meta, color="CBD5E1")
    meta_rows = [
        ("Tên đề tài:", "Xây dựng và Đánh giá Custom CNN trên bộ Intel Image Classification"),
        ("Sinh viên thực hiện:", "[Điền Họ và tên sinh viên — Mã sinh viên]"),
        ("Giảng viên hướng dẫn:", "[Điền Họ và tên Giảng viên hướng dẫn]"),
        ("Kiến trúc chính:", "Custom CNN 4 khối (1,242,470 tham số) — Trained From Scratch"),
        ("Năm học / Địa điểm:", "Hà Nội, 2026 — Đại học Thăng Long"),
    ]
    for ri, (k, v) in enumerate(meta_rows):
        set_shading(meta.cell(ri, 0), "F1F5F9")
        set_margins(meta.cell(ri, 0), top=70, bottom=70, left=120, right=100)
        set_margins(meta.cell(ri, 1), top=70, bottom=70, left=120, right=100)
        meta.cell(ri, 0).width = Inches(2.1)
        meta.cell(ri, 1).width = Inches(4.4)
        rk = meta.cell(ri, 0).paragraphs[0].add_run(k)
        rk.bold = True
        rk.font.size = Pt(10)
        rv = meta.cell(ri, 1).paragraphs[0].add_run(v)
        rv.font.size = Pt(10)

    doc.add_page_break()

    # =========================================================================
    # MỤC LỤC, DANH MỤC HÌNH ẢNH & BẢNG BIỂU
    # =========================================================================
    add_chapter_heading(doc, "0", "MỤC LỤC & DANH MỤC MINH HỌA")
    toc_items = [
        ("Chương 1.", "Giới thiệu đề tài & Bài toán phân loại cảnh vật tự nhiên"),
        ("Chương 2.", "Cơ sở lý thuyết Mạng Nơ-ron Tích chập (CNN)"),
        ("Chương 3.", "Khảo sát bộ dữ liệu Intel Image Classification & Tiền xử lý"),
        ("Chương 4.", "Phương pháp xây dựng kiến trúc Custom CNN từ đầu"),
        ("Chương 5.", "Thiết kế thực nghiệm đối chứng & Cấu hình huấn luyện"),
        ("Chương 6.", "Đánh giá kết quả thực nghiệm (Cập nhật trung thực từ Notebook)"),
        ("Chương 7.", "Hạn chế của nghiên cứu & Hướng phát triển"),
        ("Chương 8.", "Kết luận"),
        ("Tài liệu tham khảo.", "Nguồn bộ dữ liệu, tài liệu TensorFlow/Keras và học thuật"),
        ("Phụ lục A.", "Toàn văn mã nguồn chính từ 01_Custom_CNN.ipynb"),
    ]
    for k, v in toc_items:
        add_bullet(doc, k, v)

    add_section_heading(doc, "Danh mục Hình ảnh")
    figs = [
        ("Hình 1.", "Hồ sơ nhân vật đồng hành giải thích kiến thức (NEO & GS. K — 3D Studio Reference)"),
        ("Hình 2.", "Cấu trúc bộ dữ liệu Intel Image Classification và kiểm chứng chống rò rỉ dữ liệu"),
        ("Hình 3.", "Dây chuyền tiền xử lý dữ liệu tf.data.Dataset và vị trí Rescaling trong mô hình"),
        ("Hình 4.", "Cơ chế 3 phép biến đổi Data Augmentation khi training=True"),
        ("Hình 5.", "Nguyên lý toán học bên trong CNN: Conv2D 3×3, ReLU và MaxPooling 2×2"),
        ("Hình 6.", "Kiến trúc tổng thể Custom CNN 4 khối — Trained From Scratch (1,242,470 tham số)"),
        ("Hình 7.", "Phân bổ tham số từng khối và so sánh định lượng GAP vs Flatten (giảm 80.7×)"),
        ("Hình 8.", "Biến thiên kích thước không gian và độ sâu kênh qua 4 khối CNN"),
        ("Hình 9.", "Quy trình huấn luyện Forward/Backpropagation và 3 Callback giám sát val_loss"),
        ("Hình 10.", "Bảng trạng thái thực nghiệm đối chứng Hệ thống A vs Hệ thống B"),
        ("Hình 11.", "Khung đánh giá trên tập kiểm thử độc lập seg_test & Ma trận nhầm lẫn 6×6"),
    ]
    for k, v in figs:
        add_bullet(doc, k, v)

    add_section_heading(doc, "Danh mục Bảng biểu")
    tbls = [
        ("Bảng 1.", "Danh sách 6 lớp cảnh vật và cấu trúc phân chia tập dữ liệu"),
        ("Bảng 2.", "Thông số chi tiết các lớp, kích thước Tensor và số lượng tham số Custom CNN"),
        ("Bảng 3.", "Cấu hình siêu tham số huấn luyện và 3 Callback trong 01_Custom_CNN.ipynb"),
        ("Bảng 4.", "Bảng tổng hợp đối chứng Hệ thống A (Baseline) vs Hệ thống B (Augmentation)"),
    ]
    for k, v in tbls:
        add_bullet(doc, k, v)

    doc.add_page_break()

    # =========================================================================
    # CHƯƠNG 1: GIỚI THIỆU ĐỀ TÀI
    # =========================================================================
    add_chapter_heading(doc, "1", "GIỚI THIỆU ĐỀ TÀI")
    add_narrator_box(
        doc, "DẪN NHẬP TỪ MINH & NEO (CẢNH 01–02)",
        "MINH: “Con người nhận ra rừng cây, bờ biển hay dãy núi chỉ trong vài giây. Liệu một mạng nơ-ron tự xây dựng từ đầu có thể học được khả năng ấy từ những con số điểm ảnh vô tri?”\n"
        "GS. K: “Em không chỉ cần phân loại được ảnh. Em phải tự thiết kế mạng và chứng minh hiệu quả bằng thực nghiệm.”"
    )
    add_section_heading(doc, "1.1. Bối cảnh Thị giác Máy tính và động lực nghiên cứu")
    add_body(doc,
        "Phân loại cảnh vật tự nhiên (Natural Scene Classification) là một bài toán nền tảng trong lĩnh vực Thị giác Máy tính (Computer Vision), có ứng dụng rộng rãi trong ảnh vệ tinh, xe tự hành, quy hoạch đô thị và tổ chức kho dữ liệu đa phương tiện. Khác với bài toán nhận diện một vật thể đơn lẻ, ảnh cảnh vật chứa cấu trúc không gian phức tạp, sự pha trộn của nhiều yếu tố nền và biến thiên lớn về ánh sáng, góc chụp cũng như tỷ lệ."
    )
    add_section_heading(doc, "1.2. Lý do lựa chọn Mạng Nơ-ron Tích chập (CNN)")
    add_body(doc,
        "Các phương pháp Thị giác Máy tính truyền thống phụ thuộc vào bộ trích xuất đặc trưng thiết kế thủ công (như SIFT, HOG, Color Histogram), vốn nhạy cảm với nhiễu và khó tổng quát hóa. Mạng Nơ-ron Tích chập (Convolutional Neural Network — CNN) khắc phục hạn chế này thông qua cơ chế chia sẻ trọng số cục bộ và học biểu diễn phân cấp (hierarchical representation learning), tự động chuyển từ các đặc trưng cấp thấp (cạnh, độ tương phản) đến các khái niệm ngữ nghĩa cấp cao của cảnh vật."
    )
    add_section_heading(doc, "1.3. Mục tiêu và phạm vi đồ án")
    add_bullet(doc, "Mục tiêu 1 — Dữ liệu sạch:", "Khảo sát bộ dữ liệu Intel Image Classification (6 lớp), thiết lập quy trình chia phân tầng 80/20 từ seg_train và đảm bảo giao rỗng tuyệt đối với tập seg_test độc lập.")
    add_bullet(doc, "Mục tiêu 2 — Tự thiết kế Custom CNN:", "Xây dựng kiến trúc CNN 4 khối hoàn chỉnh từ đầu bằng TensorFlow/Keras (Trained From Scratch), tuyệt đối không sử dụng các mô hình tiền huấn luyện (VGG, ResNet, MobileNet) làm kiến trúc chính.")
    add_bullet(doc, "Mục tiêu 3 — Thực nghiệm đối chứng:", "Thiết kế thí nghiệm so sánh công bằng giữa Hệ thống A (Baseline — không Augmentation) và Hệ thống B (có Augmentation) với điều kiện khởi tạo và siêu tham số tương đương.")
    add_bullet(doc, "Mục tiêu 4 — Đánh giá trung thực:", "Xây dựng bộ chỉ số định lượng (Test Accuracy, Macro Precision/Recall/F1, Confusion Matrix) và phân tích ảnh lỗi thực tế, không bịa đặt số liệu khi chưa chạy huấn luyện.")

    add_figure(doc, CHAR_DIR / "char_02_neo_sheet.jpg", "Hình 1: Nhân vật trợ lý AI NEO (3D Reference Sheet) đồng hành minh họa trực quan trong báo cáo.", width_in=5.6)

    # =========================================================================
    # CHƯƠNG 2: CƠ SỞ LÝ THUYẾT
    # =========================================================================
    add_chapter_heading(doc, "2", "CƠ SỞ LÝ THUYẾT MẠNG NƠ-RON TÍCH CHẬP (CNN)")
    add_narrator_box(
        doc, "HỘP GIẢI THÍCH CỦA NEO (CẢNH 06)",
        "“Đừng để hình ảnh điện ảnh che lấp toán học! Bên trong mỗi khối CNN là sự phối hợp chính xác giữa phép tích chập cục bộ Conv2D 3×3, chuẩn hóa phân phối BatchNorm, phi tuyến ReLU và nén không gian MaxPooling 2×2.”",
        bg="ECFDF5", border="10B981", title_col=EMERALD_DARK
    )
    add_section_heading(doc, "2.1. Phép tích chập 2 chiều (Conv2D) và Feature Map")
    add_body(doc,
        "Với ảnh đầu vào đa kênh X và bộ lọc (kernel) W kích thước K×K (trong đồ án sử dụng K = 3), phép tích chập trượt kernel qua từng vị trí không gian (i, j) để tính tổng tích có trọng số tạo ra bản đồ đặc trưng (Feature Map). Khi sử dụng padding='same' với bước trượt stride = 1, kích thước chiều cao và chiều rộng đầu ra được bảo toàn: H_out = H_in và W_out = W_in."
    )
    add_section_heading(doc, "2.2. Batch Normalization và Hàm kích hoạt ReLU")
    add_body(doc,
        "Batch Normalization chuẩn hóa đầu ra của mỗi kênh đặc trưng theo giá trị trung bình và phương sai của mini-batch, sau đó áp dụng phép biến đổi tuyến tính có thể học (gamma và beta). Cơ chế này giúp ổn định phân phối kích hoạt giữa các tầng, giảm nhạy cảm với tốc độ học và đóng vai trò điều chuẩn nhẹ. Ngay sau BatchNorm, hàm kích hoạt ReLU(z) = max(0, z) đưa tính phi tuyến vào mạng và hạn chế hiện tượng triệt tiêu đạo hàm (vanishing gradient)."
    )
    add_section_heading(doc, "2.3. MaxPooling2D, Global Average Pooling và Softmax")
    add_bullet(doc, "MaxPooling2D(2×2):", "Chọn giá trị lớn nhất trong mỗi vùng lân cận 2×2 không giao nhau, giúp giảm một nửa kích thước không gian theo công thức H_out = floor(H_in / 2) và tăng tính bất biến với dịch chuyển nhỏ.")
    add_bullet(doc, "Global Average Pooling (GAP):", "Tính trung bình toàn bộ H×W giá trị của mỗi kênh đặc trưng, nén tensor (H, W, C) thành vector C chiều mà không cần thêm bất kỳ tham số học nào.")
    add_bullet(doc, "Softmax & Sparse Categorical Crossentropy:", "Chuyển đổi vector logit 6 chiều thành phân phối xác suất có tổng bằng 1. Hàm mất mát L = -log(p_y) đo độ sai lệch giữa xác suất dự đoán và nhãn nguyên thực tế y ∈ {0..5}.")

    add_figure(doc, DIAG_DIR / "diag_04_cnn_math_internals.png", "Hình 5: Nguyên lý toán học của phép tích chập 3×3, ReLU, MaxPooling 2×2 và học đặc trưng phân cấp.", width_in=6.2)

    # =========================================================================
    # CHƯƠNG 3: KHẢO SÁT DỮ LIỆU & TIỀN XỬ LÝ
    # =========================================================================
    add_chapter_heading(doc, "3", "KHẢO SÁT DỮ LIỆU & QUY TRÌNH TIỀN XỬ LÝ")
    add_narrator_box(
        doc, "GHI CHÚ DỮ LIỆU TỪ MINH (CẢNH 03–05)",
        "“Mọi kết luận đánh giá mô hình đều trở nên vô nghĩa nếu tập Train và tập Test bị rò rỉ lẫn nhau. Vì vậy bước đầu tiên trong notebook là kiểm chứng giao rỗng tuyệt đối giữa cả ba tập.”"
    )
    add_section_heading(doc, "3.1. Bộ dữ liệu Intel Image Classification")
    add_body(doc,
        "Bộ dữ liệu được tải trực tiếp từ Kaggle thông qua thư viện kagglehub với định danh 'puneet6060/intel-image-classification'. Cấu trúc gốc gồm 3 thư mục: seg_train (ảnh có nhãn dùng để huấn luyện/kiểm định), seg_test (ảnh có nhãn giữ làm tập kiểm thử độc lập) và seg_pred (ảnh không nhãn dùng cho dự đoán thực tế). Trong 01_Custom_CNN.ipynb, hàm locate() tự động dò tìm đường dẫn lồng nhau chứa đủ 6 thư mục lớp và hàm scan() thu thập các tệp ảnh .jpg, .jpeg, .png từ seg_train và seg_test."
    )
    add_styled_table(
        doc,
        ["Mã nhãn", "Tên lớp (classes)", "Đặc trưng thị giác chính", "Số mẫu (Train / Val / Test)"],
        [
            ["0", "buildings", "Công trình kiến trúc, mặt tiền tòa nhà", "Xác nhận khi chạy scan()"],
            ["1", "forest", "Tán cây dày, mảng xanh tự nhiên", "Xác nhận khi chạy scan()"],
            ["2", "glacier", "Băng tuyết, sông băng, ánh sáng lạnh", "Xác nhận khi chạy scan()"],
            ["3", "mountain", "Đỉnh núi, vách đá, dãy địa hình cao", "Xác nhận khi chạy scan()"],
            ["4", "sea", "Mặt biển, sóng nước, đường chân trời", "Xác nhận khi chạy scan()"],
            ["5", "street", "Đường phố, phương tiện, kiến trúc đô thị", "Xác nhận khi chạy scan()"],
        ],
        [0.85, 1.35, 2.55, 1.75],
        caption="Bảng 1: Danh sách 6 lớp cảnh vật và thứ tự mã hóa nhãn nguyên trong 01_Custom_CNN.ipynb."
    )
    add_figure(doc, DIAG_DIR / "diag_01_dataset_structure.png", "Hình 2: Cấu trúc bộ dữ liệu Intel Image Classification, chia phân tầng 80/20 và kiểm chứng chống rò rỉ.", width_in=6.2)

    add_section_heading(doc, "3.2. Pipeline tiền xử lý và vị trí chuẩn hóa / Augmentation")
    add_body(doc,
        "Hàm decode() đọc tệp ảnh, giải mã cố định 3 kênh RGB (channels=3, expand_animations=False), thay đổi kích thước về 150×150 và ép hình dạng tensor tĩnh (150, 150, 3) bằng tf.ensure_shape. Pipeline tf.data.Dataset áp dụng shuffle(len(x), seed=42) riêng cho tập Train, gom nhóm batch_size = 32 và nạp trước bằng tf.data.AUTOTUNE. Đáng chú ý, cả khối Data Augmentation (RandomFlip horizontal, RandomRotation 0.08, RandomZoom 0.10) và lớp Rescaling(1/255) đều được tích hợp trực tiếp bên trong đồ thị mô hình Keras để đảm bảo đồng bộ giữa pha huấn luyện và pha dự đoán ảnh mới."
    )
    add_figure(doc, DIAG_DIR / "diag_02_preprocessing_pipeline.png", "Hình 3: Dây chuyền tiền xử lý dữ liệu ngoài mô hình và các lớp chuẩn hóa tích hợp bên trong Keras.", width_in=6.2)
    add_figure(doc, DIAG_DIR / "diag_03_augmentation_ops.png", "Hình 4: Cơ chế hoạt động của 3 phép biến đổi Data Augmentation (chỉ bật khi training=True).", width_in=6.2)

    # =========================================================================
    # CHƯƠNG 4: PHƯƠNG PHÁP XÂY DỰNG CUSTOM CNN
    # =========================================================================
    add_chapter_heading(doc, "4", "PHƯƠNG PHÁP XÂY DỰNG KIẾN TRÚC CUSTOM CNN")
    add_narrator_box(
        doc, "CAO TRÀO KỸ THUẬT — MINH & NEO (CẢNH 07–08)",
        "“Đây là kiến trúc Custom CNN tự thiết kế hoàn toàn từ đầu (Trained From Scratch) dựa trên các lớp Keras tiêu chuẩn — không sử dụng VGG, ResNet hay MobileNet làm kiến trúc chính, và cũng không tuyên bố phát minh kiến trúc mới trong nghiên cứu.”",
        bg="FEF3C7", border="F59E0B", title_col=AMBER_DARK
    )
    add_section_heading(doc, "4.1. Cấu trúc tổng thể 4 khối tích chập và phân tích kích thước Tensor")
    add_body(doc,
        "Kiến trúc Custom CNN gồm 4 khối conv_block liên tiếp với số lượng bộ lọc tăng gấp đôi qua từng tầng (32 → 64 → 128 → 256) và tỷ lệ Dropout tăng dần (0.10 → 0.15 → 0.20 → 0.25). Trong mỗi khối, bộ ba (Conv2D 3×3 padding='same' use_bias=False → BatchNormalization → ReLU) được lặp 2 lần, theo sau là MaxPooling2D(2) và Dropout(d). Kích thước không gian giảm đều 150 → 75 → 37 → 18 → 9 trước khi đi qua GlobalAveragePooling2D, Dense(256, ReLU), Dropout(0.4) và Dense(6, Softmax)."
    )
    add_figure(doc, DIAG_DIR / "diag_05_custom_cnn_architecture.png", "Hình 6: Kiến trúc hoàn chỉnh Custom CNN 4 khối khớp 100% mã nguồn 01_Custom_CNN.ipynb.", width_in=6.2)

    add_styled_table(
        doc,
        ["Thành phần", "Cấu trúc chi tiết", "Kích thước đầu ra", "Trainable", "Non-train", "Tổng tham số"],
        [
            ["Input", "tf.keras.Input((150, 150, 3))", "150×150×3", "0", "0", "0"],
            ["Aug + Rescale", "Flip/Rot/Zoom (opt) + Rescaling(1/255)", "150×150×3", "0", "0", "0"],
            ["Conv Block 1", "(Conv3×3×32→BN→ReLU)×2 → Pool2 → Drop(0.10)", "75×75×32", "10,208", "128", "10,336"],
            ["Conv Block 2", "(Conv3×3×64→BN→ReLU)×2 → Pool2 → Drop(0.15)", "37×37×64", "55,552", "256", "55,808"],
            ["Conv Block 3", "(Conv3×3×128→BN→ReLU)×2 → Pool2 → Drop(0.20)", "18×18×128", "221,696", "512", "222,208"],
            ["Conv Block 4", "(Conv3×3×256→BN→ReLU)×2 → Pool2 → Drop(0.25)", "9×9×256", "885,760", "1,024", "886,784"],
            ["GAP", "GlobalAveragePooling2D()", "256", "0", "0", "0"],
            ["Dense Head", "Dense(256, ReLU) → Dropout(0.40)", "256", "65,792", "0", "65,792"],
            ["Output", "Dense(6, Softmax)", "6", "1,542", "0", "1,542"],
            ["TỔNG CỘNG", "100% Custom CNN — Trained From Scratch", "6 lớp", "1,240,550", "1,920", "1,242,470"],
        ],
        [1.05, 2.25, 0.90, 0.78, 0.72, 0.80],
        caption="Bảng 2: Xác minh toán học kích thước Tensor và số lượng tham số từng tầng trong Custom CNN."
    )

    add_section_heading(doc, "4.2. Cơ sở lựa chọn thiết kế (Design Rationale)")
    add_bullet(doc, "Lý do đặt use_bias=False trước BatchNormalization:", "Phép trừ kỳ vọng theo batch trong BatchNorm triệt tiêu hằng số bias của Conv2D và thay thế bằng tham số dịch chuyển beta, giúp tránh dư thừa tham số.")
    add_bullet(doc, "Lý do chọn 2×Conv 3×3 và 4 khối (32→256):", "Hai tầng 3×3 liên tiếp đạt vùng cảm nhận tương đương 5×5 nhưng giảm 28% tham số và tăng số lớp phi tuyến. Bốn tầng pooling thu ảnh 150×150 về 9×9 vừa đủ nắm bắt cấu trúc toàn cảnh.")
    add_bullet(doc, "Hiệu quả định lượng của GAP so với Flatten:", "Thay Flatten (20,736 chiều → Dense 256 tốn 5,308,672 tham số) bằng GAP (256 chiều → Dense 256 chỉ tốn 65,792 tham số) giúp giảm 80.7 lần số tham số lớp phân loại, hạ mạnh nguy cơ overfitting.")

    add_figure(doc, CHART_DIR / "chart_01_params_and_gap_comparison.png", "Hình 7: Phân bổ tham số giữa 4 khối CNN và so sánh định lượng Flatten vs GAP.", width_in=6.2)
    add_figure(doc, CHART_DIR / "chart_02_tensor_spatial_reduction.png", "Hình 8: Biến thiên độ phân giải không gian (150 → 1) và số kênh đặc trưng (3 → 256).", width_in=6.0)

    # =========================================================================
    # CHƯƠNG 5: THIẾT KẾ THỰC NGHIỆM & HUẤN LUYỆN
    # =========================================================================
    add_chapter_heading(doc, "5", "THIẾT KẾ THỰC NGHIỆM & QUY TRÌNH HUẤN LUYỆN")
    add_section_heading(doc, "5.1. Cấu hình tối ưu hóa và hệ thống Callback")
    add_styled_table(
        doc,
        ["Thành phần", "Giá trị trong 01_Custom_CNN.ipynb", "Vai trò kỹ thuật"],
        [
            ["Optimizer", "Adam(learning_rate=0.001)", "Cập nhật trọng số thích nghi theo moment bậc 1 & bậc 2"],
            ["Loss Function", "sparse_categorical_crossentropy", "Phù hợp trực tiếp nhãn nguyên 0..5, không cần one-hot"],
            ["Batch Size / Epochs", "BATCH = 32  |  EPOCHS = 30 (tối đa)", "Cân bằng ổn định gradient và tốc độ huấn luyện GPU"],
            ["ModelCheckpoint", "monitor='val_loss', save_best_only=True", "Lưu mô hình tốt nhất (.keras) theo tập Validation"],
            ["EarlyStopping", "monitor='val_loss', patience=6, restore_best=True", "Dừng sớm chống overfit và khôi phục trọng số tốt nhất"],
            ["ReduceLROnPlateau", "monitor='val_loss', patience=3, factor=0.5, min_lr=1e-6", "Giảm 50% tốc độ học khi val_loss đi ngang để hội tụ mịn"],
        ],
        [1.45, 2.55, 2.50],
        caption="Bảng 3: Siêu tham số huấn luyện và 3 Callback tự động trong 01_Custom_CNN.ipynb."
    )
    add_figure(doc, DIAG_DIR / "diag_07_training_loop.png", "Hình 9: Vòng lặp Forward/Backpropagation và cơ chế điều phối 3 Callback theo val_loss.", width_in=6.2)

    add_section_heading(doc, "5.2. Thiết kế thực nghiệm đối chứng (Hệ thống A vs Hệ thống B)")
    add_body(doc,
        "Để đánh giá tách bạch tác động của Data Augmentation, notebook huấn luyện hai phiên bản song song: Hệ thống A (baseline, use_aug=False) và Hệ thống B (augmentation, use_aug=True). Cả hai cùng sử dụng SEED = 42, cùng phân chia Train/Validation 80/20, cùng siêu tham số tối ưu và cùng chiến lược lưu trọng số theo val_loss. (Lưu ý kỹ thuật kiểm toán: khi chạy trên Keras 3 / TF ≥ 2.16, cần kiểm tra dòng model.set_weights(initial) do lớp RandomFlip/Rotation/Zoom có thể tạo biến SeedGenerator non-trainable — chi tiết đã ghi nhận tại CHANGELOG.md)."
    )

    # =========================================================================
    # CHƯƠNG 6: ĐÁNH GIÁ KẾT QUẢ THỰC NGHIỆM (MINH BẠCH TUYỆT ĐỐI)
    # =========================================================================
    add_chapter_heading(doc, "6", "ĐÁNH GIÁ KẾT QUẢ THỰC NGHIỆM")
    add_narrator_box(
        doc, "TUYÊN BỐ TRUNG THỰC KHOA HỌC (CẢNH 11–12)",
        "TRẠNG THÁI HIỆN TẠI: CHƯA CÓ KẾT QUẢ THỰC NGHIỆM.\n"
        "Qua kiểm tra tệp nguồn 01_Custom_CNN.ipynb, toàn bộ các cell mã nguồn đều có execution_count = null và chưa được chạy huấn luyện trên GPU. Báo cáo tuyệt đối KHÔNG bịa đặt Accuracy, Loss, Macro F1-score, Confusion Matrix hay khẳng định Hệ thống B tốt hơn Hệ thống A trước khi có số liệu thực tế.",
        bg="FEF2F2", border="EF4444", title_col=RGBColor(0xB9, 0x1C, 0x1C)
    )
    add_styled_table(
        doc,
        ["Hệ thống", "Test Accuracy", "Macro Precision", "Macro Recall", "Macro F1-score", "Thời gian (s)"],
        [
            ["Hệ thống A — Baseline (use_aug=False)", "Chưa chạy", "Chưa chạy", "Chưa chạy", "Chưa chạy", "Chưa chạy"],
            ["Hệ thống B — Augmentation (use_aug=True)", "Chưa chạy", "Chưa chạy", "Chưa chạy", "Chưa chạy", "Chưa chạy"],
        ],
        [2.20, 0.88, 0.90, 0.86, 0.88, 0.78],
        caption="Bảng 4: Khung tổng hợp kết quả đánh giá trên tập seg_test độc lập (điền trực tiếp từ comparison.csv sau khi chạy notebook)."
    )
    add_figure(doc, CHART_DIR / "chart_03_ablation_status_board.png", "Hình 10: Bảng đối chứng Hệ thống A vs Hệ thống B và khung chờ biểu đồ Accuracy/Loss thực tế.", width_in=6.2)
    add_figure(doc, CHART_DIR / "chart_04_evaluation_protocol_board.png", "Hình 11: Khung đánh giá tập seg_test, Ma trận nhầm lẫn 6×6 và giả thuyết cặp lớp dễ nhầm cần kiểm chứng.", width_in=6.2)

    add_section_heading(doc, "6.1. Quy trình phân tích lỗi dự đoán và chọn mô hình cuối")
    add_body(doc,
        "Sau khi thực thi 01_Custom_CNN.ipynb trên Google Colab GPU, hệ thống tự động xuất comparison.csv, các tệp *_report.csv, ma trận nhầm lẫn (*_matrix.png) và 6 ảnh dự đoán sai đầu tiên (*_errors.png). Về mặt giả thuyết thị giác cần kiểm chứng bằng kết quả thật, các cặp lớp có khả năng giao thoa đặc trưng cao gồm: glacier ↔ mountain (băng tuyết, địa hình dốc), buildings ↔ street (ảnh đường phố có tòa nhà hai bên) và sea ↔ glacier (đường chân trời và tông màu xanh-trắng). Quyết định chọn mô hình triển khai cho bước Demo luôn căn cứ vào val_loss thấp nhất (không chọn dựa trên seg_test)."
    )

    # =========================================================================
    # CHƯƠNG 7 & 8: HẠN CHẾ, HƯỚNG PHÁT TRIỂN & KẾT LUẬN
    # =========================================================================
    add_chapter_heading(doc, "7", "HẠN CHẾ & HƯỚNG PHÁT TRIỂN")
    add_bullet(doc, "Hạn chế 1 — Thử nghiệm đơn seed (SEED = 42):", "Một lần chạy duy nhất chưa đủ đo độ lệch chuẩn và kết luận ý nghĩa thống kê giữa Baseline và Augmentation.")
    add_bullet(doc, "Hạn chế 2 — Độ phân giải cố định 150×150:", "Có thể làm mờ các chi tiết nhỏ trong ảnh đường phố hoặc công trình phức tạp.")
    add_bullet(doc, "Hạn chế 3 — Khả năng diễn giải (Explainability):", "Chưa tích hợp bản đồ nhiệt Grad-CAM để kiểm tra vùng ảnh mà CNN tập trung khi đưa ra dự đoán.")
    add_bullet(doc, "Hướng phát triển:", "(1) Chạy huấn luyện đa seed (3–5 seeds) tính mean ± std; (2) Bổ sung Grad-CAM phân tích sâu các mẫu dự đoán sai; (3) Mở rộng đối chiếu phụ với mô hình tiền huấn luyện (MobileNetV2/EfficientNet) để đánh giá đánh đổi giữa độ chính xác và chi phí tự huấn luyện từ đầu; (4) Kiểm thử ảnh ngoài phân phối (out-of-distribution).")

    add_chapter_heading(doc, "8", "KẾT LUẬN")
    add_body(doc,
        "Đồ án đã hoàn thiện quy trình nghiên cứu khoa học bài bản cho bài toán phân loại 6 lớp cảnh vật tự nhiên trên bộ Intel Image Classification: từ khảo sát dữ liệu chống rò rỉ, thiết kế pipeline tiền xử lý đồng bộ, xây dựng kiến trúc Custom CNN 4 khối gọn nhẹ (1,242,470 tham số) huấn luyện hoàn toàn từ đầu, cho tới thiết lập thí nghiệm đối chứng và khung đánh giá minh bạch. Kết hợp với hình thức truyền đạt trực quan theo cấu trúc phim hoạt hình điện ảnh 13 cảnh, báo cáo giúp người đọc không chỉ nắm vững kết cấu toán học của mạng CNN mà còn hiểu sâu triết lý khoa học phía sau từng lựa chọn thiết kế."
    )
    add_narrator_box(
        doc, "LỜI KẾT CỦA MINH (CẢNH 13)",
        "“Điều quan trọng không chỉ là máy tính nhận ra một bức ảnh, mà còn là hiểu cách chúng ta đã dạy nó học.”",
        bg="EFF6FF", border="2563EB", title_col=ROYAL
    )

    # =========================================================================
    # TÀI LIỆU THAM KHẢO
    # =========================================================================
    add_chapter_heading(doc, "9", "TÀI LIỆU THAM KHẢO")
    refs = [
        "[1] Bansal, P. (2019). Intel Image Classification Dataset. Kaggle. https://www.kaggle.com/datasets/puneet6060/intel-image-classification",
        "[2] Chollet, F. et al. (2015–2026). Keras API Documentation. https://keras.io/api/",
        "[3] TensorFlow Authors. Image Classification Tutorial. https://www.tensorflow.org/tutorials/images/classification",
        "[4] Simonyan, K., & Zisserman, A. (2015). Very Deep Convolutional Networks for Large-Scale Image Recognition (ICLR 2015) — cơ sở nguyên lý xếp chồng 2×Conv 3×3.",
        "[5] Ioffe, S., & Szegedy, C. (2015). Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift (ICML 2015).",
        "[6] Lin, M., Chen, Q., & Yan, S. (2014). Network In Network (ICLR 2014) — cơ sở Global Average Pooling.",
    ]
    for r in refs:
        add_body(doc, r, space_after=3)

    # =========================================================================
    # PHỤ LỤC A: MÃ NGUỒN CHÍNH TỪ 01_Custom_CNN.ipynb
    # =========================================================================
    doc.add_page_break()
    add_chapter_heading(doc, "A", "PHỤ LỤC CODE — TRÍCH TỪ 01_Custom_CNN.ipynb")
    add_code_block(
        doc,
        "# 1. Tiền xử lý, Augmentation & Kiến trúc Custom CNN 4 khối",
        'def decode(path, label):\n'
        '    im = tf.io.decode_image(tf.io.read_file(path), channels=3, expand_animations=False)\n'
        '    im = tf.image.resize(im, SIZE)\n'
        '    im = tf.ensure_shape(im, (*SIZE, 3))\n'
        '    return im, label\n\n'
        'def augmentation():\n'
        '    return tf.keras.Sequential([\n'
        '        L.RandomFlip("horizontal", seed=42),\n'
        '        L.RandomRotation(.08, seed=43),\n'
        '        L.RandomZoom(.1, seed=44)\n'
        '    ])\n\n'
        'def conv_block(x, f, d):\n'
        '    for _ in range(2):\n'
        '        x = L.Conv2D(f, 3, padding="same", use_bias=False)(x)\n'
        '        x = L.BatchNormalization()(x)\n'
        '        x = L.ReLU()(x)\n'
        '    return L.Dropout(d)(L.MaxPooling2D(2)(x))\n\n'
        'def build(use_aug):\n'
        '    inp = tf.keras.Input((*SIZE, 3)); x = inp\n'
        '    if use_aug: x = augmentation()(x)\n'
        '    x = L.Rescaling(1/255)(x)\n'
        '    for f, d in zip([32, 64, 128, 256], [.1, .15, .2, .25]):\n'
        '        x = conv_block(x, f, d)\n'
        '    x = L.GlobalAveragePooling2D()(x)\n'
        '    x = L.Dense(256, activation="relu")(x)\n'
        '    x = L.Dropout(.4)(x)\n'
        '    return tf.keras.Model(inp, L.Dense(6, activation="softmax")(x))'
    )
    add_code_block(
        doc,
        "# 2. Huấn luyện đối chứng Baseline vs Augmentation & 3 Callbacks",
        'for name, aug in [("baseline", False), ("augmentation", True)]:\n'
        '    tf.keras.utils.set_random_seed(SEED)\n'
        '    model = build(aug); model.set_weights(initial)\n'
        '    model.compile(\n'
        '        optimizer=tf.keras.optimizers.Adam(.001),\n'
        '        loss="sparse_categorical_crossentropy",\n'
        '        metrics=["accuracy"]\n'
        '    )\n'
        '    callbacks = [\n'
        '        tf.keras.callbacks.ModelCheckpoint(path, monitor="val_loss", save_best_only=True),\n'
        '        tf.keras.callbacks.EarlyStopping(monitor="val_loss", patience=6, restore_best_weights=True),\n'
        '        tf.keras.callbacks.ReduceLROnPlateau(monitor="val_loss", patience=3, factor=.5, min_lr=1e-6)\n'
        '    ]\n'
        '    h = model.fit(dataset(xa, ya, True), validation_data=val, epochs=EPOCHS, callbacks=callbacks)'
    )

    out_path = BASE / "02_Bao_cao_Cinematic.docx"
    doc.save(out_path)
    print(f"REPORT_DOCX_GENERATED_OK -> {out_path}")


if __name__ == "__main__":
    build_report()
