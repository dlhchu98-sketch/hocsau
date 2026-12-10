# -*- coding: utf-8 -*-
"""
Build 05_Storyboard.pdf — Visual Cinematic Storyboard PDF (16:9 Landscape)
for "CNN – HÀNH TRÌNH DẠY MÁY TÍNH BIẾT NHÌN" (13 scenes + Cover + Character Reference Showcase).
Uses registered Windows Segoe UI & Consolas TrueType fonts for 100% crisp Vietnamese rendering.
"""
from pathlib import Path
from reportlab.lib.pagesizes import landscape
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

BASE = Path(r"C:\Users\dlhch\.gemini\antigravity\scratch\CNN_CINEMATIC_PROJECT")
CHAR_DIR = BASE / "assets" / "characters"
SCENE_DIR = BASE / "assets" / "scenes"

PAGE_W, PAGE_H = 13.333 * inch, 7.5 * inch  # 16:9 Cinema Widescreen

# Register Vietnamese-safe system TrueType fonts
pdfmetrics.registerFont(TTFont("VN", r"C:\Windows\Fonts\segoeui.ttf"))
pdfmetrics.registerFont(TTFont("VNB", r"C:\Windows\Fonts\segoeuib.ttf"))
pdfmetrics.registerFont(TTFont("VNI", r"C:\Windows\Fonts\segoeuii.ttf"))
pdfmetrics.registerFont(TTFont("MONO", r"C:\Windows\Fonts\consola.ttf"))

C_BG = colors.HexColor("#081426")
C_MID = colors.HexColor("#14233B")
C_CARD = colors.HexColor("#0E1B30")
C_ROYAL = colors.HexColor("#2563EB")
C_CYAN = colors.HexColor("#22D3EE")
C_EMERALD = colors.HexColor("#34D399")
C_AMBER = colors.HexColor("#FBBF24")
C_WHITE = colors.HexColor("#F8FAFC")
C_SLATE = colors.HexColor("#94A3B8")
C_BORDER = colors.HexColor("#1E3A5F")


def wrap_text(c, text, font_name, font_size, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        cand = (cur + " " + w).strip()
        if c.stringWidth(cand, font_name, font_size) <= max_w:
            cur = cand
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(c, text, x, y_top, max_w, font_name="VN", font_size=8.8, color=C_WHITE, leading=11.8, max_lines=10):
    c.setFont(font_name, font_size)
    c.setFillColor(color)
    lines = []
    for para in text.split("\n"):
        lines.extend(wrap_text(c, para, font_name, font_size, max_w))
    y = y_top
    for ln in lines[:max_lines]:
        c.drawString(x, y, ln)
        y -= leading
    return y


def draw_rounded_box(c, x, y, w, h, fill=C_MID, stroke=C_BORDER, r=8, lw=1.0):
    c.setFillColor(fill)
    c.setStrokeColor(stroke)
    c.setLineWidth(lw)
    c.roundRect(x, y, w, h, r, fill=1, stroke=1)


SCENES_META = [
    (1, "KHỞI ĐẦU HÀNH TRÌNH", "00:00 – 00:55 (55s)",
     "Phòng thí nghiệm AI lúc bình minh nhìn qua cửa kính toàn cảnh ra núi, biển, rừng và thành phố.",
     "MINH (áo hoodie navy, kính đen), NEO (robot trắng-navy mắt cyan).",
     "Minh đứng nhìn khung cảnh ngoài cửa kính; NEO bay vào khung hình chiếu ánh sáng cyan nhẹ.",
     "Wide establishing shot → Slow dolly-in → Medium two-shot.",
     "Ánh sáng bình minh vàng ấm (#FBBF24) kết hợp nền phòng thí nghiệm navy (#081426).",
     "MINH: Con người có thể nhận ra cảnh vật chỉ trong vài giây. Liệu máy tính có thể học được khả năng đó không?\nNEO: Chúng ta sẽ tự xây dựng một mạng CNN để tìm câu trả lời.",
     "VO: Với máy tính, một bức ảnh rực rỡ chỉ là ma trận hàng chục nghìn điểm ảnh vô tri.",
     "Piano điện ảnh nhẹ, tiếng gió tinh tế, âm thanh bay êm của NEO.",
     "Cinematic 3D AI lab at dawn, MINH in navy hoodie & glasses looking out glass window at mountains/forest/sea/city, NEO floating with cyan eyes, golden dawn light, 16:9.",
     "Slow dolly-in behind Minh; golden sunbeams sweep across glass; NEO hovers smoothly into frame blinking cyan eyes.",
     "copyrighted characters, childish 2D cartoon, garbled text, oversaturated neon, watermark."),

    (2, "NHIỆM VỤ ĐƯỢC GIAO", "00:55 – 01:55 (60s)",
     "Phòng thí nghiệm AI tông navy-cyan với bàn hologram hiển thị 6 lớp cảnh vật.",
     "GS. K (blazer xanh đậm, tóc pha bạc), MINH, NEO.",
     "GS. K giao yêu cầu nghiên cứu; Minh lắng nghe tập trung; NEO ghi chú hologram.",
     "Over-the-shoulder từ Minh sang GS. K → Orbital arc shot quanh bàn hologram.",
     "Navy và cyan học thuật, rim light tinh tế trên áo blazer và bàn kính.",
     "GS. K: Em không chỉ cần phân loại được ảnh. Em phải tự thiết kế mạng và chứng minh hiệu quả bằng thực nghiệm.",
     "VO: CNN tự động học cấu trúc không gian từ ảnh thay vì thiết kế đặc trưng thủ công.",
     "Tiếng kích hoạt hologram êm nhẹ, nhạc nền khám phá tập trung.",
     "Cinematic 3D dark navy AI lab, GS. K in dark navy blazer gesturing at 6 floating realistic landscape hologram cards, MINH listening intently, NEO hovering nearby, 16:9.",
     "Smooth orbital arc around holographic console as six landscape panels pulse gently with cyan frames.",
     "cartoon landscapes, messy clutter, inconsistent clothing, garbled text."),

    (3, "THẾ GIỚI CỦA SÁU CẢNH VẬT", "01:55 – 03:00 (65s)",
     "Không gian mô phỏng 3D gồm 6 cổng hiển thị ảnh thực tế của Intel Image Classification.",
     "MINH, NEO.",
     "Minh và NEO bước qua 6 vùng cảnh vật: Buildings, Forest, Glacier, Mountain, Sea, Street; kiểm chứng chia tập.",
     "Forward tracking shot theo chân Minh → High-angle overview sơ đồ seg_train/seg_test/seg_pred.",
     "Màu thiên nhiên chân thực bên trong 6 khung ảnh, sàn phản chiếu ánh cyan.",
     "NEO: Chia phân tầng 80/20 từ seg_train (SEED=42) và giữ seg_test hoàn toàn độc lập.\nMINH: Câu lệnh assert đảm bảo giao rỗng tuyệt đối giữa 3 tập!",
     "VO: Không dùng ảnh hoạt hình thay thế dữ liệu thực tế; số lượng ảnh xác nhận khi chạy scan().",
     "Âm thanh môi trường tinh tế (gió rừng, sóng biển nhẹ) chuyển mượt theo bước chân.",
     "Cinematic 3D simulation hall with 6 large luminous realistic photographic portals (buildings, forest, glacier, mountain, sea, street), MINH & NEO walking down center, 16:9.",
     "Forward tracking shot following Minh & NEO past the six realistic natural portals with subtle floor reflections.",
     "cartoon dataset replacement, fake image counts, cluttered neon, watermark."),

    (4, "NHÀ MÁY XỬ LÝ DỮ LIỆU", "03:00 – 04:05 (65s)",
     "Dây chuyền xử lý ảnh 3D hiện đại với băng chuyền phát sáng Electric Cyan.",
     "NEO (dẫn đường), MINH (kiểm tra thông số).",
     "Ảnh thực tế đi qua các trạm: Decode RGB → Resize 150×150 → Split 80/20 → Batch 32 → Rescaling(1/255) trong mô hình.",
     "Lateral tracking shot chạy song song theo dòng ảnh qua từng trạm.",
     "Tông Deep Ocean & Electric Cyan sạch sẽ, nhấn Golden Amber tại trạm Rescaling.",
     "NEO: Lớp Rescaling(1/255) và Augmentation được đặt NGAY BÊN TRONG mô hình Keras!\nMINH: Nhờ vậy khi dự đoán ảnh mới, bước chuẩn hóa luôn đồng bộ tuyệt đối.",
     "VO: Pipeline tf.data.Dataset sử dụng shuffle(SEED=42), batch 32 và prefetch AUTOTUNE.",
     "Tiếng máy quét quang học tinh tế, nhịp cơ khí mượt mà không ồn.",
     "Futuristic clean 3D university data pipeline conveyor glowing cyan, landscape photos passing through Resize 150x150, RGB, Batch 32, Rescaling gates, NEO guiding Minh, 16:9.",
     "Lateral tracking camera gliding along transparent data pipeline as images normalize uniformly.",
     "garbled UI letters, messy industrial factory, dark grime, cartoon style."),

    (5, "PHÒNG THÍ NGHIỆM BIẾN ĐỔI", "04:05 – 05:05 (60s)",
     "Buồng quang học ánh sáng vàng ấm với bản sao ảnh đang lật ngang, xoay và thu phóng.",
     "MINH, NEO.",
     "Minh quan sát các biến thể ảnh; NEO giải thích RandomFlip horizontal, RandomRotation 0.08, RandomZoom 0.10.",
     "Medium shot kết hợp orbit chậm 30° quanh buồng quang học.",
     "Ánh sáng khám phá vàng ấm (#FBBF24) tương phản nền Deep Ocean.",
     "NEO: Ba phép biến đổi an toàn: lật ngang, xoay ±28.8°, thu phóng ±10%.\nMINH: Không lật dọc vì bầu trời không thể ở dưới đất; chỉ bật khi training=True!",
     "VO: Data Augmentation động giúp giảm nguy cơ Overfitting mà không tốn thêm dung lượng lưu trữ.",
     "Âm thanh chuyển động thấu kính quang học nhẹ nhàng, nhạc nền truyền cảm hứng.",
     "Optical 3D augmentation chamber bathed in warm Golden Amber light, central landscape photo ringed by horizontally flipped, tilted, and zoomed holographic copies, MINH & NEO observing, 16:9.",
     "Gentle 30-degree orbit as holographic image copies smoothly flip, rotate, and zoom in scientific demonstration.",
     "upside-down vertical flip, harsh neon pink, blurry artifacts, garbled text."),

    (6, "BƯỚC VÀO BÊN TRONG CNN", "05:05 – 06:15 (70s)",
     "Không gian vi mô bên trong mạng nơ-ron với lưới ma trận điểm ảnh 3D phát sáng.",
     "MINH & NEO (thu nhỏ đứng trên sàn kính).",
     "Khung kính Kernel 3×3 màu vàng ấm trượt trên ma trận pixel tạo Feature Map, qua ReLU và MaxPooling 2×2.",
     "Macro cinematic zoom-in góc thấp tạo cảm giác kỳ vĩ khoa học.",
     "Lưới pixel Electric Cyan, Kernel 3×3 Golden Amber, lớp Feature Map Emerald.",
     "NEO: ReLU(z)=max(0,z) giữ tín hiệu dương; MaxPooling 2×2 nén không gian theo floor(H/2): 150→75→37→18→9!\nMINH: Nhờ xếp tầng, mạng học từ cạnh đơn giản đến toàn cảnh phức tạp.",
     "VO: Nguyên lý toán học chính xác 100% — Conv2D padding='same' giữ nguyên H, W trước pooling.",
     "Tiếng xung điện tử nhịp nhàng mỗi bước trượt kernel 3×3.",
     "Macro 3D visualization inside a CNN, miniaturized MINH & NEO on glass deck watching a glowing Golden Amber 3x3 sliding kernel sweep across a 3D cyan pixel matrix into ReLU & MaxPool planes, 16:9.",
     "Low-angle macro push-in as golden 3x3 frame steps cleanly across pixel grid firing cyan pulses upward.",
     "mathematically wrong grid, spaghetti wires, childish cartoon, blurry text."),

    (7, "XÂY DỰNG BỘ NÃO NHÂN TẠO", "06:15 – 07:35 (80s — CAO TRÀO)",
     "Phòng thí nghiệm AI chế độ lắp ráp 4 khối Custom CNN hologram hoành tráng.",
     "MINH (tự lắp ráp 4 khối), NEO (hỗ trợ cân chỉnh).",
     "Minh ghép lần lượt Block 1 (32), Block 2 (64), Block 3 (128), Block 4 (256), GAP, Dense 256, Dropout 0.4, Softmax 6.",
     "Dynamic crane shot quét dọc 4 khối thu nhỏ chiều rộng/cao và dày dần độ sâu kênh.",
     "Ánh sáng cao trào vàng ấm khám phá + Electric Cyan + Emerald Green ở khối GAP.",
     "MINH: Bốn khối Custom CNN huấn luyện từ đầu — 1,242,470 tham số, không dùng VGG, ResNet hay MobileNet!\nNEO: Không gian nén 150→75→37→18→9 rồi GAP gom gọn về 256!",
     "VO: CUSTOM CNN – TRAINED FROM SCRATCH. Mỗi khối gồm 2 lượt Conv2D 3×3 → BatchNorm → ReLU → MaxPool → Dropout.",
     "Nhạc nền cao trào giao hưởng-điện tử đầy cảm hứng, tiếng khóa khớp hologram sắc nét.",
     "Epic climax 3D AI lab, MINH assembling 4 monumental holographic CNN blocks shrinking spatially and deepening in channels (32,64,128,256) into an emerald GAP core and 6 output nodes, NEO assisting, 16:9.",
     "Dynamic crane shot sweeping along all four glowing blocks as Minh locks each block sequentially into resonance.",
     "wrong number of blocks, pretrained logos, chaotic neon, childish proportions."),

    (8, "BÍ MẬT CỦA TỪNG KHỐI", "07:35 – 08:40 (65s)",
     "Bản thiết kế hologram tách lớp (exploded view) một khối conv_block giữa phòng thí nghiệm.",
     "NEO (trình chiếu tách lớp), MINH (quan sát phân tích).",
     "NEO mở rộng từng lớp Conv2D(use_bias=False), BatchNorm, ReLU, MaxPool, Dropout và biểu đồ GAP vs Flatten.",
     "Close-up bản vẽ tách lớp kết hợp reaction shot của Minh.",
     "Midnight Blue trong trẻo, các tấm kính lớp phát sáng cyan/emerald/amber rõ nét.",
     "NEO: Bỏ bias ở Conv2D vì BatchNorm đã có beta; GAP thay Flatten giảm 80.7 lần tham số lớp Dense(256)!\nMINH: Đây là lựa chọn thiết kế chuẩn Keras, hiệu quả cuối cùng cần thực nghiệm chứng minh.",
     "VO: Khoa học luôn phân biệt rõ lựa chọn thiết kế (Design Choice) với kết luận đã được kiểm chứng.",
     "Tiếng tách lớp hologram mượt mà, nhạc nền học thuật sâu lắng.",
     "Close-medium 3D lab shot, NEO projecting a crisp exploded-view hologram of a single CNN conv_block (translucent glass plates for Conv2D, BN, ReLU, MaxPool, Dropout), MINH studying thoughtfully, 16:9.",
     "Slow push-in as glass plates smoothly expand along a glowing cyan axis illuminating one by one.",
     "opaque flat rectangles, messy overlapping text, inconsistent robot design."),

    (9, "TỪ Ý TƯỞNG ĐẾN CODE", "08:40 – 09:40 (60s)",
     "Bàn làm việc lập trình công nghệ cao với màn hình rộng hiển thị code thật từ notebook.",
     "MINH (lập trình), NEO (đối chiếu wireframe 3D).",
     "Minh viết hàm conv_block(x, f, d), build(use_aug) và kiểm tra build(True).summary() bằng Keras Functional API.",
     "Over-the-shoulder hướng màn hình code → Close-up ánh mắt tập trung của Minh.",
     "Đèn bàn vàng ấm nhẹ cân bằng ánh sáng màn hình code xanh navy-cyan.",
     "MINH: Chỉ một cờ use_aug trong hàm build() tạo ra hai hệ thống đối chứng có kiến trúc giống hệt nhau.\nNEO: 100% code thực tế sinh viên tự viết — không một dòng code trang trí vô nghĩa!",
     "VO: Từ sơ đồ kiến trúc đến mã nguồn thực thi gói gọn trong chưa đầy 20 dòng Keras mô-đun hóa.",
     "Tiếng gõ phím cơ êm dịu, nhịp nhạc điện tử nhẹ tập trung.",
     "Cozy futuristic 3D university AI workstation, MINH in navy hoodie & glasses typing before wide curved monitor showing clean structured dark-theme deep learning code, NEO hovering projecting mini 4-block wireframe, 16:9.",
     "Over-the-shoulder dolly past Minh typing; cyan code light reflects subtly on glasses as NEO rotates mini CNN wireframe.",
     "garbled gibberish letters, cluttered desk, wrong outfit, bright white glare."),

    (10, "QUÁ TRÌNH HUẤN LUYỆN", "09:40 – 10:40 (60s)",
     "Buồng huấn luyện mạng 3D với luồng sáng Forward (Cyan) và Backpropagation (Amber).",
     "MINH, NEO (đứng tại bảng giám sát 3 Callback).",
     "Luồng ánh sáng truyền xuôi tính Sparse Categorical Crossentropy và lan truyền ngược cập nhật Adam(lr=0.001).",
     "Sweeping horizontal camera glide theo luồng truyền xuôi và truyền ngược.",
     "Deep Ocean sâu thẳm, luồng cyan thuận chiều, sóng vàng ấm ngược chiều, 3 lá chắn callback xanh ngọc.",
     "NEO: ModelCheckpoint lưu trọng số tốt nhất, ReduceLROnPlateau giảm 50% LR sau 3 epoch, EarlyStopping dừng sau 6 epoch!\nMINH: Mọi callback đều theo dõi val_loss — tuyệt đối không nhìn tập Test.",
     "VO: Qua tối đa 30 epochs với batch size 32, hơn 1.24 triệu trọng số được tinh chỉnh từng bước.",
     "Tiếng sóng năng lượng hài hòa, nhịp điệu tiến triển dần ổn định.",
     "3D neural training chamber, glowing cyan forward-propagation light streams flowing left-to-right and warm amber backpropagation waves rippling right-to-left across 4 CNN blocks, MINH & NEO at monitoring rail, 16:9.",
     "Horizontal glide tracking cyan forward pulse and amber backward ripple adjusting node intensity.",
     "chaotic blinding neon, inaccurate training labels, cartoon sparkles."),

    (11, "CUỘC THỬ NGHIỆM", "10:40 – 11:40 (60s)",
     "Phòng thí nghiệm đối chứng chia đôi đối xứng: Khoang A (Royal Blue) vs Khoang B (Emerald).",
     "MINH, NEO (đứng trung tâm bảng trạng thái chờ kết quả thật).",
     "Đặt song song Hệ thống A (Baseline) và Hệ thống B (Augmentation) dưới cùng SEED=42; hiển thị CHƯA CÓ KẾT QUẢ THỰC NGHIỆM.",
     "Symmetrical split-frame wide shot thể hiện tính công bằng tuyệt đối.",
     "Royal Blue khoang trái, Emerald khoang phải, Golden Amber trạng thái standby ở giữa.",
     "MINH: Notebook chưa chạy huấn luyện nên ta ghi rõ CHƯA CÓ KẾT QUẢ THỰC NGHIỆM — không vẽ đường cong giả hay tuyên bố B thắng A.\nNEO: Khi chạy GPU Colab xong, biểu đồ thật từ history.csv sẽ nạp thẳng vào đây!",
     "VO: Đối chứng khoa học chỉ có giá trị khi giữ đồng nhất mọi điều kiện trừ biến Augmentation.",
     "Âm thanh cân chỉnh phòng lab tĩnh lặng, khách quan, chuẩn mực.",
     "Strictly symmetrical 3D experiment hall split into Royal Blue Bay A (Baseline CNN) and Emerald Bay B (Augmented CNN), MINH & NEO at neutral amber standby console between bays, 16:9.",
     "Symmetrical slow dolly-forward down center aisle showing both calibrated CNN cores in objective standby.",
     "fake accuracy chart, trophy, victory celebration, biased lighting favoring B."),

    (12, "THỬ THÁCH CUỐI CÙNG", "11:40 – 12:40 (60s)",
     "Phòng đánh giá học thuật với bàn kính trình chiếu Ma trận nhầm lẫn 6×6 và tập seg_test.",
     "GS. K (phản biện), MINH (bảo vệ), NEO (chiếu ma trận).",
     "GS. K đặt tập ảnh kiểm thử độc lập và đặt câu hỏi phản biện về tổng quát hóa và nguyên nhân nhầm lẫn.",
     "Shot / reverse-shot giữa GS. K và Minh, cận cảnh ma trận 6×6 hologram.",
     "Ánh sáng học thuật navy-cyan nghiêm túc, điểm nhấn đỏ nhẹ cho khung phân tích lỗi.",
     "GS. K: Làm sao em chắc chắn mô hình tổng quát hóa tốt chứ không chỉ phụ thuộc vào một seed cố định?\nMINH: Em đánh giá bằng Macro F1, Ma trận nhầm lẫn, 6 ảnh lỗi thật và thừa nhận cần kiểm thử đa seed.",
     "VO: Các giả thuyết nhầm lẫn như glacier–mountain hay buildings–street chỉ kết luận sau khi xem *_errors.png.",
     "Nhạc nền trầm lắng căng thẳng nhẹ kiểu hội đồng khoa học.",
     "Academic 3D evaluation room, GS. K in dark navy blazer presenting independent landscape test deck across holographic 6x6 confusion matrix to MINH, NEO illuminating matrix grid, 16:9.",
     "Measured medium pan from GS. K to Minh across glowing 6x6 evaluation matrix grid.",
     "fabricated confusion matrix numbers, aggressive angry faces, cartoon style."),

    (13, "HÀNH TRÌNH TIẾP TỤC", "12:40 – 13:30 (50s)",
     "Phòng thí nghiệm toàn cảnh lúc hoàng hôn vàng ấm hòa xanh dương cùng 6 miền cảnh vật.",
     "MINH, NEO, GS. K (đứng cùng nhau trước màn hình thế giới).",
     "Tổng kết 5 bước đồ án, GS. K gật đầu ghi nhận, Minh nói câu kết, chuyển sang End Credits Card.",
     "Slow pull-back wide crane shot mở rộng từ 3 nhân vật ra toàn cảnh phòng lab → Fade to Credits.",
     "Hoàng hôn Golden Amber ấm áp kết hợp chòm sao mạng nơ-ron Electric Cyan tinh tế.",
     "MINH: Điều quan trọng không chỉ là máy tính nhận ra một bức ảnh, mà còn là hiểu cách chúng ta đã dạy nó học.",
     "VO: THANK YOU FOR WATCHING — ĐẠI HỌC THĂNG LONG – DEEP LEARNING PROJECT.",
     "Nhạc kết giao hưởng ấm áp, giàu cảm hứng, nhỏ dần mượt mà.",
     "Inspiring 3D animated film finale, MINH, NEO, and GS. K standing together facing panoramic twilight window blending all six realistic natural landscapes under golden sunset and subtle cyan neural constellations, 16:9.",
     "Majestic slow pull-back crane shot revealing all three characters united before the glowing six-world horizon, fading smoothly to end title.",
     "sad dark mood, inconsistent characters, garbled credits text, watermark."),
]


def build_storyboard():
    out_path = BASE / "05_Storyboard.pdf"
    c = canvas.Canvas(str(out_path), pagesize=(PAGE_W, PAGE_H))
    c.setTitle("CNN - Hanh trinh Day May Tinh Biet Nhin - Storyboard 13 Canh")

    # =========================================================================
    # PAGE 1: COVER PAGE
    # =========================================================================
    c.setFillColor(C_BG)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
    c.setFillColor(C_CYAN)
    c.rect(0, PAGE_H - 6, PAGE_W, 6, fill=1, stroke=0)

    # Hero image right
    if (SCENE_DIR / "scene_01.png").exists():
        c.drawImage(str(SCENE_DIR / "scene_01.png"), 5.55 * inch, 1.35 * inch, width=7.35 * inch, height=4.13 * inch)
        c.setStrokeColor(C_CYAN)
        c.setLineWidth(1.5)
        c.rect(5.55 * inch, 1.35 * inch, 7.35 * inch, 4.13 * inch, fill=0, stroke=1)

    draw_rounded_box(c, 0.55 * inch, 5.95 * inch, 4.2 * inch, 0.42 * inch, fill=C_MID, stroke=C_AMBER, r=6)
    c.setFont("VNB", 10)
    c.setFillColor(C_AMBER)
    c.drawCentredString(2.65 * inch, 6.10 * inch, "STORYBOARD ĐIỆN ẢNH 3D  •  13 PHÂN CẢNH")

    c.setFont("VNB", 26)
    c.setFillColor(C_WHITE)
    c.drawString(0.55 * inch, 5.25 * inch, "CNN – HÀNH TRÌNH")
    c.drawString(0.55 * inch, 4.78 * inch, "DẠY MÁY TÍNH BIẾT NHÌN")
    c.setFont("VNB", 13)
    c.setFillColor(C_CYAN)
    c.drawString(0.55 * inch, 4.35 * inch, "CNN – Teaching Machines to See")

    draw_wrapped(c,
        "Đề tài (Phương án 6): Xây dựng và Đánh giá Mạng Nơ-ron Tích chập (CNN) cho Bài toán Phân loại Cảnh vật Tự nhiên trên Bộ dữ liệu Intel Image Classification.\n\n"
        "• Đơn vị: Đại học Thăng Long | Học phần: Học sâu\n"
        "• Thời lượng mục tiêu: 13 phút 30 giây (12–15 phút)\n"
        "• Tỷ lệ khung hình: 16:9 (1920×1080 Full HD)\n"
        "• Nhân vật cố định: MINH, NEO, GS. K\n"
        "• Nguồn kỹ thuật: 01_Custom_CNN.ipynb (Trained From Scratch)",
        0.55 * inch, 3.85 * inch, 4.7 * inch, font_name="VN", font_size=10.2, color=C_SLATE, leading=15, max_lines=14
    )

    draw_rounded_box(c, 0.55 * inch, 0.55 * inch, 12.23 * inch, 0.52 * inch, fill=C_CARD, stroke=C_BORDER, r=6)
    c.setFont("VNI", 10.5)
    c.setFillColor(C_AMBER)
    c.drawCentredString(PAGE_W / 2, 0.74 * inch, "“Từ những điểm ảnh vô tri, một mạng nơ-ron có thể học cách nhận biết thế giới.”")
    c.showPage()

    # =========================================================================
    # PAGE 2: CHARACTER REFERENCE SHEETS SHOWCASE
    # =========================================================================
    c.setFillColor(C_BG)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
    c.setFillColor(C_CYAN)
    c.rect(0, PAGE_H - 5, PAGE_W, 5, fill=1, stroke=0)
    c.setFont("VNB", 18)
    c.setFillColor(C_WHITE)
    c.drawString(0.5 * inch, 6.95 * inch, "HỒ SƠ NHÂN VẬT CỐ ĐỊNH (CHARACTER REFERENCE SHEETS)")
    c.setFont("VN", 10)
    c.setFillColor(C_SLATE)
    c.drawString(0.5 * inch, 6.68 * inch, "Giữ nguyên khuôn mặt, tóc, trang phục, bảng màu và tỷ lệ nhân vật xuyên suốt 13 phân cảnh.")

    chars = [
        ("MINH — Sinh viên AI (21 tuổi)", CHAR_DIR / "char_01_minh_sheet.png",
         "Tóc đen gọn, kính gọng đen, áo hoodie xanh navy, áo thun trắng, quần xám đậm, sneaker trắng."),
        ("NEO — Trợ lý AI đồng hành", CHAR_DIR / "char_02_neo_sheet.jpg",
         "Robot bay lơ lửng bo tròn, thân trắng + xanh navy, đôi mắt phát sáng cyan #22D3EE, chiếu hologram."),
        ("GS. K — Giảng viên hướng dẫn", CHAR_DIR / "char_03_gsk_sheet.jpg",
         "Nam trung niên (~50t), tóc đen pha bạc, đeo kính, blazer xanh đậm, điềm tĩnh và phản biện chặt chẽ."),
    ]
    cw = 3.92 * inch
    gap = 0.28 * inch
    for i, (cname, cpath, cdesc) in enumerate(chars):
        cx = 0.50 * inch + i * (cw + gap)
        draw_rounded_box(c, cx, 0.85 * inch, cw, 5.55 * inch, fill=C_MID, stroke=C_CYAN if i == 1 else C_BORDER, r=8)
        if cpath.exists():
            c.drawImage(str(cpath), cx + 0.12 * inch, 3.85 * inch, width=cw - 0.24 * inch, height=2.08 * inch, preserveAspectRatio=True)
        c.setFont("VNB", 11.5)
        c.setFillColor(C_CYAN if i == 1 else (C_AMBER if i == 2 else C_WHITE))
        c.drawString(cx + 0.16 * inch, 3.48 * inch, cname)
        draw_wrapped(c, cdesc, cx + 0.16 * inch, 3.18 * inch, cw - 0.32 * inch, font_name="VN", font_size=9.5, color=C_WHITE, leading=14, max_lines=6)
        c.setFont("MONO", 8.2)
        c.setFillColor(C_SLATE)
        c.drawString(cx + 0.16 * inch, 1.05 * inch, f"Asset: {cpath.name}")
    c.showPage()

    # =========================================================================
    # PAGES 3..15: 13 CINEMATIC SCENE STORYBOARD SHEETS
    # =========================================================================
    for (num, title, dur, setting, chars_s, action, cam, light, dialog, vo, sfx, p_img, p_vid, p_neg) in SCENES_META:
        c.setFillColor(C_BG)
        c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
        c.setFillColor(C_AMBER if num in (7, 11, 13) else C_CYAN)
        c.rect(0, PAGE_H - 5, PAGE_W, 5, fill=1, stroke=0)

        # Header
        draw_rounded_box(c, 0.45 * inch, 6.82 * inch, 1.45 * inch, 0.38 * inch, fill=C_MID, stroke=C_CYAN, r=5)
        c.setFont("VNB", 10)
        c.setFillColor(C_CYAN)
        c.drawCentredString(1.175 * inch, 6.95 * inch, f"CẢNH {num:02d} / 13")
        c.setFont("VNB", 16.5)
        c.setFillColor(C_WHITE)
        c.drawString(2.05 * inch, 6.92 * inch, title)
        c.setFont("VNB", 10.5)
        c.setFillColor(C_AMBER)
        c.drawRightString(12.88 * inch, 6.95 * inch, f"Thời lượng: {dur}")

        # Left column: 16:9 Scene Preview + Dialogue & Narration box
        img_p = SCENE_DIR / f"scene_{num:02d}.png"
        if img_p.exists():
            c.drawImage(str(img_p), 0.45 * inch, 3.28 * inch, width=6.05 * inch, height=3.40 * inch)
            c.setStrokeColor(C_CYAN)
            c.setLineWidth(1.2)
            c.rect(0.45 * inch, 3.28 * inch, 6.05 * inch, 3.40 * inch, fill=0, stroke=1)

        draw_rounded_box(c, 0.45 * inch, 0.45 * inch, 6.05 * inch, 2.68 * inch, fill=C_CARD, stroke=C_AMBER, r=7)
        c.setFont("VNB", 9.5)
        c.setFillColor(C_AMBER)
        c.drawString(0.60 * inch, 2.90 * inch, "LỜI THOẠI NHÂN VẬT & LỜI DẪN (VO) & ÂM THANH (SFX)")
        y = draw_wrapped(c, dialog, 0.60 * inch, 2.66 * inch, 5.75 * inch, font_name="VN", font_size=8.8, color=C_WHITE, leading=11.8, max_lines=6)
        y = draw_wrapped(c, vo, 0.60 * inch, y - 4, 5.75 * inch, font_name="VNI", font_size=8.4, color=C_CYAN, leading=11.2, max_lines=3)
        draw_wrapped(c, f"SFX / Nhạc: {sfx}", 0.60 * inch, y - 4, 5.75 * inch, font_name="VN", font_size=8.2, color=C_SLATE, leading=11, max_lines=2)

        # Right column top: Production Specs (Setting, Chars, Action, Camera, Lighting)
        draw_rounded_box(c, 6.72 * inch, 3.55 * inch, 6.16 * inch, 3.13 * inch, fill=C_MID, stroke=C_BORDER, r=7)
        c.setFont("VNB", 9.8)
        c.setFillColor(C_CYAN)
        c.drawString(6.88 * inch, 6.45 * inch, "THÔNG SỐ ĐẠO DIỄN & QUAY PHIM")
        specs = [
            ("Bối cảnh:", setting),
            ("Nhân vật:", chars_s),
            ("Hành động:", action),
            ("Góc máy & Camera:", cam),
            ("Ánh sáng:", light),
        ]
        yy = 6.20 * inch
        for k, v in specs:
            c.setFont("VNB", 8.6)
            c.setFillColor(C_EMERALD)
            c.drawString(6.88 * inch, yy, k)
            yy = draw_wrapped(c, v, 6.88 * inch, yy - 11.5, 5.82 * inch, font_name="VN", font_size=8.4, color=C_WHITE, leading=11.0, max_lines=2) - 5

        # Right column bottom: AI Image Prompt + Video Prompt + Negative Prompt
        draw_rounded_box(c, 6.72 * inch, 0.45 * inch, 6.16 * inch, 2.96 * inch, fill=C_CARD, stroke=C_ROYAL, r=7)
        c.setFont("VNB", 9.5)
        c.setFillColor(C_CYAN)
        c.drawString(6.88 * inch, 3.18 * inch, "PROMPT TẠO ẢNH / VIDEO & NEGATIVE PROMPT (16:9)")
        yy2 = draw_wrapped(c, f"[IMAGE PROMPT] {p_img}", 6.88 * inch, 2.95 * inch, 5.84 * inch, font_name="MONO", font_size=7.4, color=C_WHITE, leading=9.8, max_lines=5)
        yy2 = draw_wrapped(c, f"[VIDEO PROMPT] {p_vid}", 6.88 * inch, yy2 - 4, 5.84 * inch, font_name="MONO", font_size=7.4, color=C_EMERALD, leading=9.8, max_lines=4)
        draw_wrapped(c, f"[NEGATIVE] {p_neg}", 6.88 * inch, yy2 - 4, 5.84 * inch, font_name="MONO", font_size=7.2, color=C_SLATE, leading=9.4, max_lines=3)

        c.showPage()

    c.save()
    print(f"STORYBOARD_PDF_GENERATED_OK -> {out_path}")


if __name__ == "__main__":
    build_storyboard()
