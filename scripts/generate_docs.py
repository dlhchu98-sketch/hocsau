# -*- coding: utf-8 -*-
"""
Generate:
- 06_Loi_thuyet_trinh.docx (Complete 13-slide presentation script synchronized with slides)
- 07_Cau_hoi_bao_ve.docx (Comprehensive GS. K defense Q&A bank)
"""
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

BASE = Path(r"C:\Users\dlhch\.gemini\antigravity\scratch\CNN_CINEMATIC_PROJECT")

NAVY = RGBColor(0x08, 0x14, 0x26)
ROYAL = RGBColor(0x25, 0x63, 0xEB)
CYAN_DARK = RGBColor(0x0E, 0x74, 0x90)
SLATE = RGBColor(0x47, 0x55, 0x69)
EMERALD_DARK = RGBColor(0x04, 0x78, 0x57)
AMBER_DARK = RGBColor(0xB4, 0x53, 0x09)


def set_cell_shading(cell, hex_color):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def style_base_doc(doc):
    for s in doc.sections:
        s.page_width = Inches(8.27)   # A4
        s.page_height = Inches(11.69)
        s.top_margin = Inches(0.85)
        s.bottom_margin = Inches(0.85)
        s.left_margin = Inches(0.9)
        s.right_margin = Inches(0.85)
    normal = doc.styles["Normal"]
    normal.font.name = "Segoe UI"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = NAVY


def add_callout(doc, title, body, bg="F0F9FF", border="2563EB", title_color=ROYAL):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    set_cell_shading(cell, bg)
    set_cell_margins(cell, top=120, bottom=120, left=180, right=160)
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="{border}"/>'
        f'<w:top w:val="none"/><w:right w:val="none"/><w:bottom w:val="none"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(borders)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3)
    r1 = p.add_run(title)
    r1.bold = True
    r1.font.name = "Segoe UI"
    r1.font.size = Pt(10.5)
    r1.font.color.rgb = title_color
    p2 = cell.add_paragraph()
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after = Pt(0)
    p2.paragraph_format.line_spacing = 1.25
    r2 = p2.add_run(body)
    r2.font.name = "Segoe UI"
    r2.font.size = Pt(10)
    r2.font.color.rgb = NAVY
    doc.add_paragraph().paragraph_format.space_after = Pt(4)


def add_title_banner(doc, k_tag, title, subtitle):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    set_cell_shading(cell, "081426")
    set_cell_margins(cell, top=200, bottom=200, left=240, right=240)
    p0 = cell.paragraphs[0]
    r0 = p0.add_run(k_tag)
    r0.bold = True
    r0.font.name = "Segoe UI"
    r0.font.size = Pt(9.5)
    r0.font.color.rgb = RGBColor(0x22, 0xD3, 0xEE)
    p1 = cell.add_paragraph()
    p1.paragraph_format.space_before = Pt(4)
    r1 = p1.add_run(title)
    r1.bold = True
    r1.font.name = "Segoe UI"
    r1.font.size = Pt(17)
    r1.font.color.rgb = RGBColor(0xF8, 0xFA, 0xFC)
    p2 = cell.add_paragraph()
    p2.paragraph_format.space_before = Pt(4)
    r2 = p2.add_run(subtitle)
    r2.font.name = "Segoe UI"
    r2.font.size = Pt(10.5)
    r2.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)
    doc.add_paragraph().paragraph_format.space_after = Pt(6)


def build_presentation_script():
    doc = Document()
    style_base_doc(doc)
    add_title_banner(
        doc,
        "ĐẠI HỌC THĂNG LONG  |  HỌC PHẦN: HỌC SÂU  |  PHƯƠNG ÁN 6",
        "LỜI THUYẾT TRÌNH CHI TIẾT 13 SLIDE",
        "CNN – HÀNH TRÌNH DẠY MÁY TÍNH BIẾT NHÌN (CNN – Teaching Machines to See)\nThời lượng dự kiến: 12 – 15 phút | Đồng bộ 100% với 03_PowerPoint_13_Scenes.pptx & 01_Custom_CNN.ipynb"
    )

    add_callout(
        doc,
        "HƯỚNG DẪN PHONG CÁCH TRÌNH BÀY",
        "• Giữ nhịp nói mạch lạc (~130–145 từ/phút), kết hợp kể chuyện điện ảnh qua 3 nhân vật (MINH, NEO, GS. K) với lập luận học thuật chặt chẽ.\n"
        "• Khi tới Slide 11 và Slide 12, nhấn mạnh tính trung thực khoa học: notebook gốc hiện chưa chạy huấn luyện nên trình bày rõ trạng thái CHƯA CÓ KẾT QUẢ THỰC NGHIỆM, tuyệt đối không bịa số liệu.\n"
        "• Ghi chú [Chuyển cảnh] đánh dấu thời điểm bấm sang slide kế tiếp.",
        bg="EFF6FF", border="2563EB", title_color=ROYAL
    )

    slides = [
        ("SLIDE 01 — CẢNH 01: KHỞI ĐẦU HÀNH TRÌNH", "00:00 – 00:55 (55 giây)",
         "Kính chào quý thầy cô và các bạn sinh viên. Hôm nay em xin trình bày đồ án môn Học sâu — Phương án 6: Xây dựng và Đánh giá Mạng Nơ-ron Tích chập (CNN) cho Bài toán Phân loại Cảnh vật Tự nhiên trên bộ dữ liệu Intel Image Classification.\n"
         "Thay vì trình bày theo cách liệt kê khô khan, em chuyển tải toàn bộ đồ án thành hành trình điện ảnh mang tên: 'CNN – Hành trình Dạy Máy Tính Biết Nhìn'. Mở đầu là câu hỏi của sinh viên Minh trước khung cửa phòng thí nghiệm AI: Con người có thể nhận ra núi, rừng, biển hay thành phố chỉ trong vài giây — liệu máy tính, vốn chỉ nhìn thấy những ma trận điểm ảnh vô tri, có thể học được khả năng đó không? Trợ lý AI NEO trả lời: Chúng ta sẽ tự xây dựng một mạng CNN từ đầu để tìm câu trả lời. [Chuyển cảnh]"),
        ("SLIDE 02 — CẢNH 02: NHIỆM VỤ ĐƯỢC GIAO", "00:55 – 01:55 (60 giây)",
         "Bước vào phòng thí nghiệm, Giáo sư K giao cho Minh một yêu cầu mang tính học thuật rất rõ ràng: 'Em không chỉ cần phân loại được ảnh. Em phải tự thiết kế mạng và chứng minh hiệu quả bằng thực nghiệm.'\n"
         "Trong Thị giác Máy tính, các phương pháp cổ điển phải thiết kế đặc trưng thủ công rất tốn công và kém linh hoạt trước thay đổi ánh sáng, góc nhìn. CNN giải quyết bài toán này nhờ khả năng tự động học đặc trưng phân cấp từ dữ liệu ảnh. Vì vậy, mục tiêu của đồ án gồm 4 trụ cột: khảo sát và chuẩn hóa bộ dữ liệu Intel 6 lớp, tự thiết kế kiến trúc Custom CNN huấn luyện từ đầu bằng TensorFlow/Keras (không dùng pretrained model làm mô hình chính), thiết kế thí nghiệm đối chứng có/không Augmentation và đánh giá khách quan trên tập test độc lập. [Chuyển cảnh]"),
        ("SLIDE 03 — CẢNH 03: THẾ GIỚI CỦA SÁU CẢNH VẬT", "01:55 – 03:00 (65 giây)",
         "Minh và NEO bước vào không gian mô phỏng sáu vùng cảnh vật thực tế của bộ Intel Image Classification trên Kaggle: buildings, forest, glacier, mountain, sea và street — tương ứng nhãn nguyên từ 0 đến 5.\n"
         "Cấu trúc gốc trên Kaggle gồm 3 thư mục: seg_train, seg_test và seg_pred (tập ảnh không nhãn). Trong notebook 01_Custom_CNN.ipynb, hàm scan() đọc ảnh từ seg_train và seg_test. Em chia phân tầng (stratified) 80/20 từ seg_train với SEED = 42 để tạo tập Train và tập Validation, còn seg_test được giữ tách biệt hoàn toàn. Đặc biệt, notebook có câu lệnh assert kiểm chứng giao rỗng giữa cả 3 tập để đảm bảo tuyệt đối không có rò rỉ dữ liệu. Số lượng ảnh thực tế từng lớp sẽ được in và vẽ biểu đồ class_counts.png ngay khi chạy notebook. [Chuyển cảnh]"),
        ("SLIDE 04 — CẢNH 04: NHÀ MÁY XỬ LÝ DỮ LIỆU", "03:00 – 04:05 (65 giây)",
         "Tiếp theo là dây chuyền xử lý ảnh được thiết kế bằng tf.data.Dataset. Mỗi tệp ảnh được giải mã thành 3 kênh màu RGB qua tf.io.decode_image, chuẩn hóa kích thước về 150×150 bằng tf.image.resize và cố định hình dạng tensor (150, 150, 3) bằng tf.ensure_shape.\n"
         "Tập huấn luyện được xáo trộn ngẫu nhiên với SEED = 42, gom theo batch size 32 và nạp song song bằng AUTOTUNE để tránh nghẽn cổ chai I/O.\n"
         "Một điểm thiết kế đáng chú ý: lớp Rescaling(1/255) và khối Augmentation được đặt NGAY BÊN TRONG mô hình Keras. Nhờ vậy, khi lưu file .keras và đưa ảnh mới vào dự đoán ở bước Demo, quá trình chuẩn hóa pixel về đoạn [0, 1] luôn diễn ra tự động và đồng bộ. [Chuyển cảnh]"),
        ("SLIDE 05 — CẢNH 05: PHÒNG THÍ NGHIỆM BIẾN ĐỔI", "04:05 – 05:05 (60 giây)",
         "Để hạn chế hiện tượng học thuộc lòng dữ liệu huấn luyện (overfitting), em xây dựng khối Data Augmentation gồm đúng 3 phép biến đổi hình học an toàn cho cảnh vật tự nhiên:\n"
         "Thứ nhất, RandomFlip('horizontal', seed=42) lật ngang trái-phải — em không lật dọc vì ảnh cảnh vật đảo ngược bầu trời xuống dưới là phi thực tế. Thứ hai, RandomRotation(0.08, seed=43) xoay ngẫu nhiên khoảng ±28.8 độ. Thứ ba, RandomZoom(0.10, seed=44) thu phóng ±10%.\n"
         "Vì tích hợp trong Keras Sequential, các phép biến đổi này chỉ hoạt động khi training=True và tự động tắt hoàn toàn ở giai đoạn Validation, Test và suy luận ảnh mới. [Chuyển cảnh]"),
        ("SLIDE 06 — CẢNH 06: BƯỚC VÀO BÊN TRONG CNN", "05:05 – 06:15 (70 giây)",
         "Bây giờ hãy cùng Minh và NEO thu nhỏ bước vào bên trong mạng CNN để xem toán học vận hành ra sao. Một bộ lọc Kernel 3×3 trượt trên ma trận ảnh với padding='same' để tính tích chập cục bộ mà không làm co biên ảnh.\n"
         "Ngay sau đó, hàm kích hoạt ReLU(z) = max(0, z) loại bỏ giá trị âm để tạo tính phi tuyến, giúp mạng học được các mối quan hệ phức tạp. Cuối mỗi khối, MaxPooling2D(2×2) chọn giá trị lớn nhất trong từng cửa sổ 2×2, giảm một nửa kích thước không gian theo công thức floor(H/2), tạo chuỗi kích thước chính xác: 150 → 75 → 37 → 18 → 9.\n"
         "Cơ chế xếp tầng này cho phép khối đầu học cạnh và màu sắc, trong khi các khối sâu ghép nối thành kết cấu rừng, tòa nhà hay dãy núi. [Chuyển cảnh]"),
        ("SLIDE 07 — CẢNH 07: XÂY DỰNG BỘ NÃO NHÂN TẠO", "06:15 – 07:35 (80 giây)",
         "Đây là phần trọng tâm kỹ thuật của đồ án: kiến trúc Custom CNN tự thiết kế và huấn luyện hoàn toàn từ đầu (Trained From Scratch), không sử dụng VGG, ResNet hay MobileNet làm kiến trúc chính.\n"
         "Từ đầu vào 150×150×3, ảnh đi qua tùy chọn Augmentation và Rescaling(1/255), sau đó vào 4 khối Conv Block với số lượng filter tăng gấp đôi qua từng tầng: 32, 64, 128 và 256. Mỗi khối lặp 2 lần bộ ba (Conv2D 3×3 → BatchNormalization → ReLU), kết thúc bằng MaxPooling2D(2) và Dropout tăng dần 0.10, 0.15, 0.20, 0.25.\n"
         "Sau khối 4, tensor kích thước 9×9×256 đi qua GlobalAveragePooling2D thành vector 256 chiều, tiếp nối Dense(256, ReLU), Dropout(0.4) và Dense(6, Softmax). Tổng cộng mô hình có chính xác 1,242,470 tham số, gồm 1,240,550 tham số huấn luyện và 1,920 tham số không huấn luyện của BatchNorm. [Chuyển cảnh]"),
        ("SLIDE 08 — CẢNH 08: BÍ MẬT CỦA TỪNG KHỐI", "07:35 – 08:40 (65 giây)",
         "NEO tách lớp một khối conv_block để làm rõ từng lựa chọn thiết kế: Đầu tiên, lớp Conv2D đặt use_bias=False vì ngay sau đó là BatchNormalization vốn đã có tham số dịch chuyển beta, tránh dư thừa tính toán. Thứ hai, hai lớp Conv 3×3 xếp liên tiếp cho vùng cảm nhận hiệu dụng tương đương 5×5 nhưng ít tham số hơn và bổ sung thêm một lần kích hoạt phi tuyến.\n"
         "Đặc biệt, biểu đồ so sánh bên phải chứng minh lý do dùng Global Average Pooling thay cho Flatten: nếu dùng Flatten trên tensor 9×9×256 sẽ tạo 20,736 đặc trưng, khiến lớp Dense(256) ngốn tới 5,308,672 tham số. Trong khi đó, GAP chỉ cần 65,792 tham số — giảm 80.7 lần, giúp mô hình gọn nhẹ và giảm mạnh nguy cơ overfitting.\n"
         "Em cũng xin nhấn mạnh sự tách bạch học thuật: đây là lựa chọn thiết kế dựa trên các lớp chuẩn Keras, không tuyên bố phát minh kiến trúc mới, và hiệu quả cuối cùng cần được thực nghiệm chứng minh. [Chuyển cảnh]"),
        ("SLIDE 09 — CẢNH 09: TỪ Ý TƯỞNG ĐẾN CODE", "08:40 – 09:40 (60 giây)",
         "Trên màn hình là mã nguồn thực tế trích nguyên văn từ 01_Custom_CNN.ipynb sử dụng Keras Functional API. Toàn bộ kiến trúc được đóng gói gọn gàng trong hai hàm: conv_block(x, f, d) và build(use_aug).\n"
         "Cách tổ chức mô-đun này đảm bảo chỉ bằng một cờ nhị phân use_aug, ta sinh ra đúng hai hệ thống đối chứng có cấu trúc xương sống đồng nhất 100%, giúp kiểm chứng tác động riêng lẻ của Data Augmentation một cách sạch sẽ và dễ tái lập. [Chuyển cảnh]"),
        ("SLIDE 10 — CẢNH 10: QUÁ TRÌNH HUẤN LUYỆN", "09:40 – 10:40 (60 giây)",
         "Trong pha huấn luyện, mô hình sử dụng bộ tối ưu Adam với tốc độ học khởi tạo 0.001, hàm mất mát Sparse Categorical Crossentropy phù hợp trực tiếp với nhãn nguyên 0–5, batch size 32 và tối đa 30 epoch.\n"
         "Quá trình cập nhật trọng số được bảo vệ bởi 3 callback đều giám sát duy nhất trên val_loss: ModelCheckpoint lưu lại trọng số tốt nhất; ReduceLROnPlateau giảm một nửa learning rate sau 3 epoch val_loss không cải thiện (đến ngưỡng tối thiểu 1e-6); và EarlyStopping dừng sớm sau 6 epoch đồng thời khôi phục trọng số tốt nhất. Tập Test tuyệt đối không tham gia vào bước này. [Chuyển cảnh]"),
        ("SLIDE 11 — CẢNH 11: CUỘC THỬ NGHIỆM", "10:40 – 11:40 (60 giây)",
         "Để kiểm định giả thuyết về Data Augmentation, em thiết kế thí nghiệm đối chứng song song giữa Hệ thống A (Baseline — không Augmentation) và Hệ thống B (có Augmentation). Cả hai hệ thống dùng chung cách chia dữ liệu 80/20, chung SEED = 42, chung bộ trọng số khởi tạo ban đầu và chung cấu hình callback.\n"
         "Tuy nhiên, tuân thủ nghiêm ngặt tính trung thực khoa học: vì tệp notebook 01_Custom_CNN.ipynb hiện tại chưa được chạy huấn luyện trên GPU Colab, slide này hiển thị rõ trạng thái CHƯA CÓ KẾT QUẢ THỰC NGHIỆM. Em không vẽ đường cong giả và chưa tuyên bố Hệ thống B tốt hơn trước khi có dữ liệu thực tế từ baseline_history.csv và augmentation_history.csv. [Chuyển cảnh]"),
        ("SLIDE 12 — CẢNH 12: THỬ THÁCH CUỐI CÙNG", "11:40 – 12:40 (60 giây)",
         "Ở thử thách cuối cùng, Giáo sư K đưa tập kiểm thử độc lập seg_test để đánh giá khả năng tổng quát hóa. Notebook tính đầy đủ 4 nhóm chỉ số: Test Accuracy, Macro Precision, Macro Recall, Macro F1-score, xuất Ma trận nhầm lẫn 6×6 và trực quan hóa 6 mẫu ảnh dự đoán sai.\n"
         "Về mặt giả thuyết thị giác cần kiểm chứng sau khi có kết quả thật, các cặp lớp dễ gây nhầm lẫn nhất thường là glacier với mountain (cùng có tuyết trắng và địa hình dốc), buildings với street (cảnh đường phố chứa nhiều mặt tiền công trình), hoặc sea với glacier. Đồng thời, em nhìn nhận rõ hạn chế rằng một seed duy nhất (SEED = 42) chưa đủ để khẳng định ưu thế tổng quát và mô hình cuối luôn phải chọn theo val_loss thay vì chọn theo test. [Chuyển cảnh]"),
        ("SLIDE 13 — CẢNH 13: HÀNH TRÌNH TIẾP TỤC", "12:40 – 13:30 (50 giây)",
         "Tổng kết lại, đồ án đã hoàn thiện trọn vẹn quy trình nghiên cứu học sâu: khảo sát và chia dữ liệu chống rò rỉ, tự thiết kế kiến trúc Custom CNN 4 khối gọn nhẹ 1.24 triệu tham số, xây dựng quy trình huấn luyện có kiểm soát đối chứng và khung đánh giá minh bạch.\n"
         "Hướng phát triển tiếp theo là thực thi huấn luyện đa seed trên GPU để đo độ ổn định thống kê, bổ sung Grad-CAM giải thích vùng ảnh mô hình chú ý, và so sánh mở rộng với Transfer Learning như một thí nghiệm đối chiếu phụ.\n"
         "Như lời kết của Minh trong bộ phim: 'Điều quan trọng không chỉ là máy tính nhận ra một bức ảnh, mà còn là hiểu cách chúng ta đã dạy nó học.' Em xin chân thành cảm ơn quý thầy cô và các bạn đã lắng nghe, và rất mong nhận được câu hỏi phản biện từ hội đồng!")
    ]

    for idx, (stitle, dur, text) in enumerate(slides, 1):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(f"{stitle}   ")
        r.bold = True
        r.font.size = Pt(12)
        r.font.color.rgb = ROYAL
        r2 = p.add_run(f"[{dur}]")
        r2.bold = True
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = CYAN_DARK

        for para_text in text.split("\n"):
            bp = doc.add_paragraph(para_text)
            bp.paragraph_format.space_before = Pt(2)
            bp.paragraph_format.space_after = Pt(4)
            bp.paragraph_format.line_spacing = 1.3
            bp.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.save(BASE / "06_Loi_thuyet_trinh.docx")


def build_defense_qa():
    doc = Document()
    style_base_doc(doc)
    add_title_banner(
        doc,
        "ĐẠI HỌC THĂNG LONG  |  HỌC PHẦN: HỌC SÂU  |  BẢO VỆ ĐỒ ÁN",
        "BỘ CÂU HỎI PHẢN BIỆN & HƯỚNG DẪN TRẢ LỜI (GS. K)",
        "15 câu hỏi trọng tâm về Dữ liệu, Kiến trúc Custom CNN, Toán học, Thực nghiệm đối chứng & Tính trung thực khoa học"
    )

    qas = [
        ("1. Tại sao em không sử dụng các mô hình tiền huấn luyện (ResNet, VGG, MobileNet) làm mô hình chính?",
         "Mục tiêu cốt lõi của Phương án 6 là hiểu sâu và làm chủ toàn bộ quá trình thiết kế, huấn luyện và điều chỉnh một mạng CNN từ đầu (trained from scratch). Việc tự xây dựng kiến trúc 4 khối (~1.24M tham số) giúp kiểm soát hoàn toàn kích thước feature map, vai trò của BatchNorm, Dropout, GAP và đánh giá độc lập tác động của Data Augmentation mà không bị che lấp bởi tri thức sẵn có từ ImageNet. Pretrained model chỉ nên được xem là hướng mở rộng đối chiếu phụ sau này."),
        ("2. Tại sao đặt lớp Rescaling(1/255) và Augmentation BÊN TRONG mô hình Keras thay vì xử lý trước ở tf.data.Dataset?",
         "Đặt Rescaling(1/255) bên trong mô hình đảm bảo bước tiền chuẩn hóa trở thành một phần bất tách rời của đồ thị tính toán lưu trong tệp .keras. Khi dự đoán ảnh mới (bước Demo hoặc triển khai thực tế), người dùng chỉ cần đưa ảnh RGB [0..255] đúng kích thước 150×150 mà không lo quên chia 255. Với Augmentation, đặt bên trong mô hình cho phép chạy song song trên GPU và tận dụng cờ training của Keras: tự động BẬT khi fit() và tự động TẮT khi evaluate()/predict()."),
        ("3. Tại sao lại chia phân tầng (stratify=y) 80/20 từ seg_train thay vì chia ngẫu nhiên thường, và làm sao đảm bảo không rò rỉ dữ liệu?",
         "Chia phân tầng đảm bảo tỷ lệ 6 lớp cảnh vật trong tập Train và tập Validation giữ nguyên như phân phối gốc, tránh tình huống một lớp bị thiếu mẫu khi kiểm định. Ngoài ra, tập seg_test của Kaggle được giữ hoàn toàn độc lập, không tham gia vào bất kỳ bước chia hay chọn siêu tham số nào. Notebook có dòng lệnh assert not (set(xa)&set(xv) or set(xa)&set(xt) or set(xv)&set(xt)) để xác minh giao rỗng tuyệt đối giữa 3 tập."),
        ("4. Tại sao chọn RandomFlip('horizontal') mà KHÔNG chọn lật dọc (vertical)?",
         "Cảnh vật tự nhiên và đô thị (rừng, biển, núi, tòa nhà, đường phố) có tính đối xứng ngang tự nhiên (lật trái-phải vẫn giữ nguyên ngữ nghĩa lớp), nhưng KHÔNG đối xứng dọc (bầu trời luôn ở trên, mặt đất/mặt nước ở dưới). Lật dọc tạo ra ảnh phi thực tế, làm nhiễu phân phối huấn luyện và có thể gây hại hiệu năng trên tập test thực tế."),
        ("5. Giải thích ý nghĩa tham số 0.08 của RandomRotation và 0.10 của RandomZoom trong Keras.",
         "Trong Keras, tham số factor của RandomRotation biểu thị tỷ lệ theo toàn vòng tròn 2π (360°). Do đó factor=0.08 tương ứng góc xoay ngẫu nhiên trong khoảng [-0.08×360°, +0.08×360°] ≈ [-28.8°, +28.8°]. Tương tự, RandomZoom(0.10) phóng to hoặc thu nhỏ ngẫu nhiên tối đa ±10% theo mỗi chiều, mô phỏng sự thay đổi góc nghiêng máy ảnh và khoảng cách chụp ngoài thực tế."),
        ("6. Hãy tính chính xác kích thước không gian tensor đi qua từng khối của mô hình.",
         "Đầu vào là 150×150×3. Vì các lớp Conv2D đều dùng padding='same' với stride=1 nên kích thước H×W giữ nguyên trước pooling. MaxPooling2D(2) thực hiện chia lấy phần nguyên floor(H/2): Block 1 cho 150→75 (75×75×32); Block 2 cho floor(75/2)=37 (37×37×64); Block 3 cho floor(37/2)=18 (18×18×128); Block 4 cho floor(18/2)=9 (9×9×256). Sau GlobalAveragePooling2D thu được vector 256, đi qua Dense(256) và Dense(6)."),
        ("7. Vì sao trong conv_block lại đặt use_bias=False ở Conv2D?",
         "Ngay sau mỗi lớp Conv2D là một lớp BatchNormalization(). Phép chuẩn hóa theo batch trừ đi giá trị trung bình của feature map nên mọi hằng số cộng thêm (bias) từ Conv2D đều bị triệt tiêu hoàn toàn, đồng thời bản thân BatchNormalization đã có tham số học dịch chuyển beta (β). Do đó, use_bias=False giúp loại bỏ tham số thừa và gọn nhẹ hơn mà không làm giảm năng lực biểu diễn."),
        ("8. Tại sao xếp 2 lớp Conv2D 3×3 liên tiếp trong mỗi block thay vì dùng 1 lớp Conv2D 5×5?",
         "Hai lớp Conv2D 3×3 xếp chồng có trường cảm nhận hiệu dụng (effective receptive field) tương đương một lớp 5×5, nhưng: (1) số tham số ít hơn (2×3×3 = 18 so với 5×5 = 25 trên mỗi cặp kênh, giảm 28% tham số), và (2) chèn được hai lớp BatchNorm + ReLU thay vì một, tăng tính phi tuyến và khả năng học đặc trưng phức tạp hơn."),
        ("9. Chứng minh định lượng lợi ích của Global Average Pooling (GAP) so với Flatten trong mô hình của em.",
         "Sau Block 4, feature map có kích thước 9×9×256. Nếu dùng Flatten sẽ thu được vector 9×9×256 = 20,736 chiều; kết nối vào Dense(256) tốn 20,736×256 + 256 = 5,308,672 tham số. Khi thay bằng GAP, mỗi kênh 9×9 được nén thành 1 giá trị trung bình, tạo vector 256 chiều; nối vào Dense(256) chỉ tốn 256×256 + 256 = 65,792 tham số — giảm 80.7 lần số tham số lớp phân loại, giúp tổng mô hình chỉ còn 1,242,470 tham số và giảm mạnh nguy cơ overfitting."),
        ("10. Tại sao sử dụng hàm mất mát Sparse Categorical Crossentropy thay vì Categorical Crossentropy?",
         "Trong hàm scan(), nhãn y của 6 lớp được mã hóa trực tiếp dưới dạng số nguyên (0..5) thay vì vector one-hot 6 chiều. Sparse Categorical Crossentropy tính toán trực tiếp trên nhãn nguyên, cho kết quả toán học tương đương hoàn toàn với Categorical Crossentropy nhưng tiết kiệm bộ nhớ RAM/VRAM và tránh bước chuyển đổi one-hot dư thừa."),
        ("11. Ba callback (ModelCheckpoint, EarlyStopping, ReduceLROnPlateau) phối hợp với nhau như thế nào?",
         "Cả ba đều theo dõi val_loss trên tập Validation. Nếu val_loss đi ngang 3 epoch liên tiếp, ReduceLROnPlateau giảm một nửa tốc độ học (factor=0.5, min_lr=1e-6) để mô hình dò tìm điểm tối ưu tinh hơn. Mỗi khi val_loss lập kỷ lục thấp mới, ModelCheckpoint lập tức lưu file .keras tốt nhất. Nếu sau 6 epoch liên tiếp (patience=6) val_loss vẫn không cải thiện dù đã giảm learning rate, EarlyStopping dừng huấn luyện sớm và khôi phục trọng số tốt nhất để tiết kiệm thời gian và tránh overfit."),
        ("12. Trong thí nghiệm đối chứng Baseline vs Augmentation, có rủi ro kỹ thuật nào khi gọi model.set_weights(initial) trên Keras 3 không?",
         "Có — đây là phát hiện kiểm toán kỹ thuật đã ghi rõ trong CHANGELOG.md. Trên Keras 2, các lớp Augmentation không có biến trọng số nên set_weights(initial) chạy bình thường. Tuy nhiên trên Keras 3 (TensorFlow ≥ 2.16), các lớp random có truyền seed có thể chứa biến trạng thái SeedGenerator (non-trainable), khiến số lượng weight array của build(True) khác với build(False). Khi chạy thực tế trên Colab bản mới, cần gán trọng số theo tên từng lớp tương ứng hoặc tách riêng bước khởi tạo cho phần backbone."),
        ("13. Tại sao trong Slide 11 và 12 em không đưa số liệu Accuracy hay kết luận Augmentation tốt hơn?",
         "Bởi vì kiểm tra mã nguồn cho thấy tệp 01_Custom_CNN.ipynb chưa được thực thi (toàn bộ execution_count đều bằng null). Theo nguyên tắc đạo đức và tính trung thực khoa học, tuyệt đối không được bịa đặt số liệu thực nghiệm hay khẳng định Hệ thống B tốt hơn Hệ thống A khi chưa có bằng chứng định lượng thực tế. Toàn bộ biểu đồ và bảng đều được thiết kế sẵn sàng để cập nhật ngay sau khi chạy thực nghiệm trên GPU."),
        ("14. Tại sao việc chọn mô hình cuối cùng phải dựa trên val_loss chứ không dựa trên kết quả tập seg_test?",
         "Tập seg_test đóng vai trò là thước đo khách quan cuối cùng đại diện cho dữ liệu chưa từng thấy. Nếu dùng kết quả tập test để chọn giữa Baseline và Augmentation (hoặc để chỉnh siêu tham số), thông tin từ tập test sẽ bị rò rỉ gián tiếp vào quyết định mô hình hóa, khiến độ chính xác báo cáo bị lạc quan giả tạo (optimistic bias). Do đó notebook chọn chosen = min(histories, key=lambda k: histories[k]['val_loss'].min())."),
        ("15. Hạn chế lớn nhất của thiết kế thực nghiệm hiện tại là gì và hướng cải thiện ra sao?",
         "Có 4 hạn chế chính: (1) Chỉ dùng một hạt giống ngẫu nhiên (SEED = 42) nên chưa đủ đánh giá phương sai và ý nghĩa thống kê — cần chạy lặp 3–5 seed khác nhau; (2) Độ phân giải cố định 150×150 có thể làm mất chi tiết nhỏ ở cảnh phức tạp; (3) Chưa có công cụ diễn giải trực quan (như Grad-CAM) để xác minh mô hình dựa vào đối tượng chính hay nền ảnh; (4) Chưa kiểm thử có hệ thống trên ảnh ngoài phân phối (out-of-distribution) có điều kiện thời tiết/ánh sáng khắc nghiệt.")
    ]

    for q, a in qas:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(2)
        rq = p.add_run(q)
        rq.bold = True
        rq.font.size = Pt(11)
        rq.font.color.rgb = ROYAL

        pa = doc.add_paragraph()
        pa.paragraph_format.space_before = Pt(1)
        pa.paragraph_format.space_after = Pt(5)
        pa.paragraph_format.left_indent = Inches(0.2)
        pa.paragraph_format.line_spacing = 1.28
        pa.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        rl = pa.add_run("Trả lời: ")
        rl.bold = True
        rl.font.color.rgb = EMERALD_DARK
        ra = pa.add_run(a)
        ra.font.color.rgb = NAVY

    doc.save(BASE / "07_Cau_hoi_bao_ve.docx")


if __name__ == "__main__":
    build_presentation_script()
    build_defense_qa()
    print("DOCS_06_07_GENERATED_OK")
