"""Optional: re-inline css/style.css (minified) into every .html page after you edit it.
Run from the site folder:  python3 inline-css.py"""
import re, glob
css = open("css/style.css").read()
css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
css = re.sub(r'\s+', ' ', css)
css = re.sub(r'\s*([{};,>])\s*', r'\1', css)
css = re.sub(r'\s*:\s*', ':', css).replace(';}', '}').strip()
for f in glob.glob("*.html"):
    h = open(f, encoding="utf-8").read()
    h = re.sub(r'<style>.*?</style>', lambda m: '<style>' + css + '</style>', h, count=1, flags=re.S)
    open(f, "w", encoding="utf-8").write(h)
print("done")
