"""Собирает public/index.html для собственного сервера из исходника портала (portal/index.html)."""
import re, shutil, pathlib, sys
SRC = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/portal")
ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
s = (SRC / "index.html").read_text(encoding="utf-8")
server_js = (ROOT / "src" / "server-mode.js").read_text(encoding="utf-8")
server_js += "\n" + (ROOT / "src" / "plus.js").read_text(encoding="utf-8")
k = "/* ---------- data: live portal (Claude runtime) or browser-only demo ---------- */"
assert s.count(k) == 1
s = s.replace(k, server_js + "\n" + k)
head = """<!doctype html><html lang="ru"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<base href="/">
<title>Портал #СказалаДа!</title>
<link rel="icon" type="image/png" href="/assets/favicon.png">
<link rel="manifest" href="/manifest.webmanifest"><meta name="theme-color" content="#22303B"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="СказалаДа!">
<script>window.SD_SERVER=true;</script>
<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0;font:14px system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style>
</head><body>
"""
s = s.replace("https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js", "/assets/qrcode.js")  # своя копия: QR работает и без внешнего CDN
s = s.replace('<p>К вашему дню — вместе.</p></div>', '<p>К вашему дню — вместе.</p><p class="partners" style="font-size:13px;line-height:1.7">Партнёры: <a href="https://opt.expert-bloknot.ru/">Эксперт Блокнот — дневники спортсменов и блокноты тренера оптом</a> · <a href="https://asyanova.ru/">АСЯ NOVA — песни для детей и конкурсов</a> · <a href="https://premierum.ru/">ПРЕМЬЕРУМ — продвижение юных артистов</a></p></div>', 1)  # партнёры в подвале
(PUB / "index.html").write_text(head + s + "\n</body></html>\n", encoding="utf-8")
for f in (SRC / "assets").iterdir():
    if f.suffix.lower() in (".jpg", ".png") or f.name == "credits.json":
        shutil.copy2(f, PUB / "assets" / f.name)
print("built", (PUB / "index.html").stat().st_size, "bytes")
