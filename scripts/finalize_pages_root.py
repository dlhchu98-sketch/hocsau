from pathlib import Path
import shutil

base = Path(r"C:\Users\dlhch\.gemini\antigravity\scratch\CNN_CINEMATIC_PROJECT")
src_html = base / "web_publish" / "index.html"
if src_html.exists():
    html = src_html.read_text(encoding="utf-8").replace('href="downloads/', 'href="')
    (base / "index.html").write_text(html, encoding="utf-8")
    shutil.rmtree(base / "web_publish", ignore_errors=True)
print("ROOT_INDEX_FIXED_OK:", (base / "index.html").exists(), "web_publish_exists:", (base / "web_publish").exists())
