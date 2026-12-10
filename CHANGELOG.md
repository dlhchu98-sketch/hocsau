# CHANGELOG — KIỂM TRA TÍNH NHẤT QUÁN & LỊCH SỬ CHUYỂN ĐỔI ĐỒ ÁN

**Dự án:** CNN – Hành trình Dạy Máy Tính Biết Nhìn (`CNN_CINEMATIC_PROJECT`)  
**Đề tài:** Xây dựng và Đánh giá Mạng Nơ-ron Tích chập (CNN) cho Bài toán Phân loại Cảnh vật Tự nhiên trên Bộ dữ liệu Intel Image Classification  
**Đơn vị:** Đại học Thăng Long | Học phần: Học sâu  
**Ngày kiểm tra:** 10/12/2026

---

## 1. Kiểm tra tài liệu nguồn đầu vào

| Tệp yêu cầu | Trạng thái tìm thấy | Ghi chú kiểm tra |
|---|---|---|
| `01_Custom_CNN.ipynb` | **Đã tìm thấy** (`Downloads\01_Custom_CNN.ipynb`) | Nguồn chân lý (source of truth) cho toàn bộ kiến trúc, cấu hình, tiền xử lý và thiết kế thực nghiệm. Giữ nguyên bản gốc không chỉnh sửa. |
| `Custom_CNN_ThangLong.ipynb` | Tìm thấy thêm (bản nháp trước đó) | So sánh đối chiếu cho thấy `01_Custom_CNN.ipynb` mới hơn và bổ sung: `assert` kiểm tra chống trùng lặp tập dữ liệu, `tf.ensure_shape(im, (*SIZE, 3))`, và lưu `class_counts.png`. |
| `02_Bao_cao.docx` | **Không tồn tại trên ổ đĩa nguồn** | Đã xây dựng mới hoàn chỉnh báo cáo khoa học chuẩn A4 phong cách Visual Research Book tại `02_Bao_cao_Cinematic.docx`, bám sát 100% `01_Custom_CNN.ipynb`. |
| `03_Slide_13_trang.pptx` | **Không tồn tại trên ổ đĩa nguồn** | Đã xây dựng mới hoàn chỉnh bộ trình chiếu 13 slide điện ảnh có thể chỉnh sửa tại `03_PowerPoint_13_Scenes.pptx`, đồng bộ với mục 8 của notebook. |
| `04_Thuyet_trinh_va_bao_ve.txt` | **Không tồn tại trên ổ đĩa nguồn** | Đã xây dựng mới hoàn chỉnh `06_Loi_thuyet_trinh.docx`, `07_Cau_hoi_bao_ve.docx`, `04_Kich_ban_phim.md` và `08_Phu_de_vi.srt` khớp 100% với 13 cảnh phim và notebook. |

---

## 2. Kiểm chứng kỹ thuật từ `01_Custom_CNN.ipynb`

### 2.1. Trạng thái thực nghiệm (Cực kỳ quan trọng)
- Toàn bộ các code cell trong `01_Custom_CNN.ipynb` đều có `execution_count: null` và `outputs: []`.
- **Kết luận kiểm toán:** Mô hình **CHƯA ĐƯỢC CHẠY HUẤN LUYỆN THỰC TẾ**.
- **Hành động tuân thủ nguyên tắc khoa học:**
  - Tuyệt đối **KHÔNG bịa đặt** Accuracy, Precision, Recall, Macro F1-score, Loss curve hay Confusion Matrix.
  - Mọi vị trí hiển thị kết quả thực nghiệm trong Slide 11, Slide 12, Báo cáo Word và Storyboard đều gắn nhãn minh bạch: **`CHƯA CÓ KẾT QUẢ THỰC NGHIỆM`**.
  - Không dựng cảnh chiến thắng hay tuyên bố Hệ thống B (có Augmentation) tốt hơn Hệ thống A (Baseline) trước khi có số liệu chạy thật.

### 2.2. Xác minh chính xác kiến trúc Custom CNN & kích thước Tensor
Kiểm chứng toán học từng lớp từ `conv_block(x, f, d)` và `build(use_aug)`:
- **Input:** `(150, 150, 3)` — RGB float32.
- **Augmentation (chỉ khi `use_aug=True` và `training=True`):**
  - `RandomFlip("horizontal", seed=42)`
  - `RandomRotation(0.08, seed=43)`
  - `RandomZoom(0.1, seed=44)`
- **Rescaling:** `Rescaling(1/255)` đặt **bên trong mô hình**, ngay sau lớp Augmentation.
- **4 Conv Blocks:** Mỗi block = `(Conv2D(f, 3, padding="same", use_bias=False) → BatchNormalization() → ReLU()) × 2 → MaxPooling2D(2) → Dropout(d)`:
  - Block 1 (`f=32, d=0.10`): `(150, 150, 32)` → MaxPool → `(75, 75, 32)` | `10,336` params (`128` non-trainable).
  - Block 2 (`f=64, d=0.15`): `(75, 75, 64)` → MaxPool → `(37, 37, 64)` | `55,808` params (`256` non-trainable).
  - Block 3 (`f=128, d=0.20`): `(37, 37, 128)` → MaxPool → `(18, 18, 128)` | `222,208` params (`512` non-trainable).
  - Block 4 (`f=256, d=0.25`): `(18, 18, 256)` → MaxPool → `(9, 9, 256)` | `886,784` params (`1,024` non-trainable).
- **Classifier Head:**
  - `GlobalAveragePooling2D()` → `(256,)` | `0` params (so với `Flatten` 20,736 → `Dense(256)` tốn `5,308,672` params, GAP giảm **80.7×** số tham số phần đầu phân loại).
  - `Dense(256, activation="relu")` → `(256,)` | `65,792` params.
  - `Dropout(0.4)` → `(256,)` | `0` params.
  - `Dense(6, activation="softmax")` → `(6,)` | `1,542` params.
- **Tổng số tham số xác minh toán học:**
  - Total params: **`1,242,470`**
  - Trainable params: **`1,240,550`**
  - Non-trainable params (moving mean/variance của BatchNorm): **`1,920`**
- **Xác nhận không dùng pretrained model:** Không sử dụng VGG, ResNet, MobileNet hay bất kỳ bộ trọng số tiền huấn luyện nào.

---

## 3. Các điểm lưu ý kỹ thuật phát hiện trong `01_Custom_CNN.ipynb` (Không tự ý sửa code gốc)

1. **Lưu ý tương thích Keras 3 tại dòng `model.set_weights(initial)` (Cell 4):**
   - Trong notebook: `initial = build(False).get_weights()` rồi áp dụng cho `build(True)` (có thêm `augmentation()`).
   - Trên Keras 2, các lớp `RandomFlip`/`RandomRotation`/`RandomZoom` không có weight tensor nên chạy bình thường. Tuy nhiên trên **Keras 3 (TF ≥ 2.16)**, các lớp random với `seed` cố định có thể sinh thêm biến trạng thái `SeedGenerator` (non-trainable variable), khiến `len(build(True).get_weights()) != len(initial)` và phát sinh `ValueError`.
   - *Khuyến nghị khi chạy trên Colab (Keras 3):* Gán trọng số theo từng lớp tương ứng (bỏ qua lớp `augmentation`) hoặc kiểm tra phiên bản Keras trước khi chạy. Không sửa `01_Custom_CNN.ipynb` để giữ nguyên bản gốc theo yêu cầu.
2. **Thư mục `seg_pred` trong Intel Image Classification:**
   - Bộ dữ liệu Kaggle gốc có 3 thư mục `seg_train`, `seg_test`, `seg_pred`. Notebook hiện tại chỉ quét `seg_train` (chia 80/20 Train/Val) và `seg_test` (đánh giá độc lập), không quét `seg_pred` (tập không nhãn). Đã mô tả chính xác điều này trong Slide 03 và Báo cáo Word.
3. **Thứ tự Cell tải file zip và Cell demo ảnh (Mục 7):**
   - Trong `01_Custom_CNN.ipynb`, cell `files.download("/content/cnn_results.zip")` đứng trước cell `files.upload()` demo ảnh mới (hợp lý để tải kết quả huấn luyện trước khi chạy demo tương tác).
4. **Giới hạn thực nghiệm 1 seed:**
   - Notebook sử dụng duy nhất `SEED = 42`. Như chính mục 8 của notebook đã lưu ý: một seed duy nhất chưa đủ bằng chứng thống kê để kết luận ưu thế tổng quát của Augmentation.

---

## 4. Danh mục sản phẩm đã tạo trong `CNN_CINEMATIC_PROJECT/`

- [x] `01_Custom_CNN.ipynb` (bản gốc giữ nguyên vẹn)
- [x] `assets/characters/` — 3 Character Reference Sheet (`char_02_neo_sheet.jpg` & `char_03_gsk_sheet.jpg` dựng bằng AI 3D; `char_01_minh_sheet.png` dựng dạng studio concept 1920×1080 do dịch vụ ảnh `gemini-nano-banana-3` trả lỗi HTTP 503 hết tài nguyên máy chủ tại thời điểm chạy)
- [x] `assets/scenes/` — 13 khung cảnh điện ảnh 16:9 độ phân giải 1920×1080 (kết hợp sprite 3D NEO & GS. K thực tế cùng bối cảnh hologram 3D concept; kèm đủ 13 prompt gốc trong `prompts/` để người dùng có thể render bổ sung khi máy chủ ảnh ổn định)
- [x] `assets/diagrams/` — 7 sơ đồ kỹ thuật chuẩn toán học & mã nguồn
- [x] `assets/charts/` — 4 biểu đồ định lượng tham số/tensor & bảng trạng thái thực nghiệm minh bạch
- [x] `03_PowerPoint_13_Scenes.pptx` — 13 slide điện ảnh 16:9 chỉnh sửa được + Speaker Notes lời thoại
- [x] `02_Bao_cao_Cinematic.docx` — Báo cáo khoa học chuẩn A4 phong cách Visual Research Book
- [x] `04_Kich_ban_phim.md` — Kịch bản phim hoạt hình đầy đủ 13 cảnh (12–15 phút)
- [x] `05_Storyboard.pdf` — Storyboard điện ảnh trực quan kèm hình cảnh, góc máy, lời thoại, prompt
- [x] `06_Loi_thuyet_trinh.docx` — Kịch bản lời thuyết trình chi tiết từng slide
- [x] `07_Cau_hoi_bao_ve.docx` — Bộ câu hỏi phản biện bảo vệ đồ án từ GS. K & hướng dẫn trả lời
- [x] `08_Phu_de_vi.srt` — Phụ đề tiếng Việt chuẩn SRT (12–15 phút)
- [x] `prompts/` — Bộ prompt tạo ảnh, tạo video và negative prompt đầy đủ cho 3 nhân vật + 13 cảnh
- [x] `CHANGELOG.md` & `README.md`
- [ ] `09_CNN_Animated_Film.mp4` — Xem ghi chú trong `README.md` về tình trạng công cụ dựng video (`ffmpeg` không có sẵn trong môi trường cục bộ; đã cung cấp trọn bộ Storyboard, kịch bản, SRT và prompt sẵn sàng dựng video).
