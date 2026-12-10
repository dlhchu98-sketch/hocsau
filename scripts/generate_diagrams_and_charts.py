# -*- coding: utf-8 -*-
"""
Generate all verified technical diagrams and analytical/status charts
for CNN_CINEMATIC_PROJECT directly from 01_Custom_CNN.ipynb specifications.
Zero fabricated experimental metrics.
"""
import os
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

BASE = Path(r"C:\Users\dlhch\.gemini\antigravity\scratch\CNN_CINEMATIC_PROJECT")
DIAG_DIR = BASE / "assets" / "diagrams"
CHART_DIR = BASE / "assets" / "charts"
DIAG_DIR.mkdir(parents=True, exist_ok=True)
CHART_DIR.mkdir(parents=True, exist_ok=True)

# Brand Palette
DEEP_OCEAN = "#081426"
MIDNIGHT = "#14233B"
CARD_BG = "#101E34"
ROYAL_BLUE = "#2563EB"
CYAN = "#22D3EE"
EMERALD = "#34D399"
AMBER = "#FBBF24"
CORAL = "#F87171"
WHITE = "#F8FAFC"
SLATE = "#94A3B8"
BORDER = "#1E3A5F"

plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["Segoe UI", "Arial", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def new_canvas(w=16, h=9, bg=DEEP_OCEAN):
    fig, ax = plt.subplots(figsize=(w, h), dpi=180)
    fig.patch.set_facecolor(bg)
    ax.set_facecolor(bg)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 56.25)
    ax.axis("off")
    return fig, ax


def draw_box(ax, x, y, w, h, facecolor=MIDNIGHT, edgecolor=BORDER, lw=1.6, radius=1.2, alpha=1.0, zorder=2):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.0,rounding_size={radius}",
        facecolor=facecolor, edgecolor=edgecolor, linewidth=lw, alpha=alpha, zorder=zorder
    )
    ax.add_patch(box)
    return box


def draw_arrow(ax, x1, y1, x2, y2, color=CYAN, lw=2.0, style="-|>", rad=0.0, zorder=4):
    arr = FancyArrowPatch(
        (x1, y1), (x2, y2),
        arrowstyle=style,
        mutation_scale=16,
        color=color,
        linewidth=lw,
        connectionstyle=f"arc3,rad={rad}",
        zorder=zorder
    )
    ax.add_patch(arr)
    return arr


def add_header(ax, tag, title, subtitle):
    draw_box(ax, 3, 50.8, 17, 3.0, facecolor="#0E2A47", edgecolor=CYAN, lw=1.2, radius=0.8)
    ax.text(11.5, 52.3, tag, color=CYAN, fontsize=10, fontweight="bold", ha="center", va="center")
    ax.text(21.5, 52.7, title, color=WHITE, fontsize=18, fontweight="bold", ha="left", va="center")
    ax.text(21.5, 50.2, subtitle, color=SLATE, fontsize=10.5, ha="left", va="center")


# ==============================================================================
# 1. DIAGRAM 01: INTEL IMAGE CLASSIFICATION DATASET STRUCTURE & SPLIT
# ==============================================================================
def make_diag_01_dataset():
    fig, ax = new_canvas(16, 9)
    add_header(
        ax, "SCENE 03 • DATA",
        "CẤU TRÚC BỘ DỮ LIỆU INTEL IMAGE CLASSIFICATION",
        "Nguồn: Kaggle (puneet6060/intel-image-classification) | Chia phân tầng 80/20 + kiểm chứng không trùng lặp"
    )

    # Top root box
    draw_box(ax, 33, 41.5, 34, 6.2, facecolor=MIDNIGHT, edgecolor=CYAN, lw=2.0, radius=1.2)
    ax.text(50, 45.6, "Intel Image Classification Dataset", color=WHITE, fontsize=14, fontweight="bold", ha="center", va="center")
    ax.text(50, 43.1, "kagglehub.dataset_download('puneet6060/intel-image-classification')", color=CYAN, fontsize=9.5, family="Consolas", ha="center", va="center")

    # 3 Folder branches
    branches = [
        (6, 28, 34, "seg_train/", "Dùng để huấn luyện & kiểm định", ROYAL_BLUE,
         "Chia phân tầng (Stratified 80/20, SEED=42)\n• Train (xa, ya): 80%  |  Validation (xv, yv): 20%\n• Dùng cho fit() và chọn checkpoint theo val_loss"),
        (43, 28, 25, "seg_test/", "Tập kiểm thử ĐỘC LẬP", EMERALD,
         "Giữ tách biệt hoàn toàn (xt, yt)\n• Không dùng để chỉnh siêu tham số\n• Đánh giá cuối: Acc, Macro F1, Matrix"),
        (71, 28, 23, "seg_pred/", "Ảnh không nhãn (Kaggle)", SLATE,
         "Ảnh thực tế không có nhãn lớp\n• Không quét trong scan() của notebook\n• Ghi nhận minh bạch trong CHANGELOG")
    ]
    for bx, by, bw, title, sub, col, desc in branches:
        draw_box(ax, bx, by, bw, 9.8, facecolor=CARD_BG, edgecolor=col, lw=1.8, radius=1.2)
        ax.text(bx + bw / 2, by + 8.0, title, color=col, fontsize=13.5, fontweight="bold", family="Consolas", ha="center", va="center")
        ax.text(bx + bw / 2, by + 6.0, sub, color=WHITE, fontsize=10.5, fontweight="bold", ha="center", va="center")
        ax.text(bx + bw / 2, by + 2.6, desc, color=SLATE, fontsize=8.8, ha="center", va="center", linespacing=1.45)
        draw_arrow(ax, 50, 41.5, bx + bw / 2, by + 9.8, color=col, lw=1.8)

    # Zero-leakage assertion box
    draw_box(ax, 6, 19.2, 62, 6.2, facecolor="#0B2239", edgecolor=AMBER, lw=1.6, radius=1.0)
    ax.text(8, 23.3, "KIỂM CHỨNG CHỐNG RÒ RỈ DỮ LIỆU (DATA LEAKAGE CHECK)", color=AMBER, fontsize=10.5, fontweight="bold", ha="left", va="center")
    ax.text(8, 20.8, "assert not (set(xa)&set(xv) or set(xa)&set(xt) or set(xv)&set(xt))   # Đảm bảo 3 tập giao rỗng tuyệt đối", color=WHITE, fontsize=9.8, family="Consolas", ha="left", va="center")

    # Note box right
    draw_box(ax, 71, 19.2, 23, 6.2, facecolor="#1A1F36", edgecolor=AMBER, lw=1.4, radius=1.0)
    ax.text(82.5, 23.3, "SỐ LƯỢNG ẢNH THỰC TẾ", color=AMBER, fontsize=10, fontweight="bold", ha="center", va="center")
    ax.text(82.5, 20.8, "Xác nhận chính xác qua\nlen(xa), len(xv), len(xt)\nkhi chạy notebook", color=SLATE, fontsize=8.8, ha="center", va="center")

    # 6 Classes bar
    draw_box(ax, 6, 4.0, 88, 12.8, facecolor=MIDNIGHT, edgecolor=BORDER, lw=1.6, radius=1.2)
    ax.text(50, 14.8, "6 LỚP CẢNH VẬT TỰ NHIÊN & ĐÔ THỊ (THỨ TỰ NHÃN CHÍNH XÁC TRONG CODE)", color=CYAN, fontsize=11.5, fontweight="bold", ha="center", va="center")

    cls_info = [
        ("0", "buildings", "Công trình\nkiến trúc", "#3B82F6"),
        ("1", "forest", "Rừng cây\ntự nhiên", "#10B981"),
        ("2", "glacier", "Sông băng\n& băng tuyết", "#06B6D4"),
        ("3", "mountain", "Núi đồi\nhùng vĩ", "#6366F1"),
        ("4", "sea", "Biển &\nđại dương", "#0EA5E9"),
        ("5", "street", "Đường phố\nđô thị", "#F59E0B"),
    ]
    cw = 13.0
    gap = 1.4
    start_x = 8.0
    for idx, (cid, cname, desc, col) in enumerate(cls_info):
        cx = start_x + idx * (cw + gap)
        draw_box(ax, cx, 5.5, cw, 7.6, facecolor=DEEP_OCEAN, edgecolor=col, lw=1.8, radius=0.9)
        draw_box(ax, cx + 0.8, 10.6, 3.0, 1.9, facecolor=col, edgecolor=col, lw=0.5, radius=0.4)
        ax.text(cx + 2.3, 11.55, f"#{cid}", color=DEEP_OCEAN, fontsize=9, fontweight="bold", ha="center", va="center")
        ax.text(cx + cw / 2 + 1.0, 11.55, cname, color=WHITE, fontsize=10.5, fontweight="bold", family="Consolas", ha="center", va="center")
        ax.text(cx + cw / 2, 7.8, desc, color=SLATE, fontsize=9, ha="center", va="center", linespacing=1.35)

    fig.savefig(DIAG_DIR / "diag_01_dataset_structure.png", dpi=180, bbox_inches="tight", facecolor=DEEP_OCEAN)
    plt.close(fig)


# ==============================================================================
# 2. DIAGRAM 02: PREPROCESSING PIPELINE
# ==============================================================================
def make_diag_02_pipeline():
    fig, ax = new_canvas(16, 9)
    add_header(
        ax, "SCENE 04 • PIPELINE",
        "DÂY CHUYỀN TIỀN XỬ LÝ DỮ LIỆU (DATA PIPELINE)",
        "Khớp chính xác hàm decode(), dataset() và vị trí Augmentation + Rescaling trong 01_Custom_CNN.ipynb"
    )

    # Stage 1..5 in tf.data.Dataset
    draw_box(ax, 3.5, 25.5, 93, 21.5, facecolor="#0B192E", edgecolor=ROYAL_BLUE, lw=1.8, radius=1.4)
    ax.text(5.5, 44.8, "PHẦN 1 — NGOÀI MÔ HÌNH: tf.data.Dataset PIPELINE (CPU / AUTOTUNE)", color=CYAN, fontsize=11.5, fontweight="bold", ha="left", va="center")

    stages = [
        ("1. Đọc & Giải mã", "tf.io.decode_image\nchannels=3 (RGB)\nexpand_animations=False", "Ảnh gốc (.jpg/.png)"),
        ("2. Chuẩn kích thước", "tf.image.resize\n(150, 150)\ntf.ensure_shape(150,150,3)", "Tensor 150×150×3\nfloat32 [0..255]"),
        ("3. Chia tập 80/20", "train_test_split\nstratify=y, SEED=42\nseg_test độc lập", "Train 80% | Val 20%\nTest riêng biệt"),
        ("4. Xáo trộn & Batch", "shuffle(len(x), seed=42)\n(Chỉ tập Train)\nbatch(32)", "Batch Tensor\n(32, 150, 150, 3)"),
        ("5. Prefetch GPU", "map(AUTOTUNE)\nprefetch(AUTOTUNE)\nTối ưu I/O song song", "Luồng dữ liệu\nliên tục vào GPU")
    ]
    bw, bh = 16.2, 14.5
    gap = 2.0
    sx = 5.5
    for i, (st, code, out) in enumerate(stages):
        x = sx + i * (bw + gap)
        draw_box(ax, x, 28.0, bw, bh, facecolor=MIDNIGHT, edgecolor=CYAN if i < 4 else EMERALD, lw=1.6, radius=1.0)
        ax.text(x + bw / 2, 40.5, st, color=WHITE, fontsize=10.5, fontweight="bold", ha="center", va="center")
        ax.text(x + bw / 2, 35.3, code, color=CYAN, fontsize=8.3, family="Consolas", ha="center", va="center", linespacing=1.45)
        draw_box(ax, x + 0.9, 29.0, bw - 1.8, 3.6, facecolor=DEEP_OCEAN, edgecolor=BORDER, lw=1.0, radius=0.6)
        ax.text(x + bw / 2, 30.8, out, color=EMERALD, fontsize=8.3, ha="center", va="center", linespacing=1.25)
        if i < len(stages) - 1:
            draw_arrow(ax, x + bw, 35.2, x + bw + gap, 35.2, color=CYAN, lw=2.0)

    # Arrow down to inside model
    draw_arrow(ax, 50, 25.5, 50, 21.8, color=AMBER, lw=2.5)

    # Part 2: INSIDE MODEL
    draw_box(ax, 3.5, 4.5, 93, 17.3, facecolor="#0D2138", edgecolor=AMBER, lw=1.8, radius=1.4)
    ax.text(5.5, 19.6, "PHẦN 2 — BÊN TRONG MÔ HÌNH KERAS (build(use_aug)): CHUẨN HÓA & AUGMENTATION TÍCH HỢP", color=AMBER, fontsize=11.5, fontweight="bold", ha="left", va="center")

    in_boxes = [
        (5.5, 20, "Input Layer", "tf.keras.Input((150, 150, 3))\nNhận ảnh RGB [0..255]", WHITE),
        (29.5, 29, "Data Augmentation (Tùy chọn)", "Chỉ bật khi use_aug=True & training=True\nRandomFlip → RandomRotation(0.08) → RandomZoom(0.10)\nTự động TẮT khi Validation / Test / Inference", AMBER),
        (62.5, 18, "Rescaling(1/255)", "Chuẩn hóa [0, 255] → [0.0, 1.0]\nĐóng gói sẵn trong file .keras", EMERALD),
        (83.5, 11, "4 Conv\nBlocks", "Trích xuất\nđặc trưng\nCustom CNN", CYAN),
    ]
    for idx, (bx, bw2, t, d, col) in enumerate(in_boxes):
        draw_box(ax, bx, 6.5, bw2, 10.8, facecolor=DEEP_OCEAN, edgecolor=col, lw=1.8, radius=1.0)
        ax.text(bx + bw2 / 2, 15.0, t, color=col, fontsize=10.5, fontweight="bold", ha="center", va="center")
        ax.text(bx + bw2 / 2, 10.3, d, color=WHITE if col != AMBER else "#FEF3C7", fontsize=8.4, ha="center", va="center", linespacing=1.4)
        if idx < len(in_boxes) - 1:
            nx = in_boxes[idx + 1][0]
            draw_arrow(ax, bx + bw2, 11.9, nx, 11.9, color=AMBER, lw=2.0)

    fig.savefig(DIAG_DIR / "diag_02_preprocessing_pipeline.png", dpi=180, bbox_inches="tight", facecolor=DEEP_OCEAN)
    plt.close(fig)


# ==============================================================================
# 3. DIAGRAM 03: DATA AUGMENTATION OPERATIONS
# ==============================================================================
def make_diag_03_augmentation():
    fig, ax = new_canvas(16, 9)
    add_header(
        ax, "SCENE 05 • AUGMENTATION",
        "CƠ CHẾ DATA AUGMENTATION TRONG MÔ HÌNH",
        "Tăng đa dạng dữ liệu động trên GPU mỗi epoch — Chỉ kích hoạt khi training=True"
    )

    ops = [
        ("LỚP 1: RandomFlip", 'RandomFlip("horizontal", seed=42)', CYAN,
         "Lật ngang ngẫu nhiên (trái ↔ phải)",
         "Phù hợp cảnh vật tự nhiên (rừng, biển, núi, phố)\nkhông làm sai lệch ngữ nghĩa nhãn lớp.\nKHÔNG lật dọc (tránh ảnh ngược trời/đất)."),
        ("LỚP 2: RandomRotation", "RandomRotation(0.08, seed=43)", AMBER,
         "Xoay ngẫu nhiên ±8% vòng tròn (±28.8°)",
         "Mô phỏng góc chụp máy ảnh hơi nghiêng\ntrong thực tế, giúp CNN bất biến tốt hơn\nvới biến thiên góc quan sát nhỏ."),
        ("LỚP 3: RandomZoom", "RandomZoom(0.10, seed=44)", EMERALD,
         "Phóng to / thu nhỏ ngẫu nhiên ±10%",
         "Mô phỏng khoảng cách chụp gần hoặc xa\ncông trình, dãy núi, bờ biển,\ngiúp mô hình học đặc trưng đa tỷ lệ.")
    ]

    for i, (title, code, col, summary, detail) in enumerate(ops):
        x = 4.5 + i * 31.2
        draw_box(ax, x, 21.5, 29.0, 24.5, facecolor=MIDNIGHT, edgecolor=col, lw=2.0, radius=1.4)
        draw_box(ax, x + 2.0, 41.2, 25.0, 3.2, facecolor=DEEP_OCEAN, edgecolor=col, lw=1.2, radius=0.7)
        ax.text(x + 14.5, 42.8, title, color=col, fontsize=11.5, fontweight="bold", ha="center", va="center")
        ax.text(x + 14.5, 37.8, code, color=WHITE, fontsize=9.2, family="Consolas", ha="center", va="center")
        ax.text(x + 14.5, 33.4, summary, color=col, fontsize=10.2, fontweight="bold", ha="center", va="center")
        ax.text(x + 14.5, 26.5, detail, color=SLATE, fontsize=9.3, ha="center", va="center", linespacing=1.5)
        if i < 2:
            draw_arrow(ax, x + 29.0, 33.8, x + 31.2, 33.8, color=WHITE, lw=2.0)

    # Bottom train vs eval comparison
    draw_box(ax, 4.5, 4.5, 44.5, 13.5, facecolor="#0B2A24", edgecolor=EMERALD, lw=1.8, radius=1.2)
    ax.text(26.75, 15.4, "KHI HUẤN LUYỆN (training=True)", color=EMERALD, fontsize=11.5, fontweight="bold", ha="center", va="center")
    ax.text(26.75, 9.8,
            "• Ảnh gốc biến đổi ngẫu nhiên mỗi epoch (on-the-fly)\n"
            "• Không tăng dung lượng lưu trữ ổ cứng\n"
            "• Giảm nguy cơ ghi nhớ máy móc (Overfitting)",
            color=WHITE, fontsize=9.8, ha="center", va="center", linespacing=1.6)

    draw_box(ax, 51.0, 4.5, 44.5, 13.5, facecolor="#1E1B3A", edgecolor=CYAN, lw=1.8, radius=1.2)
    ax.text(73.25, 15.4, "KHI VALIDATION / TEST (training=False)", color=CYAN, fontsize=11.5, fontweight="bold", ha="center", va="center")
    ax.text(73.25, 9.8,
            "• Các lớp Augmentation tự động đi qua nguyên vẹn (Identity)\n"
            "• Chỉ chạy Rescaling(1/255) và mạng CNN chính\n"
            "• Đảm bảo đánh giá công bằng trên ảnh thực tế",
            color=WHITE, fontsize=9.8, ha="center", va="center", linespacing=1.6)

    fig.savefig(DIAG_DIR / "diag_03_augmentation_ops.png", dpi=180, bbox_inches="tight", facecolor=DEEP_OCEAN)
    plt.close(fig)


# ==============================================================================
# 4. DIAGRAM 04: CONVOLUTION, RELU, MAXPOOLING MATH INTERNALS
# ==============================================================================
def make_diag_04_cnn_math():
    fig, ax = new_canvas(16, 9)
    add_header(
        ax, "SCENE 06 • CNN MATH",
        "NGUYÊN LÝ TOÁN HỌC BÊN TRONG MẠNG CNN",
        "Tích chập (Conv2D 3×3) → Kích hoạt phi tuyến (ReLU) → Giảm chiều (MaxPooling 2×2)"
    )

    # Panel 1: 4x4 Input patch with highlighted 3x3 region
    draw_box(ax, 3.5, 22.0, 26.5, 24.5, facecolor=MIDNIGHT, edgecolor=CYAN, lw=1.6, radius=1.2)
    ax.text(16.75, 44.5, "1. MA TRẬN ẢNH ĐẦU VÀO", color=CYAN, fontsize=11, fontweight="bold", ha="center", va="center")
    inp_vals = [[10, 20, 80, 90], [15, 25, 85, 95], [10, 30, 80, 85], [12, 22, 78, 88]]
    cs = 3.8
    ox, oy = 9.1, 26.5
    for r in range(4):
        for c in range(4):
            in_win = (r < 3 and c < 3)
            fc = "#133B5C" if in_win else DEEP_OCEAN
            ec = AMBER if in_win else BORDER
            draw_box(ax, ox + c * cs, oy + (3 - r) * cs, cs - 0.25, cs - 0.25, facecolor=fc, edgecolor=ec, lw=1.5 if in_win else 0.9, radius=0.25)
            ax.text(ox + c * cs + (cs - 0.25) / 2, oy + (3 - r) * cs + (cs - 0.25) / 2,
                    str(inp_vals[r][c]), color=WHITE, fontsize=9.5, family="Consolas", fontweight="bold", ha="center", va="center")
    ax.text(16.75, 24.0, "Vùng receptive field 3×3 đang trượt", color=AMBER, fontsize=9, ha="center", va="center")

    # Symbol * (convolution)
    ax.text(31.8, 34.8, "*", color=AMBER, fontsize=30, fontweight="bold", ha="center", va="center")
    ax.text(31.8, 31.4, "Conv", color=AMBER, fontsize=8.5, fontweight="bold", ha="center", va="center")

    # Panel 2: 3x3 Kernel (vertical edge detector example)
    draw_box(ax, 33.8, 22.0, 19.5, 24.5, facecolor=MIDNIGHT, edgecolor=AMBER, lw=1.6, radius=1.2)
    ax.text(43.55, 44.5, "2. KERNEL 3×3", color=AMBER, fontsize=11, fontweight="bold", ha="center", va="center")
    kern = [[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]]
    kx, ky = 37.9, 28.4
    for r in range(3):
        for c in range(3):
            v = kern[r][c]
            fc = "#1F3A52" if v == 1 else ("#3B1D2A" if v == -1 else DEEP_OCEAN)
            draw_box(ax, kx + c * cs, ky + (2 - r) * cs, cs - 0.25, cs - 0.25, facecolor=fc, edgecolor=AMBER, lw=1.2, radius=0.25)
            ax.text(kx + c * cs + (cs - 0.25) / 2, ky + (2 - r) * cs + (cs - 0.25) / 2,
                    f"{v:+d}" if v != 0 else "0", color=WHITE, fontsize=10, family="Consolas", fontweight="bold", ha="center", va="center")
    ax.text(43.55, 24.0, "Trọng số học tự động\n(padding='same')", color=SLATE, fontsize=8.8, ha="center", va="center")

    draw_arrow(ax, 53.3, 34.2, 56.5, 34.2, color=CYAN, lw=2.2)

    # Panel 3: ReLU
    draw_box(ax, 56.8, 22.0, 19.5, 24.5, facecolor=MIDNIGHT, edgecolor=EMERALD, lw=1.6, radius=1.2)
    ax.text(66.55, 44.5, "3. FEATURE MAP + ReLU", color=EMERALD, fontsize=10.5, fontweight="bold", ha="center", va="center")
    ax.text(66.55, 40.3, "ReLU(z) = max(0, z)", color=WHITE, fontsize=10.5, family="Consolas", fontweight="bold", ha="center", va="center")
    # Small 2x2 feature map after ReLU
    fmap = [[210, 0], [195, 42]]
    fx, fy = 61.8, 29.0
    cs2 = 4.8
    for r in range(2):
        for c in range(2):
            v = fmap[r][c]
            fc = "#0F3D34" if v > 0 else "#2A1F2D"
            draw_box(ax, fx + c * cs2, fy + (1 - r) * cs2, cs2 - 0.3, cs2 - 0.3, facecolor=fc, edgecolor=EMERALD if v > 0 else CORAL, lw=1.3, radius=0.3)
            ax.text(fx + c * cs2 + (cs2 - 0.3) / 2, fy + (1 - r) * cs2 + (cs2 - 0.3) / 2,
                    str(v), color=WHITE, fontsize=11, family="Consolas", fontweight="bold", ha="center", va="center")
    ax.text(66.55, 24.2, "Giữ đặc trưng dương,\ntạo tính phi tuyến", color=SLATE, fontsize=8.8, ha="center", va="center")

    draw_arrow(ax, 76.3, 34.2, 79.3, 34.2, color=EMERALD, lw=2.2)

    # Panel 4: MaxPooling 2x2
    draw_box(ax, 79.6, 22.0, 17.0, 24.5, facecolor=MIDNIGHT, edgecolor=ROYAL_BLUE, lw=1.6, radius=1.2)
    ax.text(88.1, 44.5, "4. MAXPOOL 2×2", color="#60A5FA", fontsize=10.5, fontweight="bold", ha="center", va="center")
    draw_box(ax, 84.3, 31.2, 7.6, 7.6, facecolor=ROYAL_BLUE, edgecolor=CYAN, lw=2.0, radius=0.6)
    ax.text(88.1, 35.0, "210", color=WHITE, fontsize=16, family="Consolas", fontweight="bold", ha="center", va="center")
    ax.text(88.1, 25.4, "max(210, 0, 195, 42)\nGiảm ½ kích thước H, W\nGiữ tín hiệu mạnh nhất", color=SLATE, fontsize=8.5, ha="center", va="center", linespacing=1.4)

    # Bottom hierarchy bar + exact formula
    draw_box(ax, 3.5, 4.2, 93.1, 15.0, facecolor=CARD_BG, edgecolor=BORDER, lw=1.6, radius=1.2)
    ax.text(50, 17.0, "PHÂN CẤP HỌC ĐẶC TRƯNG TỪ ĐƠN GIẢN ĐẾN PHỨC TẠP & CÔNG THỨC KÍCH THƯỚC", color=AMBER, fontsize=11, fontweight="bold", ha="center", va="center")

    hier = [
        ("Block 1 (32 filters)", "Cạnh, đường viền,\nđộ tương phản màu", CYAN),
        ("Block 2 (64 filters)", "Kết cấu lá cây, sóng,\ngạch tường, vân băng", "#38BDF8"),
        ("Block 3 (128 filters)", "Hình khối mái nhà,\nđỉnh núi, mặt đường", EMERALD),
        ("Block 4 (256 filters)", "Ngữ cảnh toàn cục\ncủa 6 loại cảnh vật", AMBER),
    ]
    for idx, (h1, h2, col) in enumerate(hier):
        hx = 5.5 + idx * 22.8
        draw_box(ax, hx, 8.6, 20.4, 6.2, facecolor=DEEP_OCEAN, edgecolor=col, lw=1.5, radius=0.8)
        ax.text(hx + 10.2, 13.1, h1, color=col, fontsize=9.5, fontweight="bold", ha="center", va="center")
        ax.text(hx + 10.2, 10.3, h2, color=WHITE, fontsize=8.5, ha="center", va="center", linespacing=1.25)
        if idx < 3:
            draw_arrow(ax, hx + 20.4, 11.7, hx + 22.8, 11.7, color=col, lw=1.6)

    ax.text(
        50, 6.0,
        "Công thức:  Conv2D(padding='same'): H_out = H_in   |   MaxPooling2D(2×2, stride=2): H_out = floor(H_in / 2)   →   150 → 75 → 37 → 18 → 9",
        color=CYAN, fontsize=9.5, family="Consolas", fontweight="bold", ha="center", va="center"
    )

    fig.savefig(DIAG_DIR / "diag_04_cnn_math_internals.png", dpi=180, bbox_inches="tight", facecolor=DEEP_OCEAN)
    plt.close(fig)


# ==============================================================================
# 5. DIAGRAM 05: HERO CUSTOM CNN ARCHITECTURE (EXACT NOTEBOOK SPEC)
# ==============================================================================
def make_diag_05_architecture():
    fig, ax = new_canvas(16, 9)
    add_header(
        ax, "SCENE 07 • ARCHITECTURE",
        "KIẾN TRÚC CUSTOM CNN — TRAINED FROM SCRATCH",
        "Khớp 100% mã nguồn 01_Custom_CNN.ipynb | Không dùng VGG / ResNet / MobileNet | Tổng tham số: 1,242,470"
    )

    # Row 1: Input -> Aug -> Rescale -> Block 1 -> Block 2
    row1 = [
        ("INPUT", "150×150×3", "Ảnh RGB\n0 params", SLATE),
        ("AUG + RESCALE", "150×150×3", "Flip/Rot/Zoom (train)\nRescaling(1/255)", AMBER),
        ("CONV BLOCK 1", "75×75×32", "(Conv3×3→BN→ReLU)×2\nMaxPool(2)→Drop(0.10)\n10,336 params", CYAN),
        ("CONV BLOCK 2", "37×37×64", "(Conv3×3→BN→ReLU)×2\nMaxPool(2)→Drop(0.15)\n55,808 params", "#38BDF8"),
        ("CONV BLOCK 3", "18×18×128", "(Conv3×3→BN→ReLU)×2\nMaxPool(2)→Drop(0.20)\n222,208 params", ROYAL_BLUE),
    ]
    bw, bh = 16.8, 16.5
    gap = 2.0
    sx = 4.0
    for i, (t, shape, desc, col) in enumerate(row1):
        x = sx + i * (bw + gap)
        draw_box(ax, x, 30.0, bw, bh, facecolor=MIDNIGHT, edgecolor=col, lw=2.0, radius=1.1)
        draw_box(ax, x + 0.8, 42.8, bw - 1.6, 2.8, facecolor=col, edgecolor=col, lw=0.5, radius=0.5)
        ax.text(x + bw / 2, 44.2, t, color=DEEP_OCEAN if col != ROYAL_BLUE else WHITE, fontsize=9.8, fontweight="bold", ha="center", va="center")
        ax.text(x + bw / 2, 39.8, shape, color=WHITE, fontsize=12, family="Consolas", fontweight="bold", ha="center", va="center")
        ax.text(x + bw / 2, 34.3, desc, color=SLATE if col != AMBER else "#FEF3C7", fontsize=8.4, ha="center", va="center", linespacing=1.45)
        if i < len(row1) - 1:
            draw_arrow(ax, x + bw, 38.2, x + bw + gap, 38.2, color=CYAN, lw=2.0)

    # Connector snake from Block 3 down to Block 4
    ax.plot([sx + 4 * (bw + gap) + bw / 2, sx + 4 * (bw + gap) + bw / 2], [30.0, 27.6], color=CYAN, lw=2.0)
    ax.plot([sx + bw / 2, sx + 4 * (bw + gap) + bw / 2], [27.6, 27.6], color=CYAN, lw=2.0)
    draw_arrow(ax, sx + bw / 2, 27.6, sx + bw / 2, 25.0, color=CYAN, lw=2.0)

    # Row 2: Block 4 -> GAP -> Dense 256 -> Dropout 0.4 -> Softmax 6
    row2 = [
        ("CONV BLOCK 4", "9×9×256", "(Conv3×3→BN→ReLU)×2\nMaxPool(2)→Drop(0.25)\n886,784 params", "#818CF8"),
        ("GLOBAL AVG POOL", "256", "Trung bình mỗi kênh\n9×9 → 1 giá trị\n0 params (giảm 80.7×)", EMERALD),
        ("DENSE 256", "256", "Dense(256, ReLU)\nTổng hợp đặc trưng\n65,792 params", "#38BDF8"),
        ("DROPOUT 0.4", "256", "Ngắt ngẫu nhiên 40%\nChống Overfitting\n0 params", AMBER),
        ("SOFTMAX OUTPUT", "6 lớp", "Dense(6, Softmax)\nXác suất 6 cảnh vật\n1,542 params", EMERALD),
    ]
    for i, (t, shape, desc, col) in enumerate(row2):
        x = sx + i * (bw + gap)
        draw_box(ax, x, 8.5, bw, bh, facecolor=MIDNIGHT, edgecolor=col, lw=2.0, radius=1.1)
        draw_box(ax, x + 0.8, 21.3, bw - 1.6, 2.8, facecolor=col, edgecolor=col, lw=0.5, radius=0.5)
        ax.text(x + bw / 2, 22.7, t, color=DEEP_OCEAN if col not in ("#818CF8",) else WHITE, fontsize=9.6, fontweight="bold", ha="center", va="center")
        ax.text(x + bw / 2, 18.3, shape, color=WHITE, fontsize=12, family="Consolas", fontweight="bold", ha="center", va="center")
        ax.text(x + bw / 2, 12.8, desc, color=SLATE if col != EMERALD else "#D1FAE5", fontsize=8.4, ha="center", va="center", linespacing=1.45)
        if i < len(row2) - 1:
            draw_arrow(ax, x + bw, 16.7, x + bw + gap, 16.7, color=EMERALD, lw=2.0)

    # Footer badge
    draw_box(ax, 4.0, 2.2, 92.0, 4.4, facecolor="#0B2239", edgecolor=CYAN, lw=1.4, radius=0.8)
    ax.text(
        50, 4.4,
        "TỔNG THAM SỐ: 1,242,470   |   Trainable: 1,240,550   |   Non-trainable (BatchNorm): 1,920   |   100% Tự thiết kế từ đầu (From Scratch)",
        color=WHITE, fontsize=10.5, fontweight="bold", ha="center", va="center"
    )

    fig.savefig(DIAG_DIR / "diag_05_custom_cnn_architecture.png", dpi=180, bbox_inches="tight", facecolor=DEEP_OCEAN)
    plt.close(fig)


# ==============================================================================
# 6. DIAGRAM 06: ANATOMY OF A CONV BLOCK
# ==============================================================================
def make_diag_06_block_anatomy():
    fig, ax = new_canvas(16, 9)
    add_header(
        ax, "SCENE 08 • BLOCK ANATOMY",
        "GIẢI PHẪU CHI TIẾT HÀM conv_block(x, f, d) & CÁC LỚP CHÍNH",
        "Phân biệt rõ lựa chọn thiết kế (Design Choices) với kết luận cần kiểm chứng bằng thực nghiệm"
    )

    # Left: Vertical conv_block flow
    draw_box(ax, 3.5, 4.5, 36.0, 42.5, facecolor=CARD_BG, edgecolor=CYAN, lw=1.8, radius=1.2)
    ax.text(21.5, 44.8, "CẤU TRÚC 1 KHỐI conv_block(x, f, d)", color=CYAN, fontsize=11, fontweight="bold", ha="center", va="center")

    steps = [
        ("Conv2D(f, 3×3, same, use_bias=False)", "Trích đặc trưng cục bộ; bỏ bias vì có BN ngay sau", ROYAL_BLUE),
        ("BatchNormalization()", "Chuẩn hóa phân phối kích hoạt, ổn định gradient", CYAN),
        ("ReLU()", "Phi tuyến hóa f(x)=max(0,x), tránh bão hòa", EMERALD),
        ("Lặp lần 2: Conv2D → BN → ReLU", "2 lớp 3×3 nối tiếp = vùng nhìn tương đương 5×5\nnhưng ít tham số và thêm phi tuyến", "#38BDF8"),
        ("MaxPooling2D(pool_size=2)", "Giảm ½ chiều H, W; tăng tính bất biến tịnh tiến", "#818CF8"),
        ("Dropout(d)  [0.10 → 0.25]", "Tắt ngẫu nhiên neuron để điều chuẩn (regularize)", AMBER),
    ]
    for i, (st, ds, col) in enumerate(steps):
        y = 37.8 - i * 6.3
        draw_box(ax, 5.5, y, 32.0, 4.9, facecolor=MIDNIGHT, edgecolor=col, lw=1.5, radius=0.8)
        ax.text(21.5, y + 3.4, st, color=col, fontsize=9.2, family="Consolas", fontweight="bold", ha="center", va="center")
        ax.text(21.5, y + 1.3, ds, color=WHITE, fontsize=8.0, ha="center", va="center")
        if i < len(steps) - 1:
            draw_arrow(ax, 21.5, y, 21.5, y - 1.4, color=SLATE, lw=1.6)

    # Right: Design Rationale Cards
    cards = [
        ("TẠI SAO CHỌN 4 BLOCKS & FILTERS 32→64→128→256?", CYAN,
         "• Ảnh 150×150 sau 4 lần MaxPool(2) giảm gọn về 9×9: đủ sâu để gom ngữ cảnh toàn cảnh.\n"
         "• Tăng gấp đôi số filter mỗi block giúp bù đắp thông tin không gian khi H, W giảm một nửa.\n"
         "• Tổng tham số ~1.24M: gọn nhẹ, huấn luyện nhanh trên Colab GPU mà vẫn đủ biểu diễn."),
        ("TẠI SAO DÙNG GLOBAL AVERAGE POOLING (GAP)?", EMERALD,
         "• Flatten(9×9×256) tạo vector 20,736 chiều → nối Dense(256) tốn 5,308,672 tham số.\n"
         "• GAP(9×9×256) lấy trung bình mỗi kênh → chỉ còn vector 256 chiều → Dense(256) tốn 65,792 tham số.\n"
         "• Giảm 80.7 lần số tham số phần đầu phân loại, hạn chế mạnh nguy cơ overfitting."),
        ("PHÂN BIỆT LỰA CHỌN THIẾT KẾ vs KẾT LUẬN THỰC NGHIỆM", AMBER,
         "• Đây là lựa chọn thiết kế dựa trên nguyên lý chuẩn của Deep Learning (design rationale).\n"
         "• Kiến trúc sử dụng các lớp Keras phổ biến, KHÔNG tuyên bố phát minh kiến trúc mới.\n"
         "• Hiệu quả thực sự của từng lựa chọn CHỈ được khẳng định sau khi có kết quả thực nghiệm đối chứng.")
    ]
    for idx, (ct, col, body) in enumerate(cards):
        y = 33.8 - idx * 14.5
        draw_box(ax, 42.0, y, 54.5, 13.2, facecolor=MIDNIGHT, edgecolor=col, lw=1.8, radius=1.2)
        ax.text(44.2, y + 10.8, ct, color=col, fontsize=10.5, fontweight="bold", ha="left", va="center")
        ax.text(44.2, y + 5.0, body, color=WHITE, fontsize=9.2, ha="left", va="center", linespacing=1.55)

    fig.savefig(DIAG_DIR / "diag_06_block_anatomy.png", dpi=180, bbox_inches="tight", facecolor=DEEP_OCEAN)
    plt.close(fig)


# ==============================================================================
# 7. DIAGRAM 07: TRAINING LOOP & CALLBACKS
# ==============================================================================
def make_diag_07_training():
    fig, ax = new_canvas(16, 9)
    add_header(
        ax, "SCENE 10 • TRAINING",
        "QUY TRÌNH HUẤN LUYỆN & HỆ THỐNG CALLBACK TỰ ĐỘNG",
        "Forward Pass → Sparse Categorical Crossentropy → Backpropagation (Adam) → Giám sát val_loss"
    )

    # Cycle diagram top
    cycle = [
        (5.0, 32.5, 20, 12.5, "1. FORWARD PASS", "Đưa batch 32 ảnh qua\n4 Conv Blocks + Dense\n→ Xác suất ŷ (Softmax)", CYAN),
        (29.0, 32.5, 20, 12.5, "2. TÍNH HÀM MẤT MÁT", "Sparse Categorical\nCrossentropy:\nL = -log(ŷ_true)", AMBER),
        (53.0, 32.5, 20, 12.5, "3. BACKPROPAGATION", "Tính đạo hàm ngược\n∂L/∂W cho 1,240,550\ntham số huấn luyện", CORAL),
        (77.0, 32.5, 19, 12.5, "4. ADAM UPDATE", "Optimizer: Adam\nlr = 0.001 (khởi tạo)\nCập nhật trọng số W", EMERALD),
    ]
    for i, (x, y, w, h, t, d, col) in enumerate(cycle):
        draw_box(ax, x, y, w, h, facecolor=MIDNIGHT, edgecolor=col, lw=2.0, radius=1.1)
        ax.text(x + w / 2, y + 10.2, t, color=col, fontsize=10.2, fontweight="bold", ha="center", va="center")
        ax.text(x + w / 2, y + 4.8, d, color=WHITE, fontsize=9.0, ha="center", va="center", linespacing=1.45)
        if i < 3:
            draw_arrow(ax, x + w, y + 6.2, cycle[i + 1][0], y + 6.2, color=WHITE, lw=2.0)

    # Loop back arrow
    draw_arrow(ax, 86.5, 32.5, 15.0, 32.5, color=CYAN, lw=1.8, rad=0.14)
    ax.text(50, 27.6, "Lặp qua toàn bộ batch trong tối đa EPOCHS = 30  |  Giám sát trên tập Validation độc lập sau mỗi epoch", color=CYAN, fontsize=9.8, fontweight="bold", ha="center", va="center")

    # 3 Callbacks bottom
    cbs = [
        ("ModelCheckpoint", "monitor='val_loss'\nsave_best_only=True", EMERALD,
         "Tự động lưu lại file trọng số tốt nhất\n(baseline.keras / augmentation.keras)\nngay khi val_loss đạt mức thấp mới."),
        ("EarlyStopping", "monitor='val_loss'\npatience=6, restore_best_weights=True", AMBER,
         "Dừng huấn luyện sớm nếu val_loss không\ncải thiện sau 6 epoch liên tiếp, khôi phục\ntrọng số tốt nhất để tránh overfit."),
        ("ReduceLROnPlateau", "monitor='val_loss'\npatience=3, factor=0.5, min_lr=1e-6", CYAN,
         "Giảm một nửa learning rate khi val_loss\nđi ngang 3 epoch liên tiếp, giúp hội tụ\nmịn hơn quanh cực tiểu địa phương.")
    ]
    for i, (t, cfg, col, desc) in enumerate(cbs):
        x = 5.0 + i * 31.0
        draw_box(ax, x, 4.5, 29.0, 19.5, facecolor=CARD_BG, edgecolor=col, lw=1.8, radius=1.2)
        ax.text(x + 14.5, 21.5, f"CALLBACK {i+1}: {t}", color=col, fontsize=10.8, fontweight="bold", ha="center", va="center")
        draw_box(ax, x + 1.5, 14.2, 26.0, 5.2, facecolor=DEEP_OCEAN, edgecolor=BORDER, lw=1.0, radius=0.6)
        ax.text(x + 14.5, 16.8, cfg, color=WHITE, fontsize=8.6, family="Consolas", ha="center", va="center", linespacing=1.4)
        ax.text(x + 14.5, 8.8, desc, color=SLATE, fontsize=9.0, ha="center", va="center", linespacing=1.45)

    fig.savefig(DIAG_DIR / "diag_07_training_loop.png", dpi=180, bbox_inches="tight", facecolor=DEEP_OCEAN)
    plt.close(fig)


# ==============================================================================
# 8. CHART 01: VERIFIED PARAMETER DISTRIBUTION & GAP vs FLATTEN
# ==============================================================================
def make_chart_01_params():
    fig = plt.figure(figsize=(16, 8.5), dpi=180, facecolor=DEEP_OCEAN)
    gs = fig.add_gridspec(1, 2, width_ratios=[1.25, 1.0], wspace=0.25, left=0.07, right=0.96, top=0.82, bottom=0.14)

    fig.suptitle("PHÂN TÍCH THAM SỐ KIẾN TRÚC CUSTOM CNN (TÍNH TOÁN CHÍNH XÁC TỪ CODE)", color=WHITE, fontsize=16, fontweight="bold", y=0.94)
    fig.text(0.5, 0.885, "Tổng tham số: 1,242,470 (1,240,550 trainable + 1,920 non-trainable)  |  So sánh định lượng GAP vs Flatten",
             color=CYAN, fontsize=11, ha="center")

    # Left subplot: Parameter breakdown per block
    ax1 = fig.add_subplot(gs[0])
    ax1.set_facecolor(MIDNIGHT)
    labels = ["Block 1\n(32)", "Block 2\n(64)", "Block 3\n(128)", "Block 4\n(256)", "Dense 256\n(sau GAP)", "Dense 6\n(Softmax)"]
    vals = [10336, 55808, 222208, 886784, 65792, 1542]
    colors = [CYAN, "#38BDF8", ROYAL_BLUE, "#818CF8", EMERALD, AMBER]
    bars = ax1.bar(labels, [v / 1000 for v in vals], color=colors, edgecolor=WHITE, linewidth=0.6, width=0.62)
    ax1.set_title("Phân bổ số lượng tham số theo từng thành phần (nghìn tham số)", color=WHITE, fontsize=12, fontweight="bold", pad=12)
    ax1.set_ylabel("Số tham số (× 1,000)", color=SLATE, fontsize=10.5)
    ax1.tick_params(colors=WHITE, labelsize=9.5)
    ax1.grid(axis="y", color=BORDER, linestyle="--", alpha=0.6)
    ax1.set_ylim(0, 1020)
    for sp in ["top", "right"]:
        ax1.spines[sp].set_visible(False)
    for sp in ["bottom", "left"]:
        ax1.spines[sp].set_color(BORDER)

    for b, v in zip(bars, vals):
        pct = v / sum(vals) * 100
        ax1.text(b.get_x() + b.get_width() / 2, b.get_height() + 18, f"{v:,}\n({pct:.1f}%)",
                 color=WHITE, fontsize=8.8, fontweight="bold", ha="center", va="bottom")

    # Right subplot: GAP vs Flatten head params
    ax2 = fig.add_subplot(gs[1])
    ax2.set_facecolor(MIDNIGHT)
    comp_labels = ["Flatten (9×9×256)\n→ Dense(256)", "GAP (256)\n→ Dense(256)\n[Đang dùng]"]
    comp_vals = [5308672 / 1e6, 65792 / 1e6]
    bars2 = ax2.bar(comp_labels, comp_vals, color=[CORAL, EMERALD], edgecolor=WHITE, linewidth=0.8, width=0.5)
    ax2.set_title("So sánh tham số lớp Dense(256): Flatten vs GAP", color=WHITE, fontsize=12, fontweight="bold", pad=12)
    ax2.set_ylabel("Triệu tham số (Millions)", color=SLATE, fontsize=10.5)
    ax2.tick_params(colors=WHITE, labelsize=10)
    ax2.grid(axis="y", color=BORDER, linestyle="--", alpha=0.6)
    ax2.set_ylim(0, 6.2)
    for sp in ["top", "right"]:
        ax2.spines[sp].set_visible(False)
    for sp in ["bottom", "left"]:
        ax2.spines[sp].set_color(BORDER)

    ax2.text(bars2[0].get_x() + bars2[0].get_width() / 2, comp_vals[0] + 0.15, "5,308,672\n(5.31M)", color=CORAL, fontsize=10.5, fontweight="bold", ha="center")
    ax2.text(bars2[1].get_x() + bars2[1].get_width() / 2, comp_vals[1] + 0.15, "65,792\n(0.066M)\nGiảm 80.7×", color=EMERALD, fontsize=10.5, fontweight="bold", ha="center")

    fig.savefig(CHART_DIR / "chart_01_params_and_gap_comparison.png", dpi=180, facecolor=DEEP_OCEAN)
    plt.close(fig)


# ==============================================================================
# 9. CHART 02: TENSOR SPATIAL RESOLUTION vs CHANNEL DEPTH
# ==============================================================================
def make_chart_02_tensor_flow():
    fig, ax1 = plt.subplots(figsize=(15, 7.5), dpi=180, facecolor=DEEP_OCEAN)
    ax1.set_facecolor(MIDNIGHT)

    stages = ["Input\n150×150×3", "Block 1\n75×75×32", "Block 2\n37×37×64", "Block 3\n18×18×128", "Block 4\n9×9×256", "GAP\n1×1×256"]
    x = np.arange(len(stages))
    spatial = [150, 75, 37, 18, 9, 1]
    channels = [3, 32, 64, 128, 256, 256]

    l1 = ax1.plot(x, spatial, color=CYAN, marker="o", markersize=10, linewidth=3.0, label="Kích thước không gian H = W (px)")
    ax1.fill_between(x, spatial, color=CYAN, alpha=0.12)
    ax1.set_ylabel("Kích thước không gian H, W (pixel)", color=CYAN, fontsize=11.5, fontweight="bold")
    ax1.set_ylim(0, 175)
    ax1.tick_params(axis="y", colors=CYAN, labelsize=10)
    ax1.tick_params(axis="x", colors=WHITE, labelsize=10.5)
    ax1.set_xticks(x)
    ax1.set_xticklabels(stages)
    ax1.grid(axis="y", color=BORDER, linestyle="--", alpha=0.5)

    for xi, yi in zip(x, spatial):
        ax1.annotate(f"{yi}×{yi}", (xi, yi), textcoords="offset points", xytext=(0, 11), ha="center", color=CYAN, fontsize=10, fontweight="bold")

    ax2 = ax1.twinx()
    l2 = ax2.plot(x, channels, color=AMBER, marker="s", markersize=9, linewidth=3.0, linestyle="--", label="Độ sâu kênh đặc trưng (Channels / Filters)")
    ax2.set_ylabel("Số kênh đặc trưng (Filters)", color=AMBER, fontsize=11.5, fontweight="bold")
    ax2.set_ylim(0, 305)
    ax2.tick_params(axis="y", colors=AMBER, labelsize=10)
    for xi, yi in zip(x, channels):
        ax2.annotate(f"{yi} ch", (xi, yi), textcoords="offset points", xytext=(0, -18 if xi >= 4 else 11), ha="center", color=AMBER, fontsize=10, fontweight="bold")

    for sp in ["top"]:
        ax1.spines[sp].set_visible(False)
        ax2.spines[sp].set_visible(False)
    ax1.spines["left"].set_color(CYAN)
    ax2.spines["right"].set_color(AMBER)
    ax1.spines["bottom"].set_color(BORDER)

    lines = l1 + l2
    labels = [l.get_label() for l in lines]
    ax1.legend(lines, labels, loc="upper center", frameon=True, facecolor=DEEP_OCEAN, edgecolor=BORDER, labelcolor=WHITE, fontsize=10.5)

    fig.suptitle("BIẾN THIÊN KÍCH THƯỚC TENSOR QUA 4 KHỐI CUSTOM CNN", color=WHITE, fontsize=15.5, fontweight="bold", y=0.96)
    fig.text(0.5, 0.905, "Không gian nén dần (150 → 75 → 37 → 18 → 9 → 1) trong khi độ sâu ngữ nghĩa tăng gấp đôi (3 → 32 → 64 → 128 → 256)",
             color=SLATE, fontsize=10.5, ha="center")
    plt.subplots_adjust(top=0.84, bottom=0.14, left=0.08, right=0.92)
    fig.savefig(CHART_DIR / "chart_02_tensor_spatial_reduction.png", dpi=180, facecolor=DEEP_OCEAN)
    plt.close(fig)


# ==============================================================================
# 10. CHART 03: ABLATION EXPERIMENT STATUS BOARD (NO FABRICATED NUMBERS!)
# ==============================================================================
def make_chart_03_ablation_status():
    fig, ax = new_canvas(16, 9)
    add_header(
        ax, "SCENE 11 • EXPERIMENT",
        "THỰC NGHIỆM ĐỐI CHỨNG: HỆ THỐNG A (BASELINE) vs HỆ THỐNG B (AUGMENTATION)",
        "Điều kiện đối chứng chặt chẽ theo 01_Custom_CNN.ipynb | Tuyệt đối không bịa đặt kết quả"
    )

    # Status warning banner
    draw_box(ax, 4.0, 41.2, 92.0, 6.2, facecolor="#2B1D0E", edgecolor=AMBER, lw=2.2, radius=1.0)
    ax.text(50, 45.2, "TRẠNG THÁI HIỆN TẠI: CHƯA CÓ KẾT QUẢ THỰC NGHIỆM", color=AMBER, fontsize=14, fontweight="bold", ha="center", va="center")
    ax.text(50, 42.6, "Notebook 01_Custom_CNN.ipynb chưa chạy huấn luyện (execution_count = null). Không dựng biểu đồ giả hoặc tuyên bố mô hình nào thắng.",
            color="#FEF3C7", fontsize=9.8, ha="center", va="center")

    # Left: Controlled conditions comparison
    draw_box(ax, 4.0, 22.8, 44.5, 16.5, facecolor=MIDNIGHT, edgecolor=ROYAL_BLUE, lw=1.8, radius=1.2)
    ax.text(26.25, 37.2, "HỆ THỐNG A — BASELINE (use_aug=False)", color="#60A5FA", fontsize=11.5, fontweight="bold", ha="center", va="center")
    ax.text(6.5, 30.0,
            "• Kiến trúc: Custom CNN 4 khối (1,242,470 tham số)\n"
            "• Trọng số khởi tạo: initial = build(False).get_weights()\n"
            "• Tiền xử lý: Resize 150×150 + Rescaling(1/255)\n"
            "• Data Augmentation: TẮT (Không biến đổi ảnh)\n"
            "• Siêu tham số: Adam(0.001), Batch 32, Max 30 epochs\n"
            "• Tệp kết quả dự kiến: baseline.keras, baseline_history.csv",
            color=WHITE, fontsize=9.2, ha="left", va="center", linespacing=1.55)

    draw_box(ax, 51.5, 22.8, 44.5, 16.5, facecolor=MIDNIGHT, edgecolor=EMERALD, lw=1.8, radius=1.2)
    ax.text(73.75, 37.2, "HỆ THỐNG B — AUGMENTATION (use_aug=True)", color=EMERALD, fontsize=11.5, fontweight="bold", ha="center", va="center")
    ax.text(54.0, 30.0,
            "• Kiến trúc: Giữ nguyên 100% cùng Custom CNN 4 khối\n"
            "• Trọng số khởi tạo: Cùng bộ trọng số initial (SEED=42)\n"
            "• Tiền xử lý: Resize 150×150 + Rescaling(1/255)\n"
            "• Data Augmentation: BẬT (Flip + Rotation 0.08 + Zoom 0.10)\n"
            "• Siêu tham số: Giữ đồng nhất hoàn toàn với Hệ thống A\n"
            "• Tệp kết quả dự kiến: augmentation.keras, augmentation_history.csv",
            color=WHITE, fontsize=9.2, ha="left", va="center", linespacing=1.55)

    # Bottom: Two empty plot frames awaiting real curves
    for idx, (title, ylab) in enumerate([("Biểu đồ Accuracy (Train vs Validation)", "Accuracy (0.0 → 1.0)"),
                                          ("Biểu đồ Loss (Train vs Validation)", "Sparse Categorical Crossentropy")]):
        bx = 4.0 + idx * 47.5
        draw_box(ax, bx, 4.0, 44.5, 16.8, facecolor=CARD_BG, edgecolor=BORDER, lw=1.6, radius=1.0)
        ax.text(bx + 22.25, 18.8, title, color=CYAN, fontsize=10.8, fontweight="bold", ha="center", va="center")
        # Draw inner axes lines
        ax.plot([bx + 5.5, bx + 41.5], [7.0, 7.0], color=SLATE, lw=1.2)
        ax.plot([bx + 5.5, bx + 5.5], [7.0, 16.5], color=SLATE, lw=1.2)
        ax.text(bx + 23.5, 5.4, "Epoch (0 → 29)", color=SLATE, fontsize=8.5, ha="center")
        ax.text(bx + 3.2, 11.75, ylab, color=SLATE, fontsize=8.0, ha="center", va="center", rotation=90)
        draw_box(ax, bx + 11.0, 9.8, 25.0, 4.2, facecolor="#1E293B", edgecolor=AMBER, lw=1.2, radius=0.6)
        ax.text(bx + 23.5, 11.9, "ĐANG CHỜ DỮ LIỆU CHẠY THỰC TẾ\n(baseline_curves.png / augmentation_curves.png)",
                color=AMBER, fontsize=8.2, fontweight="bold", ha="center", va="center")

    fig.savefig(CHART_DIR / "chart_03_ablation_status_board.png", dpi=180, bbox_inches="tight", facecolor=DEEP_OCEAN)
    plt.close(fig)


# ==============================================================================
# 11. CHART 04: EVALUATION PROTOCOL & CONFUSION MATRIX TEMPLATE (SCENE 12)
# ==============================================================================
def make_chart_04_evaluation_board():
    fig, ax = new_canvas(16, 9)
    add_header(
        ax, "SCENE 12 • EVALUATION",
        "KHUNG ĐÁNH GIÁ TRÊN TẬP TEST ĐỘC LẬP (seg_test)",
        "Chỉ số đánh giá định lượng & phân tích lỗi dự đoán — Trạng thái: CHƯA CÓ KẾT QUẢ THỰC NGHIỆM"
    )

    # Top KPI cards (pending)
    kpis = [
        ("TEST ACCURACY", "Chưa chạy", "Tỷ lệ dự đoán đúng tổng thể", CYAN),
        ("MACRO PRECISION", "Chưa chạy", "Độ chính xác trung bình 6 lớp", "#38BDF8"),
        ("MACRO RECALL", "Chưa chạy", "Độ phủ trung bình 6 lớp", EMERALD),
        ("MACRO F1-SCORE", "Chưa chạy", "Trung bình điều hòa 6 lớp", AMBER),
    ]
    for i, (k, v, sub, col) in enumerate(kpis):
        kx = 4.0 + i * 23.5
        draw_box(ax, kx, 37.8, 21.5, 9.6, facecolor=MIDNIGHT, edgecolor=col, lw=1.8, radius=1.0)
        ax.text(kx + 10.75, 45.2, k, color=col, fontsize=9.8, fontweight="bold", ha="center", va="center")
        ax.text(kx + 10.75, 41.8, v, color=WHITE, fontsize=14, fontweight="bold", ha="center", va="center")
        ax.text(kx + 10.75, 39.2, sub, color=SLATE, fontsize=8.2, ha="center", va="center")

    # Left: 6x6 Empty Confusion Matrix grid
    draw_box(ax, 4.0, 4.5, 44.5, 30.8, facecolor=CARD_BG, edgecolor=CYAN, lw=1.6, radius=1.2)
    ax.text(26.25, 33.2, "MA TRẬN NHẦM LẪN 6×6 (CHỜ KẾT QUẢ seg_test)", color=CYAN, fontsize=10.8, fontweight="bold", ha="center", va="center")
    cls = ["buildings", "forest", "glacier", "mountain", "sea", "street"]
    gx, gy = 13.5, 7.8
    cell = 3.6
    for r in range(6):
        ax.text(gx - 0.8, gy + (5 - r) * cell + cell / 2, cls[r], color=WHITE, fontsize=8.3, family="Consolas", ha="right", va="center")
        ax.text(gx + r * cell + cell / 2, gy + 6 * cell + 1.1, cls[r][:5], color=WHITE, fontsize=8.0, family="Consolas", ha="center", va="center")
        for c in range(6):
            diag = (r == c)
            fc = "#0E3A36" if diag else DEEP_OCEAN
            ec = EMERALD if diag else BORDER
            draw_box(ax, gx + c * cell, gy + (5 - r) * cell, cell - 0.25, cell - 0.25, facecolor=fc, edgecolor=ec, lw=1.0, radius=0.2)
            ax.text(gx + c * cell + (cell - 0.25) / 2, gy + (5 - r) * cell + (cell - 0.25) / 2,
                    "—", color=EMERALD if diag else SLATE, fontsize=10, ha="center", va="center")
    ax.text(26.25, 6.0, "Xuất tự động từ notebook: baseline_matrix.png & augmentation_matrix.png", color=SLATE, fontsize=8.3, ha="center")

    # Right: Scientific Error Hypotheses & GS. K Critical Criteria
    draw_box(ax, 51.0, 19.5, 45.0, 15.8, facecolor=MIDNIGHT, edgecolor=AMBER, lw=1.8, radius=1.2)
    ax.text(53.2, 33.2, "GIẢ THUYẾT CẶP LỚP DỄ NHẦM LẪN (CẦN KIỂM CHỨNG)", color=AMBER, fontsize=10.2, fontweight="bold", ha="left", va="center")
    ax.text(53.2, 26.0,
            "• glacier ↔ mountain: Tương đồng về tuyết trắng, đỉnh núi đá,\n  độ dốc địa hình và ánh sáng lạnh.\n"
            "• buildings ↔ street: Ảnh đường phố thường chứa nhiều tòa nhà\n  hai bên; ảnh công trình có mặt đường phía trước.\n"
            "• sea ↔ glacier: Đường chân trời rộng và sắc xanh/trắng tương đồng.\n"
            "→ Chỉ kết luận nguyên nhân thực tế sau khi kiểm tra *_errors.png.",
            color=WHITE, fontsize=8.8, ha="left", va="center", linespacing=1.48)

    draw_box(ax, 51.0, 4.5, 45.0, 13.0, facecolor="#1A162B", edgecolor=CORAL, lw=1.8, radius=1.2)
    ax.text(53.2, 15.4, "NGUYÊN TẮC PHẢN BIỆN KHOA HỌC CỦA GS. K", color=CORAL, fontsize=10.2, fontweight="bold", ha="left", va="center")
    ax.text(53.2, 9.5,
            "1. Chọn mô hình cuối theo val_loss, KHÔNG chọn theo tập test.\n"
            "2. Một seed (SEED=42) chưa đủ để kết luận ưu thế tổng quát.\n"
            "3. Cần kiểm tra ảnh ngoài phân phối (out-of-distribution) ở bước Demo.",
            color=WHITE, fontsize=8.9, ha="left", va="center", linespacing=1.5)

    fig.savefig(CHART_DIR / "chart_04_evaluation_protocol_board.png", dpi=180, bbox_inches="tight", facecolor=DEEP_OCEAN)
    plt.close(fig)


if __name__ == "__main__":
    make_diag_01_dataset()
    make_diag_02_pipeline()
    make_diag_03_augmentation()
    make_diag_04_cnn_math()
    make_diag_05_architecture()
    make_diag_06_block_anatomy()
    make_diag_07_training()
    make_chart_01_params()
    make_chart_02_tensor_flow()
    make_chart_03_ablation_status()
    make_chart_04_evaluation_board()
    print("ALL_DIAGRAMS_AND_CHARTS_GENERATED_OK")
