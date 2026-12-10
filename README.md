# CNN – HÀNH TRÌNH DẠY MÁY TÍNH BIẾT NHÌN
*(CNN – Teaching Machines to See)*

**Đề tài (Phương án 6):** Xây dựng và Đánh giá Mạng Nơ-ron Tích chập (CNN) cho Bài toán Phân loại Cảnh vật Tự nhiên trên Bộ dữ liệu Intel Image Classification  
**Đơn vị:** Đại học Thăng Long | **Học phần:** Học sâu  
**Thông điệp:** *"Từ những điểm ảnh vô tri, một mạng nơ-ron có thể học cách nhận biết thế giới."*

---

## 1. Cấu trúc thư mục dự án (`CNN_CINEMATIC_PROJECT/`)

```text
CNN_CINEMATIC_PROJECT/
├── 01_Custom_CNN.ipynb             # Notebook gốc (giữ nguyên vẹn 100%, nguồn chân lý kỹ thuật)
├── 02_Bao_cao_Cinematic.docx       # Báo cáo khoa học chuẩn A4 phong cách Visual Research Book
├── 03_PowerPoint_13_Scenes.pptx    # Trình chiếu 13 slide 16:9 chỉnh sửa được + Speaker Notes
├── 04_Kich_ban_phim.md             # Kịch bản phim hoạt hình 3D đầy đủ 13 cảnh (13 phút 30 giây)
├── 05_Storyboard.pdf               # Storyboard điện ảnh trực quan kèm hình, góc máy & prompt
├── 06_Loi_thuyet_trinh.docx        # Kịch bản lời thuyết trình chi tiết khớp từng slide
├── 07_Cau_hoi_bao_ve.docx          # 15 câu hỏi phản biện từ GS. K & hướng dẫn trả lời học thuật
├── 08_Phu_de_vi.srt                # Phụ đề tiếng Việt chuẩn SRT (13:30)
├── assets/
│   ├── characters/                 # Character Reference Sheets 3D (MINH, NEO, GS. K)
│   ├── scenes/                     # 13 khung cảnh 3D điện ảnh 16:9 (1920×1080)
│   ├── diagrams/                   # 7 sơ đồ toán học, pipeline & kiến trúc Custom CNN
│   ├── charts/                     # 4 biểu đồ phân tích tham số, tensor & bảng trạng thái thực nghiệm
│   └── audio/                      # Thư mục lưu âm thanh thuyết minh/lời thoại
├── prompts/
│   ├── 01_character_prompts.md     # Prompt chuẩn cố định cho 3 nhân vật
│   ├── 02_scene_image_prompts.md   # Prompt ảnh & video cho 13 cảnh phim
│   └── 03_negative_prompts.md      # Negative prompt chống sai lệch phong cách & khoa học
├── scripts/                        # Mã nguồn Python tự động sinh sơ đồ, slide, báo cáo, PDF
├── CHANGELOG.md                    # Nhật ký kiểm toán kỹ thuật & tính nhất quán
└── README.md                       # Tài liệu hướng dẫn sử dụng dự án
```

---

## 2. Tóm tắt kiến trúc & quy trình từ `01_Custom_CNN.ipynb`

- **Bộ dữ liệu:** Intel Image Classification (`puneet6060/intel-image-classification`) — 6 lớp: `buildings`, `forest`, `glacier`, `mountain`, `sea`, `street`.
- **Phân chia dữ liệu:** Chia phân tầng 80/20 từ `seg_train` (`SEED = 42`), giữ `seg_test` độc lập tuyệt đối, kiểm chứng giao rỗng bằng `assert`.
- **Tiền xử lý & Augmentation tích hợp trong mô hình:**
  - Resize RGB `150×150×3`, `Batch size = 32`, `tf.data.AUTOTUNE`.
  - Augmentation (`training=True` only): `RandomFlip("horizontal", seed=42)`, `RandomRotation(0.08, seed=43)`, `RandomZoom(0.10, seed=44)`.
  - `Rescaling(1/255)` ngay bên trong mô hình Keras.
- **Kiến trúc Custom CNN (Trained From Scratch — Không dùng Pretrained Model):**
  - 4 khối `conv_block`: `(Conv2D 3×3 same, use_bias=False → BatchNorm → ReLU) × 2 → MaxPool2D(2) → Dropout(d)` với `filters = [32, 64, 128, 256]`, `dropout = [0.10, 0.15, 0.20, 0.25]`.
  - Không gian tensor: `150 → 75 → 37 → 18 → 9`.
  - Đầu phân loại: `GlobalAveragePooling2D` → `Dense(256, ReLU)` → `Dropout(0.4)` → `Dense(6, Softmax)`.
  - **Tổng tham số:** `1,242,470` (`1,240,550` trainable | `1,920` non-trainable).
- **Huấn luyện & Đối chứng:** `Adam(0.001)`, `SparseCategoricalCrossentropy`, `Epochs ≤ 30`, 3 callbacks (`ModelCheckpoint`, `EarlyStopping(patience=6)`, `ReduceLROnPlateau(patience=3, factor=0.5, min_lr=1e-6)`). So sánh **Hệ thống A (Baseline)** vs **Hệ thống B (Augmentation)** trên cùng `SEED = 42`.

---

## 3. Trạng thái thực nghiệm & cách cập nhật sau khi chạy GPU Colab

> **LƯU Ý TRUNG THỰC KHOA HỌC:**  
> Tệp `01_Custom_CNN.ipynb` nguồn chưa được chạy huấn luyện (`execution_count = null`). Do đó, toàn bộ Slide 11–12 và Báo cáo Word hiện ghi rõ trạng thái **`CHƯA CÓ KẾT QUẢ THỰC NGHIỆM`** và không bịa đặt bất kỳ số liệu nào.

Sau khi chạy `01_Custom_CNN.ipynb` trên Google Colab (GPU T4) và tải về `/content/cnn_results.zip`:
1. Giải nén các ảnh thật (`class_counts.png`, `baseline_curves.png`, `augmentation_curves.png`, `baseline_matrix.png`, `augmentation_matrix.png`, `*_errors.png`) và bảng `comparison.csv`.
2. Mở trực tiếp `03_PowerPoint_13_Scenes.pptx` (mọi bảng, tiêu đề, khung ảnh đều chỉnh sửa được) để chèn các biểu đồ thật vào Slide 03, 11, 12 và điền số liệu thật từ `comparison.csv`.
3. Cập nhật tương ứng vào Chương 6 của `02_Bao_cao_Cinematic.docx`.

---

## 4. Ghi chú về xuất video MP4 (`09_CNN_Animated_Film.mp4`)

Môi trường cục bộ không cài đặt sẵn `ffmpeg` và `moviepy` để dựng và mã hóa video 1080p MP4 trực tiếp. Theo đúng yêu cầu minh bạch của dự án, không tạo tệp video giả; thay vào đó dự án cung cấp đầy đủ:
- 3 Character Reference Sheet + 13 cảnh 3D 16:9 (`assets/characters/`, `assets/scenes/`)
- Kịch bản đầy đủ 13 cảnh (`04_Kich_ban_phim.md`)
- Storyboard điện ảnh trực quan (`05_Storyboard.pdf`)
- Phụ đề tiếng Việt chuẩn thời gian (`08_Phu_de_vi.srt`)
- Bộ prompt ảnh, video và negative prompt (`prompts/`) sẵn sàng đưa vào các công cụ dựng phim (Runway, Veo, Kling, CapCut, Premiere Pro).
