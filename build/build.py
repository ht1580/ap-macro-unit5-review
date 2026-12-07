import subprocess
from pathlib import Path
from content1 import CSS, COVER, S0, S1
from content2 import S2, S3, S4, S5
from content3 import S6, S7
from content4 import S8, S9, S10

out = Path(__file__).resolve().parent.parent
html = ("<!DOCTYPE html><html lang='zh-CN'><head><meta charset='utf-8'>"
        "<title>AP Macro Unit 5 Review 中英对照复习</title><style>" + CSS + "</style></head><body>"
        + COVER + S0 + S1 + S2 + S3 + S4 + S5 + S6 + S7 + S8 + S9 + S10 + "</body></html>")
src = out / "Unit5_Quest_Review_Bilingual.html"
src.write_text(html, encoding="utf-8")
pdf = out / "AP_Macro_Unit5_Quest_Review_Bilingual.pdf"
edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
subprocess.run([edge, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                f"--print-to-pdf={pdf}", src.as_uri()], capture_output=True, timeout=120)
print(src, pdf, pdf.stat().st_size)
