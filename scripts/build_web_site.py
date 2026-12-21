# -*- coding: utf-8 -*-
"""
Build a standalone static web presentation & download portal in web_publish/
ready for 1-click public deployment on Netlify.
"""
import json
import shutil
from pathlib import Path

BASE = Path(r"C:\Users\dlhch\.gemini\antigravity\scratch\CNN_CINEMATIC_PROJECT")
WEB = BASE / "web_publish"
if WEB.exists():
    shutil.rmtree(WEB)
WEB.mkdir(parents=True)

# Copy assets & downloadable deliverables
shutil.copytree(BASE / "assets", WEB / "assets")
DL_DIR = WEB / "downloads"
DL_DIR.mkdir()
download_files = [
    ("03_PowerPoint_13_Scenes.pptx", "PowerPoint 13 Slide (Chỉnh sửa được)", "PPTX"),
    ("02_Bao_cao_Cinematic.docx", "Báo cáo Khoa học chuẩn A4", "DOCX"),
    ("05_Storyboard.pdf", "Storyboard Điện ảnh 15 trang", "PDF"),
    ("06_Loi_thuyet_trinh.docx", "Lời thuyết trình chi tiết 13 Slide", "DOCX"),
    ("07_Cau_hoi_bao_ve.docx", "15 Câu hỏi phản biện bảo vệ (GS. K)", "DOCX"),
    ("08_Phu_de_vi.srt", "Phụ đề tiếng Việt chuẩn SRT (13:30)", "SRT"),
    ("01_Custom_CNN.ipynb", "Notebook gốc TensorFlow / Keras", "IPYNB"),
    ("04_Kich_ban_phim.md", "Kịch bản phim hoạt hình 13 cảnh", "MD"),
    ("CHANGELOG.md", "Nhật ký kiểm toán kỹ thuật", "MD"),
]
for fname, _, _ in download_files:
    src = BASE / fname
    if src.exists():
        shutil.copy2(src, DL_DIR / fname)

SLIDES = [
    {
        "num": 1, "title": "KHỞI ĐẦU HÀNH TRÌNH", "en": "CNN – Teaching Machines to See",
        "accent": "#FBBF24", "scene": "assets/scenes/scene_01.png", "extra": None,
        "badge": "PHƯƠNG ÁN 6 • ĐẠI HỌC THĂNG LONG • HỌC SÂU",
        "bullets": [
            "Đề tài: Xây dựng và Đánh giá Mạng Nơ-ron Tích chập (CNN) cho Bài toán Phân loại Cảnh vật Tự nhiên trên Bộ dữ liệu Intel Image Classification.",
            "Thông điệp: Từ những điểm ảnh vô tri, một mạng nơ-ron có thể học cách nhận biết thế giới.",
            "Kiến trúc: Custom CNN 4 khối tự thiết kế hoàn toàn từ đầu (Trained From Scratch) — 1,242,470 tham số.",
        ],
        "dialogue": "MINH: Con người có thể nhận ra cảnh vật chỉ trong vài giây. Liệu máy tính có thể học được khả năng đó không?\nNEO: Chúng ta sẽ tự xây dựng một mạng CNN để tìm câu trả lời.",
        "note": "Poster mở đầu phim • Thời lượng cảnh: 55 giây"
    },
    {
        "num": 2, "title": "NHIỆM VỤ ĐƯỢC GIAO", "en": "Bối cảnh Computer Vision & Mục tiêu nghiên cứu",
        "accent": "#22D3EE", "scene": "assets/scenes/scene_02.png", "extra": None,
        "badge": "CẢNH 02 • ĐẶT BÀI TOÁN",
        "bullets": [
            "Bài toán: Phân loại 6 lớp cảnh vật tự nhiên & đô thị từ bộ Intel Image Classification.",
            "Lý do chọn CNN: Tự học đặc trưng không gian phân cấp (cạnh → kết cấu → hình khối → cảnh vật), vượt trội trích xuất thủ công.",
            "Yêu cầu cốt lõi: Tự thiết kế Custom CNN từ đầu bằng TensorFlow/Keras; KHÔNG dùng pretrained model (VGG/ResNet/MobileNet) làm lõi.",
            "Đối chứng khoa học: So sánh Hệ thống A (Baseline) vs Hệ thống B (Augmentation) trên cùng SEED = 42.",
        ],
        "dialogue": "GS. K: Em không chỉ cần phân loại được ảnh. Em phải tự thiết kế mạng và chứng minh hiệu quả bằng thực nghiệm.\nMINH: Em sẽ tự xây dựng kiến trúc Custom CNN từ đầu và thiết kế thí nghiệm đối chứng chặt chẽ ạ.",
        "note": "Nguồn: 01_Custom_CNN.ipynb • Thời lượng cảnh: 60 giây"
    },
    {
        "num": 3, "title": "THẾ GIỚI CỦA SÁU CẢNH VẬT", "en": "Intel Image Classification & Chống rò rỉ dữ liệu",
        "accent": "#34D399", "scene": "assets/scenes/scene_03.png", "extra": "assets/diagrams/diag_01_dataset_structure.png",
        "badge": "CẢNH 03 • BỘ DỮ LIỆU",
        "bullets": [
            "6 lớp theo đúng thứ tự nhãn trong code: 0: buildings, 1: forest, 2: glacier, 3: mountain, 4: sea, 5: street.",
            "Cấu trúc Kaggle gồm seg_train, seg_test và seg_pred (ảnh không nhãn). Notebook quét seg_train & seg_test.",
            "Chia phân tầng (Stratified) 80/20 từ seg_train (SEED = 42) và giữ seg_test hoàn toàn độc lập.",
            "Kiểm chứng bằng câu lệnh assert đảm bảo giao rỗng tuyệt đối giữa Train, Validation và Test.",
        ],
        "dialogue": "NEO: Hàm scan() đọc seg_train và seg_test, chia phân tầng 80/20 với SEED = 42.\nMINH: Câu lệnh assert đảm bảo không có rò rỉ dữ liệu. Số lượng chính xác và ảnh mẫu thật xuất ra ngay khi chạy notebook.",
        "note": "Không dùng ảnh hoạt hình thay ảnh dữ liệu thực tế • Thời lượng cảnh: 65 giây"
    },
    {
        "num": 4, "title": "NHÀ MÁY XỬ LÝ DỮ LIỆU", "en": "Pipeline tf.data.Dataset & Vị trí Rescaling",
        "accent": "#22D3EE", "scene": "assets/scenes/scene_04.png", "extra": "assets/diagrams/diag_02_preprocessing_pipeline.png",
        "badge": "CẢNH 04 • TIỀN XỬ LÝ",
        "bullets": [
            "Luồng xử lý: Dataset → decode_image (RGB 3 kênh) → Resize 150×150 → ensure_shape(150, 150, 3).",
            "Train/Validation 80/20, Batch size = 32, shuffle(SEED=42) cho Train và prefetch(AUTOTUNE).",
            "Điểm tinh tế: Lớp Augmentation và Rescaling(1/255) đặt NGAY BÊN TRONG mô hình Keras.",
            "Giúp đồng bộ chuẩn hóa [0, 255] → [0, 1] khi lưu file .keras và dự đoán ảnh mới.",
        ],
        "dialogue": "NEO: Lớp Rescaling(1/255) và khối Augmentation nằm ngay bên trong mô hình Keras!\nMINH: Nhờ vậy khi dự đoán ảnh mới ở bước Demo, chuẩn hóa pixel luôn tự động và đồng bộ.",
        "note": "Khớp hàm decode(), dataset() & build() trong 01_Custom_CNN.ipynb • Thời lượng cảnh: 65 giây"
    },
    {
        "num": 5, "title": "PHÒNG THÍ NGHIỆM BIẾN ĐỔI", "en": "Data Augmentation hạn chế Overfitting",
        "accent": "#FBBF24", "scene": "assets/scenes/scene_05.png", "extra": "assets/diagrams/diag_03_augmentation_ops.png",
        "badge": "CẢNH 05 • DATA AUGMENTATION",
        "bullets": [
            "RandomFlip('horizontal', seed=42): Lật ngang trái-phải (không lật dọc để bảo toàn bầu trời/mặt đất).",
            "RandomRotation(0.08, seed=43): Xoay ngẫu nhiên khoảng ±28.8° mô phỏng góc nghiêng máy ảnh.",
            "RandomZoom(0.10, seed=44): Thu phóng ±10% giúp CNN học đặc trưng đa tỷ lệ.",
            "Chỉ kích hoạt khi training=True; tự động TẮT ở pha Validation, Test và suy luận.",
        ],
        "dialogue": "NEO: Ba phép biến đổi an toàn cho cảnh vật: lật ngang, xoay 0.08 và zoom 0.10.\nMINH: Không lật dọc vì bầu trời không thể ở dưới đất — và chỉ bật khi huấn luyện!",
        "note": "Hạn chế Overfitting trên dữ liệu hữu hạn • Thời lượng cảnh: 60 giây"
    },
    {
        "num": 6, "title": "BƯỚC VÀO BÊN TRONG CNN", "en": "Toán học: Conv2D 3×3, ReLU & MaxPooling 2×2",
        "accent": "#22D3EE", "scene": "assets/scenes/scene_06.png", "extra": "assets/diagrams/diag_04_cnn_math_internals.png",
        "badge": "CẢNH 06 • NGUYÊN LÝ TOÁN HỌC",
        "bullets": [
            "Conv2D(3×3, padding='same'): Trượt kernel 3×3 trích đặc trưng cục bộ, giữ nguyên H×W.",
            "ReLU(z) = max(0, z): Tạo tính phi tuyến, loại bỏ giá trị âm và hạn chế triệt tiêu gradient.",
            "MaxPooling2D(2×2): Nén một nửa chiều không gian theo floor(H/2) → 150 → 75 → 37 → 18 → 9.",
            "Học đặc trưng phân cấp: Cạnh & màu sắc → Kết cấu → Hình khối → Ngữ cảnh toàn cục.",
        ],
        "dialogue": "NEO: ReLU giữ tín hiệu dương, MaxPooling 2×2 giảm một nửa kích thước theo floor(H/2).\nMINH: Các khối đầu học cạnh và màu sắc, các khối sâu ghép thành tán rừng, tòa nhà hay đỉnh núi.",
        "note": "Sơ đồ toán học chuẩn xác 100% • Thời lượng cảnh: 70 giây"
    },
    {
        "num": 7, "title": "XÂY DỰNG BỘ NÃO NHÂN TẠO", "en": "CUSTOM CNN – TRAINED FROM SCRATCH (Cao trào kỹ thuật)",
        "accent": "#FBBF24", "scene": "assets/scenes/scene_07.png", "extra": "assets/diagrams/diag_05_custom_cnn_architecture.png",
        "badge": "CẢNH 07 • CAO TRÀO KỸ THUẬT",
        "bullets": [
            "4 khối Conv Block (filters 32 → 64 → 128 → 256; Dropout 0.10 → 0.15 → 0.20 → 0.25).",
            "Mỗi khối: (Conv2D 3×3 same, use_bias=False → BatchNorm → ReLU) × 2 → MaxPool(2) → Dropout(d).",
            "Kích thước tensor chính xác: 150×150×3 → 75×75×32 → 37×37×64 → 18×18×128 → 9×9×256 → GAP(256) → Dense(256) → Dropout(0.4) → Softmax(6).",
            "Tổng tham số xác minh từ code: 1,242,470 (1,240,550 trainable | 1,920 non-trainable). Không dùng Pretrained Model.",
        ],
        "dialogue": "MINH: Bốn khối Custom CNN huấn luyện từ đầu với đúng 1,242,470 tham số — không dùng VGG, ResNet hay MobileNet!\nNEO: Không gian nén 150 → 75 → 37 → 18 → 9 rồi GAP gom gọn về 256 trước lớp Softmax 6 lớp!",
        "note": "Khớp 100% build(use_aug) trong 01_Custom_CNN.ipynb • Thời lượng cảnh: 80 giây"
    },
    {
        "num": 8, "title": "BÍ MẬT CỦA TỪNG KHỐI", "en": "Phân tích tham số & GAP vs Flatten (Giảm 80.7×)",
        "accent": "#34D399", "scene": "assets/scenes/scene_08.png", "extra": "assets/charts/chart_01_params_and_gap_comparison.png",
        "badge": "CẢNH 08 • GIẢI PHẪU KIẾN TRÚC",
        "bullets": [
            "use_bias=False ở Conv2D: Tránh dư thừa vì BatchNormalization ngay sau đã có tham số dịch chuyển β.",
            "2×Conv 3×3 liên tiếp: Vùng cảm nhận tương đương 5×5 nhưng ít tham số hơn 28% và thêm lớp phi tuyến.",
            "GAP vs Flatten: Thay Flatten (5,308,672 tham số ở Dense 256) bằng GAP (65,792 tham số) — giảm 80.7 lần!",
            "Chuẩn mực khoa học: Đây là lựa chọn thiết kế dựa trên lớp Keras chuẩn; hiệu quả thực sự cần kiểm chứng bằng thực nghiệm.",
        ],
        "dialogue": "NEO: Thay Flatten bằng Global Average Pooling giúp giảm 80.7 lần tham số ở lớp Dense 256!\nMINH: Và ta phân biệt rạch ròi giữa lý do thiết kế và kết luận thực nghiệm.",
        "note": "Biểu đồ định lượng tính toán trực tiếp từ kiến trúc • Thời lượng cảnh: 65 giây"
    },
    {
        "num": 9, "title": "TỪ Ý TƯỞNG ĐẾN CODE", "en": "Mã nguồn thực tế TensorFlow / Keras Functional API",
        "accent": "#2563EB", "scene": "assets/scenes/scene_09.png", "extra": "assets/charts/chart_02_tensor_spatial_reduction.png",
        "badge": "CẢNH 09 • MÃ NGUỒN THỰC TẾ",
        "bullets": [
            "Trích nguyên văn hàm conv_block(x, f, d) và build(use_aug) từ 01_Custom_CNN.ipynb.",
            "Chỉ dùng một tham số use_aug để sinh hai phiên bản đối chứng có xương sống đồng nhất 100%.",
            "Kiểm chứng cấu trúc trực tiếp bằng build(True).summary() — sinh viên tự viết từ đầu, không dùng code giả.",
        ],
        "dialogue": "MINH: Chỉ một cờ use_aug trong hàm build() tạo ra cả Hệ thống A và Hệ thống B có kiến trúc giống hệt nhau.\nNEO: Gọn gàng dưới 20 dòng Keras Functional API, sạch sẽ và dễ tái lập!",
        "note": "Trích trực tiếp cell 4 của 01_Custom_CNN.ipynb • Thời lượng cảnh: 60 giây"
    },
    {
        "num": 10, "title": "QUÁ TRÌNH HUẤN LUYỆN", "en": "Adam(0.001), Crossentropy & 3 Callback giám sát val_loss",
        "accent": "#22D3EE", "scene": "assets/scenes/scene_10.png", "extra": "assets/diagrams/diag_07_training_loop.png",
        "badge": "CẢNH 10 • HUẤN LUYỆN",
        "bullets": [
            "Optimizer: Adam(lr=0.001) | Loss: Sparse Categorical Crossentropy (nhãn nguyên 0..5).",
            "Batch size = 32 | Tối đa 30 epochs | Cố định SEED = 42.",
            "ModelCheckpoint(val_loss, best) + ReduceLROnPlateau(patience=3, factor=0.5, min_lr=1e-6) + EarlyStopping(patience=6, restore_best).",
            "Mọi quyết định chọn trọng số đều dựa trên tập Validation — không nhìn vào tập Test.",
        ],
        "dialogue": "NEO: Ba vệ sĩ bảo vệ quá trình học theo val_loss: ModelCheckpoint, ReduceLROnPlateau và EarlyStopping!\nMINH: Tập Test tuyệt đối không tham gia vào giai đoạn huấn luyện hay chọn checkpoint.",
        "note": "Forward Propagation (Cyan) & Backpropagation (Amber) • Thời lượng cảnh: 60 giây"
    },
    {
        "num": 11, "title": "CUỘC THỬ NGHIỆM ĐỐI CHỨNG", "en": "Hệ thống A (Baseline) vs Hệ thống B (Augmentation)",
        "accent": "#FBBF24", "scene": "assets/scenes/scene_11.png", "extra": "assets/charts/chart_03_ablation_status_board.png",
        "badge": "CẢNH 11 • ĐỐI CHỨNG TRUNG THỰC",
        "bullets": [
            "Hệ thống A (use_aug=False) vs Hệ thống B (use_aug=True) giữ tương đương SEED=42, dữ liệu 80/20 và siêu tham số.",
            "TRẠNG THÁI HIỆN TẠI: CHƯA CÓ KẾT QUẢ THỰC NGHIỆM (01_Custom_CNN.ipynb chưa chạy huấn luyện trên GPU).",
            "Tuyệt đối không vẽ đường cong Accuracy/Loss giả hay tuyên bố Hệ thống B tốt hơn trước khi có số liệu thật.",
            "Lưu ý kỹ thuật Keras 3: Kiểm tra tương thích model.set_weights(initial) (chi tiết tại CHANGELOG.md).",
        ],
        "dialogue": "MINH: Vì notebook chưa chạy thực tế nên ta hiển thị trung thực CHƯA CÓ KẾT QUẢ THỰC NGHIỆM — không bịa số liệu.\nNEO: Sau khi chạy Colab GPU, đường cong thật từ history.csv sẽ nạp thẳng vào khung đối chứng này!",
        "note": "Trung thực khoa học 100% • Thời lượng cảnh: 60 giây"
    },
    {
        "num": 12, "title": "THỬ THÁCH CUỐI CÙNG", "en": "Đánh giá seg_test độc lập & Phản biện từ GS. K",
        "accent": "#F87171", "scene": "assets/scenes/scene_12.png", "extra": "assets/charts/chart_04_evaluation_protocol_board.png",
        "badge": "CẢNH 12 • ĐÁNH GIÁ & PHẢN BIỆN",
        "bullets": [
            "Bộ chỉ số đánh giá trên seg_test: Test Accuracy, Macro Precision, Macro Recall, Macro F1-score, Confusion Matrix 6×6 & 6 ảnh dự đoán sai.",
            "Trạng thái hiện tại: CHƯA CÓ KẾT QUẢ THỰC NGHIỆM (chờ xuất comparison.csv & *_matrix.png).",
            "Giả thuyết cặp lớp dễ nhầm (cần kiểm chứng bằng *_errors.png thật): glacier ↔ mountain, buildings ↔ street, sea ↔ glacier.",
            "Phản biện GS. K: Một seed (SEED=42) chưa đủ khẳng định ưu thế tổng quát; mô hình cuối phải chọn theo val_loss.",
        ],
        "dialogue": "GS. K: Làm sao em chắc chắn mô hình tổng quát hóa tốt chứ không chỉ phụ thuộc một seed cố định?\nMINH: Em sẽ phân tích đồng thời Macro F1, Ma trận nhầm lẫn, 6 mẫu lỗi thật và đề xuất kiểm thử đa seed ở bước mở rộng.",
        "note": "Đánh giá khách quan trên tập seg_test • Thời lượng cảnh: 60 giây"
    },
    {
        "num": 13, "title": "HÀNH TRÌNH TIẾP TỤC", "en": "Tổng kết, Hạn chế & Hướng phát triển",
        "accent": "#FBBF24", "scene": "assets/scenes/scene_13.png", "extra": None,
        "badge": "CẢNH 13 • THANK YOU FOR WATCHING",
        "bullets": [
            "Hoàn thiện quy trình khép kín: Dữ liệu sạch chống rò rỉ → Custom CNN 4 khối từ đầu (1.24M tham số) → Huấn luyện đối chứng → Khung đánh giá minh bạch.",
            "Hướng phát triển: Chạy đa seed (3–5 seeds) đánh giá mean ± std, bổ sung Grad-CAM diễn giải vùng chú ý, và đối chiếu mở rộng với Transfer Learning.",
            "THANK YOU FOR WATCHING — ĐẠI HỌC THĂNG LONG – DEEP LEARNING PROJECT.",
        ],
        "dialogue": "MINH: Điều quan trọng không chỉ là máy tính nhận ra một bức ảnh, mà còn là hiểu cách chúng ta đã dạy nó học.",
        "note": "Kết thúc bộ phim • Tổng thời lượng: 13 phút 30 giây"
    },
]

# ---------------------------------------------------------------------------
# STORY MODULE — nhân vật & bảng màu theo từng chương.
# Thêm chương mới: thêm 1 phần tử vào SLIDES và 1 key vào CHAPTER_CAST.
# Thêm nhân vật mới: thêm 1 mục vào CHARACTERS (ảnh đặt trong assets/chapters/).
# theme: accent (màu nhấn chính), accent2 (màu nhấn phụ), bg1/bg2 (nền gradient).
# ---------------------------------------------------------------------------
CHARACTERS = {
    "cat":      {"name": "Mèo Tinh Vân",      "role": "Người dẫn chuyện mở màn",         "image": "assets/chapters/ch01_cat.jpg",
                 "theme": {"accent": "#FBBF24", "accent2": "#A855F7", "bg1": "#2A1650", "bg2": "#0B0820"}},
    "fox":      {"name": "Cáo Lửa Sao",       "role": "Người giao nhiệm vụ",             "image": "assets/chapters/ch02_fox.png",
                 "theme": {"accent": "#FB923C", "accent2": "#EF4444", "bg1": "#4A1A12", "bg2": "#12070A"}},
    "rabbit":   {"name": "Thỏ Ngọc Lục Bảo",  "role": "Người giữ kho dữ liệu",           "image": "assets/chapters/ch03_rabbit.png",
                 "theme": {"accent": "#34D399", "accent2": "#A7F3D0", "bg1": "#0F3B33", "bg2": "#04120F"}},
    "wolf":     {"name": "Sói Băng Hà",       "role": "Kỹ sư nhà máy dữ liệu",           "image": "assets/chapters/ch04_wolf.png",
                 "theme": {"accent": "#22D3EE", "accent2": "#3B82F6", "bg1": "#0C2F4F", "bg2": "#030B18"}},
    "owl":      {"name": "Cú Mèo Hoàng Kim",  "role": "Nhà giả kim biến đổi",            "image": "assets/chapters/ch05_owl.png",
                 "theme": {"accent": "#FACC15", "accent2": "#F59E0B", "bg1": "#3D300A", "bg2": "#100C03"}},
    "deer":     {"name": "Hươu Ánh Sao",      "role": "Người dẫn đường vào CNN",         "image": "assets/chapters/ch06_deer.png",
                 "theme": {"accent": "#2DD4BF", "accent2": "#67E8F9", "bg1": "#0B3A3D", "bg2": "#031214"}},
    "dragon":   {"name": "Rồng Tím Tinh Hà",  "role": "Kiến trúc sư bộ não",             "image": "assets/chapters/ch07_dragon.png",
                 "theme": {"accent": "#E879F9", "accent2": "#8B5CF6", "bg1": "#3B1050", "bg2": "#0E0418"}},
    "panda":    {"name": "Gấu Trúc Đỏ Lục",   "role": "Nhà giải phẫu kiến trúc",         "image": "assets/chapters/ch08_panda.png",
                 "theme": {"accent": "#A3E635", "accent2": "#22C55E", "bg1": "#25380C", "bg2": "#080F03"}},
    "squirrel": {"name": "Sóc Thiên Thanh",   "role": "Lập trình viên nhanh nhẹn",       "image": "assets/chapters/ch09_squirrel.png",
                 "theme": {"accent": "#38BDF8", "accent2": "#818CF8", "bg1": "#0C2D4D", "bg2": "#030A16"}},
    "snowleopard": {"name": "Báo Tuyết Chàm", "role": "Huấn luyện viên kiên nhẫn",       "image": "assets/chapters/ch10_snowleopard.png",
                 "theme": {"accent": "#818CF8", "accent2": "#C4B5FD", "bg1": "#1E1B4B", "bg2": "#07061A"}},
    "lion":     {"name": "Sư Tử Hổ Phách",    "role": "Trọng tài đối chứng",             "image": "assets/chapters/ch11_lion.png",
                 "theme": {"accent": "#F59E0B", "accent2": "#FDE68A", "bg1": "#3F2506", "bg2": "#120A02"}},
    "eagle":    {"name": "Đại Bàng Hồng Ngọc", "role": "Giám khảo thử thách",            "image": "assets/chapters/ch12_eagle.png",
                 "theme": {"accent": "#F87171", "accent2": "#FB7185", "bg1": "#45121A", "bg2": "#140407"}},
    "phoenix":  {"name": "Phượng Hoàng Bình Minh", "role": "Biểu tượng hành trình mới",  "image": "assets/chapters/ch13_phoenix.png",
                 "theme": {"accent": "#F472B6", "accent2": "#FBBF24", "bg1": "#4A1238", "bg2": "#140410"}},
}
CHAPTER_CAST = ["cat", "fox", "rabbit", "wolf", "owl", "deer", "dragon",
                "panda", "squirrel", "snowleopard", "lion", "eagle", "phoenix"]
assert len(CHAPTER_CAST) == len(SLIDES) and len(set(CHAPTER_CAST)) == len(CHAPTER_CAST), "Mỗi chương cần 1 nhân vật riêng"

CHAPTERS = [
    {
        "chapter": s["num"],
        "title": s["title"],
        "character": {"id": key, "name": CHARACTERS[key]["name"], "role": CHARACTERS[key]["role"]},
        "image": CHARACTERS[key]["image"],
        "theme": CHARACTERS[key]["theme"],
        "content": s,
    }
    for s, key in zip(SLIDES, CHAPTER_CAST)
]

HTML = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<meta name="theme-color" content="#2A1650" />
<title>CNN – Hành trình Dạy Máy Tính Biết Nhìn | Đại học Thăng Long</title>
<meta name="description" content="Phim hoạt hình thuyết trình 13 cảnh: Custom CNN 4 khối (1,242,470 tham số) phân loại Intel Image Classification." />
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet">
<style>
  :root {{
    --royal: #2563EB;
    --blue5: #3B82F6;
    --cyan: #22D3EE;
    --cyan3: #67E8F9;
    --blue2: #BFDBFE;
    --blue3: #93C5FD;
    --emerald: #34D399;
    --amber: #FBBF24;
    --white: #F1F5F9;
    --slate3: #CBD5E1;
    --slate4: #94A3B8;
    /* Theme động theo nhân vật chương (JS cập nhật) */
    --accent: #FBBF24;
    --accent2: #A855F7;
    --bg1: #2A1650;
    --bg2: #0B0820;
    transition: --accent .7s ease, --accent2 .7s ease, --bg1 .9s ease, --bg2 .9s ease;
  }}
  @property --accent {{ syntax: '<color>'; inherits: true; initial-value: #FBBF24; }}
  @property --accent2 {{ syntax: '<color>'; inherits: true; initial-value: #A855F7; }}
  @property --bg1 {{ syntax: '<color>'; inherits: true; initial-value: #2A1650; }}
  @property --bg2 {{ syntax: '<color>'; inherits: true; initial-value: #0B0820; }}
  body::before {{
    content: ""; position: fixed; inset: 0; z-index: -1; pointer-events: none;
    background:
      radial-gradient(ellipse at 18% 12%, color-mix(in srgb, var(--bg1) 90%, var(--accent2)) 0%, transparent 55%),
      radial-gradient(ellipse at 85% 85%, color-mix(in srgb, var(--accent) 18%, transparent) 0%, transparent 50%),
      radial-gradient(ellipse at 50% 50%, var(--bg1) 0%, var(--bg2) 75%);
  }}
  body::after {{
    content: ""; position: fixed; inset: 0; z-index: -1; pointer-events: none; opacity: .55;
    background-image:
      radial-gradient(1px 1px at 12% 22%, #fff, transparent), radial-gradient(1px 1px at 72% 14%, #fff, transparent),
      radial-gradient(1.5px 1.5px at 38% 68%, #fff, transparent), radial-gradient(1px 1px at 88% 52%, #fff, transparent),
      radial-gradient(1px 1px at 22% 88%, #fff, transparent), radial-gradient(1.5px 1.5px at 58% 36%, #fff, transparent),
      radial-gradient(1px 1px at 94% 92%, #fff, transparent), radial-gradient(1px 1px at 5% 55%, #fff, transparent);
    animation: twinkle 6s ease-in-out infinite alternate;
  }}
  @keyframes twinkle {{ from {{ opacity: .3; }} to {{ opacity: .7; }} }}

  /* Character hero */
  .hero-card {{ padding: 14px; display: flex; flex-direction: column; gap: 12px; }}
  .hero-frame {{
    position: relative; border-radius: 14px; overflow: hidden; aspect-ratio: 4 / 5; background: #030712;
    box-shadow: 0 0 0 1px color-mix(in srgb, var(--accent) 45%, transparent), 0 20px 60px -10px color-mix(in srgb, var(--accent) 45%, transparent);
    perspective: 900px; cursor: zoom-in;
  }}
  .hero-frame img {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: center 25%;
    transition: opacity .6s ease, transform .8s cubic-bezier(.2,.7,.2,1); animation: floaty 7s ease-in-out infinite; }}
  .hero-frame img.leaving {{ opacity: 0; transform: scale(1.08) rotateY(-8deg); }}
  .hero-frame::after {{ content: ""; position: absolute; inset: 0; pointer-events: none;
    background: linear-gradient(180deg, transparent 55%, rgba(2,6,23,.9) 100%), radial-gradient(circle at 50% 30%, transparent 40%, color-mix(in srgb, var(--accent2) 25%, transparent) 100%); }}
  @keyframes floaty {{ 0%,100% {{ translate: 0 0; }} 50% {{ translate: 0 -6px; }} }}
  .hero-info {{ position: absolute; left: 14px; right: 14px; bottom: 12px; z-index: 2; }}
  .hero-name {{ font-size: 18px; font-weight: 700; color: #fff; text-shadow: 0 0 18px var(--accent); }}
  .hero-role {{ font-size: 12px; color: var(--accent); font-weight: 600; }}
  .hero-chip {{ position: absolute; top: 12px; left: 12px; z-index: 2; }}
  .fade-swap {{ animation: swapIn .55s ease; }}
  @keyframes swapIn {{ from {{ opacity: 0; transform: translateY(6px); filter: blur(3px); }} to {{ opacity: 1; transform: none; filter: none; }} }}
  .chapter-ava {{ width: 34px; height: 34px; border-radius: 10px; object-fit: cover; flex-shrink: 0; border: 1px solid rgba(255,255,255,.15); background: #030712; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html {{ -webkit-text-size-adjust: 100%; }}
  body {{
    font-family: "Be Vietnam Pro", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
    background: var(--bg2);
    color: var(--white);
    min-height: 100vh;
    display: flex;
    flex-direction: column;
  }}
  a {{ color: inherit; text-decoration: none; }}
  button {{ font-family: inherit; }}
  .ico {{ width: 14px; height: 14px; flex-shrink: 0; }}
  .glass-card {{
    background: color-mix(in srgb, var(--bg1) 55%, rgba(8, 12, 30, 0.7));
    border: 1px solid color-mix(in srgb, var(--accent) 26%, transparent);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border-radius: 18px;
    box-shadow: 0 20px 50px rgba(2, 6, 23, 0.55);
  }}

  /* Header */
  header {{
    border-bottom: 1px solid rgba(96, 165, 250, 0.15);
    background: rgba(2, 6, 23, 0.6);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    position: sticky; top: 0; z-index: 30;
  }}
  .header-inner {{
    max-width: 1280px; margin: 0 auto; padding: 0 24px; min-height: 64px;
    display: flex; align-items: center; justify-content: space-between; gap: 12px;
  }}
  .brand {{ display: flex; align-items: center; gap: 12px; min-width: 0; }}
  .logo {{
    width: 36px; height: 36px; border-radius: 12px; flex-shrink: 0;
    background: linear-gradient(135deg, var(--accent2), var(--accent));
    color: #020617; display: flex; align-items: center; justify-content: center;
    box-shadow: 0 10px 20px -3px color-mix(in srgb, var(--accent) 40%, transparent);
  }}
  .logo svg {{ width: 20px; height: 20px; }}
  .brand-text {{ min-width: 0; }}
  .brand-title {{ font-size: 14px; font-weight: 700; letter-spacing: -0.01em; color: #fff; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
  .brand-sub {{ font-size: 11px; color: color-mix(in srgb, var(--accent) 80%, #fff); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
  nav.tabs {{ display: flex; align-items: center; gap: 8px; flex-shrink: 0; }}
  .tab-btn {{
    display: inline-flex; align-items: center; gap: 6px;
    padding: 8px 14px; border-radius: 12px; font-size: 12px; font-weight: 600; cursor: pointer;
    background: rgba(30, 41, 59, 0.9); color: var(--blue2);
    border: 1px solid rgba(96, 165, 250, 0.25); transition: all 0.18s ease;
  }}
  .tab-btn:hover {{ background: #334155; }}
  .tab-btn.active {{
    background: linear-gradient(135deg, var(--accent2), var(--accent)); color: #0B0820; border-color: transparent;
    box-shadow: 0 10px 20px -3px color-mix(in srgb, var(--accent) 35%, transparent);
  }}
  .tab-btn.active:hover {{ filter: brightness(1.08); }}

  /* Layout */
  main {{ flex: 1; max-width: 1280px; width: 100%; margin: 0 auto; padding: 32px 24px; }}
  .view {{ display: none; }}
  .view.active {{ display: block; animation: fade .25s ease; }}
  @keyframes fade {{ from {{ opacity: 0; transform: translateY(4px); }} to {{ opacity: 1; transform: none; }} }}
  .deck-grid {{ display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); gap: 24px; align-items: start; }}
  .deck-left {{ grid-column: span 8 / span 8; display: flex; flex-direction: column; gap: 20px; min-width: 0; }}
  .deck-aside {{ grid-column: span 4 / span 4; padding: 20px; display: flex; flex-direction: column; gap: 14px; min-width: 0;
    position: sticky; top: 88px; max-height: calc(100vh - 112px); }}

  /* Player card */
  .player-card {{ padding: 12px; overflow: hidden; }}
  .media-box {{
    position: relative; border-radius: 12px; overflow: hidden; aspect-ratio: 16 / 9;
    background: #030712; box-shadow: 0 25px 50px -12px rgba(0,0,0,0.6); cursor: zoom-in;
  }}
  .media-box img {{ width: 100%; height: 100%; object-fit: contain; display: block; transition: transform .25s ease, opacity .2s ease; }}
  .media-box:hover img {{ transform: scale(1.015); }}
  .media-caption {{
    position: absolute; bottom: 10px; right: 10px; display: inline-flex; align-items: center; gap: 5px;
    background: rgba(2, 6, 23, 0.78); color: var(--accent); font-size: 11px; font-weight: 500;
    padding: 4px 10px; border-radius: 9999px; border: 1px solid color-mix(in srgb, var(--accent) 35%, transparent);
  }}
  .player-bar {{ padding: 12px 8px 4px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px; }}
  .bar-left {{ display: flex; align-items: center; gap: 8px; font-size: 12px; min-width: 0; flex: 1 1 260px; }}
  .pill {{
    display: inline-flex; align-items: center; gap: 4px; padding: 4px 10px; border-radius: 9999px; flex-shrink: 0;
    background: color-mix(in srgb, var(--accent) 18%, transparent); border: 1px solid color-mix(in srgb, var(--accent) 40%, transparent); color: var(--accent); font-weight: 600;
    font-family: 'JetBrains Mono', monospace; font-size: 11px;
  }}
  #current-scene {{ color: var(--slate3); font-weight: 500; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
  .bar-right {{ display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
  .btn {{
    display: inline-flex; align-items: center; gap: 6px; padding: 6px 12px; border-radius: 8px;
    font-size: 12px; font-weight: 500; cursor: pointer; transition: all .18s ease;
    background: rgba(30, 41, 59, 0.8); color: #E2E8F0; border: 1px solid rgba(71, 85, 105, 0.5);
  }}
  .btn:hover {{ background: #334155; }}
  .btn-primary {{ background: linear-gradient(135deg, var(--accent2), var(--accent)); color: #0B0820; border-color: transparent; font-weight: 700; box-shadow: 0 10px 20px -3px color-mix(in srgb, var(--accent) 35%, transparent); }}
  .btn-primary:hover {{ background: linear-gradient(135deg, var(--accent2), var(--accent)); filter: brightness(1.1); }}

  /* Extra diagram */
  .extra-card {{ padding: 12px; }}
  .extra-card .media-box {{ aspect-ratio: auto; }}
  .extra-card .media-box img {{ height: auto; }}
  .card-label {{ font-size: 12px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; color: var(--accent); }}
  .extra-card .card-label {{ padding: 4px 6px 10px; display: flex; align-items: center; gap: 6px; }}

  /* Summary card */
  .summary-card {{ padding: 24px; display: flex; flex-direction: column; gap: 16px; }}
  .summary-card h1 {{ font-size: 24px; font-weight: 700; color: #fff; line-height: 1.35; margin-top: 6px; }}
  .summary-card .en {{ font-size: 14px; color: color-mix(in srgb, var(--accent2) 55%, #fff); margin-top: 2px; }}
  .bullets {{ list-style: none; display: flex; flex-direction: column; gap: 10px; }}
  .bullets li {{ font-size: 14px; color: var(--slate3); line-height: 1.65; padding-left: 18px; position: relative; }}
  .bullets li::before {{ content: ""; position: absolute; left: 2px; top: 9px; width: 7px; height: 7px; border-radius: 2px;
    background: linear-gradient(135deg, var(--accent2), var(--accent)); box-shadow: 0 0 8px var(--accent); }}
  .dialogue {{ border-radius: 12px; background: rgba(15, 23, 42, 0.65); border: 1px solid rgba(251, 191, 36, 0.25); padding: 14px 16px; }}
  .dialogue .lbl {{ font-size: 11px; font-weight: 600; text-transform: uppercase; letter-spacing: .05em; color: var(--amber); margin-bottom: 6px; display: flex; align-items: center; gap: 6px; }}
  .dialogue pre {{ font-family: inherit; white-space: pre-wrap; font-size: 13.5px; line-height: 1.6; color: #FEF3C7; }}
  .stat-grid {{ display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; }}
  .stat {{ border-radius: 12px; background: rgba(15, 23, 42, 0.65); border: 1px solid rgba(96, 165, 250, 0.15); padding: 12px; }}
  .stat .k {{ font-size: 11px; color: var(--slate4); }}
  .stat .v {{ font-size: 12px; font-weight: 600; color: color-mix(in srgb, var(--accent) 70%, #fff); margin-top: 2px; }}
  .card-foot {{ padding-top: 10px; border-top: 1px solid rgba(51, 65, 85, 0.6); display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px; font-size: 12px; color: var(--slate4); }}
  .card-foot .links {{ display: flex; gap: 12px; flex-wrap: wrap; }}
  .link {{ display: inline-flex; align-items: center; gap: 4px; font-weight: 600; color: var(--accent); cursor: pointer; background: none; border: 0; font-size: 12px; }}
  .link:hover {{ color: #A5F3FC; }}
  .link.blue {{ color: color-mix(in srgb, var(--accent2) 60%, #fff); }}

  /* Chapter list */
  .aside-head h2 {{ font-size: 14px; font-weight: 700; color: #fff; display: flex; align-items: center; gap: 8px; }}
  .aside-head h2 svg {{ color: var(--accent); width: 16px; height: 16px; }}
  .aside-head p {{ font-size: 11px; color: var(--slate4); margin-top: 2px; }}
  #scene-strip {{ display: flex; flex-direction: column; gap: 8px; overflow-y: auto; padding-right: 4px; min-height: 0; }}
  .chapter-btn {{
    width: 100%; text-align: left; border-radius: 12px; padding: 12px; display: flex; align-items: flex-start; gap: 12px; cursor: pointer;
    background: rgba(15, 23, 42, 0.55); border: 1px solid rgba(148, 163, 184, 0.16); color: inherit; transition: all 0.18s ease;
  }}
  .chapter-btn:hover {{ background: color-mix(in srgb, var(--accent2) 22%, rgba(15,23,42,.6)); border-color: color-mix(in srgb, var(--accent) 45%, transparent); transform: translateY(-1px); }}
  .chapter-btn.active {{
    background: linear-gradient(135deg, color-mix(in srgb, var(--accent2) 38%, transparent), color-mix(in srgb, var(--accent) 22%, transparent));
    border-color: var(--accent); box-shadow: 0 0 0 1px color-mix(in srgb, var(--accent) 35%, transparent), 0 8px 24px -8px var(--accent);
  }}
  .chapter-num {{ padding: 4px 8px; border-radius: 8px; background: color-mix(in srgb, var(--accent) 18%, transparent); color: var(--accent);
    font-family: 'JetBrains Mono', monospace; font-size: 11px; font-weight: 700; flex-shrink: 0; margin-top: 2px; }}
  .chapter-t {{ font-size: 12px; font-weight: 600; color: #fff; line-height: 1.35; }}
  .chapter-d {{ font-size: 11px; color: var(--slate4); margin-top: 2px; line-height: 1.35; }}

  /* Characters & downloads */
  .section-head {{ margin-bottom: 20px; }}
  .section-head h1 {{ font-size: 24px; font-weight: 700; color: #fff; margin-top: 6px; }}
  .section-head p {{ font-size: 14px; color: var(--slate3); margin-top: 6px; line-height: 1.6; }}
  .grid-3 {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 20px; }}
  .card {{ padding: 16px; display: flex; flex-direction: column; gap: 12px; transition: transform .18s ease, border-color .18s ease; }}
  .card:hover {{ transform: translateY(-2px); border-color: color-mix(in srgb, var(--accent) 55%, transparent); }}
  .card img {{ width: 100%; border-radius: 12px; background: #030712; cursor: zoom-in; display: block; }}
  .card h3 {{ font-size: 15px; font-weight: 700; }}
  .card p {{ font-size: 13.5px; color: var(--slate4); line-height: 1.6; }}
  .dl-item {{ padding: 16px; display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-direction: row; }}
  .dl-item .meta {{ min-width: 0; }}
  .dl-name {{ font-weight: 600; font-size: 14px; margin-top: 8px; color: #fff; }}
  .dl-file {{ font-size: 11.5px; color: var(--slate4); font-family: 'JetBrains Mono', monospace; margin-top: 2px; word-break: break-all; }}
  .honesty-banner {{
    background: rgba(251, 191, 36, 0.1); border: 1px solid rgba(251, 191, 36, 0.4); color: #FEF3C7;
    padding: 14px 16px; border-radius: 14px; font-size: 13px; margin-bottom: 20px; line-height: 1.6;
  }}
  code {{ font-family: 'JetBrains Mono', monospace; font-size: 12px; background: rgba(15,23,42,.7); padding: 1px 5px; border-radius: 5px; }}

  /* Lightbox */
  #lightbox {{ position: fixed; inset: 0; background: rgba(2, 6, 23, 0.94); display: none; align-items: center; justify-content: center; z-index: 200; padding: 24px; cursor: zoom-out; }}
  #lightbox.open {{ display: flex; }}
  #lightbox img {{ max-width: 96vw; max-height: 92vh; border-radius: 12px; border: 1px solid rgba(96,165,250,.4); box-shadow: 0 20px 60px rgba(0,0,0,0.7); }}

  ::-webkit-scrollbar {{ width: 6px; height: 6px; }}
  ::-webkit-scrollbar-thumb {{ background: rgba(148, 163, 184, 0.35); border-radius: 9999px; }}

  /* Responsive */
  @media (max-width: 1023px) {{
    main {{ padding: 24px 16px; }}
    .deck-left, .deck-aside {{ grid-column: span 12 / span 12; }}
    .deck-aside {{ position: static; max-height: none; }}
    #scene-strip {{ max-height: 420px; }}
    .hero-frame {{ aspect-ratio: 16 / 10; }}
  }}
  @media (max-width: 760px) {{
    .header-inner {{ padding: 10px 16px; flex-wrap: wrap; }}
    nav.tabs {{ width: 100%; overflow-x: auto; }}
    .tab-btn {{ flex: 1 0 auto; justify-content: center; }}
    .tab-btn .long {{ display: none; }}
    .summary-card {{ padding: 18px; }}
    .summary-card h1, .section-head h1 {{ font-size: 18px; }}
    .stat-grid {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
    .player-card, .extra-card {{ padding: 8px; }}
    .btn .lbl-txt {{ display: none; }}
    .grid-3 {{ grid-template-columns: 1fr; }}
    .deck-aside {{ padding: 16px; }}
  }}
</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute">
  <symbol id="i-scale" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/></symbol>
  <symbol id="i-film" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="20" rx="2.18"/><path d="M7 2v20M17 2v20M2 12h20M2 7h5M2 17h5M17 17h5M17 7h5"/></symbol>
  <symbol id="i-users" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/></symbol>
  <symbol id="i-download" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4M7 10l5 5 5-5M12 15V3"/></symbol>
  <symbol id="i-left" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m15 18-6-6 6-6"/></symbol>
  <symbol id="i-right" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m9 18 6-6-6-6"/></symbol>
  <symbol id="i-max" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 3H5a2 2 0 0 0-2 2v3M21 8V5a2 2 0 0 0-2-2h-3M3 16v3a2 2 0 0 0 2 2h3M16 21h3a2 2 0 0 0 2-2v-3"/></symbol>
  <symbol id="i-zoom" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3M11 8v6M8 11h6"/></symbol>
  <symbol id="i-list" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 12H3M16 6H3M12 18H3M16 12l5 3-5 3v-6z"/></symbol>
  <symbol id="i-chart" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 3v18h18M18 17V9M13 17V5M8 17v-3"/></symbol>
  <symbol id="i-mic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2M12 19v3"/></symbol>
  <symbol id="i-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 7h10v10M7 17 17 7"/></symbol>
</svg>

<header>
  <div class="header-inner">
    <a href="./" class="brand">
      <div class="logo"><svg><use href="#i-scale"/></svg></div>
      <div class="brand-text">
        <div class="brand-title">CNN – HÀNH TRÌNH DẠY MÁY TÍNH BIẾT NHÌN</div>
        <div class="brand-sub">Đại học Thăng Long · Học sâu · Custom CNN 1,242,470 tham số</div>
      </div>
    </a>
    <nav class="tabs">
      <button class="tab-btn active" onclick="switchTab('deck', this)"><svg class="ico"><use href="#i-film"/></svg><span>13 Cảnh</span><span class="long">&nbsp;trình chiếu</span></button>
      <button class="tab-btn" onclick="switchTab('chars', this)"><svg class="ico"><use href="#i-users"/></svg><span>Nhân vật</span></button>
      <button class="tab-btn" onclick="switchTab('downloads', this)"><svg class="ico"><use href="#i-download"/></svg><span>Tải về</span><span class="long">&nbsp;PPTX / Word / PDF</span></button>
    </nav>
  </div>
</header>

<main>
  <!-- VIEW 1: 13-SCENE INTERACTIVE DECK -->
  <section id="view-deck" class="view active">
    <div class="deck-grid">
      <div class="deck-left">
        <div class="glass-card player-card">
          <div class="media-box" onclick="openZoom(document.getElementById('scene-img').src)">
            <img id="scene-img" src="assets/scenes/scene_01.png" alt="Scene preview" />
            <span class="media-caption"><svg class="ico" style="width:12px;height:12px"><use href="#i-zoom"/></svg>Nhấn để phóng to 1080p</span>
          </div>
          <div class="player-bar">
            <div class="bar-left">
              <span class="pill" id="slide-counter"><svg class="ico" style="width:12px;height:12px"><use href="#i-film"/></svg>01 / 13</span>
              <span id="current-scene">Cảnh 01 · KHỞI ĐẦU HÀNH TRÌNH</span>
            </div>
            <div class="bar-right">
              <button class="btn" onclick="prevSlide()" aria-label="Trước"><svg class="ico"><use href="#i-left"/></svg><span class="lbl-txt">Trước</span></button>
              <button class="btn btn-primary" onclick="nextSlide()" aria-label="Tiếp theo"><span>Tiếp theo</span><svg class="ico"><use href="#i-right"/></svg></button>
              <button class="btn" onclick="toggleFullscreen()" aria-label="Toàn màn hình"><svg class="ico"><use href="#i-max"/></svg><span class="lbl-txt">Toàn màn hình</span></button>
            </div>
          </div>
        </div>

        <div class="glass-card summary-card">
          <div>
            <div class="card-label" id="scene-badge">CẢNH 01 / 13</div>
            <h1 id="scene-title">KHỞI ĐẦU HÀNH TRÌNH</h1>
            <div class="en" id="scene-en">CNN – Teaching Machines to See</div>
          </div>
          <ul class="bullets" id="scene-bullets"></ul>
          <div class="dialogue">
            <div class="lbl"><svg class="ico" style="width:12px;height:12px"><use href="#i-mic"/></svg>Lời thoại nhân vật (Speaker Notes)</div>
            <pre id="scene-dialogue"></pre>
          </div>
          <div class="stat-grid">
            <div class="stat"><div class="k">Kiến trúc</div><div class="v">Custom CNN 4 khối</div></div>
            <div class="stat"><div class="k">Tham số</div><div class="v">1,242,470</div></div>
            <div class="stat"><div class="k">Dữ liệu</div><div class="v">Intel Image · 6 lớp</div></div>
            <div class="stat"><div class="k">Huấn luyện</div><div class="v">From Scratch · SEED 42</div></div>
          </div>
          <div class="card-foot">
            <span id="scene-note"></span>
            <div class="links">
              <button class="link" onclick="switchTab('chars')">Hồ sơ nhân vật<svg class="ico" style="width:12px;height:12px"><use href="#i-arrow"/></svg></button>
              <button class="link blue" onclick="switchTab('downloads')">Tải tài liệu<svg class="ico" style="width:12px;height:12px"><use href="#i-arrow"/></svg></button>
            </div>
          </div>
        </div>

        <div class="glass-card extra-card" id="extra-box" style="display:none;">
          <div class="card-label"><svg class="ico"><use href="#i-chart"/></svg>Sơ đồ / Biểu đồ kỹ thuật</div>
          <div class="media-box" onclick="openZoom(document.getElementById('extra-img').src)">
            <img id="extra-img" src="" alt="Technical diagram" />
            <span class="media-caption"><svg class="ico" style="width:12px;height:12px"><use href="#i-zoom"/></svg>Nhấn phóng to</span>
          </div>
        </div>
      </div>

      <aside class="glass-card deck-aside">
        <div class="hero-frame" onclick="openZoom(document.getElementById('hero-img').src)">
          <img id="hero-img" src="" alt="Nhân vật chương" />
          <span class="pill hero-chip" id="hero-chip">CHƯƠNG 01</span>
          <div class="hero-info"><div class="hero-name" id="hero-name"></div><div class="hero-role" id="hero-role"></div></div>
        </div>
        <div class="aside-head">
          <h2><svg><use href="#i-list"/></svg><span>Mục lục 13 phân cảnh</span></h2>
          <p>Nhân vật & màu sắc đổi theo từng chương · Nhấn để chuyển · Phím ← / → để điều hướng</p>
        </div>
        <div id="scene-strip"></div>
      </aside>
    </div>
  </section>

  <!-- VIEW 2: CHARACTER REFERENCE SHEETS -->
  <section id="view-chars" class="view">
    <div class="section-head">
      <div class="card-label">Character reference sheets</div>
      <h1>Hồ sơ nhân vật phim hoạt hình</h1>
    </div>
    <div class="grid-3">
      <div class="glass-card card">
        <img src="assets/characters/char_01_minh_sheet.png" onclick="openZoom(this.src)" alt="MINH Sheet" />
        <h3 style="color:var(--cyan3);">01. MINH — Sinh viên AI (21 tuổi)</h3>
        <p>Nam sinh viên Việt Nam, tóc đen gọn, kính gọng đen, áo hoodie xanh navy bên ngoài áo thun trắng, quần xám đậm, sneaker trắng. Nhiệm vụ: tự xây dựng mạng Custom CNN từ đầu.</p>
      </div>
      <div class="glass-card card">
        <img src="assets/characters/char_02_neo_sheet.jpg" onclick="openZoom(this.src)" alt="NEO Sheet" />
        <h3 style="color:var(--cyan3);">02. NEO — Trợ lý AI đồng hành</h3>
        <p>Robot nhỏ bay lơ lửng, thân trắng kết hợp xanh navy, đôi mắt phát sáng cyan #22D3EE, thiết kế bo tròn, trình chiếu hologram giải thích dữ liệu, convolution, pooling và training.</p>
      </div>
      <div class="glass-card card">
        <img src="assets/characters/char_03_gsk_sheet.jpg" onclick="openZoom(this.src)" alt="GS. K Sheet" />
        <h3 style="color:var(--amber);">03. GS. K — Giảng viên hướng dẫn</h3>
        <p>Nam trung niên (~50 tuổi), tóc đen pha bạc, đeo kính, áo blazer xanh đậm, phong thái điềm tĩnh. Nhiệm vụ: đặt câu hỏi phản biện khoa học và kiểm chứng thực nghiệm.</p>
      </div>
    </div>
  </section>

  <!-- VIEW 3: DOWNLOAD ALL DELIVERABLES -->
  <section id="view-downloads" class="view">
    <div class="section-head">
      <div class="card-label">Deliverables</div>
      <h1>Tải PPTX / Word / PDF và tài liệu dự án</h1>
    </div>
    <div class="honesty-banner">
      ⚠️ <b>Lưu ý trung thực khoa học:</b> Tệp <code>01_Custom_CNN.ipynb</code> nguồn chưa được chạy huấn luyện trên GPU Colab (<code>execution_count = null</code>). Mọi bảng kết quả trên Slide 11–12 và Báo cáo Word đều ghi rõ trạng thái <b>CHƯA CÓ KẾT QUẢ THỰC NGHIỆM</b> và có thể chỉnh sửa trực tiếp ngay sau khi chạy thực tế.
    </div>
    <div class="grid-3">
      {"".join(
          f'''<div class="glass-card card dl-item">
            <div class="meta">
              <span class="pill">{ext}</span>
              <div class="dl-name">{label}</div>
              <div class="dl-file">{fname}</div>
            </div>
            <a class="btn btn-primary" href="downloads/{fname}" download><svg class="ico"><use href="#i-download"/></svg>Tải về</a>
          </div>'''
          for fname, label, ext in download_files
      )}
    </div>
  </section>
</main>

<div id="lightbox" onclick="this.classList.remove('open')">
  <img id="lightbox-img" src="" alt="Zoomed view" />
</div>

<script>
const CHAPTERS = {json.dumps(CHAPTERS, ensure_ascii=False)};
const SLIDES = CHAPTERS.map(c => c.content);
let cur = 0;
const pad = n => String(n).padStart(2, '0');

function renderSlide(idx) {{
  cur = (idx + SLIDES.length) % SLIDES.length;
  const ch = CHAPTERS[cur];
  const s = ch.content;
  applyChapter(ch);
  const badge = document.getElementById('scene-badge');
  badge.textContent = s.badge;
  document.getElementById('scene-title').textContent = s.title;
  document.getElementById('scene-en').textContent = s.en;
  document.getElementById('scene-img').src = s.scene;
  document.getElementById('current-scene').textContent = `Cảnh ${{pad(s.num)}} · ${{s.title}}`;

  const extraBox = document.getElementById('extra-box');
  if (s.extra) {{
    document.getElementById('extra-img').src = s.extra;
    extraBox.style.display = 'block';
  }} else {{
    extraBox.style.display = 'none';
  }}

  ['scene-title','scene-en','scene-bullets','scene-dialogue','scene-img'].forEach(id => {{ const el = document.getElementById(id); el.classList.remove('fade-swap'); void el.offsetWidth; el.classList.add('fade-swap'); }});
  document.getElementById('scene-bullets').innerHTML = s.bullets.map(b => `<li>${{b}}</li>`).join('');
  document.getElementById('scene-dialogue').textContent = s.dialogue;
  document.getElementById('scene-note').textContent = s.note;
  document.getElementById('slide-counter').lastChild.textContent = `${{pad(s.num)}} / ${{pad(SLIDES.length)}}`;

  document.querySelectorAll('.chapter-btn').forEach((el, i) => el.classList.toggle('active', i === cur));
  const act = document.querySelectorAll('.chapter-btn')[cur];
  const strip = document.getElementById('scene-strip');
  if (act && strip.scrollHeight > strip.clientHeight) {{
    strip.scrollTo({{ top: act.offsetTop - strip.offsetTop - 8, behavior: 'smooth' }});
  }}
}}

function applyChapter(ch) {{
  const root = document.documentElement.style;
  Object.entries(ch.theme).forEach(([k, v]) => root.setProperty('--' + k, v));
  document.querySelector('meta[name=theme-color]').content = ch.theme.bg1;
  const img = document.getElementById('hero-img');
  document.getElementById('hero-chip').textContent = `CHƯƠNG ${{pad(ch.chapter)}}`;
  document.getElementById('hero-name').textContent = ch.character.name;
  document.getElementById('hero-role').textContent = ch.character.role;
  if (img.getAttribute('src') === ch.image) return;
  img.classList.add('leaving');
  const pre = new Image();
  pre.onload = pre.onerror = () => setTimeout(() => {{
    img.src = ch.image; img.alt = ch.character.name; img.classList.remove('leaving');
  }}, img.getAttribute('src') ? 280 : 0);
  pre.src = ch.image;
}}

function nextSlide() {{ renderSlide(cur + 1); }}
function prevSlide() {{ renderSlide(cur - 1); }}

function switchTab(id, btn) {{
  document.querySelectorAll('.view').forEach(v => v.classList.remove('active'));
  document.getElementById('view-' + id).classList.add('active');
  const tabs = [...document.querySelectorAll('nav.tabs .tab-btn')];
  tabs.forEach(b => b.classList.remove('active'));
  (btn || tabs[['deck','chars','downloads'].indexOf(id)]).classList.add('active');
  window.scrollTo({{ top: 0, behavior: 'smooth' }});
}}

function openZoom(src) {{
  document.getElementById('lightbox-img').src = src;
  document.getElementById('lightbox').classList.add('open');
}}

function toggleFullscreen() {{
  if (!document.fullscreenElement) document.documentElement.requestFullscreen();
  else document.exitFullscreen();
}}

// Build chapter list
const strip = document.getElementById('scene-strip');
SLIDES.forEach((s, i) => {{
  const b = document.createElement('button');
  b.type = 'button';
  b.className = 'chapter-btn';
  const c = CHAPTERS[i];
  b.style.setProperty('--accent', c.theme.accent);
  b.innerHTML = `<img class="chapter-ava" src="${{c.image}}" alt="" loading="lazy" onerror="this.style.visibility='hidden'"><span class="chapter-num" style="display:none">${{pad(s.num)}}</span><div style="min-width:0"><div class="chapter-t"></div><div class="chapter-d"></div></div>`;
  b.querySelector('.chapter-t').textContent = `${{pad(s.num)}} · ${{s.title}}`;
  b.querySelector('.chapter-d').textContent = `${{c.character.name}} — ${{s.en}}`;
  b.onclick = () => renderSlide(i);
  strip.appendChild(b);
}});

document.addEventListener('keydown', (e) => {{
  const onDeck = document.getElementById('view-deck').classList.contains('active');
  if ((e.key === 'ArrowRight' || e.key === ' ') && onDeck) {{ e.preventDefault(); nextSlide(); }}
  else if (e.key === 'ArrowLeft' && onDeck) {{ e.preventDefault(); prevSlide(); }}
  else if (e.key === 'Escape') document.getElementById('lightbox').classList.remove('open');
}});

renderSlide(0);
</script>
</body>
</html>
"""

(WEB / "index.html").write_text(HTML, encoding="utf-8")
print(f"WEB_SITE_READY -> {WEB / 'index.html'}")
