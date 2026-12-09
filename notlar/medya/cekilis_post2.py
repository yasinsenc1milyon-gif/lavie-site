import base64, random
from playwright.sync_api import sync_playwright
b64=lambda f:base64.b64encode(open(f,'rb').read()).decode()
LOGO=b64('/home/claude/lavie-repo/public/logo-acik.svg'); SCR=b64('galeri-acilis.png')
random.seed(7)
def nokta():
  while True:
    x,y=random.randint(0,1065),random.randint(0,1335)
    if x<40 or x>1040 or (y<140 and (x<330 or x>750)) or (y>1300): return x,y
konf="".join(f'<i style="left:{(n:=nokta())[0]}px;top:{n[1]}px;width:{s}px;height:{s}px;opacity:{random.uniform(.25,.8):.2f};border-radius:{"50%" if random.random()<.6 else "2px"};transform:rotate({random.randint(0,90)}deg)"></i>' for s in [random.choice([6,8,10,12,14]) for _ in range(45)])
html=f"""<html lang="tr"><head><style>
*{{margin:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:Jost;color:#f6eee4;
background:radial-gradient(70% 45% at 30% 60%,rgba(231,201,138,.22),transparent 70%),radial-gradient(110% 80% at 50% 30%,#7a2436 0%,#45101c 55%,#1e050a 100%)}}
.konf i{{position:absolute;background:#e7c98a;display:block}}
.logo{{position:absolute;top:22px;left:0;right:0;margin:auto;width:310px;filter:drop-shadow(0 2px 10px rgba(0,0,0,.45))}}
.serit{{position:absolute;top:150px;left:0;right:0;margin:auto;width:max-content;background:linear-gradient(90deg,#c9a46a,#f3dea8,#c9a46a);color:#3a0d16;font-weight:600;font-size:34px;letter-spacing:.3em;padding:14px 40px 14px 52px;border-radius:999px;box-shadow:0 14px 34px -10px rgba(0,0,0,.6)}}
h1{{position:absolute;top:232px;width:100%;text-align:center;font-family:'Cormorant Garamond';font-weight:600;font-size:84px;line-height:1;color:#fff;padding:0 40px;text-shadow:0 6px 30px rgba(0,0,0,.4)}}
h1 em{{font-family:'Pinyon Script';font-weight:400;font-style:normal;color:#f0d395;font-size:104px}}
/* telefon */
.tel{{position:absolute;left:66px;top:468px;width:372px;height:768px;border-radius:64px;background:linear-gradient(145deg,#3a3a3c,#111 40%,#2b2b2d);padding:13px;transform:rotate(-6deg);
box-shadow:0 0 0 2px #555 inset,0 60px 100px -30px rgba(0,0,0,.85),0 0 90px rgba(231,201,138,.28)}}
.tel .ekran{{width:100%;height:100%;border-radius:52px;overflow:hidden;position:relative;background:#000}}
.tel img{{width:100%;height:100%;object-fit:cover;display:block}}
.ada{{position:absolute;top:14px;left:50%;width:112px;height:32px;margin-left:-56px;border-radius:20px;background:#000;z-index:2}}
.btn1,.btn2,.btn3{{position:absolute;width:5px;background:#2a2a2c;border-radius:3px}}
.btn1{{left:-4px;top:170px;height:56px}}.btn2{{left:-4px;top:240px;height:56px}}.btn3{{right:-4px;top:200px;height:90px}}
.damga{{position:absolute;left:318px;top:452px;width:160px;height:160px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff1c9,#e7c98a 45%,#b8894a);color:#3a0d16;
display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;transform:rotate(12deg);box-shadow:0 20px 40px -10px rgba(0,0,0,.6),0 0 0 6px rgba(231,201,138,.35)}}
.damga b{{font-size:30px;font-weight:700;letter-spacing:.08em;margin-top:4px}}.damga span{{font-family:'Cormorant Garamond';font-size:25px;font-weight:700;line-height:1}}
/* ödüller */
.sag{{position:absolute;left:500px;top:470px;z-index:3;width:510px;display:flex;flex-direction:column;gap:22px}}
.o1{{border-radius:30px;padding:28px 30px 26px;background:linear-gradient(150deg,#f6e2ad,#e7c98a 45%,#c49a5c);color:#3a0d16;box-shadow:0 30px 60px -20px rgba(0,0,0,.7)}}
.o1 .k{{display:inline-block;background:#3a0d16;color:#f0d395;font-weight:600;font-size:24px;letter-spacing:.14em;padding:8px 18px;border-radius:999px}}
.o1 b{{display:block;font-family:'Cormorant Garamond';font-weight:700;font-size:62px;line-height:.98;margin:16px 0 10px}}
.o1 strong{{font-weight:700}}.o1 span{{display:block;font-size:20px;font-weight:500;line-height:1.3;white-space:nowrap}}
.o2{{border-radius:30px;padding:24px 30px;border:3px solid #e7c98a;background:rgba(58,13,22,.65);display:flex;align-items:center;gap:22px}}
.o2 .y{{font-family:'Cormorant Garamond';font-weight:700;font-size:104px;line-height:.9;color:#f0d395}}
.o2 .k{{font-size:22px;letter-spacing:.08em;color:#e7c98a;font-weight:600}}.o2 b{{display:block;font-family:'Cormorant Garamond';font-size:46px;font-weight:700;color:#fff;margin-top:2px;line-height:1}}.o2 span{{display:block;font-size:19px;color:#e2cfc2;margin-top:6px;white-space:nowrap}}
.adim{{display:flex;flex-direction:column;gap:12px;margin-top:6px}}
.adim div{{display:flex;gap:14px;align-items:center;font-size:27px;font-weight:500}}.adim i{{flex:0 0 44px;height:44px;border-radius:50%;background:#f0d395;color:#3a0d16;font:700 24px/44px Jost;text-align:center;font-style:normal}}
.dip{{position:absolute;bottom:40px;left:60px;right:60px;display:flex;justify-content:center;gap:16px;font-size:27px}}
.dip span{{border:2px solid rgba(231,201,138,.55);border-radius:999px;padding:10px 24px;background:rgba(30,5,10,.4)}}.dip b{{color:#f0d395;font-weight:600}}
</style></head><body><div class="konf">{konf}</div>
<img class="logo" src="data:image/svg+xml;base64,{LOGO}">
<div class="serit">YILBAŞI ÇEKİLİŞİ</div>
<h1>2027'de evleniyorsanız<br>davetiyeniz <em>bizden</em></h1>
<div class="tel"><span class="btn1"></span><span class="btn2"></span><span class="btn3"></span><div class="ekran"><div class="ada"></div><img src="data:image/png;base64,{SCR}"></div></div>
<div class="damga"><span>Premium<br>Dijital<br>Davetiye</span><b>HEDİYE</b></div>
<div class="sag">
 <div class="o1"><span class="k">🥇 1. KİŞİYE</span><b>Premium Dijital Davetiye</b><span>Instagram sayfamızdaki Premium tasarımlardan<br>dilediğini seç, <strong>bizden hediye.</strong></span></div>
 <div class="o2"><div class="y">%20</div><div><div class="k">2, 3, 4 VE 5. KİŞİYE</div><b>İndirim</b><span>Basic ve Premium tüm tasarımlarda</span></div></div>
 <div class="adim"><div><i>1</i>@la.viecreative'i takip et</div><div><i>2</i>2 arkadaşını etiketle</div><div><i>3</i>Bio'daki formu doldur</div></div>
</div>
<div class="dip"><span>Düğün, Nişan, Söz</span><span>Son katılım <b>31 Aralık</b></span><span>Kura sonucu <b>2 Ocak</b></span></div>
</body></html>"""
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={"width":1080,"height":1350});pg.set_content(html);pg.wait_for_timeout(700);pg.screenshot(path="cekilis-post2.png");b.close()
from PIL import Image
Image.open("cekilis-post2.png").convert("RGB").save("LaVie-Cekilis-Post.jpg",quality=93)
