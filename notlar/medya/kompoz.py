import base64
from playwright.sync_api import sync_playwright
b64=lambda f:base64.b64encode(open(f,'rb').read()).decode()
tel=lambda f,c:f'<div class="t {c}"><img src="data:image/png;base64,{b64(f)}"></div>'
html=f"""<html><head><style>*{{margin:0;box-sizing:border-box}}
body{{width:1200px;height:1200px;background:radial-gradient(90% 80% at 50% 45%,#6a2030 0%,#3f0f1a 55%,#22060d 100%);position:relative;overflow:hidden;font-family:Georgia,serif}}
.t{{position:absolute;top:290px;width:330px;height:587px;border-radius:44px;background:#0d0d0d;padding:11px;box-shadow:0 50px 90px -25px rgba(0,0,0,.75),0 0 0 2px rgba(231,201,138,.35)}}
.t img{{width:100%;height:100%;border-radius:34px;display:block;object-fit:cover}}
.a{{left:120px;transform:rotate(-8deg) translateY(30px)}} .b{{left:435px;top:255px;z-index:2;transform:scale(1.04)}} .c{{left:750px;transform:rotate(8deg) translateY(30px)}}
.u{{position:absolute;top:120px;left:0;right:0;text-align:center;color:#e7c98a;font-size:30px;letter-spacing:.5em;padding-left:.5em}}
.u2{{position:absolute;top:165px;left:0;right:0;text-align:center;color:#f4e6cf;font-style:italic;font-size:44px}}
.l{{position:absolute;bottom:105px;left:0;right:0;text-align:center;color:#f4e6cf;font-size:26px;letter-spacing:.22em;opacity:.85}}
</style></head><body><div class="u">PREMIUM</div><div class="u2">Dijital Davetiye</div>
{tel('bordo.png','a')}{tel('galeri.png','b')}{tel('dantel.png','c')}
<div class="l">BORDO VINTAGE · YAĞLI BOYA · DANTEL MEKTUP</div></body></html>"""
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={"width":1200,"height":1200});pg.set_content(html);pg.wait_for_timeout(500)
  pg.screenshot(path="premium-urun.png");b.close()
from PIL import Image
Image.open("premium-urun.png").convert("RGB").save("LaVie-Premium-Shopier.jpg",quality=92)
