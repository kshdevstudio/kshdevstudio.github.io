import sys, os, shutil, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(here, n + ".py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
en, ko = load("content_en"), load("content_ko")
out, icon = sys.argv[1], sys.argv[2]
for sub in ("gatherday", "ko"): shutil.rmtree(os.path.join(out, sub), ignore_errors=True)
pages = [  # (path under lang root, key, en title, ko title, crumb)
    ("", "HOME", en.DEV, en.DEV, None),
    ("gatherday/", "APP", "Gatherday", "Gatherday", None),
    ("gatherday/privacy/", "PRIVACY", "Privacy policy · Gatherday", "개인정보 처리방침 · Gatherday", True),
    ("gatherday/support/", "SUPPORT", "Support · Gatherday", "고객 지원 · Gatherday", True),
    ("gatherday/delete-data/", "DELETE", "Delete your data · Gatherday", "데이터 삭제 안내 · Gatherday", True),
]
def write(lang, path, key, title, crumb):
    mod = en if lang == "en" else ko
    rel = ("ko/" if lang == "ko" else "") + path
    depth = rel.count("/")
    up = "../" * depth
    root = up + ("ko/" if lang == "ko" else "")
    other = (up + ("" if lang == "ko" else "ko/") + path) or "./"
    crumbs = f'<a href="{root}">{mod.DEV}</a>'
    if path.startswith("gatherday/") and path != "gatherday/":
        crumbs += f' <span>›</span> <a href="{root}gatherday/">Gatherday</a>'
    elif path == "gatherday/":
        crumbs += ' <span>›</span> Gatherday'
    switch = "한국어" if lang == "en" else "English"
    footer = (f'© 2026 {mod.DEV} · <a href="mailto:{mod.EMAIL}">{mod.EMAIL}</a>')
    html = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="{up}style.css">
<link rel="icon" href="{up}gatherday/icon.png">
</head>
<body>
<header><nav class="crumbs">{crumbs}</nav><a class="lang" href="{other}" hreflang="{'ko' if lang=='en' else 'en'}">{switch}</a></header>
<main>
{getattr(mod, key)}
</main>
<footer>{footer}</footer>
</body>
</html>
"""
    d = os.path.join(out, rel); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(html)
for lang in ("en", "ko"):
    for path, key, te, tk, c in pages:
        write(lang, path, key, te if lang == "en" else tk, c)
shutil.copy(os.path.join(here, "style.css"), os.path.join(out, "style.css"))
from PIL import Image
Image.open(icon).convert("RGB").resize((256, 256), Image.LANCZOS).save(os.path.join(out, "gatherday/icon.png"))
open(os.path.join(out, ".nojekyll"), "w").close()
