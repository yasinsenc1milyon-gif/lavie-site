# Dijital davetiye örnekleri galerisi: public/dijital-davetiye-ornekleri.html
import json, html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from tur_sayfalari import U, KOK, CSS, IG, WA

def e(s): return html.escape(str(s), quote=True)

SLUG = "dijital-davetiye-ornekleri"
TURLER = ["Nişan", "Düğün", "Kına", "Söz"]
# (id, ad, varsayılan tür, kısa açıklama, uygun türler)
TASARIMLAR = [
 ("elele", "El Ele", "Nişan", "Yüzüklü eller el çizimi; sade, samimi ve modern bir nişan davetiyesi.", "Nişan · Söz"),
 ("kalp", "Kalp Balon", "Nişan", "Kahverengi mürekkeple çizilmiş kalp balon; sıcak ve romantik.", "Nişan · Söz · Düğün"),
 ("kadeh", "Kadeh Kadehe", "Düğün", "Kadeh tokuşturan eller ve iri başlık; eğlenceli, kutlama havasında.", "Düğün · Nişan"),
 ("altin", "Altın Varak", "Nişan", "Koyu zemin, altın monogram ve çerçeve; lüks ve klasik.", "Nişan · Düğün"),
 ("mektup", "Mühürlü Mektup", "Nişan", "Mühürlü mektup zarfı ve zarif yazı; klasik davetiye sevenlere.", "Nişan · Düğün · Söz"),
 ("kemer", "Bahar Kemeri", "Düğün", "Çiçekli kemer ve yeşil tonlar; bahar ve yaz düğünleri için.", "Düğün · Nişan"),
 ("ay", "Ay Işığı", "Düğün", "Lacivert gece, yıldızlar ve ay evreleri; gece düğünlerine çok yakışır.", "Düğün · Nişan"),
 ("kurdele", "Kırmızı Kurdele", "Kına", "El çizimi kırmızı kurdele çerçeve; kına gecesinin rengi.", "Kına · Nişan"),
 ("fiyonk", "Saten Fiyonk", "Söz", "Pudra tonları ve saten fiyonk; söz ve kız isteme için zarif.", "Söz · Nişan"),
 ("mocha", "Mocha Editoryal", "Nişan", "Dergi kapağı düzeni ve kahve tonları; modern çiftler için.", "Nişan · Düğün"),
 ("sofra", "Akşam Sofrası", "Nişan", "Mumlar ve kadehler; akşam yemeğiyle yapılan nişan ve söz için.", "Nişan · Söz"),
 ("araba", "Gelin Arabası", "Nişan", "Kurdeleli gelin arabası çizimi; neşeli ve eğlenceli.", "Nişan · Düğün"),
 ("mavi", "Mavi Mürekkep", "Nişan", "Mavi mürekkep el çizimleri; ferah ve minimal.", "Nişan · Söz"),
 ("sade", "Sessiz Lüks", "Nişan", "Bol beyaz alan ve ince tipografi; sade ve şık.", "Nişan · Düğün · Söz"),
]
TUR_SAYFA = {"Nişan": "dijital-nisan-davetiyesi", "Düğün": "dijital-dugun-davetiyesi", "Kına": "dijital-kina-davetiyesi", "Söz": "dijital-soz-davetiyesi"}
SSS = [
 ("Dijital davetiye örneklerini kendi isimlerimle görebilir miyim?", "Evet. Her örnekte \"Bu tasarımla oluştur\" düğmesine basıp isimlerinizi, tarihinizi ve mekânınızı yazdığınızda davetiyeniz canlı önizlemede anında görünür. Önizleme ücretsizdir; ödemeyi beğendikten sonra yaparsınız."),
 ("Tasarımlar nişan, düğün, kına ve söz için ayrı mı?", "Hayır. Buradaki tasarımların hepsi her davet türüyle kullanılabilir; seçtiğiniz türe göre başlık (Nişanlanıyoruz, Evleniyoruz, Kına gecemize davetlisiniz gibi) kendiliğinden değişir. Yukarıdaki türü değiştirerek örnekleri o türe göre açabilirsiniz."),
 ("Dijital davetiye nasıl gönderilir?", "Davetiyeniz bir link olarak hazırlanır. Bu linki WhatsApp, SMS ya da sosyal medyadan dilediğiniz kadar kişiye gönderebilirsiniz; misafirlerin uygulama indirmesi gerekmez."),
 ("Bir dijital davetiye kaç TL?", "LaVie'de davetiye sitesi 500 TL'dir ve tek seferlik ödenir; zarf açılışı, müzik, geri sayım, konum, program, katılım (LCV) formu, hatıra defteri ve size özel panel dahildir. Fotoğraflı ve özel açılışlı el çizimi tasarımlar isterseniz Premium Plan 2.000 TL'dir."),
 ("Bilgileri sonradan değiştirebilir miyim?", "Evet. Size özel panelden müziği, saat, mekân, program ve davet notunu dilediğiniz zaman değiştirebilirsiniz; davetiyenizin linki değişmez. Seçtiğiniz tasarım sabit kalır."),
]

def sayfa():
    url = f"{U}/{SLUG}"
    title = "Dijital Davetiye Örnekleri: 14 Canlı Nişan ve Düğün Davetiyesi | LaVie"
    desc = "Dijital davetiye örnekleri: nişan, düğün, kına ve söz için 14 el çizimi tasarım. Her örneği canlı açın, kendi isimlerinizle ücretsiz deneyin. 500 TL tek seferlik."
    col = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Dijital Davetiye Örnekleri", "description": desc, "url": url, "inLanguage": "tr-TR",
           "publisher": {"@type": "Organization", "name": "LaVie Davetiye", "url": U + "/"},
           "mainEntity": {"@type": "ItemList", "numberOfItems": len(TASARIMLAR), "itemListElement": [
               {"@type": "ListItem", "position": i + 1, "name": f"{ad} dijital davetiye", "url": f"{U}/d?c=ornek&tur={tur}&t={t}",
                "image": f"{U}/ornek/{t}.webp"} for i, (t, ad, tur, _, _) in enumerate(TASARIMLAR)]}}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Ana sayfa", "item": U + "/"},
        {"@type": "ListItem", "position": 2, "name": "Dijital davetiye örnekleri", "item": url}]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in SSS]}
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (col, bc, faq))
    kart = "".join(f'''<article class="orn" data-t="{t}" data-tur="{tur}">
  <a class="gor" href="/d?c=ornek&amp;tur={tur}&amp;t={t}" target="_blank" rel="noopener" data-onizle><img src="/ornek/{t}.webp" alt="{e(ad)} dijital davetiye örneği" width="400" height="800" loading="lazy"></a>
  <div class="bil"><h3>{e(ad)}</h3><p>{e(ac)}</p><small>{e(uy)}</small>
  <div class="dg"><a class="btn sec" href="/d?c=ornek&amp;tur={tur}&amp;t={t}" target="_blank" rel="noopener" data-onizle>Canlı önizle</a><a class="btn pri" href="/?tur={tur}&amp;t={t}#olustur" data-olustur>Bu tasarımla oluştur</a></div></div>
</article>''' for t, ad, tur, ac, uy in TASARIMLAR)
    cips = "".join(f'<button type="button" data-tur="{t}"{" aria-pressed=\"true\"" if i == 0 else ""}>{t}</button>' for i, t in enumerate(["Tümü"] + TURLER))
    sss = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in SSS)
    turler = "".join(f'<a href="/{s}">Dijital {t.lower()} davetiyesi</a>' for t, s in TUR_SAYFA.items())
    ek_css = """
.orn-gri{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:22px;margin-top:26px}
.orn{background:#fff;border:1px solid var(--line);border-radius:22px;overflow:hidden;display:flex;flex-direction:column}
.orn .gor{display:block;background:#f1ece8;aspect-ratio:2/3;overflow:hidden}
.orn img{width:100%;height:auto;display:block;transition:transform .4s}
.orn .gor:hover img{transform:scale(1.03)}
.orn .bil{padding:16px 18px 18px;display:flex;flex-direction:column;gap:6px;flex:1}
.orn h3{margin:0;font-size:1.25rem}.orn p{margin:0;font-size:.93rem;color:var(--muted)}
.orn small{font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;color:var(--gold);font-weight:500}
.orn .dg{display:flex;gap:8px;margin-top:auto;padding-top:10px;flex-wrap:wrap}.orn .dg .btn{flex:1;justify-content:center;font-size:.85rem;padding:10px 12px;white-space:nowrap}
.cips{display:flex;gap:8px;flex-wrap:wrap;margin-top:18px}
.cips button{font:inherit;font-size:.9rem;padding:8px 16px;border-radius:99px;border:1px solid var(--line);background:#fff;cursor:pointer;color:var(--ink)}
.cips button[aria-pressed="true"]{background:var(--accent);border-color:var(--accent);color:#fff}
@media (max-width:600px){.orn-gri{grid-template-columns:1fr 1fr;gap:12px}.orn{border-radius:16px}.orn .bil{padding:10px 12px 12px;gap:4px}.orn h3{font-size:1.02rem}.orn p{display:none}.orn small{font-size:.62rem;letter-spacing:.08em}.orn .dg{flex-direction:column;gap:6px}.orn .dg .btn{font-size:.78rem;padding:8px 10px}}
.ipucu{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px;margin-top:18px}
"""
    return f"""<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-48.png" sizes="48x48" type="image/png"><link rel="apple-touch-icon" href="/favicon-180.png">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#f6f3f1">
<meta property="og:type" content="website"><meta property="og:locale" content="tr_TR"><meta property="og:site_name" content="LaVie Davetiye">
<meta property="og:title" content="Dijital Davetiye Örnekleri · LaVie"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{U}/og/lavie.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Italiana&family=Pinyon+Script&family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Jost:wght@400;500&display=swap" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Italiana&family=Pinyon+Script&family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Jost:wght@400;500&display=swap"></noscript>
{ld}
<style>{CSS}{ek_css}</style>
</head>
<body>
<a class="ust-serit" href="https://instagram.com/la.viecreative" target="_blank" rel="noopener"><div class="in">{IG}<span>Instagram'da biz: <b>@la.viecreative</b></span></div></a>
<header class="nav"><div class="in"><a href="/" aria-label="LaVie Davetiye ana sayfa"><img src="/logo.svg" alt="La Vie Creative Studio" width="630" height="165"></a><a class="btn pri" href="/#olustur">Davetiyemi oluştur</a></div></header>
<main>
<div class="in yol"><a href="/">Ana sayfa</a> › Dijital davetiye örnekleri</div>
<section class="blk" style="padding-top:24px"><div class="in">
  <div class="eyebrow">14 canlı tasarım</div>
  <h1>Dijital davetiye <em>örnekleri</em></h1>
  <p class="lead">Nişan, düğün, kına ve söz için hazırladığımız el çizimi dijital davetiyelerin hepsi burada. Her örneği canlı açıp zarfını kendiniz açabilir, beğendiğinizi tek dokunuşla kendi isimlerinizle deneyebilirsiniz. Tüm tasarımlar <b>500 TL</b>, tek seferlik.</p>
  <div class="cips" role="group" aria-label="Davet türü">{cips}</div>
  <div class="orn-gri" id="galeri">{kart}</div>
</div></section>

<section class="blk gri"><div class="in">
  <div class="eyebrow">Seçim rehberi</div>
  <h2>Hangi dijital davetiye size uygun?</h2>
  <div class="ipucu">
    <div class="kart"><h3>Davetin saatine göre</h3><p>Gündüz ve bahçe düğünlerinde Bahar Kemeri, Mavi Mürekkep gibi açık tonlar; akşam ve gece davetlerinde Ay Işığı, Altın Varak gibi koyu zeminler daha iyi durur.</p></div>
    <div class="kart"><h3>Davetin havasına göre</h3><p>Samimi ve eğlenceli bir kutlama için Kadeh Kadehe, Gelin Arabası ya da Kalp Balon; daha resmî ve klasik bir davet için Mühürlü Mektup ya da Sessiz Lüks.</p></div>
    <div class="kart"><h3>Davet türüne göre</h3><p>Kına gecesinde kırmızı tonlar (Kırmızı Kurdele), söz ve kız istemede pudra tonlar (Saten Fiyonk) en çok tercih edilenler. Ama her tasarım her türle kullanılabilir.</p></div>
    <div class="kart"><h3>Önce isimlerinizle görün</h3><p>Ekranda başlığın, isimlerin ve tarihin nasıl durduğunu görmenin en iyi yolu denemektir. Önizleme ücretsiz; ödemeyi beğendikten sonra yaparsınız.</p></div>
  </div>
</div></section>

<section class="blk"><div class="in">
  <div class="fiyat">
    <div><h2>Her tasarımda aynı özellikler</h2><p>Zarf açılışı, müzik, geri sayım, konum ve program, katılım (LCV) formu, hatıra defteri ve kimin geleceğini gösteren size özel panel. Abonelik yok.</p></div>
    <div><div class="tl">500<small>TL</small></div><a class="btn pri" href="/#olustur">Davetiyemi oluştur</a></div>
  </div>
</div></section>

<section class="blk" style="padding-top:0"><div class="in">
  <div class="eyebrow">Sıkça sorulanlar</div>
  <h2>Dijital davetiye örnekleri hakkında</h2>
  <div class="sss">{sss}</div>
  <h2 style="font-size:1.6rem;margin-top:48px">Davet türüne göre</h2>
  <div class="diger">{turler}<a href="/nisan-davetiyesi-sozleri">Nişan davetiyesi sözleri</a><a href="/dugun-davetiyesi-sozleri">Düğün davetiyesi sözleri</a><a href="/davetiye-sozu-olusturucu">Davetiye sözü oluşturucu</a></div>
</div></section>
</main>
<footer><div class="in"><a href="/" aria-label="LaVie Davetiye"><img src="/logo-acik.svg" alt="La Vie Creative Studio" width="630" height="165"></a><span>© <span id="yil">2026</span> LaVie Davetiye · <a href="https://instagram.com/la.viecreative" target="_blank" rel="noopener">@la.viecreative</a></span></div></footer>
<a class="destek" id="destek" target="_blank" rel="noopener" aria-label="WhatsApp destek hattı">{WA}</a>
<script src="/ayarlar.js"></script>
<script>
document.getElementById("yil").textContent = new Date().getFullYear();
document.getElementById("destek").href = "https://wa.me/" + window.LAVIE_AYAR.WHATSAPP + "?text=" + encodeURIComponent("Merhaba LaVie, dijital davetiye örnekleri hakkında bilgi almak istiyorum.");
// Tür seçimi: önizleme ve oluşturma linkleri seçilen türle açılır
document.querySelectorAll(".cips button").forEach(b => b.onclick = () => {{
  document.querySelectorAll(".cips button").forEach(x => x.setAttribute("aria-pressed", String(x === b)));
  const sec = b.dataset.tur;
  document.querySelectorAll(".orn").forEach(k => {{
    const tur = sec === "Tümü" ? k.dataset.tur : sec, t = k.dataset.t;
    k.querySelectorAll("[data-onizle]").forEach(a => a.href = "/d?c=ornek&tur=" + encodeURIComponent(tur) + "&t=" + t);
    k.querySelector("[data-olustur]").href = "/?tur=" + encodeURIComponent(tur) + "&t=" + t + "#olustur";
  }});
}});
</script>
</body>
</html>
"""

if __name__ == "__main__":
    for t, *_ in TASARIMLAR:
        assert os.path.exists(os.path.join(KOK, "ornek", t + ".webp")), t
    for s in TUR_SAYFA.values():
        assert os.path.exists(os.path.join(KOK, s + ".html")), s
    open(os.path.join(KOK, SLUG + ".html"), "w", encoding="utf8").write(sayfa())
    print("ok", SLUG)
