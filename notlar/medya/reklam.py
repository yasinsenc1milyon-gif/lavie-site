# Reklam videosu orta kısmı: telefon çerçevesinde gerçek Bordo Vintage açılışı
import os, sys, json, time, subprocess
import yeni_video as Y
from yeni_video import kayit, dokun, kaydir, inv_kok, hiz, q
from premium_video import hedef_js

Y.O = O = "reklam"; os.makedirs(O, exist_ok=True)
EK = 1.0
W = 820                      # telefon ekran genişliği (px)
S = W / 390
H = 693.34 * S
X = (1080 - W) / 2
TOP = 330

TEL = f"""<html><head><style>*{{margin:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:radial-gradient(110% 70% at 50% 45%,#5a1a26 0%,#3a0d16 55%,#1e050a 100%);font-family:Jost}}
.tel{{position:absolute;left:{X-22}px;top:{TOP-22}px;width:{W+44}px;height:{H+44}px;border-radius:84px;background:#111;
 box-shadow:0 0 0 3px #3b3b3b inset,0 60px 120px -30px rgba(0,0,0,.8),0 0 0 2px rgba(231,201,138,.25)}}
.ekran{{position:absolute;left:{X}px;top:{TOP}px;width:{W}px;height:{H}px;border-radius:64px;overflow:hidden;background:#fff}}
iframe{{position:absolute;left:0;top:0;width:390px;height:693.34px;border:0;transform:scale({S:.5f});transform-origin:0 0}}
.cent{{position:absolute;left:50%;top:{TOP+16}px;width:150px;height:40px;margin-left:-75px;border-radius:40px;background:#000;z-index:5}}
.rl-tap{{position:fixed;width:110px;height:110px;margin:-55px 0 0 -55px;border-radius:50%;background:rgba(255,255,255,.35);border:6px solid #fff;z-index:8;pointer-events:none;animation:rltap .7s ease-out forwards}}
@keyframes rltap{{from{{transform:scale(.4);opacity:1}}to{{transform:scale(1.6);opacity:0}}}}
.y{{position:fixed;left:50%;top:120px;transform:translate(-50%,30px);opacity:0;color:#fff;font:italic 600 92px/1 'Cormorant Garamond',serif;white-space:nowrap;
 text-shadow:0 6px 24px rgba(0,0,0,.5);transition:opacity .3s,transform .3s;z-index:9}}
.y.on{{opacity:1;transform:translate(-50%,0)}} .y em{{color:#e7c98a}}
.alt{{position:fixed;left:0;right:0;top:{TOP+H+60}px;text-align:center;color:#f4e6cf;font-size:44px;letter-spacing:.18em;text-transform:uppercase;opacity:.85}}
</style></head><body><div class="tel"></div><div class="ekran"><iframe src="%SRC%"></iframe></div><div class="cent"></div>
<div class="y"></div><div class="alt">Premium · Bordo Vintage</div></body></html>"""

def ac(pg, yol, bekle=1800):
    pg.set_content(TEL.replace("%SRC%", Y.KOK + yol))
    pg.wait_for_timeout(bekle)
    fr = [f for f in pg.frames if f != pg.main_frame][0]
    fr.evaluate("()=>{const s=document.createElement('style');s.textContent='html,body,*{scroll-behavior:auto!important}.destek,#destek{display:none!important}';document.head.appendChild(s)}")
    return fr

def sahne(pg, t0):
    fr = ac(pg, f"/d?c=ornek&tur={q('Düğün')}&t=bordo")
    bas = time.time() - t0
    Y.yazi(pg, "Mühürlü <em>zarf</em>"); pg.wait_for_timeout(900)
    dokun(pg, fr, ".zarf .ac"); pg.wait_for_timeout(3300)
    for sel, yz, ofset in [(".b-galeri", "Fotoğraflarınız <em>çerçevede</em>", 40),
                           (".cd", "Canlı <em>geri sayım</em>", 380),
                           (".b-detay", "Konum ve <em>LCV</em>", 120)]:
        k = inv_kok(fr); h = fr.evaluate(hedef_js(sel, ofset))
        if h is None: continue
        Y.yazi(pg, yz); kaydir(fr, max(0, h), 1600, k); pg.wait_for_timeout(1500)
    return bas

if __name__ == "__main__":
    kayit("orta0", sahne); hiz("orta0", "orta", 1.2)
