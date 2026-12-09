# Premium tasarım videoları (1080x1920, Shorts/TikTok)
import os, sys, json, time, subprocess
import yeni_video as Y
from yeni_video import kart, kayit, ac, yazi, dokun, kaydir, inv_kok, hiz, q

O = "premium2"; os.makedirs(O, exist_ok=True); os.makedirs("vtmp6", exist_ok=True)
Y.O = O
Y.TEMA["pro"] = dict(zemin="radial-gradient(110% 70% at 50% 38%,#5a1a26 0%,#3a0d16 55%,#1e050a 100%)", vurgu="#e7c98a", koyu="#2a080e")
Y.SAR = Y.SAR.replace('<div class="r">500 TL</div>', '<div class="r">PREMIUM</div>')
MUZ = Y.MUZ
YENI = "/tmp/claude-0/-home-claude/efde8596-81d7-5ef2-b440-751e64211b0c/scratchpad/muzik_yeni/"

def _vctx_patch():
    # kayıt dizinini ayır
    import yeni_video
    src = yeni_video.kayit.__code__
_vctx_patch()

def kapak(ust, buyuk, alt, dugme):
    T = Y.TEMA["pro"]
    return f"""<html><head><style>{Y.ORT.replace('%Z%', T['zemin'])}
.u{{font-size:50px;letter-spacing:.34em;text-transform:uppercase;color:{T['vurgu']};opacity:0;animation:in .45s .05s forwards;padding:0 60px;line-height:1.3}}
.f{{font-family:'Pinyon Script';font-size:210px;line-height:1.05;margin:30px 0 10px;color:#fff;transform:scale(.6);opacity:0;animation:pop2 .7s .35s cubic-bezier(.2,1.4,.4,1) forwards;padding:0 40px}}
@keyframes pop2{{to{{transform:scale(1);opacity:1}}}}
.c{{width:0;height:2px;background:{T['vurgu']};margin:10px auto 34px;animation:cz .6s .8s forwards}}@keyframes cz{{to{{width:360px}}}}
.a{{font-family:'Cormorant Garamond';font-style:italic;font-size:66px;line-height:1.2;opacity:0;animation:in .5s 1s forwards;padding:0 80px;color:#f4e6cf}}
.b{{margin-top:60px;font-size:44px;padding:22px 48px;border-radius:99px;border:2px solid {T['vurgu']};color:{T['vurgu']};font-weight:500;opacity:0;animation:in .5s 1.35s forwards;letter-spacing:.04em}}
</style></head><body><img class="logo" src="data:image/svg+xml;base64,{Y.LOGO}">
<div class="u">{ust}</div><div class="f">{buyuk}</div><div class="c"></div><div class="a">{alt}</div><div class="b">{dugme}</div>{Y.patla([T['vurgu'], '#fff'])}</body></html>"""

def son(rozetler):
    T = Y.TEMA["pro"]
    return f"""<html><head><style>{Y.ORT.replace('%Z%', T['zemin'])}
body{{gap:30px}}img{{width:500px;opacity:0;animation:in .45s forwards}}
.u{{font-size:48px;letter-spacing:.3em;text-transform:uppercase;color:{T['vurgu']};opacity:0;animation:in .45s .1s forwards}}
.f{{font-family:'Cormorant Garamond';font-weight:500;font-size:230px;line-height:1;color:#fff;transform:scale(0);animation:pop .5s .25s cubic-bezier(.2,1.6,.4,1) forwards;font-variant-numeric:lining-nums}}
.f span{{font-family:Jost;font-size:.3em;vertical-align:1.6em;margin-left:14px;color:{T['vurgu']}}}
.alt{{font-size:46px;color:#f4e6cf;letter-spacing:.04em;opacity:0;animation:in .45s .5s forwards}}
.l{{display:flex;flex-wrap:wrap;justify-content:center;gap:16px;padding:0 70px;opacity:0;animation:in .45s .75s forwards}}
.l b{{font-weight:500;font-size:38px;padding:15px 28px;border:2px solid rgba(231,201,138,.6);border-radius:99px;color:#fff}}
.url{{margin-top:26px;font-size:62px;font-weight:500;padding:28px 60px;border-radius:99px;background:{T['vurgu']};color:{T['koyu']};opacity:0;animation:in .45s 1.05s forwards, nabiz 1.1s 1.6s ease-in-out infinite}}
</style></head><body><img src="data:image/svg+xml;base64,{Y.LOGO}"><div class="u">Premium Plan</div><div class="f">2.000<span>TL</span></div>
<div class="alt">tek seferlik · aynı gün hazır</div><div class="l">{''.join(f'<b>{r}</b>' for r in rozetler)}</div>
<div class="url">laviedavetiye.com</div>{Y.patla([T['vurgu'], '#fff'])}</body></html>"""

def kanca(pg, ust, alt=""):
    # İlk saniyeden görünen büyük soru (Shorts'ta kaydırıp geçmeyi azaltmak için)
    pg.evaluate("""([u,a])=>{const d=document.createElement('div');d.id='kanca';d.innerHTML=`<b>${u}</b>`+(a?`<span>${a}</span>`:'');
      d.style.cssText='position:fixed;left:0;right:0;top:290px;z-index:50;text-align:center;padding:34px 70px 40px;background:linear-gradient(180deg,rgba(20,4,8,.88),rgba(20,4,8,.72) 70%,rgba(20,4,8,0));transition:opacity .5s';
      d.querySelector('b').style.cssText="display:block;font:italic 600 92px/1.08 'Cormorant Garamond',serif;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.5)";
      const s=d.querySelector('span');if(s)s.style.cssText="display:inline-block;margin-top:22px;font:600 38px/1 Jost,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#2a080e;background:#e7c98a;padding:14px 26px;border-radius:99px";
      document.body.appendChild(d)}""", [ust, alt])

def kanca_kaldir(pg):
    pg.evaluate("(()=>{const d=document.getElementById('kanca');if(d){d.style.opacity=0;setTimeout(()=>d.remove(),600)}})()")

def hedef_js(sel, ofset):
    return f"""(()=>{{const e=document.querySelector({json.dumps(sel)});if(!e)return null;const k=document.querySelector('.inv');const s=(k&&k.scrollHeight>k.clientHeight+5)?k:document.scrollingElement;const r=e.getBoundingClientRect();return r.top+s.scrollTop-{ofset}}})()"""

def sahne(tasarim, tur, ilk, adimlar, dil=None, hook=None):
    """adimlar: [(selector, yazı, ofset, tıkla?)]"""
    def fn(pg, t0):
        yol = f"/d?c=ornek&tur={q(tur)}&t={tasarim}" + (f"&dil={dil}" if dil else "")
        fr = ac(pg, "pro", yol, 1800)
        if hook: kanca(pg, *hook)
        pg.wait_for_timeout(150)
        bas = time.time() - t0
        if hook:
            pg.wait_for_timeout(900)
            dokun(pg, fr, ".zarf .ac"); pg.wait_for_timeout(1500)
            kanca_kaldir(pg); yazi(pg, ilk); pg.wait_for_timeout(2600)
        else:
            yazi(pg, ilk); pg.wait_for_timeout(1300)
            dokun(pg, fr, ".zarf .ac"); pg.wait_for_timeout(4200)
        for sel, yz, ofset, tikla in adimlar:
            k = inv_kok(fr)
            h = fr.evaluate(hedef_js(sel, ofset))
            if h is None: continue
            yazi(pg, yz)
            kaydir(fr, max(0, h), 1700, k); pg.wait_for_timeout(500)
            if tikla:
                dokun(pg, fr, tikla); pg.wait_for_timeout(1800)
            pg.wait_for_timeout(1500)
        return bas
    return fn

ROZET = ["Fotoğraflı tasarım", "Özel açılış", "10 müzik", "Yabancı dil", "Misafir albümü"]
TASARIM = {
    "bordo": dict(kanca="Davetiyeniz mühürlü bir zarfla açılsın mı?", ad="Bordo Vintage", alt="Mühürlü zarf, kuşlar ve<br>fotoğraflarınızla çerçeveler",
                  ilk="Mühürlü <em>zarf</em>",
                  adim=[(".b-galeri", "Fotoğraflarınız <em>çerçevede</em>", 40, None),
                        (".cd", "Canlı <em>geri sayım</em>", 380, None),
                        (".b-detay", "Tarih · saat · <em>konum</em>", 120, None)]),
    "galeri": dict(kanca="Davetiyeniz bir tablo gibi açılsın mı?", ad="Yağlı Boya", alt="Tablo gibi açılan,<br>sanat galerisi davetiye",
                   ilk="Tablo gibi <em>açılış</em>",
                   adim=[(".g-yazi", "Yağlı boya <em>çerçeveler</em>", 300, None),
                         (".cd", "Canlı <em>geri sayım</em>", 380, None),
                         ("form.lcv,.katilim", "Tek dokunuşla <em>LCV</em>", 200, None)]),
    "dantel": dict(kanca="Misafirlerinize gümüş tepside bir mektup", ad="Dantel Mektup", alt="Gümüş tepside<br>mühürlü bir mektup",
                   ilk="Size bir <em>mektup</em> var",
                   adim=[(".d-sod,.d-ad", "Dantel <em>Save the Date</em>", 300, None),
                         ("[data-ac=d-detay]", "Detaylar <em>tepside</em>", 520, "[data-ac=d-detay]"),
                         (".cd", "Canlı <em>geri sayım</em>", 380, None)]),
}
TUR_KISA = {"Düğün": "Düğün", "Nişan": "Nişan", "Kına": "Kına", "Söz": "Söz"}
TUR_UST = {"Düğün": "Premium düğün davetiyesi", "Nişan": "Premium nişan davetiyesi", "Kına": "Premium kına davetiyesi", "Söz": "Premium söz davetiyesi"}
MUZIK = {"bordo": MUZ + "dugun-piyanosu.mp3", "galeri": YENI + "akustik.mp3", "dantel": MUZ + "yesil-kirlar.mp3"}

def birlestir(ad, parcalar, muzik):
    liste = f"{O}/{ad}-liste.txt"
    open(liste, "w").write("".join(f"file '{os.path.abspath(O + '/' + p + '.mp4')}'\n" for p in parcalar))
    top = sum(float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{O}/{p}.mp4"], capture_output=True, text=True).stdout) for p in parcalar)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", liste, "-stream_loop", "-1", "-i", muzik,
                    "-filter_complex", f"[1:a]atrim=0:{top:.2f},afade=t=in:d=0.4,afade=t=out:st={top - 1.8:.2f}:d=1.8[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-r", "30", "-c:a", "aac", "-b:a", "160k",
                    "-movflags", "+faststart", f"{O}/{ad}.mp4"], check=True)
    print(ad, "toplam", round(top, 1), flush=True)

def tasarim_video(t, tur):
    D = TASARIM[t]; ad = f"pro-{t}-{tur.lower().replace('ü','u').replace('ş','s').replace('ı','i').replace('ö','o').replace('ğ','g')}"
    kayit(f"{ad}-sahne0", sahne(t, tur, D["ilk"], D["adim"], hook=(D["kanca"], f"{D['ad']} · {TUR_KISA[tur]}"))); hiz(f"{ad}-sahne0", f"{ad}-sahne", 1.25)
    kart(f"{ad}-son", son(ROZET), 2.8)
    birlestir(ad, [f"{ad}-sahne", f"{ad}-son"], MUZIK[t])

def tanitim_video():
    ad = "pro-tanitim"
    kart(f"{ad}-kapak", kapak("Yeni sezon", "Premium", "Atölyemizde el çizimi<br>3 yeni davetiye", "Bordo · Yağlı Boya · Dantel"), 2.8)
    def fn(pg, t0):
        bas = None
        for t, yz in [("bordo", "Bordo <em>Vintage</em>"), ("galeri", "Yağlı <em>Boya</em>"), ("dantel", "Dantel <em>Mektup</em>")]:
            fr = ac(pg, "pro", f"/d?c=ornek&tur={q('Düğün')}&t={t}", 2800)
            if bas is None: bas = time.time() - t0
            yazi(pg, yz); pg.wait_for_timeout(700)
            dokun(pg, fr, ".zarf .ac"); pg.wait_for_timeout(3600)
            k = inv_kok(fr); h = fr.evaluate(hedef_js(".cd", 700)) or 900
            kaydir(fr, max(0, h), 1300, k); pg.wait_for_timeout(500)
        return bas
    kayit(f"{ad}-sahne0", fn); hiz(f"{ad}-sahne0", f"{ad}-sahne", 1.35)
    kart(f"{ad}-son", son(ROZET), 3.6)
    birlestir(ad, [f"{ad}-kapak", f"{ad}-sahne", f"{ad}-son"], YENI + "pop.mp3")

def dil_video():
    ad = "pro-dil"
    def fn(pg, t0):
        bas = None
        for dl, yz in [("en", "<em>English</em>"), ("de", "<em>Deutsch</em>"), ("ru", "<em>Русский</em>"), ("fr", "<em>Français</em>"), ("es", "<em>Español</em>")]:
            fr = ac(pg, "pro", f"/d?c=ornek&tur={q('Düğün')}&t=bordo&dil={dl}", 2800)
            if bas is None:
                kanca(pg, "Yabancı misafirleriniz mi var?", "Davetiyeniz 5 dilde"); pg.wait_for_timeout(400); bas = time.time() - t0; pg.wait_for_timeout(1300)
            yazi(pg, yz); pg.wait_for_timeout(1500)
        fr.locator(".zarf .ac").first.click(); pg.wait_for_timeout(3000)
        k = inv_kok(fr); h = fr.evaluate(hedef_js(".cd", 380)) or 900
        yazi(pg, "Geri sayım <em>da çevrilir</em>"); kaydir(fr, max(0, h), 1500, k); pg.wait_for_timeout(1800)
        return bas
    kayit(f"{ad}-sahne0", fn); hiz(f"{ad}-sahne0", f"{ad}-sahne", 1.15)
    kart(f"{ad}-son", son(ROZET), 2.8)
    birlestir(ad, [f"{ad}-sahne", f"{ad}-son"], YENI + "caz.mp3")

if __name__ == "__main__":
    hangi = sys.argv[1:]
    for h in hangi:
        if h == "tanitim": tanitim_video()
        elif h == "dil": dil_video()
        else:
            t, tur = h.split(":"); tasarim_video(t, tur)
