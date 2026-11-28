# favicon-32.png, apple-touch-icon.png and og.png from the logo SVGs (needs Chrome + playwright).
from playwright.sync_api import sync_playwright
import pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
chrome = sys.argv[1] if len(sys.argv) > 1 else '/usr/bin/google-chrome'
sym = (root / 'public/brand/bodco-symbol-ink.svg').read_text()
wm = (root / 'public/brand/bodco-wordmark-ink.svg').read_text()
og = f"""<html><head><style>
@font-face {{ font-family: IT; src: url('file://{root}/public/fonts/InterTight-ExtraBold.woff2'); }}
@font-face {{ font-family: PM; src: url('file://{root}/public/fonts/IBMPlexMono-Regular.woff2'); }}
body {{ margin: 0; width: 1200px; height: 630px; background: #fff; color: #0B0B0C; font-family: IT; box-sizing: border-box; padding: 64px 72px; display: flex; flex-direction: column; }}
.wm svg {{ width: 820px; height: auto; display: block; }}
.rule {{ margin-top: 28px; border-top: 8px solid #0B0B0C; border-bottom: 2px solid #0B0B0C; height: 12px; }}
.line {{ font-family: PM; font-size: 22px; color: #46464C; margin-top: 16px; display: flex; justify-content: space-between; }}
h1 {{ margin: auto 0 0; font-size: 50px; line-height: 1.05; letter-spacing: -0.03em; max-width: 1000px; }}
</style></head><body><div class="wm">{wm}</div><div class="rule"></div>
<div class="line"><span>Control Tower · Pacenote</span><span>bodco.pm</span></div>
<h1>I run software delivery. Then I build the tools I run it with.</h1></body></html>"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=chrome)
    for size, name in [(32, 'favicon-32.png'), (180, 'apple-touch-icon.png')]:
        pg = b.new_page(viewport={'width': size, 'height': size})
        pg.set_content(f'<html><body style="margin:0">{sym.replace("<svg ", f"<svg width=\"{size}\" height=\"{size}\" ")}</body></html>')
        pg.screenshot(path=str(root / 'public' / name))
    pg = b.new_page(viewport={'width': 1200, 'height': 630})
    pg.set_content(og); pg.wait_for_timeout(300)
    pg.screenshot(path=str(root / 'public/og.png'))
    b.close()
print('images ok')
