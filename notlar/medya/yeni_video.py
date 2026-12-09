# Yeni tanıtım videoları (1080x1920): sünnet, doğum günü/baby shower, takı yerine IBAN
import os, sys, json, time, subprocess, base64, urllib.parse
from playwright.sync_api import sync_playwright

KOK = "http://127.0.0.1:8790"
O = "reels3"; os.makedirs(O, exist_ok=True); os.makedirs("vtmp4", exist_ok=True)
Z = 1080 / 390
q = urllib.parse.quote
LOGO = base64.b64encode(open("/home/claude/lavie-repo/public/logo-acik.svg", "rb").read()).decode()
MUZ = "/home/claude/lavie-repo/public/muzik/"

TEMA = {
    "sunnet": dict(zemin="radial-gradient(110% 70% at 50% 40%,#25397a 0%,#16245a 55%,#0b1433 100%)", vurgu="#e9cf8e", koyu="#0b1433"),
    "dogum": dict(zemin="radial-gradient(110% 70% at 50% 40%,#f06f8b 0%,#d94a6d 55%,#9c2a4d 100%)", vurgu="#ffe08a", koyu="#6b1834"),
    "iban": dict(zemin="radial-gradient(110% 70% at 50% 40%,#a03a45 0%,#7d2630 55%,#4f161d 100%)", vurgu="#f3d9a4", koyu="#4f161d"),
}

ORT = """*{margin:0;box-sizing:border-box}
body{width:1080px;height:1920px;background:%Z%;color:#fff;font-family:Jost;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;overflow:hidden}
@keyframes in{from{opacity:0;transform:translateY(50px)}to{opacity:1;transform:none}}
@keyframes pop{to{transform:scale(1)}}@keyframes nabiz{50%{transform:scale(1.06)}}
@keyframes ucus{0%{opacity:1;transform:translate(0,0) scale(1)}100%{opacity:0;transform:translate(var(--x),var(--y)) scale(.3)}}
.p{position:absolute;width:24px;height:24px;border-radius:50%;opacity:0;animation:ucus 1.7s .45s ease-out forwards}
img.logo{position:absolute;top:150px;width:420px;opacity:0;animation:in .5s forwards}
"""
def patla(renkler):
    yon = [(-420,-520),(380,-600),(-500,200),(470,260),(-120,-760),(160,640),(-330,560),(520,-160),(-560,-120),(260,-820),(40,780),(-250,-300)]
    return "".join(f'<i class="p" style="left:530px;top:900px;--x:{x}px;--y:{y}px;background:{renkler[i % len(renkler)]}"></i>' for i,(x,y) in enumerate(yon))

def kapak(t, ust, buyuk, alt, dugme, renkler, buyuk_font="Anton", buyuk_boy=300):
    T = TEMA[t]
    return f"""<html><head><style>{ORT.replace('%Z%', T['zemin'])}
.u{{font-size:56px;letter-spacing:.26em;text-transform:uppercase;color:{T['vurgu']};opacity:0;animation:in .45s .05s forwards;padding:0 60px;line-height:1.3}}
.f{{font-family:{buyuk_font};font-size:{buyuk_boy}px;line-height:1;margin:26px 0 14px;transform:scale(0);animation:pop .55s .35s cubic-bezier(.2,1.6,.4,1) forwards, nabiz 1s 1s ease-in-out infinite}}
.f span{{font-size:.42em;vertical-align:.95em;margin-left:10px}}
.a{{font-family:'Cormorant Garamond';font-style:italic;font-size:70px;line-height:1.15;opacity:0;animation:in .5s .9s forwards;padding:0 70px}}
.b{{margin-top:56px;font-size:46px;padding:22px 46px;border-radius:99px;background:{T['vurgu']};color:{T['koyu']};font-weight:500;opacity:0;animation:in .5s 1.3s forwards}}
</style></head><body><img class="logo" src="data:image/svg+xml;base64,{LOGO}">
<div class="u">{ust}</div><div class="f">{buyuk}</div><div class="a">{alt}</div><div class="b">{dugme}</div>{patla(renkler)}</body></html>"""

def son(t, ust, rozetler, renkler):
    T = TEMA[t]
    return f"""<html><head><style>{ORT.replace('%Z%', T['zemin'])}
body{{gap:34px}}img{{width:520px;opacity:0;animation:in .45s forwards}}
.u{{font-size:50px;letter-spacing:.2em;text-transform:uppercase;color:{T['vurgu']};opacity:0;animation:in .45s .1s forwards}}
.f{{font-family:Anton;font-size:290px;line-height:1;transform:scale(0);animation:pop .5s .25s cubic-bezier(.2,1.6,.4,1) forwards, nabiz 1s .9s ease-in-out infinite}}
.f span{{font-size:.42em;vertical-align:.95em;margin-left:10px}}
.alt{{font-size:50px;color:{T['vurgu']};letter-spacing:.04em;opacity:0;animation:in .45s .5s forwards}}
.l{{display:flex;flex-wrap:wrap;justify-content:center;gap:18px;padding:0 70px;opacity:0;animation:in .45s .75s forwards}}
.l b{{font-weight:500;font-size:40px;padding:16px 30px;border:2px solid rgba(255,255,255,.55);border-radius:99px}}
.url{{margin-top:26px;font-size:66px;font-weight:500;padding:30px 64px;border-radius:99px;background:{T['vurgu']};color:{T['koyu']};opacity:0;animation:in .45s 1.05s forwards, nabiz 1.1s 1.6s ease-in-out infinite}}
</style></head><body><img src="data:image/svg+xml;base64,{LOGO}"><div class="u">{ust}</div><div class="f">500<span>TL</span></div>
<div class="alt">tek seferlik · aynı gün hazır</div><div class="l">{''.join(f'<b>{r}</b>' for r in rozetler)}</div>
<div class="url">laviedavetiye.com</div>{patla(renkler)}</body></html>"""

def kart(ad, html, sure):
    with sync_playwright() as p:
        b = p.chromium.launch(); ctx = b.new_context(viewport={"width": 1080, "height": 1920}, record_video_dir="vtmp4", record_video_size={"width": 1080, "height": 1920})
        pg = ctx.new_page(); pg.set_content(html); pg.wait_for_timeout(int(sure * 1000) + 500)
        v = pg.video.path(); ctx.close(); b.close()
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", "0.35", "-t", str(sure), "-i", v, "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-an", f"{O}/{ad}.mp4"], check=True)
    os.remove(v); return sure

# --- telefon içi kayıtlar ---
SAR = """<html><head><style>*{margin:0}html,body{width:1080px;height:1920px;overflow:hidden;background:#000}
iframe{position:absolute;left:0;top:0;width:390px;height:693.34px;border:0;transform:scale(%Z%);transform-origin:0 0;background:#fff}
.rl-tap{position:fixed;width:110px;height:110px;margin:-55px 0 0 -55px;border-radius:50%;background:rgba(255,255,255,.35);border:6px solid #fff;
 z-index:8;pointer-events:none;animation:rltap .7s ease-out forwards}
@keyframes rltap{from{transform:scale(.4);opacity:1}to{transform:scale(1.6);opacity:0}}
.y{position:fixed;left:50%;bottom:250px;transform:translate(-50%,40px);opacity:0;background:#1d1824;color:#fff;font-family:Anton;font-size:82px;
 padding:24px 54px;border-radius:30px;white-space:nowrap;box-shadow:0 30px 70px -20px rgba(0,0,0,.6);text-transform:uppercase;transition:opacity .3s,transform .3s;z-index:9}
.y.on{opacity:1;transform:translate(-50%,0)} .y em{font-style:normal;color:%V%}
.r{position:fixed;right:46px;top:230px;background:%V%;color:%K%;font-family:Anton;font-size:76px;padding:16px 36px;border-radius:26px;transform:rotate(4deg);box-shadow:0 20px 50px -14px rgba(0,0,0,.55);z-index:9}
</style></head><body><iframe src="%SRC%"></iframe><div class="y"></div><div class="r">500 TL</div></body></html>"""

def ac(pg, t, yol, bekle=1500):
    T = TEMA[t]
    pg.set_content(SAR.replace("%Z%", f"{Z:.5f}").replace("%SRC%", KOK + yol).replace("%V%", T["vurgu"]).replace("%K%", T["koyu"]))
    pg.wait_for_timeout(bekle)
    fr = [f for f in pg.frames if f != pg.main_frame][0]
    fr.evaluate("()=>{const s=document.createElement('style');s.textContent='html,body,*{scroll-behavior:auto!important}.destek,#destek{display:none!important}';document.head.appendChild(s)}")
    return fr

def yazi(pg, html):
    pg.evaluate("""h=>{const y=document.querySelector('.y');y.classList.remove('on');setTimeout(()=>{y.innerHTML=h;y.classList.add('on')},160)}""", html)

def dokun(pg, fr, sel, kok=None):
    loc = fr.locator(sel).first; loc.scroll_into_view_if_needed(); pg.wait_for_timeout(120)
    r = loc.bounding_box()  # iframe koordinatları sayfa ölçeğinde döner
    pg.evaluate(f"(()=>{{const t=document.createElement('div');t.className='rl-tap';t.style.left='{r['x'] + r['width']/2}px';t.style.top='{r['y'] + r['height']/2}px';document.body.appendChild(t);setTimeout(()=>t.remove(),800)}})()")
    pg.wait_for_timeout(220); loc.click()

def kaydir(fr, hedef, sure=1600, kutu=None):
    n = max(1, sure // 33)
    get = f"document.querySelector({json.dumps(kutu)})" if kutu else "document.scrollingElement"
    bas = fr.evaluate(f"{get}.scrollTop")
    for i in range(n + 1):
        x = i / n; e = x * x * (3 - 2 * x)
        fr.evaluate(f"{get}.scrollTop={bas + (hedef - bas) * e}"); fr.page.wait_for_timeout(33)

def kayit(ad, fn):
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--lang=tr-TR"])
        ctx = b.new_context(locale="tr-TR", timezone_id="Europe/Istanbul", viewport={"width": 1080, "height": 1920}, record_video_dir="vtmp4", record_video_size={"width": 1080, "height": 1920})
        pg = ctx.new_page(); t0 = time.time(); bas = fn(pg, t0)
        v = pg.video.path(); ctx.close(); b.close()
    sure = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v], capture_output=True, text=True).stdout) - bas - 0.3
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{bas:.2f}", "-t", f"{sure:.2f}", "-i", v, "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19", "-an", f"{O}/{ad}.mp4"], check=True)
    os.remove(v); print(ad, round(sure, 1)); return sure

def inv_kok(fr):
    # davetiye kaydırma kabı (d.html'de .inv ya da sayfa)
    return fr.evaluate("(()=>{const e=document.querySelector('.inv');return e&&e.scrollHeight>e.clientHeight+5?'.inv':''})()") or None

def zarf_sahne(t, tur, tasarim, yazilar, ikinci=None):
    def fn(pg, t0):
        fr = ac(pg, t, f"/d?c=ornek&tur={q(tur)}&t={tasarim}")
        bas = time.time() - t0
        yazi(pg, yazilar[0]); pg.wait_for_timeout(1200)
        dokun(pg, fr, ".zarf"); pg.wait_for_timeout(3600)
        yazi(pg, yazilar[1]); pg.wait_for_timeout(1300)
        k = inv_kok(fr)
        hedef = fr.evaluate("(()=>{const e=document.querySelector('.cd');if(!e)return 900;const r=e.getBoundingClientRect();return r.top+(document.querySelector('.inv')||document.scrollingElement).scrollTop-200})()")
        kaydir(fr, hedef, 1800, k); pg.wait_for_timeout(400)
        if len(yazilar) > 2: yazi(pg, yazilar[2])
        pg.wait_for_timeout(1700)
        return bas
    return fn

def hero_sahne(t, liste, yazilar):
    """Birkaç tasarımın açılış ekranını art arda gösterir (zarfsız, hızlı)"""
    def fn(pg, t0):
        bas = None
        for i, (tur, tasarim) in enumerate(liste):
            fr = ac(pg, t, f"/d?c=ornek&tur={q(tur)}&t={tasarim}", 1000)
            if bas is None: bas = time.time() - t0
            yazi(pg, yazilar[i]); pg.wait_for_timeout(500)
            dokun(pg, fr, ".zarf"); pg.wait_for_timeout(3300)
        return bas
    return fn

def iban_sahne(pg, t0):
    fr = ac(pg, "iban", "/d?c=ornek&tur=" + q("Düğün") + "&t=elele")
    fr.locator(".zarf").first.click(); pg.wait_for_timeout(4600)
    k = inv_kok(fr)
    hedef = fr.evaluate("(()=>{const e=document.querySelector('.hediye');const r=e.getBoundingClientRect();return r.top+(document.querySelector('.inv')||document.scrollingElement).scrollTop-120})()")
    fr.evaluate(f"({json.dumps(k)}?document.querySelector({json.dumps(k)}):document.scrollingElement).scrollTop={hedef - 900}")
    pg.wait_for_timeout(300); bas = time.time() - t0
    yazi(pg, "Davetiyede <em>hediye</em> bölümü"); kaydir(fr, hedef, 1700, k); pg.wait_for_timeout(1400)
    yazi(pg, "Tek dokunuşla <em>kopyala</em>"); pg.wait_for_timeout(700)
    fr.evaluate("Object.defineProperty(navigator,'clipboard',{value:{writeText:async()=>{}},configurable:true})")
    dokun(pg, fr, "[data-iban]"); pg.wait_for_timeout(2200)
    return bas

def panel_sahne(pg, t0):
    C = {"slug": "elif-burak", "gelin": "Elif", "damat": "Burak", "tarih": "2027-06-12", "saat": "19:30", "tur": "Düğün", "tasarim": "elele", "defter": "onayli", "muzik": "yok",
         "mekan": "Dragos Kır Bahçesi", "adres": "Kartal / İstanbul", "iban": "", "ibanAd": "", "hediyeNotu": ""}
    pg.route("**/api/panel**", lambda r: r.fulfill(json={"ok": True, "cift": C, "yanitlar": [], "mesajlar": [], "yorum": None, "ornek": False}))
    fr = ac(pg, "iban", "/panel.html?c=elif-burak&k=x", 1800)
    for s in ['[data-s="bilgi"]', 'button:has-text("Bilgiler")', 'button:has-text("Düzenle")']:
        if fr.locator(s).count(): fr.locator(s).first.click(); break
    pg.wait_for_timeout(700)
    hedef = fr.evaluate("(()=>{const e=document.querySelector('input[name=ibanAd]');const r=e.getBoundingClientRect();return r.top+document.scrollingElement.scrollTop-330})()")
    fr.evaluate(f"document.scrollingElement.scrollTop={hedef}"); pg.wait_for_timeout(400)
    bas = time.time() - t0
    yazi(pg, "IBAN'ı <em>panelden</em> ekleyin"); pg.wait_for_timeout(800)
    fr.locator("input[name=ibanAd]").click(); pg.keyboard.type("Elif Yılmaz", delay=90)
    fr.locator("input[name=iban]").click(); pg.keyboard.type("TR33 0006 1005 1978 6457 8413 26", delay=55); pg.wait_for_timeout(700)
    yazi(pg, "İsterseniz <em>boş</em> bırakın"); pg.wait_for_timeout(1900)
    return bas

def hiz(src, cik, h):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{O}/{src}.mp4", "-filter:v", f"setpts=PTS/{h},fps=30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19", "-an", f"{O}/{cik}.mp4"], check=True)

def birlestir(ad, parcalar, muzik):
    liste = f"{O}/{ad}-liste.txt"
    open(liste, "w").write("".join(f"file '{p}.mp4'\n" for p in parcalar))
    top = sum(float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{O}/{p}.mp4"], capture_output=True, text=True).stdout) for p in parcalar)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", liste, "-stream_loop", "-1", "-i", MUZ + muzik,
                    "-filter_complex", f"[1:a]atrim=0:{top:.2f},afade=t=in:d=0.4,afade=t=out:st={top - 1.8:.2f}:d=1.8[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-r", "30", "-c:a", "aac", "-b:a", "160k",
                    "-movflags", "+faststart", f"{O}/{ad}.mp4"], check=True)
    print(ad, "toplam", round(top, 1))

if __name__ == "__main__":
    hangi = sys.argv[1:] or ["sunnet", "dogum", "iban"]
    if "sunnet" in hangi:
        kart("s-kapak", kapak("sunnet", "Dijital sünnet davetiyesi", "500<span>TL</span>", "Şehzadeniz için taçlı, zarflı, müzikli davetiye", "WhatsApp'tan tek linkle gönder", ["#e9cf8e", "#fff"]), 2.7)
        kayit("s-zarf0", zarf_sahne("sunnet", "Sünnet", "sehzade", ["Zarf <em>açılır</em>", "Taçlı <em>şehzade</em> tasarımı", "Geri sayım · <em>takvim</em>"])); hiz("s-zarf0", "s-zarf", 1.35)
        kayit("s-hero0", hero_sahne("sunnet", [("Sünnet", "minik"), ("Sünnet", "sehzade")], ["Açık renk: <em>Minik Şehzade</em>", "Koyu renk: <em>Şehzade</em>"])); hiz("s-hero0", "s-hero", 1.2)
        kart("s-son", son("sunnet", "Sünnet davetiyesi", ["Zarf açılışı", "Müzik", "LCV", "Takvime ekle", "IBAN"], ["#e9cf8e", "#fff"]), 3.6)
        birlestir("LaVie-sunnet-davetiyesi", ["s-kapak", "s-zarf", "s-hero", "s-son"], "dugun-piyanosu.mp3")
    if "dogum" in hangi:
        kart("d-kapak", kapak("dogum", "Doğum günü · Baby shower", "500<span>TL</span>", "Balonlu, pastalı, bulutlu dijital davetiye", "Linki gönder, kim geliyor gör", ["#ffe08a", "#fff", "#8ccbe8", "#a7d8b0"]), 2.7)
        kayit("d-zarf0", zarf_sahne("dogum", "Doğum Günü", "balon", ["Zarf <em>açılır</em>", "Balonlar <em>uçuşur</em>", "Geri sayım <em>başlar</em>"])); hiz("d-zarf0", "d-zarf", 1.35)
        kayit("d-hero0", hero_sahne("dogum", [("Doğum Günü", "pasta"), ("Baby Shower", "bulut")], ["Pasta ve <em>mum</em>", "Baby <em>shower</em>"])); hiz("d-hero0", "d-hero", 1.2)
        kart("d-son", son("dogum", "Doğum günü · Baby shower", ["Zarf açılışı", "Müzik", "LCV", "Takvime ekle", "Hatıra defteri"], ["#ffe08a", "#fff", "#8ccbe8"]), 3.6)
        birlestir("LaVie-dogum-gunu-baby-shower", ["d-kapak", "d-zarf", "d-hero", "d-son"], "yesil-kirlar.mp3")
    if "iban" in hangi:
        kart("i-kapak", kapak("iban", "Düğünde takı yerine", "IBAN?", "Davetiyenize şık bir hediye bölümü ekleyin", "Tek dokunuşla kopyalanır", ["#f3d9a4", "#fff"], buyuk_boy=260), 2.7)
        kayit("i-davet0", iban_sahne); hiz("i-davet0", "i-davet", 1.25)
        kayit("i-panel0", panel_sahne); hiz("i-panel0", "i-panel", 1.5)
        kart("i-son", son("iban", "Dijital davetiye", ["Zarf açılışı", "Müzik", "LCV", "IBAN", "Takvime ekle"], ["#f3d9a4", "#fff"]), 3.6)
        birlestir("LaVie-taki-yerine-iban", ["i-kapak", "i-davet", "i-panel", "i-son"], "dugun-piyanosu.mp3")
