# -*- coding: utf-8 -*-
"""
Compose:
1. char_01_minh_sheet.png (1920x1080 Character Reference Sheet matching NEO & GS. K studio design)
2. 13 high-resolution 1920x1080 cinematic visual scenes (assets/scenes/scene_01.png .. scene_13.png)
   compositing real 3D-rendered NEO & GS. K sprites from their Character Reference Sheets
   with stylized MINH & bespoke 3D-perspective cinematic environments.
"""
import math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASE = Path(r"C:\Users\dlhch\.gemini\antigravity\scratch\CNN_CINEMATIC_PROJECT")
CHAR_DIR = BASE / "assets" / "characters"
SCENE_DIR = BASE / "assets" / "scenes"
SCENE_DIR.mkdir(parents=True, exist_ok=True)

W, H = 1920, 1080

# Colors (RGB)
DEEP_OCEAN = (8, 20, 38)
MIDNIGHT = (20, 35, 59)
ROYAL = (37, 99, 235)
CYAN = (34, 211, 238)
EMERALD = (52, 211, 153)
AMBER = (251, 191, 36)
CORAL = (248, 113, 113)
WHITE = (248, 250, 252)
SLATE = (148, 163, 184)


def load_font(size, bold=False, mono=False):
    if mono:
        paths = [r"C:\Windows\Fonts\consolab.ttf" if bold else r"C:\Windows\Fonts\consola.ttf",
                 r"C:\Windows\Fonts\segoeui.ttf"]
    else:
        paths = [r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
                 r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf"]
    for p in paths:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def make_gradient_bg(top_col, bot_col, glow_pts=None):
    y = np.linspace(0, 1, H)[:, None]
    bg = (1 - y) * np.array(top_col)[None, :] + y * np.array(bot_col)[None, :]
    arr = np.broadcast_to(bg[:, None, :], (H, W, 3)).astype(np.float32).copy()

    if glow_pts:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        for cx, cy, rx, ry, col, strength in glow_pts:
            dist2 = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
            mask = np.exp(-dist2 * 1.4) * strength
            for c in range(3):
                arr[:, :, c] += mask * col[c]

    arr = np.clip(arr, 0, 255).astype(np.uint8)
    return Image.fromarray(arr, "RGB").convert("RGBA")


def draw_perspective_grid(img, horizon_y=690, color=(34, 211, 238), alpha=45):
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    vp_x = W // 2
    # Horizontal perspective lines
    for i in range(1, 14):
        t = (i / 13.0) ** 1.75
        y = int(horizon_y + t * (H - horizon_y))
        a = int(alpha * (0.35 + 0.65 * t))
        d.line([(0, y), (W, y)], fill=(*color, a), width=1)
    # Radial perspective lines
    for k in range(-12, 13):
        bx = vp_x + k * 210
        d.line([(vp_x + k * 28, horizon_y), (bx, H)], fill=(*color, alpha), width=1)
    # Horizon glow line
    d.line([(0, horizon_y), (W, horizon_y)], fill=(*color, min(255, alpha * 2)), width=2)
    return Image.alpha_composite(img, overlay)


def add_particles(img, seed=42, count=55, color=CYAN):
    rng = np.random.default_rng(seed)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for _ in range(count):
        x = int(rng.integers(40, W - 40))
        y = int(rng.integers(40, H - 180))
        r = int(rng.integers(2, 6))
        a = int(rng.integers(35, 130))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(*color, a))
    ov = ov.filter(ImageFilter.GaussianBlur(1.2))
    return Image.alpha_composite(img, ov)


def extract_feathered_sprite(sheet_path, box_frac, target_h, feather=28, bg_thresh=None):
    """Crop a character region by fractional bbox (x0, y0, x1, y1) and feather edges smoothly."""
    im = Image.open(sheet_path).convert("RGBA")
    sw, sh = im.size
    crop = im.crop((int(box_frac[0] * sw), int(box_frac[1] * sh), int(box_frac[2] * sw), int(box_frac[3] * sh)))
    cw, ch = crop.size
    new_w = int(cw * target_h / ch)
    crop = crop.resize((new_w, target_h), Image.Resampling.LANCZOS)

    # Create smooth radial-rounded alpha mask + darken/suppress dark-navy studio edges
    arr = np.array(crop).astype(np.float32)
    yy, xx = np.mgrid[0:target_h, 0:new_w].astype(np.float32)
    # Edge feathering
    fx = np.minimum(xx / feather, (new_w - 1 - xx) / feather)
    fy = np.minimum(yy / feather, (target_h - 1 - yy) / feather)
    edge_mask = np.clip(np.minimum(fx, fy), 0.0, 1.0)
    # Also softly fade dark navy studio background pixels near the border
    if bg_thresh is not None:
        r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]
        # Studio bg is roughly RGB (14..32, 28..52, 50..82)
        bg_dist = np.sqrt((r - 20) ** 2 + (g - 38) ** 2 + (b - 62) ** 2)
        bg_alpha = np.clip((bg_dist - bg_thresh) / 36.0, 0.0, 1.0)
        # Keep interior solid, blend outer 35% softly with bg_alpha
        cx, cy = new_w / 2.0, target_h * 0.46
        rad = np.sqrt(((xx - cx) / (new_w * 0.46)) ** 2 + ((yy - cy) / (target_h * 0.48)) ** 2)
        outer = np.clip((rad - 0.52) / 0.48, 0.0, 1.0)
        combined = edge_mask * (1.0 - outer * (1.0 - bg_alpha))
    else:
        combined = edge_mask

    arr[:, :, 3] = np.clip(combined * 255.0, 0, 255)
    return Image.fromarray(arr.astype(np.uint8), "RGBA")


def draw_stylized_minh(canvas, cx, bottom_y, scale=1.0, facing="front", expression="curious", pose="stand"):
    """
    Draw a clean, modern, dignified stylized 3D-shaded portrait/figure of MINH:
    21yo Vietnamese male AI student, neat black hair, black rectangular glasses,
    navy hoodie (#182D4F) over white t-shirt, dark gray trousers, white sneakers.
    """
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    s = scale

    # Soft cyan rim-glow behind Minh
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dg = ImageDraw.Draw(glow)
    dg.ellipse([cx - 115 * s, bottom_y - 540 * s, cx + 115 * s, bottom_y - 80 * s], fill=(34, 211, 238, 38))
    glow = glow.filter(ImageFilter.GaussianBlur(28))
    canvas.alpha_composite(glow)

    # Legs / Dark gray trousers
    leg_top = bottom_y - 235 * s
    shoe_y = bottom_y - 26 * s
    d.rounded_rectangle([cx - 46 * s, leg_top, cx - 6 * s, shoe_y], radius=12 * s, fill=(51, 60, 74, 255), outline=(75, 88, 108, 255), width=2)
    d.rounded_rectangle([cx + 6 * s, leg_top, cx + 46 * s, shoe_y], radius=12 * s, fill=(44, 52, 66, 255), outline=(75, 88, 108, 255), width=2)

    # White sneakers
    d.rounded_rectangle([cx - 54 * s, shoe_y - 12 * s, cx - 2 * s, bottom_y], radius=12 * s, fill=(241, 245, 249, 255), outline=(148, 163, 184, 255), width=2)
    d.rounded_rectangle([cx + 2 * s, shoe_y - 12 * s, cx + 54 * s, bottom_y], radius=12 * s, fill=(241, 245, 249, 255), outline=(148, 163, 184, 255), width=2)
    d.line([(cx - 52 * s, bottom_y - 5 * s), (cx - 4 * s, bottom_y - 5 * s)], fill=(34, 211, 238, 180), width=max(2, int(3 * s)))
    d.line([(cx + 4 * s, bottom_y - 5 * s), (cx + 52 * s, bottom_y - 5 * s)], fill=(34, 211, 238, 180), width=max(2, int(3 * s)))

    # White t-shirt hem peeking below hoodie
    torso_top = bottom_y - 405 * s
    torso_bot = bottom_y - 222 * s
    d.rounded_rectangle([cx - 60 * s, torso_bot - 16 * s, cx + 60 * s, torso_bot + 10 * s], radius=8 * s, fill=(248, 250, 252, 255))

    # Navy blue hoodie torso
    d.rounded_rectangle([cx - 68 * s, torso_top, cx + 68 * s, torso_bot], radius=28 * s, fill=(22, 42, 74, 255), outline=(56, 108, 178, 220), width=2)
    # Hoodie front kangaroo pocket
    d.rounded_rectangle([cx - 42 * s, torso_bot - 68 * s, cx + 42 * s, torso_bot - 14 * s], radius=12 * s, fill=(17, 34, 60, 255), outline=(45, 80, 130, 200), width=2)
    # Hoodie drawstrings
    d.line([(cx - 14 * s, torso_top + 22 * s), (cx - 16 * s, torso_top + 72 * s)], fill=(226, 232, 240, 220), width=max(2, int(3 * s)))
    d.line([(cx + 14 * s, torso_top + 22 * s), (cx + 16 * s, torso_top + 72 * s)], fill=(226, 232, 240, 220), width=max(2, int(3 * s)))
    # White t-shirt crew collar peeking at neck
    d.pieslice([cx - 28 * s, torso_top - 12 * s, cx + 28 * s, torso_top + 32 * s], 0, 180, fill=(248, 250, 252, 255))

    # Arms
    if pose == "gesture":
        # Left arm relaxed, right arm gesturing toward hologram
        d.rounded_rectangle([cx - 96 * s, torso_top + 10 * s, cx - 58 * s, torso_bot - 10 * s], radius=18 * s, fill=(20, 38, 68, 255), outline=(56, 108, 178, 180), width=2)
        d.line([(cx + 56 * s, torso_top + 28 * s), (cx + 118 * s, torso_top - 4 * s)], fill=(26, 48, 84, 255), width=int(30 * s))
        d.ellipse([cx + 106 * s, torso_top - 22 * s, cx + 134 * s, torso_top + 6 * s], fill=(235, 195, 165, 255))
    else:
        d.rounded_rectangle([cx - 94 * s, torso_top + 12 * s, cx - 58 * s, torso_bot - 6 * s], radius=18 * s, fill=(20, 38, 68, 255), outline=(56, 108, 178, 180), width=2)
        d.rounded_rectangle([cx + 58 * s, torso_top + 12 * s, cx + 94 * s, torso_bot - 6 * s], radius=18 * s, fill=(24, 46, 80, 255), outline=(56, 108, 178, 180), width=2)
        d.ellipse([cx - 88 * s, torso_bot - 14 * s, cx - 64 * s, torso_bot + 10 * s], fill=(235, 195, 165, 255))
        d.ellipse([cx + 64 * s, torso_bot - 14 * s, cx + 88 * s, torso_bot + 10 * s], fill=(235, 195, 165, 255))

    # Neck
    head_cy = torso_top - 52 * s
    d.rounded_rectangle([cx - 16 * s, torso_top - 22 * s, cx + 16 * s, torso_top + 10 * s], radius=6 * s, fill=(224, 180, 148, 255))

    # Head
    hrx, hry = 42 * s, 50 * s
    d.ellipse([cx - hrx, head_cy - hry, cx + hrx, head_cy + hry], fill=(238, 198, 168, 255), outline=(210, 165, 134, 255), width=2)

    # Neat black hair
    d.chord([cx - 46 * s, head_cy - 58 * s, cx + 46 * s, head_cy + 16 * s], 188, 355, fill=(18, 24, 34, 255))
    d.polygon([
        (cx - 42 * s, head_cy - 18 * s),
        (cx - 26 * s, head_cy - 48 * s),
        (cx + 12 * s, head_cy - 54 * s),
        (cx + 42 * s, head_cy - 22 * s),
        (cx + 36 * s, head_cy - 14 * s),
        (cx + 8 * s, head_cy - 32 * s),
        (cx - 28 * s, head_cy - 26 * s),
    ], fill=(24, 32, 46, 255))

    # Eyes & Eyebrows
    ex_off = 4 * s if facing == "right" else (-4 * s if facing == "left" else 0)
    eye_y = head_cy - 4 * s
    for sx in (-17 * s, 17 * s):
        ex = cx + sx + ex_off
        d.ellipse([ex - 5 * s, eye_y - 4 * s, ex + 5 * s, eye_y + 4 * s], fill=(22, 28, 38, 255))
        d.ellipse([ex - 2 * s, eye_y - 3 * s, ex + 1 * s, eye_y], fill=(248, 250, 252, 230))
        # Eyebrow
        brow_y = eye_y - 12 * s
        d.line([(ex - 10 * s, brow_y), (ex + 10 * s, brow_y - (2 * s if expression == "curious" else 0))],
               fill=(20, 26, 36, 255), width=max(2, int(3 * s)))

    # Black rectangular glasses (signature feature!)
    gw, gh = 26 * s, 17 * s
    for sx in (-17 * s, 17 * s):
        gx = cx + sx + ex_off
        d.rounded_rectangle([gx - gw / 2, eye_y - gh / 2, gx + gw / 2, eye_y + gh / 2],
                            radius=4 * s, fill=(34, 211, 238, 22), outline=(15, 23, 42, 255), width=max(2, int(3.2 * s)))
    # Glasses bridge
    d.line([(cx - 4 * s + ex_off, eye_y), (cx + 4 * s + ex_off, eye_y)], fill=(15, 23, 42, 255), width=max(2, int(3 * s)))

    # Mouth
    my = head_cy + 22 * s
    if expression == "smile":
        d.arc([cx - 13 * s + ex_off, my - 8 * s, cx + 13 * s + ex_off, my + 8 * s], 10, 170, fill=(140, 78, 66, 255), width=max(2, int(2.8 * s)))
    elif expression == "focused":
        d.line([(cx - 10 * s + ex_off, my + 2 * s), (cx + 10 * s + ex_off, my + 2 * s)], fill=(140, 78, 66, 255), width=max(2, int(2.5 * s)))
    else:
        d.arc([cx - 10 * s + ex_off, my - 5 * s, cx + 10 * s + ex_off, my + 6 * s], 15, 165, fill=(140, 78, 66, 255), width=max(2, int(2.5 * s)))

    canvas.alpha_composite(ov)


def build_minh_character_sheet():
    bg = make_gradient_bg(DEEP_OCEAN, MIDNIGHT, glow_pts=[
        (420, 560, 420, 420, (25, 65, 130), 0.35),
        (1520, 460, 320, 320, (34, 211, 238), 0.14),
    ])
    d = ImageDraw.Draw(bg)
    # Subtle blueprint grid
    for x in range(0, W, 60):
        d.line([(x, 0), (x, H)], fill=(34, 211, 238, 16), width=1)
    for y in range(0, H, 60):
        d.line([(0, y), (W, y)], fill=(34, 211, 238, 16), width=1)

    # Header
    f_title = load_font(56, bold=True)
    f_sub = load_font(22)
    f_lbl = load_font(26, bold=True)
    f_sm = load_font(18)
    d.text((70, 52), "MINH — AI STUDENT", font=f_title, fill=WHITE)
    d.text((72, 118), "UNIVERSITY AI LAB • AGE 21 • CHARACTER REFERENCE SHEET (ILLUSTRATED CONCEPT)", font=f_sub, fill=SLATE)
    d.line([(70, 156), (920, 156)], fill=(*CYAN, 180), width=3)

    # 3 Turnaround stands
    views = [(280, "FRONT", "front", "curious", "stand"),
             (660, "3/4 VIEW", "right", "smile", "gesture"),
             (1040, "SIDE / FOCUS", "left", "focused", "stand")]
    for vx, vlbl, fac, exp, pos in views:
        d.ellipse([vx - 110, 880, vx + 110, 924], fill=(34, 211, 238, 28), outline=(*CYAN, 120), width=2)
        draw_stylized_minh(bg, vx, 900, scale=1.28, facing=fac, expression=exp, pose=pos)
        d.text((vx, 956), vlbl, font=f_lbl, fill=WHITE, anchor="mm")

    # Right panel: Expression Matrix + Color Swatches
    d.rounded_rectangle([1310, 70, 1850, 740], radius=22, fill=(14, 28, 48, 220), outline=(*CYAN, 130), width=2)
    d.text((1345, 96), "EXPRESSION & PROFILE", font=load_font(24, bold=True), fill=CYAN)

    exps = [("CURIOUS / OBSERVING", "curious", 250),
            ("FOCUSED / CODING", "focused", 440),
            ("CONFIDENT SMILE", "smile", 630)]
    for elbl, ekind, ey in exps:
        d.rounded_rectangle([1345, ey - 85, 1815, ey + 78], radius=16, fill=(10, 22, 40, 240), outline=(45, 75, 118, 220), width=2)
        # Mini portrait head
        draw_stylized_minh(bg, 1435, ey + 280, scale=0.68, facing="front", expression=ekind, pose="stand")
        # Clip cleanly below card
        d.rectangle([1345, ey + 80, 1815, ey + 340], fill=(14, 28, 48, 255))
        d.rounded_rectangle([1345, ey - 85, 1815, ey + 78], radius=16, outline=(45, 75, 118, 220), width=2)
        d.text((1535, ey - 22), elbl, font=load_font(20, bold=True), fill=WHITE)
        d.text((1535, ey + 14), "Navy hoodie • Black glasses\nNeat black hair • White tee", font=f_sm, fill=SLATE)

    # Color specifications box
    d.rounded_rectangle([1310, 775, 1850, 1005], radius=22, fill=(14, 28, 48, 220), outline=(*CYAN, 130), width=2)
    d.text((1345, 800), "COLOR SPECIFICATIONS", font=load_font(22, bold=True), fill=CYAN)
    swatches = [("#081426", DEEP_OCEAN), ("#14233B", MIDNIGHT), ("#2563EB", ROYAL), ("#F8FAFC", WHITE), ("#22D3EE", CYAN)]
    for i, (hx, rgb) in enumerate(swatches):
        sx = 1380 + i * 100
        d.ellipse([sx - 30, 865, sx + 30, 925], fill=rgb, outline=WHITE, width=2)
        d.text((sx, 955), hx, font=load_font(15, mono=True), fill=SLATE, anchor="mm")

    bg.convert("RGB").save(CHAR_DIR / "char_01_minh_sheet.png", quality=95)


def draw_landscape_card(d, x, y, w, h, kind, label):
    """Draw a clean stylized natural vista card (NOT childish cartoon, refined atmospheric art)."""
    palettes = {
        "buildings": ((22, 42, 82), (48, 86, 152), (18, 30, 52), ROYAL),
        "forest": ((10, 44, 38), (22, 92, 68), (8, 32, 26), EMERALD),
        "glacier": ((18, 58, 84), (110, 200, 232), (210, 240, 250), CYAN),
        "mountain": ((30, 38, 72), (82, 98, 148), (220, 228, 242), (129, 140, 248)),
        "sea": ((10, 58, 96), (26, 148, 198), (14, 96, 148), (14, 165, 233)),
        "street": ((34, 38, 62), (96, 76, 68), (28, 34, 48), AMBER),
    }
    sky, mid, fg, acc = palettes[kind]
    d.rounded_rectangle([x, y, x + w, y + h], radius=14, fill=(*sky, 240), outline=(*acc, 235), width=3)
    # Horizon band
    d.rectangle([x + 3, y + int(h * 0.48), x + w - 3, y + h - 38], fill=(*mid, 210))
    if kind == "buildings":
        for bx, bh in [(0.12, 0.48), (0.30, 0.62), (0.50, 0.55), (0.68, 0.68), (0.82, 0.44)]:
            d.rectangle([x + w * bx, y + h * (0.82 - bh * 0.7), x + w * (bx + 0.13), y + h - 36], fill=(*fg, 255), outline=(*CYAN, 90), width=1)
    elif kind == "forest":
        for tx in np.linspace(0.10, 0.88, 7):
            cx = x + w * tx
            d.polygon([(cx, y + h * 0.28), (cx - w * 0.09, y + h - 36), (cx + w * 0.09, y + h - 36)], fill=(*fg, 245))
    elif kind == "glacier":
        d.polygon([(x + 6, y + h - 36), (x + w * 0.35, y + h * 0.25), (x + w * 0.62, y + h * 0.46), (x + w * 0.85, y + h * 0.22), (x + w - 6, y + h - 36)], fill=(*fg, 230))
    elif kind == "mountain":
        d.polygon([(x + 6, y + h - 36), (x + w * 0.42, y + h * 0.20), (x + w * 0.78, y + h - 36)], fill=(45, 56, 86, 255))
        d.polygon([(x + w * 0.32, y + h * 0.36), (x + w * 0.42, y + h * 0.20), (x + w * 0.51, y + h * 0.36)], fill=(*fg, 245))
        d.polygon([(x + w * 0.45, y + h - 36), (x + w * 0.75, y + h * 0.30), (x + w - 6, y + h - 36)], fill=(35, 44, 70, 255))
    elif kind == "sea":
        for wy in range(int(y + h * 0.52), y + h - 38, 12):
            d.line([(x + 12, wy), (x + w - 12, wy)], fill=(186, 230, 253, 140), width=2)
    elif kind == "street":
        d.polygon([(x + w * 0.42, y + h * 0.48), (x + w * 0.58, y + h * 0.48), (x + w * 0.86, y + h - 36), (x + w * 0.14, y + h - 36)], fill=(*fg, 255))
        d.line([(x + w * 0.5, y + h * 0.52), (x + w * 0.5, y + h - 42)], fill=(*AMBER, 220), width=3)
    # Bottom label bar
    d.rectangle([x + 3, y + h - 38, x + w - 3, y + h - 3], fill=(8, 20, 38, 235))
    d.text((x + w / 2, y + h - 20), label.upper(), font=load_font(18, bold=True, mono=True), fill=WHITE, anchor="mm")


def build_all_13_scenes():
    neo_path = CHAR_DIR / "char_02_neo_sheet.jpg"
    gsk_path = CHAR_DIR / "char_03_gsk_sheet.jpg"

    # Extract crisp 3D sprites from AI-rendered character reference sheets!
    # NEO sheet: Front (0.04..0.26, 0.26..0.85), 3/4 with hologram (0.27..0.48, 0.26..0.85)
    neo_front = extract_feathered_sprite(neo_path, (0.03, 0.27, 0.26, 0.83), target_h=340, feather=24, bg_thresh=24)
    neo_34 = extract_feathered_sprite(neo_path, (0.27, 0.27, 0.49, 0.83), target_h=360, feather=24, bg_thresh=24)
    neo_small = neo_34.resize((int(neo_34.width * 0.72), int(neo_34.height * 0.72)), Image.Resampling.LANCZOS)

    # GS. K sheet: Front (0.10..0.26, 0.15..0.91), 3/4 holding tablet (0.33..0.51, 0.15..0.91)
    gsk_tablet = extract_feathered_sprite(gsk_path, (0.32, 0.15, 0.51, 0.90), target_h=650, feather=28, bg_thresh=20)
    gsk_front = extract_feathered_sprite(gsk_path, (0.09, 0.15, 0.26, 0.90), target_h=640, feather=28, bg_thresh=20)

    def paste_rgba(base, sprite, x, y):
        base.alpha_composite(sprite, (int(x), int(y)))

    # ------------------------------------------------------------------
    # SCENE 01: OPENING JOURNEY (Dawn panoramic AI Lab window + Minh + NEO)
    # ------------------------------------------------------------------
    s1 = make_gradient_bg((12, 26, 52), DEEP_OCEAN, glow_pts=[
        (1320, 420, 620, 360, AMBER, 0.55),
        (1060, 560, 500, 260, CYAN, 0.22),
    ])
    d = ImageDraw.Draw(s1)
    # Panoramic glass window frame
    d.rounded_rectangle([140, 90, 1780, 780], radius=18, fill=(14, 34, 62, 160), outline=(*CYAN, 160), width=4)
    # Distant layered mountains, forest, sea, city skyline outside glass
    d.polygon([(144, 776), (520, 340), (880, 620), (1240, 290), (1776, 776)], fill=(26, 46, 82, 235))
    d.polygon([(144, 776), (380, 520), (760, 680), (1120, 480), (1560, 630), (1776, 776)], fill=(16, 54, 68, 220))
    # Shimmering horizon sea reflection
    d.rectangle([144, 640, 1776, 776], fill=(14, 48, 84, 185))
    for r in range(12):
        d.line([(960 - r * 35, 650 + r * 10), (1580 + r * 12, 650 + r * 10)], fill=(*AMBER, max(20, 140 - r * 10)), width=3)
    # Window vertical glass mullions
    for mx in (640, 1280):
        d.line([(mx, 92), (mx, 778)], fill=(12, 28, 52, 210), width=8)
    s1 = draw_perspective_grid(s1, horizon_y=780, color=CYAN, alpha=50)
    s1 = add_particles(s1, seed=1, count=65, color=AMBER)
    draw_stylized_minh(s1, 610, 980, scale=1.22, facing="right", expression="curious", pose="stand")
    paste_rgba(s1, neo_34, 830, 390)
    s1.convert("RGB").save(SCENE_DIR / "scene_01.png")

    # ------------------------------------------------------------------
    # SCENE 02: THE MISSION (GS. K + Hologram table with 6 classes + Minh + NEO)
    # ------------------------------------------------------------------
    s2 = make_gradient_bg(DEEP_OCEAN, MIDNIGHT, glow_pts=[
        (960, 560, 560, 260, CYAN, 0.30),
        (460, 460, 300, 360, ROYAL, 0.20),
    ])
    s2 = draw_perspective_grid(s2, horizon_y=740, color=CYAN, alpha=45)
    paste_rgba(s2, gsk_tablet, 1300, 240)
    draw_stylized_minh(s2, 340, 960, scale=1.18, facing="right", expression="focused", pose="stand")
    paste_rgba(s2, neo_small, 510, 360)
    d = ImageDraw.Draw(s2)
    # Central Hologram table
    d.polygon([(560, 820), (1360, 820), (1480, 960), (440, 960)], fill=(14, 34, 62, 225), outline=(*CYAN, 200), width=3)
    d.ellipse([650, 775, 1270, 865], fill=(34, 211, 238, 40), outline=(*CYAN, 180), width=2)
    # 6 floating holographic landscape cards above table
    cls6 = ["buildings", "forest", "glacier", "mountain", "sea", "street"]
    for i, ck in enumerate(cls6):
        row, col = divmod(i, 3)
        cx = 640 + col * 220
        cy = 240 + row * 215
        draw_landscape_card(d, cx, cy, 195, 185, ck, ck)
    s2 = add_particles(s2, seed=2, count=45, color=CYAN)
    s2.convert("RGB").save(SCENE_DIR / "scene_02.png")

    # ------------------------------------------------------------------
    # SCENE 03: WORLD OF SIX SCENES (Curved 6-portal simulation hall)
    # ------------------------------------------------------------------
    s3 = make_gradient_bg((6, 18, 36), MIDNIGHT, glow_pts=[
        (960, 440, 760, 320, ROYAL, 0.25),
        (960, 780, 620, 220, CYAN, 0.22),
    ])
    s3 = draw_perspective_grid(s3, horizon_y=700, color=CYAN, alpha=55)
    d = ImageDraw.Draw(s3)
    # 6 grand curved portals across the hall
    for i, ck in enumerate(cls6):
        px = 95 + i * 292
        py = 180 + abs(i - 2.5) * 28
        draw_landscape_card(d, px, int(py), 264, 370, ck, f"#{i} {ck}")
        # Reflective cyan floor light under each portal
        d.ellipse([px + 30, 735, px + 234, 775], fill=(34, 211, 238, 32))
    draw_stylized_minh(s3, 830, 1020, scale=1.08, facing="front", expression="curious", pose="gesture")
    paste_rgba(s3, neo_front.resize((220, 260), Image.Resampling.LANCZOS), 1020, 590)
    s3 = add_particles(s3, seed=3, count=50, color=CYAN)
    s3.convert("RGB").save(SCENE_DIR / "scene_03.png")

    # ------------------------------------------------------------------
    # SCENE 04: DATA FACTORY (Elevated Cyan Conveyor Pipeline)
    # ------------------------------------------------------------------
    s4 = make_gradient_bg(DEEP_OCEAN, (16, 30, 52), glow_pts=[
        (960, 520, 820, 240, CYAN, 0.26),
        (1500, 460, 340, 260, EMERALD, 0.18),
    ])
    s4 = draw_perspective_grid(s4, horizon_y=760, color=CYAN, alpha=40)
    d = ImageDraw.Draw(s4)
    # Conveyor glowing track
    d.rounded_rectangle([80, 560, 1840, 620], radius=24, fill=(14, 42, 74, 230), outline=(*CYAN, 230), width=3)
    for x in range(130, 1800, 90):
        d.polygon([(x, 580), (x + 28, 590), (x, 600)], fill=(*CYAN, 180))
    stations = [
        (140, "DECODE RGB", "3 Channels", ROYAL),
        (490, "RESIZE", "150 × 150", CYAN),
        (840, "SPLIT 80/20", "Stratified", EMERALD),
        (1190, "BATCH 32", "Prefetch", "#38BDF8"),
        (1540, "RESCALE 1/255", "Inside Model", AMBER),
    ]
    for sx, st, sb, col in stations:
        rgb = col if isinstance(col, tuple) else (56, 189, 248)
        d.rounded_rectangle([sx, 270, sx + 260, 540], radius=18, fill=(12, 26, 48, 220), outline=(*rgb, 230), width=3)
        d.text((sx + 130, 325), st, font=load_font(24, bold=True), fill=rgb, anchor="mm")
        d.text((sx + 130, 368), sb, font=load_font(20, mono=True), fill=WHITE, anchor="mm")
        draw_landscape_card(d, sx + 48, 398, 164, 122, "mountain", "150x150x3")
    draw_stylized_minh(s4, 260, 1020, scale=0.95, facing="right", expression="focused", pose="gesture")
    paste_rgba(s4, neo_small, 1520, 650)
    s4.convert("RGB").save(SCENE_DIR / "scene_04.png")

    # ------------------------------------------------------------------
    # SCENE 05: AUGMENTATION LAB (Warm Amber Optical Chamber)
    # ------------------------------------------------------------------
    s5 = make_gradient_bg((16, 22, 42), DEEP_OCEAN, glow_pts=[
        (960, 480, 580, 340, AMBER, 0.34),
        (460, 500, 340, 300, CYAN, 0.16),
    ])
    s5 = draw_perspective_grid(s5, horizon_y=770, color=AMBER, alpha=38)
    d = ImageDraw.Draw(s5)
    # Glowing optical rings
    for r in (210, 310, 410):
        d.ellipse([960 - r, 450 - r * 0.65, 960 + r, 450 + r * 0.65], outline=(*AMBER, 95), width=2)
    # Original center + 3 transformed copies
    draw_landscape_card(d, 825, 315, 270, 250, "forest", "ORIGINAL")
    draw_landscape_card(d, 410, 210, 230, 210, "forest", "FLIP HORIZ")
    draw_landscape_card(d, 1280, 210, 230, 210, "forest", "ROTATE 0.08")
    draw_landscape_card(d, 1280, 480, 230, 210, "forest", "ZOOM 0.10")
    for tx, ty in [(640, 315), (1280, 315), (1280, 565)]:
        d.line([(960, 440), (tx, ty)], fill=(*AMBER, 190), width=3)
    draw_stylized_minh(s5, 270, 990, scale=1.12, facing="right", expression="curious", pose="stand")
    paste_rgba(s5, neo_34, 1520, 480)
    s5 = add_particles(s5, seed=5, count=55, color=AMBER)
    s5.convert("RGB").save(SCENE_DIR / "scene_05.png")

    # ------------------------------------------------------------------
    # SCENE 06: INSIDE CNN (Macro 3D Pixel Matrix + Glowing 3x3 Kernel)
    # ------------------------------------------------------------------
    s6 = make_gradient_bg((6, 16, 34), MIDNIGHT, glow_pts=[
        (960, 460, 540, 300, AMBER, 0.28),
        (960, 620, 720, 260, CYAN, 0.28),
    ])
    d = ImageDraw.Draw(s6)
    # Expansive 3D pixel cube grid
    rng = np.random.default_rng(42)
    ox, oy = 470, 230
    cell = 78
    for r in range(6):
        for c in range(12):
            v = int(rng.integers(18, 235))
            in_k = (1 <= r <= 3 and 3 <= c <= 5)
            fc = (min(255, v // 2 + 45), min(255, v // 2 + 95), min(255, v // 2 + 125), 220) if not in_k else (251, 191, 36, 175)
            ec = AMBER if in_k else (34, 211, 238, 120)
            d.rounded_rectangle([ox + c * cell, oy + r * cell, ox + (c + 1) * cell - 8, oy + (r + 1) * cell - 8],
                                radius=8, fill=fc, outline=ec, width=3 if in_k else 1)
            d.text((ox + c * cell + 35, oy + r * cell + 35), str(v), font=load_font(20, bold=True, mono=True), fill=WHITE, anchor="mm")
    # Highlighted 3x3 Kernel bounding frame
    d.rounded_rectangle([ox + 3 * cell - 8, oy + 1 * cell - 8, ox + 6 * cell, oy + 4 * cell], radius=12, outline=AMBER, width=6)
    d.text((ox + 4.5 * cell, oy + 0.55 * cell), "SLIDING KERNEL 3×3  (padding='same')", font=load_font(24, bold=True, mono=True), fill=AMBER, anchor="mm")
    # Floating Feature Map + ReLU + MaxPool beams right
    d.rounded_rectangle([1470, 220, 1830, 720], radius=18, fill=(12, 30, 56, 225), outline=EMERALD, width=3)
    d.text((1650, 270), "FEATURE MAP", font=load_font(24, bold=True), fill=EMERALD, anchor="mm")
    d.text((1650, 325), "Conv2D 3×3\n↓\nBatchNorm\n↓\nReLU(z)=max(0,z)\n↓\nMaxPool 2×2\nfloor(H/2)", font=load_font(22, mono=True), fill=WHITE, anchor="ma", align="center")
    # Miniaturized Minh & NEO standing in foreground observing
    draw_stylized_minh(s6, 230, 1020, scale=1.08, facing="right", expression="curious", pose="gesture")
    paste_rgba(s6, neo_small, 290, 560)
    s6 = add_particles(s6, seed=6, count=60, color=CYAN)
    s6.convert("RGB").save(SCENE_DIR / "scene_06.png")

    # ------------------------------------------------------------------
    # SCENE 07: BUILDING THE AI BRAIN (CLIMAX — 4 Holographic CNN Blocks!)
    # ------------------------------------------------------------------
    s7 = make_gradient_bg((8, 18, 38), (16, 30, 56), glow_pts=[
        (960, 440, 720, 340, AMBER, 0.30),
        (960, 540, 860, 280, CYAN, 0.32),
        (1620, 480, 280, 260, EMERALD, 0.28),
    ])
    s7 = draw_perspective_grid(s7, horizon_y=770, color=CYAN, alpha=50)
    d = ImageDraw.Draw(s7)
    # 4 monumental shrinking-height / thickening-depth translucent holographic 3D blocks
    blocks = [
        (360, 200, 110, 460, CYAN, "BLOCK 1", "75×75×32", 3),
        (610, 250, 145, 360, (56, 189, 248), "BLOCK 2", "37×37×64", 4),
        (890, 300, 185, 260, ROYAL, "BLOCK 3", "18×18×128", 5),
        (1205, 345, 225, 175, (129, 140, 248), "BLOCK 4", "9×9×256", 6),
    ]
    for bx, by, bw, bh, col, bname, bsh, layers_n in blocks:
        for k in range(layers_n):
            ov_blk = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            db = ImageDraw.Draw(ov_blk)
            off = k * 14
            db.rounded_rectangle([bx + off, by - off * 0.4, bx + bw + off, by + bh - off * 0.4],
                                 radius=12, fill=(*col, 34 + k * 12), outline=(*col, 225), width=2)
            s7 = Image.alpha_composite(s7, ov_blk)
        d = ImageDraw.Draw(s7)
        d.text((bx + bw / 2 + layers_n * 6, by + bh + 34), bname, font=load_font(22, bold=True), fill=col, anchor="mm")
        d.text((bx + bw / 2 + layers_n * 6, by + bh + 64), bsh, font=load_font(20, mono=True), fill=WHITE, anchor="mm")

    # GAP sphere -> Dense 256 -> 6 Softmax nodes
    d.ellipse([1560, 380, 1690, 510], fill=(*EMERALD, 90), outline=EMERALD, width=4)
    d.text((1625, 445), "GAP\n256", font=load_font(22, bold=True, mono=True), fill=WHITE, anchor="mm", align="center")
    for i in range(6):
        ny = 250 + i * 76
        d.line([(1690, 445), (1785, ny)], fill=(*EMERALD, 180), width=2)
        d.ellipse([1780, ny - 20, 1820, ny + 20], fill=(*AMBER, 220), outline=WHITE, width=2)
    draw_stylized_minh(s7, 185, 1020, scale=1.12, facing="right", expression="smile", pose="gesture")
    paste_rgba(s7, neo_small, 1460, 620)
    s7 = add_particles(s7, seed=7, count=75, color=AMBER)
    s7.convert("RGB").save(SCENE_DIR / "scene_07.png")

    # ------------------------------------------------------------------
    # SCENE 08: SECRETS OF EACH BLOCK (NEO exploding conv_block layers)
    # ------------------------------------------------------------------
    s8 = make_gradient_bg(DEEP_OCEAN, MIDNIGHT, glow_pts=[
        (980, 480, 620, 320, CYAN, 0.28),
        (460, 460, 320, 280, ROYAL, 0.22),
    ])
    s8 = draw_perspective_grid(s8, horizon_y=780, color=CYAN, alpha=40)
    paste_rgba(s8, neo_34, 140, 350)
    d = ImageDraw.Draw(s8)
    # Projection beam from NEO
    d.polygon([(430, 580), (620, 200), (1440, 200), (1440, 740), (620, 740)], fill=(34, 211, 238, 18))
    # Exploded plates
    plates = [
        ("Conv2D 3×3\nuse_bias=False", ROYAL),
        ("BatchNorm", CYAN),
        ("ReLU", EMERALD),
        ("Conv2D 3×3\n+ BN + ReLU", (56, 189, 248)),
        ("MaxPool 2×2", (129, 140, 248)),
        ("Dropout(d)", AMBER),
    ]
    for i, (pl, col) in enumerate(plates):
        px = 580 + i * 145
        py = 250 + (i % 2) * 24
        d.rounded_rectangle([px, py, px + 128, py + 410], radius=16, fill=(*col, 48), outline=(*col, 245), width=3)
        d.text((px + 64, py + 205), pl, font=load_font(19, bold=True), fill=WHITE, anchor="mm", align="center")
    draw_stylized_minh(s8, 1680, 1000, scale=1.14, facing="left", expression="curious", pose="stand")
    s8.convert("RGB").save(SCENE_DIR / "scene_08.png")

    # ------------------------------------------------------------------
    # SCENE 09: IDEA TO CODE (Workstation with REAL notebook code!)
    # ------------------------------------------------------------------
    s9 = make_gradient_bg((8, 16, 32), MIDNIGHT, glow_pts=[
        (1060, 440, 580, 320, ROYAL, 0.28),
        (560, 620, 320, 220, AMBER, 0.18),
    ])
    d = ImageDraw.Draw(s9)
    # Wide dark-glass developer monitor showing REAL 01_Custom_CNN.ipynb code
    d.rounded_rectangle([540, 120, 1810, 820], radius=24, fill=(10, 19, 36, 245), outline=(*CYAN, 220), width=4)
    d.rectangle([544, 124, 1806, 178], fill=(18, 34, 60, 255))
    for i, c in enumerate([(248, 113, 113), AMBER, EMERALD]):
        d.ellipse([576 + i * 28, 142, 594 + i * 28, 160], fill=c)
    d.text((690, 151), "01_Custom_CNN.ipynb — TensorFlow / Keras Functional API", font=load_font(20, mono=True), fill=SLATE, anchor="lm")
    code_lines = [
        ("def conv_block(x, f, d):", CYAN),
        ("    for _ in range(2):", WHITE),
        ('        x = L.Conv2D(f, 3, padding="same", use_bias=False)(x)', EMERALD),
        ("        x = L.BatchNormalization()(x)", WHITE),
        ("        x = L.ReLU()(x)", WHITE),
        ("    return L.Dropout(d)(L.MaxPooling2D(2)(x))", AMBER),
        ("", WHITE),
        ("def build(use_aug):", CYAN),
        ("    inp = tf.keras.Input((*SIZE, 3)); x = inp", WHITE),
        ("    if use_aug: x = augmentation()(x)", AMBER),
        ("    x = L.Rescaling(1/255)(x)", EMERALD),
        ("    for f, d in zip([32, 64, 128, 256], [.1, .15, .2, .25]):", WHITE),
        ("        x = conv_block(x, f, d)", CYAN),
        ("    x = L.GlobalAveragePooling2D()(x)", EMERALD),
        ('    x = L.Dense(256, activation="relu")(x)', WHITE),
        ("    x = L.Dropout(.4)(x)", AMBER),
        ('    return tf.keras.Model(inp, L.Dense(6, activation="softmax")(x))', CYAN),
    ]
    f_code = load_font(24, mono=True)
    for i, (line, col) in enumerate(code_lines):
        d.text((585, 208 + i * 34), line, font=f_code, fill=col)
    draw_stylized_minh(s9, 250, 1020, scale=1.18, facing="right", expression="focused", pose="stand")
    paste_rgba(s9, neo_small, 310, 210)
    s9.convert("RGB").save(SCENE_DIR / "scene_09.png")

    # ------------------------------------------------------------------
    # SCENE 10: TRAINING (Forward Cyan & Backprop Amber Waves)
    # ------------------------------------------------------------------
    s10 = make_gradient_bg(DEEP_OCEAN, MIDNIGHT, glow_pts=[
        (600, 420, 520, 260, CYAN, 0.30),
        (1320, 480, 520, 260, AMBER, 0.28),
    ])
    s10 = draw_perspective_grid(s10, horizon_y=770, color=CYAN, alpha=42)
    d = ImageDraw.Draw(s10)
    # Glowing wave ribbons
    xs = np.linspace(180, 1740, 180)
    fwd_pts = [(int(x), int(360 + 48 * math.sin(x / 110.0))) for x in xs]
    bwd_pts = [(int(x), int(530 - 48 * math.sin(x / 110.0 + 0.9))) for x in xs]
    d.line(fwd_pts, fill=(*CYAN, 230), width=7)
    d.line(bwd_pts, fill=(*AMBER, 230), width=7)
    # 4 glowing nodes along waves
    for i, nx in enumerate([440, 780, 1120, 1460]):
        d.ellipse([nx - 56, 390, nx + 56, 502], fill=(16, 36, 66, 230), outline=CYAN if i < 2 else AMBER, width=4)
        d.text((nx, 446), f"B{i+1}\n{[32,64,128,256][i]}", font=load_font(22, bold=True, mono=True), fill=WHITE, anchor="mm", align="center")
    d.text((960, 260), "FORWARD PROPAGATION  →  Sparse Categorical Crossentropy", font=load_font(26, bold=True), fill=CYAN, anchor="mm")
    d.text((960, 625), "←  BACKPROPAGATION  (Adam lr=0.001  |  3 Callbacks giám sát val_loss)", font=load_font(26, bold=True), fill=AMBER, anchor="mm")
    draw_stylized_minh(s10, 210, 1020, scale=1.08, facing="right", expression="focused", pose="stand")
    paste_rgba(s10, neo_small, 1550, 590)
    s10 = add_particles(s10, seed=10, count=70, color=CYAN)
    s10.convert("RGB").save(SCENE_DIR / "scene_10.png")

    # ------------------------------------------------------------------
    # SCENE 11: PARALLEL EXPERIMENT (System A Royal Blue vs System B Emerald)
    # ------------------------------------------------------------------
    s11 = make_gradient_bg(DEEP_OCEAN, MIDNIGHT, glow_pts=[
        (460, 460, 420, 300, ROYAL, 0.34),
        (1460, 460, 420, 300, EMERALD, 0.30),
        (960, 360, 280, 220, AMBER, 0.22),
    ])
    s11 = draw_perspective_grid(s11, horizon_y=780, color=CYAN, alpha=40)
    d = ImageDraw.Draw(s11)
    # Left Bay A
    d.rounded_rectangle([110, 180, 740, 740], radius=24, fill=(14, 30, 62, 210), outline=ROYAL, width=4)
    d.text((425, 240), "HỆ THỐNG A — BASELINE", font=load_font(30, bold=True), fill=(96, 165, 250), anchor="mm")
    d.text((425, 290), "Custom CNN (use_aug = False)", font=load_font(22, mono=True), fill=WHITE, anchor="mm")
    for k in range(4):
        d.rounded_rectangle([190 + k * 115, 360 + k * 25, 280 + k * 115, 650 - k * 25], radius=10, fill=(37, 99, 235, 95), outline=(96, 165, 250), width=2)
    # Right Bay B
    d.rounded_rectangle([1180, 180, 1810, 740], radius=24, fill=(10, 38, 42, 210), outline=EMERALD, width=4)
    d.text((1495, 240), "HỆ THỐNG B — AUGMENTATION", font=load_font(30, bold=True), fill=EMERALD, anchor="mm")
    d.text((1495, 290), "Custom CNN (use_aug = True)", font=load_font(22, mono=True), fill=WHITE, anchor="mm")
    for k in range(4):
        d.rounded_rectangle([1260 + k * 115, 360 + k * 25, 1350 + k * 115, 650 - k * 25], radius=10, fill=(52, 211, 153, 95), outline=EMERALD, width=2)
    # Central honest standby console
    d.rounded_rectangle([790, 290, 1130, 520], radius=18, fill=(40, 28, 14, 235), outline=AMBER, width=3)
    d.text((960, 355), "TRẠNG THÁI ĐỐI CHỨNG", font=load_font(22, bold=True), fill=AMBER, anchor="mm")
    d.text((960, 425), "CHƯA CÓ KẾT QUẢ\nTHỰC NGHIỆM", font=load_font(26, bold=True), fill=WHITE, anchor="mm", align="center")
    draw_stylized_minh(s11, 900, 1020, scale=1.02, facing="front", expression="focused", pose="stand")
    paste_rgba(s11, neo_small, 1000, 610)
    s11.convert("RGB").save(SCENE_DIR / "scene_11.png")

    # ------------------------------------------------------------------
    # SCENE 12: FINAL CHALLENGE (GS. K + Independent seg_test + 6x6 Matrix)
    # ------------------------------------------------------------------
    s12 = make_gradient_bg(DEEP_OCEAN, MIDNIGHT, glow_pts=[
        (960, 500, 520, 300, CYAN, 0.24),
        (1420, 460, 320, 300, AMBER, 0.16),
    ])
    s12 = draw_perspective_grid(s12, horizon_y=760, color=CYAN, alpha=42)
    paste_rgba(s12, gsk_front, 1380, 240)
    draw_stylized_minh(s12, 280, 990, scale=1.15, facing="right", expression="focused", pose="stand")
    paste_rgba(s12, neo_small, 450, 520)
    d = ImageDraw.Draw(s12)
    # Central floating 6x6 Confusion Matrix hologram
    d.rounded_rectangle([670, 190, 1250, 740], radius=22, fill=(10, 24, 44, 230), outline=CYAN, width=3)
    d.text((960, 235), "INDEPENDENT TEST: seg_test (6×6 MATRIX)", font=load_font(22, bold=True), fill=CYAN, anchor="mm")
    gx, gy, gc = 750, 280, 68
    for r in range(6):
        for c in range(6):
            diag = (r == c)
            d.rounded_rectangle([gx + c * gc, gy + r * gc, gx + (c + 1) * gc - 8, gy + (r + 1) * gc - 8],
                                radius=6, fill=(14, 72, 62, 210) if diag else (16, 30, 54, 210),
                                outline=EMERALD if diag else (45, 75, 115), width=2)
    d.text((960, 712), "Chờ kết quả thật — Không bịa số liệu", font=load_font(20, bold=True), fill=AMBER, anchor="mm")
    s12.convert("RGB").save(SCENE_DIR / "scene_12.png")

    # ------------------------------------------------------------------
    # SCENE 13: THE JOURNEY CONTINUES (FINALE — MINH + NEO + GS. K + 6 Worlds Twilight)
    # ------------------------------------------------------------------
    s13 = make_gradient_bg((12, 24, 52), DEEP_OCEAN, glow_pts=[
        (960, 380, 860, 340, AMBER, 0.45),
        (960, 560, 760, 280, CYAN, 0.25),
        (960, 620, 620, 220, EMERALD, 0.16),
    ])
    d = ImageDraw.Draw(s13)
    # Grand panoramic twilight window with subtle neural constellation arching overhead
    d.rounded_rectangle([120, 95, 1800, 760], radius=24, fill=(12, 30, 58, 175), outline=(*AMBER, 165), width=3)
    # 6 soft glowing horizon mini-vistas across top arc
    for i, ck in enumerate(cls6):
        draw_landscape_card(d, 175 + i * 268, 155, 235, 185, ck, ck)
    # Neural constellation lines
    nodes = [(290, 410), (560, 380), (830, 420), (1090, 380), (1360, 420), (1630, 390)]
    for i in range(len(nodes) - 1):
        d.line([nodes[i], nodes[i + 1]], fill=(*CYAN, 160), width=2)
    for nx, ny in nodes:
        d.ellipse([nx - 8, ny - 8, nx + 8, ny + 8], fill=CYAN)
    s13 = draw_perspective_grid(s13, horizon_y=760, color=AMBER, alpha=40)
    # All three characters united in center!
    draw_stylized_minh(s13, 760, 990, scale=1.18, facing="front", expression="smile", pose="stand")
    paste_rgba(s13, neo_front.resize((250, 290), Image.Resampling.LANCZOS), 895, 505)
    paste_rgba(s13, gsk_front.resize((int(gsk_front.width * 0.92), int(gsk_front.height * 0.92)), Image.Resampling.LANCZOS), 1110, 395)
    s13 = add_particles(s13, seed=13, count=85, color=AMBER)
    s13.convert("RGB").save(SCENE_DIR / "scene_13.png")


if __name__ == "__main__":
    build_minh_character_sheet()
    build_all_13_scenes()
    print("MINH_SHEET_AND_13_SCENES_GENERATED_OK")
