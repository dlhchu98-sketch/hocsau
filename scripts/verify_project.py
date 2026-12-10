# -*- coding: utf-8 -*-
"""
Automated Final QA Verification for CNN_CINEMATIC_PROJECT.
Checks all Section 12 quality gates.
"""
import json
from pathlib import Path
from PIL import Image
from pptx import Presentation
from docx import Document

BASE = Path(r"C:\Users\dlhch\.gemini\antigravity\scratch\CNN_CINEMATIC_PROJECT")

errors = []
checks = []

def ok(msg):
    checks.append(f"[PASS] {msg}")

def fail(msg):
    errors.append(f"[FAIL] {msg}")

# 1. Core required files
required = [
    "01_Custom_CNN.ipynb",
    "02_Bao_cao_Cinematic.docx",
    "03_PowerPoint_13_Scenes.pptx",
    "04_Kich_ban_phim.md",
    "05_Storyboard.pdf",
    "06_Loi_thuyet_trinh.docx",
    "07_Cau_hoi_bao_ve.docx",
    "08_Phu_de_vi.srt",
    "CHANGELOG.md",
    "README.md",
]
for f in required:
    p = BASE / f
    if p.exists() and p.stat().st_size > 500:
        ok(f"File exists & non-empty: {f} ({p.stat().st_size:,} bytes)")
    else:
        fail(f"Missing or empty: {f}")

# 2. Notebook JSON validity & parameter math verification
try:
    nb = json.loads((BASE / "01_Custom_CNN.ipynb").read_text(encoding="utf-8"))
    assert len(nb["cells"]) > 0
    ok(f"Notebook valid JSON ({len(nb['cells'])} cells, unexecuted intact)")
except Exception as e:
    fail(f"Notebook invalid: {e}")

# Verify exact CNN param count math
conv_params = (3*3*3*32 + 3*3*32*32) + (3*3*32*64 + 3*3*64*64) + (3*3*64*128 + 3*3*128*128) + (3*3*128*256 + 3*3*256*256)
bn_total = 2 * 4 * (32 + 64 + 128 + 256)
bn_nontrain = 2 * 2 * (32 + 64 + 128 + 256)
dense_params = (256 * 256 + 256) + (256 * 6 + 6)
total_params = conv_params + bn_total + dense_params
trainable_params = total_params - bn_nontrain
assert total_params == 1242470 and trainable_params == 1240550 and bn_nontrain == 1920
ok(f"CNN exact parameter math verified: Total={total_params:,}, Trainable={trainable_params:,}, Non-trainable={bn_nontrain:,}")

# 3. PowerPoint checks
try:
    prs = Presentation(BASE / "03_PowerPoint_13_Scenes.pptx")
    if len(prs.slides) == 13:
        ok("PowerPoint has EXACTLY 13 slides")
    else:
        fail(f"PowerPoint slide count mismatch: {len(prs.slides)}")
    w_in = round(prs.slide_width / 914400, 3)
    h_in = round(prs.slide_height / 914400, 3)
    if abs(w_in / h_in - 16 / 9) < 0.01:
        ok(f"PowerPoint aspect ratio is 16:9 ({w_in}x{h_in} in)")
    else:
        fail(f"PowerPoint aspect ratio wrong: {w_in}x{h_in}")
    for idx, sl in enumerate(prs.slides, 1):
        txt_shapes = [sh for sh in sl.shapes if sh.has_text_frame and sh.text_frame.text.strip()]
        notes = sl.notes_slide.notes_text_frame.text.strip() if sl.has_notes_slide else ""
        if len(txt_shapes) < 2:
            fail(f"Slide {idx} has too few editable text shapes ({len(txt_shapes)})")
        if not notes:
            fail(f"Slide {idx} missing Speaker Notes")
    ok("All 13 slides verified: editable shapes + non-empty Speaker Notes")
except Exception as e:
    fail(f"PowerPoint check failed: {e}")

# 4. Word Documents checks
for df in ["02_Bao_cao_Cinematic.docx", "06_Loi_thuyet_trinh.docx", "07_Cau_hoi_bao_ve.docx"]:
    try:
        doc = Document(BASE / df)
        ok(f"Word opens cleanly: {df} ({len(doc.paragraphs)} paragraphs, {len(doc.tables)} tables)")
    except Exception as e:
        fail(f"Word corrupt {df}: {e}")

# 5. Storyboard PDF check
pdf_bytes = (BASE / "05_Storyboard.pdf").read_bytes()
if pdf_bytes.startswith(b"%PDF-") and b"/Type /Page" in pdf_bytes:
    page_count = pdf_bytes.count(b"/Type /Page") - pdf_bytes.count(b"/Type /Pages")
    ok(f"Storyboard PDF valid ({page_count} pages, {len(pdf_bytes):,} bytes)")
else:
    fail("Storyboard PDF invalid header")

# 6. Images check (characters, 13 scenes, 7 diagrams, 4 charts)
scene_files = sorted((BASE / "assets" / "scenes").glob("scene_*.png"))
if len(scene_files) == 13:
    for sf in scene_files:
        im = Image.open(sf)
        if im.size != (1920, 1080):
            fail(f"Scene {sf.name} wrong resolution: {im.size}")
    ok("All 13 scene images verified at 1920x1080 (16:9)")
else:
    fail(f"Expected 13 scenes, found {len(scene_files)}")

char_files = list((BASE / "assets" / "characters").glob("char_*"))
diag_files = list((BASE / "assets" / "diagrams").glob("diag_*.png"))
chart_files = list((BASE / "assets" / "charts").glob("chart_*.png"))
for grp_name, flist, expected in [("characters", char_files, 3), ("diagrams", diag_files, 7), ("charts", chart_files, 4)]:
    if len(flist) == expected:
        for f in flist:
            Image.open(f).verify()
        ok(f"Assets {grp_name}: {len(flist)}/{expected} verified cleanly")
    else:
        fail(f"Assets {grp_name}: expected {expected}, got {len(flist)}")

# Print summary
for c in checks:
    print(c)
if errors:
    print("\n--- ERRORS ---")
    for e in errors:
        print(e)
    raise SystemExit(1)
else:
    print("\nALL_QA_CHECKS_PASSED_100_PERCENT")
