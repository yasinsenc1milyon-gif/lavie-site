import base64, random
from playwright.sync_api import sync_playwright
b64=lambda f:base64.b64encode(open(f,'rb').read()).decode()
LOGO=b64('/home/claude/lavie-repo/public/logo-acik.svg'); SCR=b64('galeri-acilis.png')
random.seed(11)
def nokta():
  while True:
    x,y=random.randint(0,1065),random.randint(0,1905)
    if x<50 or x>1030: return x,y
konf="".join(f'<i style="left:{(n:=nokta())[0]}px;top:{n[1]}px;width:{s}px;height:{s}px;opacity:{random.uniform(.25,.8):.2f};border-radius:{"50%" if random.random()<.6 else "2px"};transform:rotate({random.randint(0,90)}deg)"></i>' for s in [random.choice([6,8,10,12,14]) for _ in range(50)])
BG="radial-gradient(70% 40% at 50% 45%,rgba(231,201,138,.2),transparent 70%),radial-gradient(110% 80% at 50% 30%,#7a2436 0%,#45101c 55%,#1e050a 100%)"
ORT=f"""*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Jost;color:#f6eee4;background:{BG}}}
.konf i{{position:absolute;background:#e7c98a;display:block}}"""
H=f"""<html lang="tr"><head><style>{ORT}
.logo{{position:absolute;top:150px;left:0;right:0;margin:auto;width:300px;filter:drop-shadow(0 2px 10px rgba(0,0,0,.45))}}
.serit{{position:absolute;top:280px;left:0;right:0;margin:auto;width:max-content;background:linear-gradient(90deg,#c9a46a,#f3dea8,#c9a46a);color:#3a0d16;font-weight:600;font-size:40px;letter-spacing:.3em;padding:16px 44px 16px 56px;border-radius:999px;box-shadow:0 14px 34px -10px rgba(0,0,0,.6)}}
h1{{position:absolute;top:380px;width:100%;text-align:center;font-family:'Cormorant Garamond';font-weight:600;font-size:92px;line-height:1;color:#fff;padding:0 40px;text-shadow:0 6px 30px rgba(0,0,0,.4)}}
h1 em{{font-family:'Pinyon Script';font-weight:400;font-style:normal;color:#f0d395;font-size:116px}}
.tel{{position:absolute;left:80px;top:640px;width:330px;height:680px;border-radius:58px;background:linear-gradient(145deg,#3a3a3c,#111 40%,#2b2b2d);padding:12px;transform:rotate(-6deg);box-shadow:0 0 0 2px #555 inset,0 60px 100px -30px rgba(0,0,0,.85),0 0 90px rgba(231,201,138,.28)}}
.tel .ekran{{width:100%;height:100%;border-radius:47px;overflow:hidden;position:relative}}.tel img{{width:100%;height:100%;object-fit:cover;display:block}}
.ada{{position:absolute;top:12px;left:50%;width:100px;height:28px;margin-left:-50px;border-radius:20px;background:#000;z-index:2}}
.sag{{position:absolute;left:450px;top:680px;width:560px;display:flex;flex-direction:column;gap:22px}}
.o1{{border-radius:30px;padding:26px 28px;background:linear-gradient(150deg,#f6e2ad,#e7c98a 45%,#c49a5c);color:#3a0d16;box-shadow:0 30px 60px -20px rgba(0,0,0,.7)}}
.o1 .k{{display:inline-block;background:#3a0d16;color:#f0d395;font-weight:600;font-size:24px;letter-spacing:.14em;padding:8px 18px;border-radius:999px}}
.o1 b{{display:block;font-family:'Cormorant Garamond';font-weight:700;font-size:62px;line-height:.98;margin:14px 0 10px}}
.o1 span{{display:block;font-size:22px;font-weight:500;line-height:1.3}}.o1 strong{{font-weight:700}}
.o2{{border-radius:30px;padding:22px 28px;border:3px solid #e7c98a;background:rgba(58,13,22,.65);display:flex;align-items:center;gap:20px}}
.o2 .y{{font-family:'Cormorant Garamond';font-weight:700;font-size:100px;line-height:.9;color:#f0d395}}
.o2 .k{{font-size:21px;letter-spacing:.08em;color:#e7c98a;font-weight:600}}.o2 b{{display:block;font-family:'Cormorant Garamond';font-size:46px;font-weight:700;color:#fff;line-height:1}}.o2 span{{display:block;font-size:19px;color:#e2cfc2;margin-top:6px}}
.ok{{position:absolute;top:1390px;width:100%;text-align:center;font-size:40px;font-weight:600;color:#f0d395;letter-spacing:.04em}}
.ok small{{display:block;font-size:28px;font-weight:400;color:#e2cfc2;margin-top:6px;letter-spacing:0}}
.alan{{position:absolute;top:1500px;left:240px;right:240px;height:150px;border:3px dashed rgba(240,211,149,.7);border-radius:28px}}
.dip{{position:absolute;top:1700px;left:0;right:0;display:flex;justify-content:center;gap:16px;font-size:27px}}
.dip span{{border:2px solid rgba(231,201,138,.55);border-radius:999px;padding:10px 24px;background:rgba(30,5,10,.4)}}.dip b{{color:#f0d395;font-weight:600}}
</style></head><body><div class="konf">{konf}</div>
<img class="logo" src="data:image/svg+xml;base64,{LOGO}">
<div class="serit">YILBAŞI ÇEKİLİŞİ</div>
<h1>2027'de evleniyorsanız<br>davetiyeniz <em>bizden</em></h1>
<div class="tel"><div class="ekran"><div class="ada"></div><img src="data:image/png;base64,{SCR}"></div></div>
<div class="sag">
 <div class="o1"><span class="k">🥇 1. KİŞİYE</span><b>Premium Dijital Davetiye</b><span>Instagram sayfamızdaki Premium tasarımlardan dilediğini seç, <strong>bizden hediye.</strong></span></div>
 <div class="o2"><div class="y">%20</div><div><div class="k">2, 3, 4 VE 5. KİŞİYE</div><b>İndirim</b><span>Basic ve Premium tüm tasarımlarda</span></div></div>
</div>
<div class="ok">Katılmak için linke dokun 👇<small>Takip et, çekiliş gönderisine 2 arkadaşını etiketle, formu doldur</small></div>
<div class="alan"></div>
<div class="dip"><span>Son katılım <b>31 Aralık</b></span><span>Kura sonucu <b>2 Ocak</b></span></div>
</body></html>"""
KAPAK=f"""<html lang="tr"><head><style>{ORT}
.c{{position:absolute;top:50%;left:50%;width:600px;height:600px;margin:-300px 0 0 -300px;border-radius:50%;border:6px solid #e7c98a;display:flex;flex-direction:column;align-items:center;justify-content:center;background:rgba(30,5,10,.35)}}
.c b{{font-family:'Cormorant Garamond';font-weight:700;font-size:150px;line-height:1;color:#f0d395}}.c span{{font-size:52px;letter-spacing:.3em;padding-left:.3em;color:#fff;margin-top:10px}}
</style></head><body><div class="c"><svg width="230" height="230" viewBox="0 0 24 24" fill="none" stroke="#f0d395" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"><rect x="3.5" y="9" width="17" height="4" rx="1"/><path d="M5 13v7.5h14V13M12 9v11.5"/><path d="M12 9c-1.5-3.5-5.5-4-5.5-1.5S10 9 12 9zM12 9c1.5-3.5 5.5-4 5.5-1.5S14 9 12 9z"/></svg><span>ÇEKİLİŞ</span></div></body></html>"""
with sync_playwright() as p:
  b=p.chromium.launch()
  for html,ad in [(H,"hikaye"),(KAPAK,"kapak")]:
    pg=b.new_page(viewport={"width":1080,"height":1920});pg.set_content(html);pg.wait_for_timeout(700);pg.screenshot(path=ad+".png")
  b.close()
from PIL import Image
Image.open("hikaye.png").convert("RGB").save("LaVie-Cekilis-Hikaye.jpg",quality=93)
Image.open("kapak.png").convert("RGB").save("LaVie-Cekilis-OneCikan-Kapak.jpg",quality=93)
