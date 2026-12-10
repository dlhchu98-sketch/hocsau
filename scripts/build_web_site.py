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

HTML = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>CNN – Hành trình Dạy Máy Tính Biết Nhìn | Đại học Thăng Long</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<style>
  :root {{
    --deep: #081426;
    --mid: #14233B;
    --card: #0E1B30;
    --royal: #2563EB;
    --cyan: #22D3EE;
    --emerald: #34D399;
    --amber: #FBBF24;
    --white: #F8FAFC;
    --slate: #94A3B8;
    --border: #1E3A5F;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: 'Be Vietnam Pro', 'Segoe UI', system-ui, sans-serif;
    background: radial-gradient(circle at top right, #102544, var(--deep) 60%);
    color: var(--white);
    min-height: 100vh;
    display: flex;
    flex-direction: column;
  }}
  header {{
    background: rgba(8, 20, 38, 0.92);
    backdrop-filter: blur(12px);
    border-bottom: 1px solid var(--border);
    padding: 12px 24px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
    position: sticky;
    top: 0;
    z-index: 50;
    flex-wrap: wrap;
  }}
  .brand {{
    display: flex;
    align-items: center;
    gap: 12px;
  }}
  .brand-badge {{
    background: linear-gradient(135deg, var(--royal), var(--cyan));
    color: var(--deep);
    font-weight: 800;
    font-size: 12px;
    padding: 6px 10px;
    border-radius: 8px;
    letter-spacing: 0.5px;
  }}
  .brand h1 {{ font-size: 16px; font-weight: 800; line-height: 1.2; }}
  .brand p {{ font-size: 12px; color: var(--slate); }}
  nav.tabs {{
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
  }}
  nav.tabs button {{
    background: var(--mid);
    color: var(--slate);
    border: 1px solid var(--border);
    padding: 8px 14px;
    border-radius: 10px;
    font-family: inherit;
    font-size: 13px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.2s;
  }}
  nav.tabs button.active, nav.tabs button:hover {{
    color: var(--white);
    border-color: var(--cyan);
    background: #143254;
  }}
  main {{
    flex: 1;
    max-width: 1380px;
    width: 100%;
    margin: 0 auto;
    padding: 20px 20px 36px;
  }}
  .view {{ display: none; }}
  .view.active {{ display: block; }}

  /* Presentation Stage */
  .stage-card {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 18px;
    overflow: hidden;
    box-shadow: 0 24px 60px rgba(0,0,0,0.45);
  }}
  .stage-top {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 14px 22px;
    background: var(--mid);
    border-bottom: 1px solid var(--border);
    flex-wrap: wrap;
    gap: 10px;
  }}
  .scene-tag {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 12px;
    font-weight: 600;
    padding: 4px 10px;
    border-radius: 999px;
    background: rgba(34,211,238,0.12);
    border: 1px solid var(--cyan);
    color: var(--cyan);
  }}
  .stage-title-wrap h2 {{ font-size: 22px; font-weight: 800; margin-top: 4px; }}
  .stage-title-wrap p {{ font-size: 13px; color: var(--slate); }}
  .controls {{
    display: flex;
    align-items: center;
    gap: 8px;
  }}
  .btn {{
    background: var(--deep);
    color: var(--white);
    border: 1px solid var(--border);
    padding: 8px 14px;
    border-radius: 10px;
    font-family: inherit;
    font-size: 13px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.2s;
    text-decoration: none;
    display: inline-flex;
    align-items: center;
    gap: 6px;
  }}
  .btn:hover {{ border-color: var(--cyan); background: #12294A; }}
  .btn-primary {{
    background: linear-gradient(135deg, var(--royal), #0EA5E9);
    border-color: transparent;
  }}
  .btn-primary:hover {{ filter: brightness(1.1); }}

  .stage-body {{
    display: grid;
    grid-template-columns: 1.55fr 1fr;
    gap: 20px;
    padding: 20px;
    align-items: start;
  }}
  @media (max-width: 980px) {{
    .stage-body {{ grid-template-columns: 1fr; }}
  }}
  .visual-col {{
    display: flex;
    flex-direction: column;
    gap: 14px;
  }}
  .media-box {{
    position: relative;
    border-radius: 14px;
    overflow: hidden;
    border: 1px solid var(--border);
    background: var(--deep);
    cursor: zoom-in;
  }}
  .media-box img {{
    width: 100%;
    display: block;
    transition: transform 0.25s;
  }}
  .media-box:hover img {{ transform: scale(1.015); }}
  .media-caption {{
    position: absolute;
    bottom: 8px;
    right: 10px;
    background: rgba(8,20,38,0.82);
    color: var(--cyan);
    font-size: 11px;
    padding: 4px 9px;
    border-radius: 6px;
    border: 1px solid rgba(34,211,238,0.3);
  }}
  .info-col {{
    display: flex;
    flex-direction: column;
    gap: 14px;
  }}
  .panel {{
    background: var(--mid);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 16px 18px;
  }}
  .panel h3 {{
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    color: var(--cyan);
    margin-bottom: 10px;
  }}
  .panel ul {{
    list-style: none;
    display: flex;
    flex-direction: column;
    gap: 10px;
  }}
  .panel li {{
    font-size: 14px;
    line-height: 1.55;
    padding-left: 16px;
    position: relative;
    color: #E2E8F0;
  }}
  .panel li::before {{
    content: "▸";
    position: absolute;
    left: 0;
    color: var(--cyan);
    font-weight: 700;
  }}
  .dialogue-box {{
    background: linear-gradient(135deg, rgba(251,191,36,0.10), rgba(34,211,238,0.06));
    border: 1px solid rgba(251,191,36,0.45);
    border-radius: 14px;
    padding: 15px 18px;
  }}
  .dialogue-box h3 {{
    font-size: 12px;
    letter-spacing: 0.8px;
    color: var(--amber);
    margin-bottom: 8px;
    text-transform: uppercase;
  }}
  .dialogue-box pre {{
    font-family: inherit;
    white-space: pre-wrap;
    font-size: 13.5px;
    line-height: 1.6;
    color: #FEF3C7;
  }}
  .stage-footer {{
    padding: 12px 20px;
    background: rgba(8,20,38,0.75);
    border-top: 1px solid var(--border);
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-size: 12px;
    color: var(--slate);
    flex-wrap: wrap;
    gap: 8px;
  }}

  /* Scene selector strip */
  .scene-strip {{
    display: flex;
    gap: 8px;
    overflow-x: auto;
    padding: 16px 2px 4px;
  }}
  .scene-pill {{
    flex: 0 0 auto;
    background: var(--mid);
    border: 1px solid var(--border);
    color: var(--slate);
    padding: 8px 12px;
    border-radius: 10px;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.2s;
  }}
  .scene-pill.active {{
    background: linear-gradient(135deg, var(--royal), #0284C7);
    color: var(--white);
    border-color: var(--cyan);
  }}

  /* Characters & Downloads Grid */
  .grid-3 {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
    gap: 18px;
  }}
  .card {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 18px;
    display: flex;
    flex-direction: column;
    gap: 12px;
  }}
  .card img {{
    width: 100%;
    border-radius: 10px;
    border: 1px solid var(--border);
    cursor: zoom-in;
  }}
  .dl-item {{
    background: var(--mid);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 16px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
  }}
  .dl-badge {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 11px;
    font-weight: 700;
    padding: 4px 8px;
    border-radius: 6px;
    background: rgba(34,211,238,0.14);
    color: var(--cyan);
    border: 1px solid rgba(34,211,238,0.35);
  }}
  .honesty-banner {{
    background: rgba(251,191,36,0.12);
    border: 1px solid var(--amber);
    color: #FEF3C7;
    padding: 12px 16px;
    border-radius: 12px;
    font-size: 13px;
    margin-bottom: 18px;
    line-height: 1.5;
  }}

  /* Lightbox */
  #lightbox {{
    position: fixed;
    inset: 0;
    background: rgba(4, 10, 20, 0.94);
    display: none;
    align-items: center;
    justify-content: center;
    z-index: 200;
    padding: 24px;
    cursor: zoom-out;
  }}
  #lightbox.open {{ display: flex; }}
  #lightbox img {{
    max-width: 96vw;
    max-height: 92vh;
    border-radius: 12px;
    border: 1px solid var(--cyan);
    box-shadow: 0 20px 60px rgba(0,0,0,0.7);
  }}
</style>
</head>
<body>
<header>
  <div class="brand">
    <span class="brand-badge">CNN 3D FILM</span>
    <div>
      <h1>CNN – HÀNH TRÌNH DẠY MÁY TÍNH BIẾT NHÌN</h1>
      <p>Đại học Thăng Long • Học phần Học sâu • Custom CNN (1,242,470 tham số — Trained From Scratch)</p>
    </div>
  </div>
  <nav class="tabs">
    <button class="active" onclick="switchTab('deck', this)">🎬 Trình chiếu 13 Cảnh</button>
    <button onclick="switchTab('chars', this)">🤖 Hồ sơ Nhân vật</button>
    <button onclick="switchTab('downloads', this)">📥 Tải PPTX / Word / PDF</button>
  </nav>
</header>

<main>
  <!-- VIEW 1: 13-SCENE INTERACTIVE DECK -->
  <section id="view-deck" class="view active">
    <div class="stage-card">
      <div class="stage-top">
        <div class="stage-title-wrap">
          <span class="scene-tag" id="scene-badge">CẢNH 01 / 13</span>
          <h2 id="scene-title">KHỞI ĐẦU HÀNH TRÌNH</h2>
          <p id="scene-en">CNN – Teaching Machines to See</p>
        </div>
        <div class="controls">
          <button class="btn" onclick="prevSlide()">← Trước</button>
          <button class="btn btn-primary" onclick="nextSlide()">Tiếp theo →</button>
          <button class="btn" onclick="toggleFullscreen()">⛶ Toàn màn hình</button>
        </div>
      </div>

      <div class="stage-body">
        <div class="visual-col">
          <div class="media-box" onclick="openZoom(document.getElementById('scene-img').src)">
            <img id="scene-img" src="assets/scenes/scene_01.png" alt="Scene preview" />
            <span class="media-caption">🔍 Nhấn để phóng to 1080p</span>
          </div>
          <div class="media-box" id="extra-box" style="display:none;" onclick="openZoom(document.getElementById('extra-img').src)">
            <img id="extra-img" src="" alt="Technical diagram" />
            <span class="media-caption">📊 Sơ đồ / Biểu đồ kỹ thuật — Nhấn phóng to</span>
          </div>
        </div>
        <div class="info-col">
          <div class="panel">
            <h3>Nội dung học thuật trọng tâm</h3>
            <ul id="scene-bullets"></ul>
          </div>
          <div class="dialogue-box">
            <h3>🎙️ Lời thoại nhân vật (Speaker Notes)</h3>
            <pre id="scene-dialogue"></pre>
          </div>
          <div class="panel" style="padding:12px 16px;">
            <div style="font-size:12px;color:var(--slate);" id="scene-note"></div>
            <div style="margin-top:8px;font-size:12px;color:var(--emerald);">💡 Mẹo: Dùng phím mũi tên <b>← / →</b> trên bàn phím để chuyển slide mượt mà như PowerPoint.</div>
          </div>
        </div>
      </div>

      <div class="stage-footer">
        <span>Kiến trúc xác minh từ <b>01_Custom_CNN.ipynb</b> • Không dùng Pretrained Model • Không bịa số liệu thực nghiệm</span>
        <span id="slide-counter" style="color:var(--cyan);font-weight:700;">Slide 01 / 13</span>
      </div>
    </div>

    <div class="scene-strip" id="scene-strip"></div>
  </section>

  <!-- VIEW 2: CHARACTER REFERENCE SHEETS -->
  <section id="view-chars" class="view">
    <div class="grid-3">
      <div class="card">
        <img src="assets/characters/char_01_minh_sheet.png" onclick="openZoom(this.src)" alt="MINH Sheet" />
        <h3 style="color:var(--cyan);">01. MINH — Sinh viên AI (21 tuổi)</h3>
        <p style="font-size:13.5px;color:var(--slate);line-height:1.55;">Nam sinh viên Việt Nam, tóc đen gọn, kính gọng đen, áo hoodie xanh navy bên ngoài áo thun trắng, quần xám đậm, sneaker trắng. Nhiệm vụ: tự xây dựng mạng Custom CNN từ đầu.</p>
      </div>
      <div class="card">
        <img src="assets/characters/char_02_neo_sheet.jpg" onclick="openZoom(this.src)" alt="NEO Sheet" />
        <h3 style="color:var(--cyan);">02. NEO — Trợ lý AI đồng hành</h3>
        <p style="font-size:13.5px;color:var(--slate);line-height:1.55;">Robot nhỏ bay lơ lửng, thân trắng kết hợp xanh navy, đôi mắt phát sáng cyan #22D3EE, thiết kế bo tròn, trình chiếu hologram giải thích dữ liệu, convolution, pooling và training.</p>
      </div>
      <div class="card">
        <img src="assets/characters/char_03_gsk_sheet.jpg" onclick="openZoom(this.src)" alt="GS. K Sheet" />
        <h3 style="color:var(--amber);">03. GS. K — Giảng viên hướng dẫn</h3>
        <p style="font-size:13.5px;color:var(--slate);line-height:1.55;">Nam trung niên (~50 tuổi), tóc đen pha bạc, đeo kính, áo blazer xanh đậm, phong thái điềm tĩnh. Nhiệm vụ: đặt câu hỏi phản biện khoa học và kiểm chứng thực nghiệm.</p>
      </div>
    </div>
  </section>

  <!-- VIEW 3: DOWNLOAD ALL DELIVERABLES -->
  <section id="view-downloads" class="view">
    <div class="honesty-banner">
      ⚠️ <b>Lưu ý trung thực khoa học:</b> Tệp <code>01_Custom_CNN.ipynb</code> nguồn chưa được chạy huấn luyện trên GPU Colab (<code>execution_count = null</code>). Mọi bảng kết quả trên Slide 11–12 và Báo cáo Word đều ghi rõ trạng thái <b>CHƯA CÓ KẾT QUẢ THỰC NGHIỆM</b> và có thể chỉnh sửa trực tiếp ngay sau khi chạy thực tế.
    </div>
    <div class="grid-3">
      {"".join(
          f'''<div class="dl-item">
            <div>
              <span class="dl-badge">{ext}</span>
              <div style="font-weight:700;font-size:14.5px;margin-top:6px;">{label}</div>
              <div style="font-size:12px;color:var(--slate);font-family:'JetBrains Mono',monospace;margin-top:2px;">{fname}</div>
            </div>
            <a class="btn btn-primary" href="downloads/{fname}" download>⬇ Tải về</a>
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
const SLIDES = {json.dumps(SLIDES, ensure_ascii=False)};
let cur = 0;

function renderSlide(idx) {{
  cur = (idx + SLIDES.length) % SLIDES.length;
  const s = SLIDES[cur];
  document.getElementById('scene-badge').textContent = `CẢNH ${{String(s.num).padStart(2,'0')}} / 13  •  ${{s.badge}}`;
  document.getElementById('scene-badge').style.borderColor = s.accent;
  document.getElementById('scene-badge').style.color = s.accent;
  document.getElementById('scene-title').textContent = s.title;
  document.getElementById('scene-en').textContent = s.en;
  document.getElementById('scene-img').src = s.scene;

  const extraBox = document.getElementById('extra-box');
  if (s.extra) {{
    document.getElementById('extra-img').src = s.extra;
    extraBox.style.display = 'block';
  }} else {{
    extraBox.style.display = 'none';
  }}

  const ul = document.getElementById('scene-bullets');
  ul.innerHTML = s.bullets.map(b => `<li>${{b}}</li>`).join('');
  document.getElementById('scene-dialogue').textContent = s.dialogue;
  document.getElementById('scene-note').textContent = s.note;
  document.getElementById('slide-counter').textContent = `Slide ${{String(s.num).padStart(2,'0')}} / 13`;

  document.querySelectorAll('.scene-pill').forEach((el, i) => {{
    el.classList.toggle('active', i === cur);
  }});
}}

function nextSlide() {{ renderSlide(cur + 1); }}
function prevSlide() {{ renderSlide(cur - 1); }}

function switchTab(id, btn) {{
  document.querySelectorAll('.view').forEach(v => v.classList.remove('active'));
  document.getElementById('view-' + id).classList.add('active');
  document.querySelectorAll('nav.tabs button').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
}}

function openZoom(src) {{
  document.getElementById('lightbox-img').src = src;
  document.getElementById('lightbox').classList.add('open');
}}

function toggleFullscreen() {{
  if (!document.fullscreenElement) document.documentElement.requestFullscreen();
  else document.exitFullscreen();
}}

// Build strip
const strip = document.getElementById('scene-strip');
SLIDES.forEach((s, i) => {{
  const b = document.createElement('button');
  b.className = 'scene-pill';
  b.textContent = `${{String(s.num).padStart(2,'0')}}. ${{s.title}}`;
  b.onclick = () => renderSlide(i);
  strip.appendChild(b);
}});

document.addEventListener('keydown', (e) => {{
  if (e.key === 'ArrowRight' || e.key === ' ') {{
    if (document.getElementById('view-deck').classList.contains('active')) {{
      e.preventDefault(); nextSlide();
    }}
  }} else if (e.key === 'ArrowLeft') {{
    if (document.getElementById('view-deck').classList.contains('active')) {{
      e.preventDefault(); prevSlide();
    }}
  }} else if (e.key === 'Escape') {{
    document.getElementById('lightbox').classList.remove('open');
  }}
}});

renderSlide(0);
</script>
</body>
</html>
"""

(WEB / "index.html").write_text(HTML, encoding="utf-8")
print(f"WEB_SITE_READY -> {WEB / 'index.html'}")
