# Ücretsiz araç sayfaları: python3 araclar/araclar.py  (public/ içine yazar, site haritasını günceller)
import json, html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from tur_sayfalari import U, KOK, CSS, IG, WA, site_haritasi, og_gorsel, yeni_eklenenler, YENI_CSS, hub_ld
from rehber import YAZILAR

e = html.escape

ARAC_CSS = """
input[type=date],input[type=time]{-webkit-appearance:none;appearance:none;display:block;width:100%;max-width:100%;min-width:0;box-sizing:border-box;min-height:46px;text-align:left}input[type=date]::-webkit-date-and-time-value,input[type=time]::-webkit-date-and-time-value{text-align:left;margin:0}
.arac{background:#fff;border:1px solid var(--line);border-radius:22px;padding:20px;margin-top:26px;box-shadow:0 24px 50px -36px rgba(33,31,39,.4)}
@media(max-width:560px){.arac{padding:16px;border-radius:18px}}
.alan{display:grid;gap:5px;min-width:0}
.alan span{font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);font-weight:500}
.arac input,.arac select{font:inherit;font-size:16px;width:100%;padding:11px 12px;border:1px solid var(--line);border-radius:10px;background:var(--paper);color:var(--ink)}
.arac input:focus,.arac select:focus{outline:none;border-color:var(--accent);background:#fff}
.izgara{display:grid;gap:10px}
.iki{display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media(max-width:560px){.iki.tek{grid-template-columns:1fr}}
.ozet.para b{font-size:1.4rem;line-height:1.15}
.uc{display:grid;grid-template-columns:2fr 1fr 1fr;gap:10px}
@media(max-width:560px){.uc{grid-template-columns:1fr 1fr}.uc .genis{grid-column:1/-1}}
.seg{display:flex;flex-wrap:wrap;gap:6px}
.seg button{font:inherit;font-size:.86rem;padding:7px 13px;border-radius:999px;border:1px solid var(--line);background:#fff;color:var(--ink);cursor:pointer}
.seg button[aria-pressed="true"]{background:var(--accent);border-color:var(--accent);color:#fff}
.ozet{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin-top:16px}
@media(max-width:560px){.ozet{grid-template-columns:repeat(2,minmax(0,1fr))}}
.ozet div{background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:12px}
.ozet b{display:block;font-family:var(--display);font-weight:400;font-size:1.9rem;line-height:1;font-variant-numeric:tabular-nums}
.ozet span{font-size:.74rem;color:var(--muted)}
.ara{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-top:16px}
.ara input{flex:1 1 180px}
.satirlar{margin-top:12px;border:1px solid var(--line);border-radius:14px;overflow:hidden}
.satir{display:grid;grid-template-columns:1fr auto auto;gap:10px;align-items:center;padding:10px 12px;border-top:1px solid var(--line);background:#fff}
.satir:first-child{border-top:0}
.satir b{font-weight:500;display:block}.satir small{color:var(--muted);font-size:.8rem}
.adet{display:flex;align-items:center;gap:4px}
.adet button,.sil{width:30px;height:30px;border-radius:50%;border:1px solid var(--line);background:#fff;cursor:pointer;font:inherit;line-height:1;color:var(--ink)}
.adet b{min-width:22px;text-align:center;font-variant-numeric:tabular-nums}
.sil{color:#a14d4d}
.bos{padding:26px 14px;text-align:center;color:var(--muted);background:#fff}
.dugmeler{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}
.dugmeler .btn{padding:11px 18px;font-size:.88rem}
.btn.kucuk{padding:10px 16px;font-size:.88rem}
.not{font-size:.8rem;color:var(--muted);margin-top:10px}
.cta-kutu{background:var(--soft);border:1px solid #dcd0e2;border-radius:20px;padding:24px;margin:34px 0;display:grid;gap:10px}
.cta-kutu b{font-family:var(--display);font-weight:400;font-size:1.7rem;line-height:1.1}.cta-kutu p{margin:0}.cta-kutu .btn{justify-self:start}
.makale{max-width:760px}.makale h2{font-size:clamp(1.6rem,4vw,2.1rem);margin:44px 0 10px}.makale p,.makale li{color:#3d3a44;line-height:1.75}
.kalem{display:grid;grid-template-columns:1fr 130px;gap:10px;align-items:center;padding:10px 0;border-top:1px solid var(--line)}
.kalem:first-child{border-top:0}
.kalem .ad b{font-weight:500}.kalem .ad small{display:block;color:var(--muted);font-size:.78rem}
.kalem input{text-align:right;font-variant-numeric:tabular-nums}
.cubuk{height:6px;border-radius:999px;background:#eee6ea;margin-top:6px;overflow:hidden}.cubuk i{display:block;height:100%;background:var(--accent)}
.durum{margin-top:14px;padding:12px 14px;border-radius:12px;font-size:.92rem}
.durum.iyi{background:#e5f4ea;color:#2f5f40}.durum.asim{background:#f6e6e6;color:#8a3a3a}
.kars{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}
.kars div{border:1px solid var(--line);border-radius:14px;padding:14px;background:var(--paper)}
.kars div.vurgu{background:var(--soft);border-color:#dcd0e2}
.kars b{display:block;font-family:var(--display);font-weight:400;font-size:1.8rem;line-height:1.1}
.kars span{font-size:.8rem;color:var(--muted)}
.tasarruf{margin-top:10px;font-size:.95rem}
.durum.orta{background:#f7efdf;color:#7a5a22}
.lejant{display:flex;flex-wrap:wrap;gap:6px 14px;margin-top:16px;font-size:.8rem;color:var(--muted)}
.lejant span{display:flex;align-items:center;gap:6px}.lejant i.g{width:14px;height:14px;border-radius:4px;display:inline-block}
.aylar{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px 16px;margin-top:16px}
@media(max-width:700px){.aylar{grid-template-columns:repeat(2,minmax(0,1fr));gap:16px 10px}}
.ay b{font-family:var(--display);font-weight:400;font-size:1.25rem;display:block;margin-bottom:6px}
.hg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:2px}
.hg i{font-style:normal;font-size:.62rem;color:var(--muted);text-align:center}
.hg button{font:inherit;font-size:.74rem;aspect-ratio:1;border:0;border-radius:5px;cursor:pointer;padding:0;font-variant-numeric:tabular-nums;color:var(--ink)}
.g.uygun{background:#e6f2e9}.g.uzun{background:#8fc29f;color:#16301f}.g.yogun{background:#f2dfb5}.g.ikiBayram{background:#efe2cf}
.g.ramazan{background:#e3d6ea}.g.bayram{background:#c98f8f;color:#fff}.g.tatil{background:#b9cde3}.g.kandil{background:#e3d6ea}
.hg button.sol{background:transparent;color:#c5bdc2}
.hg button.sec{outline:2px solid var(--ink);outline-offset:1px;font-weight:500}
.arac input[type=date]{min-width:0;max-width:100%;min-height:46px;-webkit-appearance:none;appearance:none}
.etiketler{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:8px;margin-top:18px}
.etiket{display:grid;gap:8px;background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:12px 14px;min-width:0}
.etiket b{font-weight:500;font-size:1.02rem;overflow-wrap:anywhere;color:var(--accent)}
.etiket-d{display:flex;gap:6px;flex-wrap:wrap}
.etiket-d button,.etiket-d a{font:inherit;font-size:.8rem;font-weight:500;border:1px solid var(--line);background:#fff;color:var(--ink);border-radius:999px;padding:7px 13px;cursor:pointer;text-decoration:none;line-height:1.2}
.etiket-d a:hover,.etiket-d button:hover{border-color:var(--accent)}
.sayac-kutu{margin-top:18px;background:var(--soft);border:1px solid #dcd0e2;border-radius:18px;padding:18px 14px;text-align:center}
.sayac-baslik{margin:0;font-size:1.05rem}.sayac-baslik b{font-family:var(--display);font-weight:400;font-size:1.5rem;overflow-wrap:anywhere}
.sayac-alt{margin:10px 0 0;color:var(--muted);font-size:.9rem}
.ozet.sayac{margin-top:12px}.ozet.sayac div{background:#fff;text-align:center;padding:14px 6px}
.ozet.sayac b{font-size:clamp(1.9rem,8vw,2.8rem)}
.ozet.sayac .tam{grid-column:1/-1}.ozet.sayac .tam b{font-size:1.8rem;margin-bottom:6px}
@media(max-width:560px){.ozet.sayac{grid-template-columns:repeat(4,minmax(0,1fr));gap:6px}.ozet.sayac div{padding:12px 2px}}
.satir.adim{grid-template-columns:1fr auto}.satir.adim span:empty{display:none}
.rozet-k{font-size:.76rem;background:var(--paper);border:1px solid var(--line);border-radius:999px;padding:4px 10px;white-space:nowrap}
.satir.gecti b,.satir.gecti small{color:#a39ca5}.satir.gecti b{text-decoration:line-through}
.mesajlar{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:10px;margin-top:18px}
.mesaj{display:grid;gap:8px;align-content:start;background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:12px 14px;min-width:0}
.mesaj small{font-size:.7rem;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);font-weight:500}
.mesaj p{margin:0;white-space:pre-wrap;overflow-wrap:anywhere;font-size:.95rem;line-height:1.55}
.arac textarea{font:inherit;font-size:16px;width:100%;box-sizing:border-box;padding:11px 12px;border:1px solid var(--line);border-radius:10px;background:var(--paper);color:var(--ink);resize:vertical}
.arac textarea:focus{outline:none;border-color:var(--accent);background:#fff}
.notlar{grid-template-columns:repeat(auto-fill,minmax(220px,1fr))}.mesaj.secili{border-color:var(--accent);background:var(--soft)}
.onizleme{margin-top:16px;padding:22px 12px;border:1px dashed var(--line);border-radius:14px;background:var(--paper);display:grid;justify-items:center;gap:6px}
.onizleme .not{margin:0;text-align:center}
.etk{box-sizing:border-box;background:#fff;border:.3mm solid #cbbfd3;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:2.5mm 3mm;gap:.8mm;overflow:hidden;color:#2b2732}
.etk.yuv{border-radius:50%;padding:4mm 5mm}
.etk-m{margin:0;font-family:var(--serif);font-style:italic;font-size:calc(2.7mm * var(--o));line-height:1.2}
.etk-c{font-family:var(--display);font-weight:400;font-size:calc(3.9mm * var(--o));line-height:1.1;color:var(--accent);overflow-wrap:anywhere}
.etk-t{font-size:calc(2.1mm * var(--o));letter-spacing:.08em;color:#6a6570}
#baski{display:none}
.masalar{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:10px;margin-top:14px}
.masa{background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:12px;min-width:0;display:grid;gap:6px;align-content:start}
.masa.tam{border-color:#8fc29f}.masa.tasti{border-color:#c98f8f;background:#fbf1f1}.masa.tasti .cubuk i{background:#c98f8f}
.masa-b{display:flex;align-items:center;justify-content:space-between;gap:8px;min-width:0}
.masa-ad{font:inherit;font-family:var(--display);font-size:1.3rem;line-height:1.15;background:none;border:0;padding:0;color:var(--ink);cursor:pointer;text-align:left;overflow-wrap:anywhere;min-width:0}
.masa-b small{color:var(--muted);font-size:.85rem;white-space:nowrap;font-variant-numeric:tabular-nums}
.masa .cubuk{margin-top:0}.masa-d{justify-content:flex-end;margin-top:2px}
.mk{list-style:none;margin:8px 0 0;padding:0;display:grid;gap:6px}
.mk li{display:grid;grid-template-columns:minmax(0,1fr);gap:6px;background:#fff;border:1px solid var(--line);border-radius:10px;padding:8px 10px;font-size:.92rem;min-width:0}
.mk li>span:first-child{overflow-wrap:anywhere}.mk li small{color:var(--muted);font-size:.8rem}
.mk-d{display:flex;gap:6px;align-items:center;min-width:0}
.arac .mk-d select{padding:6px 8px;min-width:0;flex:1}
.bekleyen h3{font-size:1.15rem;margin:16px 0 0;font-weight:500}.bekleyen h3 small{color:var(--muted);font-size:.85rem;font-weight:400}
.bekleyen .mk{grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}
.satir.taki{grid-template-columns:minmax(0,1fr) auto}.satir.taki b{overflow-wrap:anywhere}.satir.taki small{display:block}
.tk-m{display:inline-block;margin:4px 0 3px;font-size:.84rem;font-weight:500;color:var(--accent);background:var(--soft);border:1px solid #dcd0e2;border-radius:999px;padding:3px 10px}
.tk-d{display:flex;gap:6px}.duz{width:30px;height:30px;border-radius:50%;border:1px solid var(--line);background:#fff;cursor:pointer;font:inherit;line-height:1;color:var(--ink)}
.satir.cy{grid-template-columns:minmax(0,1fr) auto}.cy-l{display:flex;gap:10px;align-items:flex-start;cursor:pointer;min-width:0}.cy-l>span{min-width:0}.cy-l b{overflow-wrap:anywhere}.cy-l small{display:block}
.arac .cy-l input{width:22px;height:22px;min-width:22px;padding:0;margin:1px 0 0;accent-color:var(--accent);flex:none}
.cy-kat{margin-top:14px}.cy-bas{font:inherit;display:flex;justify-content:space-between;align-items:center;gap:10px;width:100%;background:none;border:0;padding:4px 2px;cursor:pointer;color:var(--ink);text-align:left}
.cy-bas b{font-family:var(--display);font-weight:400;font-size:1.3rem;margin-right:8px}.cy-bas small{color:var(--muted);font-size:.82rem;white-space:nowrap}.cy-bas i{font-style:normal;color:var(--muted)}
.cy-kat .satirlar{margin-top:8px}
@media print{.arac .ara,.arac .tk-d,.arac #bilgi{display:none!important}.cy-kat{break-inside:avoid}}
.arac [hidden]{display:none!important}
@media print{.arac .dugmeler,.arac form,.cta-kutu,.makale,.nav,.ust-serit,.destek,footer,.masa-d{display:none!important}}
@media print{@page{size:A4;margin:10mm}body.baski-var>:not(#baski){display:none!important}body.baski-var{background:#fff!important}body.baski-var #baski{display:flex!important;flex-wrap:wrap;gap:4mm;width:190mm}#baski .etk{break-inside:avoid;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.akis{margin-top:14px;display:grid;gap:8px}
.ak-s{display:grid;grid-template-columns:58px minmax(0,1fr);gap:6px 10px;align-items:center;background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:10px 12px}
.ak-saat{font-family:var(--display);font-weight:400;font-size:1.35rem;font-variant-numeric:tabular-nums;color:var(--accent)}
.ak-alt,.ak-not{grid-column:2}.ak-saat{grid-row:1}.ak-alt{display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center}
.arac .ak-s input{background:#fff;padding:8px 10px}.arac .ak-s .ak-not{font-size:16px;padding:7px 10px;color:var(--muted)}
.ak-sure{display:flex;align-items:center;gap:6px;font-size:.85rem;color:var(--muted)}.arac .ak-sure input{width:68px}
.ak-g{display:flex;align-items:center;gap:6px;font-size:.85rem;cursor:pointer}.arac .ak-g input{width:20px;height:20px;padding:0;margin:0;accent-color:var(--accent)}
.ak-s .ak-d{grid-column:1;grid-row:2/4;flex-direction:column;align-items:center;gap:4px;align-self:start}.ak-d .duz,.ak-d .sil{width:28px;height:28px}.duz:disabled{opacity:.35;cursor:default}
@media(max-width:400px){.ak-s{grid-template-columns:48px minmax(0,1fr);padding:10px}.ak-saat{font-size:1.15rem}}
#baski .pr-sayfa{width:100%;}#baski table{width:100%;border-collapse:collapse;font-size:11pt}#baski th,#baski td{border:.3mm solid #bbb;padding:2mm 3mm;text-align:left;vertical-align:top}#baski h2{margin:0 0 2mm}
"""

def kabuk(slug, title, desc, h1, giris, govde, script, ld_ekstra=(), cta_tur="Düğün"):
    url = f"{U}/{slug}"
    app = {"@context":"https://schema.org","@type":"WebApplication","name":h1[0]+" "+h1[1],"url":url,"applicationCategory":"LifestyleApplication","operatingSystem":"Web",
           "offers":{"@type":"Offer","price":"0","priceCurrency":"TRY"},"inLanguage":"tr-TR","publisher":{"@type":"Organization","name":"LaVie Davetiye","url":U+"/"}}
    bc = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Ana sayfa","item":U+"/"},{"@type":"ListItem","position":2,"name":"Ücretsiz araçlar","item":U+"/araclar"},{"@type":"ListItem","position":3,"name":h1[0]+" "+h1[1],"item":url}]}
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in (app,bc,*ld_ekstra))
    digerleri = "".join(f'<a href="/{a["slug"]}">{e(a["ad"])}</a>' for a in ARACLAR if a["slug"] != slug)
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
<meta property="og:title" content="{e(title.split(' | ')[0])}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{og_gorsel(slug)}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Italiana&family=Pinyon+Script&family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Jost:wght@400;500&display=swap" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Italiana&family=Pinyon+Script&family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Jost:wght@400;500&display=swap"></noscript>
{ld}
<style>{CSS}{ARAC_CSS}</style>
</head>
<body>
<a class="ust-serit" href="https://instagram.com/la.viecreative" target="_blank" rel="noopener"><div class="in">{IG}<span>Instagram'da biz: <b>@la.viecreative</b></span></div></a>
<header class="nav"><div class="in"><a href="/" aria-label="LaVie Davetiye ana sayfa"><img src="/logo.svg" alt="La Vie Creative Studio" width="630" height="165"></a><a class="btn pri" href="/?tur={cta_tur}#olustur">Davetiyemi oluştur</a></div></header>
<main class="in" style="padding-bottom:60px;max-width:860px">
<div class="yol"><a href="/">Ana sayfa</a> › <a href="/rehber#araclar">Blog</a> › {e(h1[0]+' '+h1[1])}</div>
<div class="eyebrow" style="margin-top:26px">Ücretsiz araç</div>
<h1>{e(h1[0])} <em>{e(h1[1])}</em></h1>
<p class="lead">{e(giris)}</p>
{govde}
<h2 style="font-size:1.5rem;margin-top:48px">Diğer ücretsiz araçlar</h2>
<div class="diger">{digerleri}<a href="/rehber">Blog</a></div>
</main>
<footer><div class="in"><a href="/" aria-label="LaVie Davetiye"><img src="/logo-acik.svg" alt="La Vie Creative Studio" width="630" height="165"></a><span>© <span id="yil">2026</span> LaVie Davetiye · <a href="https://instagram.com/la.viecreative" target="_blank" rel="noopener">@la.viecreative</a></span></div></footer>
<a class="destek" id="destek" target="_blank" rel="noopener" aria-label="WhatsApp destek hattı">{WA}</a>
<script src="/ayarlar.js"></script>
<script>
document.getElementById("yil").textContent = new Date().getFullYear();
document.getElementById("destek").href = "https://wa.me/" + window.LAVIE_AYAR.WHATSAPP + "?text=" + encodeURIComponent("Merhaba LaVie, dijital davetiye hakkında bilgi almak istiyorum.");
const $ = id => document.getElementById(id);
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}}[c]));
const oku = (k, v) => {{ try {{ const x = localStorage.getItem(k); return x ? JSON.parse(x) : v; }} catch {{ return v; }} }};
const yaz = (k, v) => {{ try {{ localStorage.setItem(k, JSON.stringify(v)); }} catch {{}} }};
const tl = n => (Math.round(n) || 0).toLocaleString("tr-TR") + " TL";
{script}
</script>
</body>
</html>
"""

def sss_html(sss):
    return '<div class="sss">' + "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q,a in sss) + "</div>"
def sss_ld(sss):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in sss]}

# ---------------- Davetli listesi ----------------
DL_SSS = [("Davetli listesi nasıl hazırlanır?", "Önce iki tarafın aile, akraba, arkadaş ve iş çevrelerini ayrı ayrı yazın. Her kayda kaç kişi geleceğini (eşler, çocuklar) ekleyin. Toplam sayıyı salon kapasitenizle karşılaştırın, gerekirse grupları daraltın. Son hâlini Excel'e aktarıp aileyle paylaşın."),
          ("Listem nereye kaydediliyor?", "Listeniz yalnızca kendi telefonunuzda ya da bilgisayarınızda, bu tarayıcıda saklanır. Bize hiçbir bilgi gönderilmez. Başka bir cihazda kullanmak için listeyi Excel'e aktarabilirsiniz."),
          ("Listeyi Excel'de nasıl açarım?", "'Excel'e aktar' düğmesine basınca bir CSV dosyası iner. Excel, Numbers ya da Google E-Tablolar bu dosyayı doğrudan açar; Türkçe karakterler korunur."),
          ("Kaç kişilik davetiye basmalıyım?", "Kâğıt davetiye kişi başı değil hane başı gönderilir; genellikle davetli sayısının yarısı ile üçte biri arası adet yeterlidir. Dijital davetiyede adet sınırı yoktur, tek link herkese gönderilir.")]
DL_GOVDE = """
<div class="arac">
  <form id="ekleForm" class="izgara" autocomplete="off">
    <div class="uc">
      <label class="alan genis"><span>Ad soyad</span><input id="ad" placeholder="Örn. Ayşe ve Mehmet Kaya" required></label>
      <label class="alan"><span>Kişi</span><input id="kisi" type="number" min="1" max="30" value="2" inputmode="numeric"></label>
      <label class="alan"><span>Grup</span><select id="grup"><option>Aile</option><option>Akraba</option><option>Arkadaş</option><option>İş</option><option>Komşu</option><option>Diğer</option></select></label>
    </div>
    <div class="iki tek">
      <div class="alan"><span>Taraf</span><div class="seg" id="tarafSec"></div></div>
      <label class="alan"><span>Telefon (isteğe bağlı)</span><input id="tel" type="tel" inputmode="tel" placeholder="05XX XXX XX XX"></label>
    </div>
    <button class="btn pri kucuk" type="submit" style="justify-self:start">+ Listeye ekle</button>
  </form>
  <div class="ozet" id="ozet"></div>
  <div class="ara"><input id="ara" type="search" placeholder="Listede ara"><div class="seg" id="filtre"></div></div>
  <div class="satirlar" id="liste"></div>
  <div class="dugmeler">
    <button class="btn sec" type="button" id="excel">Excel'e aktar</button>
    <button class="btn sec" type="button" id="yazdir">Yazdır</button>
    <button class="btn sec" type="button" id="temizle" style="color:#a14d4d">Listeyi temizle</button>
  </div>
  <p class="not">Listeniz yalnızca bu cihazda saklanır, bize gönderilmez.</p>
</div>
<div class="cta-kutu"><b>Listeniz hazır, şimdi davet zamanı</b><p>Bu listedeki herkese tek bir linkle zarfı açılan, müzikli davetiyenizi gönderin; kimin geldiğini ve kaç kişi olduğunu panelinizden canlı takip edin. 500 TL, tek seferlik.</p><a class="btn pri" href="/?tur=Düğün#olustur">Davetiyemi oluştur</a></div>
<section class="makale">
<h2>Davetli listesi hazırlarken 5 ipucu</h2>
<ol>
<li><b>Önce sınırı belirleyin.</b> Salonun kapasitesi ve bütçeniz toplam kişi sayısını belirler; listeye bu rakamı bilerek başlayın.</li>
<li><b>Tarafları ayrı yazın.</b> Gelin ve damat tarafının sayılarını görmek, ailelerle konuşurken işinizi kolaylaştırır.</li>
<li><b>Kişi sayısını hane hane girin.</b> "Kaya ailesi, 4 kişi" gibi kayıtlar hem davetiye adedini hem masa düzenini netleştirir.</li>
<li><b>Gruplar masa planının temelidir.</b> Aile, arkadaş, iş gibi gruplar sonradan masaları yerleştirirken size zaman kazandırır.</li>
<li><b>Telefonları baştan toplayın.</b> Dijital davetiyeyi WhatsApp'tan göndereceğiniz için numaraları listeye eklemek son haftayı rahatlatır. Kime nasıl bir mesaj yazacağınızı <a href="/whatsapp-davetiye-gonderme">WhatsApp'tan davetiye gönderme</a> rehberinde örneklerle anlattık.</li>
</ol>
<h2>Sıkça sorulanlar</h2>
""" + sss_html(DL_SSS) + "</section>"
DL_JS = r"""
const TARAFLAR = [["gelin","Gelin tarafı"],["damat","Damat tarafı"],["ortak","Ortak"]];
let L = oku("lavie_davetli", []), TARAF = "gelin", FILTRE = "hepsi";
const kaydet = () => yaz("lavie_davetli", L);
function seg(el, ogeler, secili, fn){ el.innerHTML = ogeler.map(([k,v]) => `<button type="button" data-k="${k}" aria-pressed="${k===secili}">${v}</button>`).join(""); el.querySelectorAll("button").forEach(b => b.onclick = () => fn(b.dataset.k)); }
function ciz(){
  seg($("tarafSec"), TARAFLAR, TARAF, k => { TARAF = k; ciz(); });
  seg($("filtre"), [["hepsi","Hepsi"], ...TARAFLAR.map(([k,v]) => [k, v.replace(" tarafı","")])], FILTRE, k => { FILTRE = k; ciz(); });
  const top = t => L.filter(x => !t || x.taraf === t).reduce((a,x) => a + (+x.kisi||0), 0);
  const gruplar = {}; L.forEach(x => gruplar[x.grup] = (gruplar[x.grup]||0) + (+x.kisi||0));
  $("ozet").innerHTML = `<div><b>${top()}</b><span>Toplam kişi</span></div><div><b>${L.length}</b><span>Davetiye (hane)</span></div><div><b>${top("gelin")}</b><span>Gelin tarafı</span></div><div><b>${top("damat")}</b><span>Damat tarafı</span></div>`
    + (Object.keys(gruplar).length ? `<div style="grid-column:1/-1;background:#fff"><span>${Object.entries(gruplar).map(([g,n]) => `${esc(g)}: <b style="display:inline;font-family:inherit;font-size:.95rem">${n}</b>`).join(" · ")}</span></div>` : "");
  const q = $("ara").value.trim().toLocaleLowerCase("tr");
  const g = L.filter(x => (FILTRE === "hepsi" || x.taraf === FILTRE) && (!q || (x.ad + " " + x.grup + " " + (x.tel||"")).toLocaleLowerCase("tr").includes(q)));
  $("liste").innerHTML = g.length ? g.map(x => `<div class="satir" data-id="${x.id}"><div><b>${esc(x.ad)}</b><small>${esc((TARAFLAR.find(t=>t[0]===x.taraf)||[,""])[1])} · ${esc(x.grup)}${x.tel ? " · " + esc(x.tel) : ""}</small></div>
      <div class="adet"><button type="button" data-a="-" aria-label="Azalt">−</button><b>${x.kisi}</b><button type="button" data-a="+" aria-label="Artır">+</button></div>
      <button type="button" class="sil" data-a="sil" aria-label="Sil">×</button></div>`).join("")
    : `<div class="bos">${L.length ? "Aramanıza uyan kayıt yok." : "Henüz kimseyi eklemediniz. Yukarıdan ilk davetlinizi ekleyin."}</div>`;
}
$("ekleForm").addEventListener("submit", ev => {
  ev.preventDefault();
  const ad = $("ad").value.trim(); if (!ad) return;
  L.unshift({ id: Date.now().toString(36) + Math.random().toString(36).slice(2,6), ad, kisi: Math.max(1, Math.min(30, +$("kisi").value || 1)), grup: $("grup").value, taraf: TARAF, tel: $("tel").value.trim() });
  kaydet(); $("ad").value = ""; $("tel").value = ""; $("kisi").value = 2; $("ad").focus(); ciz();
});
$("liste").addEventListener("click", ev => {
  const b = ev.target.closest("button[data-a]"); if (!b) return;
  const id = b.closest(".satir").dataset.id, x = L.find(y => y.id === id); if (!x) return;
  if (b.dataset.a === "sil") { if (!confirm(x.ad + " listeden silinsin mi?")) return; L = L.filter(y => y.id !== id); }
  else x.kisi = Math.max(1, Math.min(30, x.kisi + (b.dataset.a === "+" ? 1 : -1)));
  kaydet(); ciz();
});
$("ara").addEventListener("input", ciz);
$("excel").onclick = () => {
  if (!L.length) return alert("Liste boş.");
  const h = s => `"${String(s ?? "").replace(/"/g,'""')}"`;
  const satir = [["Ad soyad","Kişi","Taraf","Grup","Telefon"], ...L.map(x => [x.ad, x.kisi, (TARAFLAR.find(t=>t[0]===x.taraf)||[,""])[1], x.grup, x.tel])];
  const csv = "﻿" + satir.map(r => r.map(h).join(";")).join("\r\n");
  const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([csv], { type: "text/csv;charset=utf-8" })); a.download = "davetli-listesi.csv"; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 2000);
};
$("yazdir").onclick = () => window.print();
$("temizle").onclick = () => { if (L.length && confirm("Tüm liste silinsin mi? Bu geri alınamaz.")) { L = []; kaydet(); ciz(); } };
ciz();
"""

# ---------------- Düğün bütçesi ----------------
BT_SSS = [("Düğün bütçesi nasıl hesaplanır?", "Önce harcayabileceğiniz toplam tutarı ve davetli sayısını belirleyin. Ardından salon ve yemek, kıyafet, fotoğraf, takı gibi kalemlere pay ayırın. En büyük kalem genellikle salon ve yemektir ve davetli sayısıyla doğrudan artar; bu yüzden kişi başı maliyeti takip etmek önemlidir."),
          ("Bu araçtaki oranlar neye göre?", "Kalemlere başlangıç için örnek oranlar dağıtılır; bunlar bir öneridir, ortalama ya da istatistik değildir. Aldığınız teklifleri girdikçe her kalemi kendi rakamınızla değiştirin."),
          ("Dijital davetiye ne kadar tasarruf sağlar?", "Kâğıt davetiyede maliyet adet sayısıyla artar; baskı, zarf ve dağıtım da eklenir. Dijital davetiye ise davetli sayısından bağımsız tek fiyattır. Aracın davetiye bölümünde kendi adet ve fiyatınızla farkı görebilirsiniz."),
          ("Bilgilerim kaydediliyor mu?", "Girdiğiniz rakamlar yalnızca bu cihazdaki tarayıcıda saklanır, bize gönderilmez.")]
KALEMLER = [("salon","Salon ve yemek","Mekân, menü, ikram",45),("kiyafet","Gelinlik ve damatlık","Kıyafet, ayakkabı, aksesuar",10),("takı","Takı ve alyans","Alyans, takı seti",12),
            ("foto","Fotoğraf ve video","Çekim, albüm, klip",8),("muzik","Müzik ve organizasyon","DJ / orkestra, organizasyon",6),("susleme","Çiçek ve süsleme","Gelin buketi, masa süsü",5),
            ("kuafor","Kuaför ve makyaj","Gelin saçı, makyaj, prova",4),("davetiye","Davetiye ve hediyelik","Davetiye, nikâh şekeri",3),("diger","Diğer","Ulaşım, sürprizler, yedek",7)]
BT_GOVDE = """
<div class="arac">
  <div class="iki">
    <label class="alan"><span>Toplam bütçe (TL)</span><input id="butce" type="number" min="0" step="1000" inputmode="numeric" placeholder="Örn. 400000"></label>
    <label class="alan"><span>Davetli sayısı (kişi)</span><input id="kisi" type="number" min="0" step="10" inputmode="numeric" placeholder="Örn. 300"></label>
  </div>
  <div class="ozet para" id="ozet"></div>
  <div style="margin-top:18px;display:flex;justify-content:space-between;align-items:baseline;gap:10px;flex-wrap:wrap"><b style="font-weight:500">Kalemler</b><button class="btn sec kucuk" type="button" id="dagit">Örnek oranlarla yeniden dağıt</button></div>
  <p class="not" style="margin-top:4px">Başlangıç tutarları örnek oranlarla dağıtılır; aldığınız teklifleri girdikçe kendi rakamlarınızla değiştirin.</p>
  <div id="kalemler"></div>
  <div id="durum"></div>
</div>
<div class="arac">
  <b style="font-weight:500;font-size:1.05rem">Davetiye: kâğıt mı dijital mi?</b>
  <p class="not" style="margin-top:4px">Kâğıt davetiye hane başına gönderilir. Kendi adet ve fiyatınızı girin.</p>
  <div class="iki" style="margin-top:10px">
    <label class="alan"><span>Davetiye adedi</span><input id="adet" type="number" min="0" inputmode="numeric"></label>
    <label class="alan"><span>Kâğıt davetiye adet fiyatı (TL)</span><input id="adetFiyat" type="number" min="0" step="1" inputmode="decimal" placeholder="Zarf ve baskı dahil"></label>
  </div>
  <div class="kars"><div><span>Kâğıt davetiye</span><b id="kagit">–</b><span>+ dağıtım zahmeti</span></div><div class="vurgu"><span>LaVie dijital davetiye</span><b>500 TL</b><span>adet sınırı yok, LCV takibi dahil</span></div></div>
  <div class="tasarruf" id="tasarruf"></div>
</div>
<div class="cta-kutu"><b>Davetiyede tasarruf edin</b><p>Zarfı açılan, müzikli, katılım formlu dijital davetiyenizi tek linkle herkese gönderin. Davetli sayısı ne olursa olsun 500 TL.</p><a class="btn pri" href="/?tur=Düğün#olustur">Davetiyemi oluştur</a></div>
<section class="makale">
<h2>Düğün bütçesi planlarken</h2>
<ol>
<li><b>Davetli sayısı bütçenin anahtarıdır.</b> Salon ve yemek kişi başı fiyatlandığı için her ek 10 kişi toplamı belirgin şekilde artırır.</li>
<li><b>Yedek ayırın.</b> Son dakika harcamaları için bütçenin bir kısmını "Diğer" kalemine bırakmak sürprizleri önler.</li>
<li><b>Teklifleri girdikçe güncelleyin.</b> Bu araç tahmin değil, plan aracıdır; gerçek teklifler geldikçe rakamları değiştirin.</li>
<li><b>Sabit maliyetli seçenekleri değerlendirin.</b> Davetiye gibi kalemlerde kişi sayısından bağımsız çözümler, kalabalık düğünlerde ciddi fark yaratır. Davetiye fiyatını nelerin belirlediğini <a href="/dijital-davetiye-fiyatlari">dijital davetiye fiyatları</a> rehberinde anlattık.</li>
</ol>
<h2>Sıkça sorulanlar</h2>
""" + sss_html(BT_SSS) + "</section>"
BT_JS = "const KALEMLER = " + json.dumps([{"k":k,"ad":a,"alt":s,"oran":o} for k,a,s,o in KALEMLER], ensure_ascii=False) + ";\n" + r"""
let S = oku("lavie_butce", { butce: "", kisi: "", tutar: {}, adet: "", adetFiyat: "" });
const kaydet = () => yaz("lavie_butce", S);
function dagit(){ const b = +S.butce || 0; KALEMLER.forEach(x => S.tutar[x.k] = Math.round(b * x.oran / 100 / 100) * 100); }
function hesapla(){
  const b = +S.butce || 0, k = +S.kisi || 0;
  const toplam = KALEMLER.reduce((a,x) => a + (+S.tutar[x.k] || 0), 0);
  $("ozet").innerHTML = `<div><b>${tl(b)}</b><span>Bütçe</span></div><div><b>${tl(toplam)}</b><span>Planlanan</span></div><div><b>${tl(b - toplam)}</b><span>${b - toplam < 0 ? "Aşım" : "Kalan"}</span></div><div><b>${k ? tl(toplam / k) : "–"}</b><span>Kişi başı</span></div>`;
  KALEMLER.forEach(x => { const el = document.querySelector(`[data-cubuk="${x.k}"]`); if (el) el.style.width = (toplam ? Math.min(100, (+S.tutar[x.k]||0) / toplam * 100) : 0) + "%"; });
  $("durum").innerHTML = b ? (toplam > b ? `<div class="durum asim">Planınız bütçeyi <b>${tl(toplam - b)}</b> aşıyor. Davetli sayısını ya da büyük kalemleri gözden geçirin.</div>` : `<div class="durum iyi">Planınız bütçe içinde, <b>${tl(b - toplam)}</b> yedeğiniz var.</div>`) : "";
  const adet = +S.adet || 0, f = +S.adetFiyat || 0;
  $("kagit").textContent = adet && f ? tl(adet * f) : "–";
  $("tasarruf").innerHTML = adet && f ? (adet * f > 500 ? `Dijital davetiyeyle yaklaşık <b>${tl(adet * f - 500)}</b> tasarruf edersiniz.` : `Bu adette kâğıt davetiye daha ucuz görünüyor; dijital davetiyede ise LCV takibi, konum ve müzik dahildir.`) : "";
  kaydet();
}
function ciz(){
  $("kalemler").innerHTML = KALEMLER.map(x => `<div class="kalem"><div class="ad"><b>${x.ad}</b><small>${x.alt}</small><div class="cubuk"><i data-cubuk="${x.k}"></i></div></div><input type="number" min="0" step="500" inputmode="numeric" data-k="${x.k}" value="${S.tutar[x.k] ?? ""}" aria-label="${x.ad} tutarı"></div>`).join("");
  $("kalemler").querySelectorAll("input").forEach(i => i.oninput = () => { S.tutar[i.dataset.k] = i.value === "" ? "" : +i.value; hesapla(); });
  hesapla();
}
$("butce").value = S.butce; $("kisi").value = S.kisi; $("adet").value = S.adet; $("adetFiyat").value = S.adetFiyat;
$("butce").oninput = () => { const ilk = !Object.values(S.tutar).some(v => v !== "" && v != null); S.butce = $("butce").value; if (ilk || S._oto) { dagit(); S._oto = true; ciz(); } else hesapla(); };
$("kisi").oninput = () => { S.kisi = $("kisi").value; if (!S._adetElle) { S.adet = S.kisi ? Math.ceil(S.kisi / 2.5) : ""; $("adet").value = S.adet; } hesapla(); };
$("adet").oninput = () => { S.adet = $("adet").value; S._adetElle = true; hesapla(); };
$("adetFiyat").oninput = () => { S.adetFiyat = $("adetFiyat").value; hesapla(); };
$("kalemler").addEventListener("input", () => { S._oto = false; });
$("dagit").onclick = () => { if (!+S.butce) { $("butce").focus(); return; } dagit(); S._oto = true; ciz(); };
ciz();
"""


# ---------------- Davetiye sözü oluşturucu ----------------
SZ_SSS = [("Davetiye sözü oluşturucu nasıl çalışır?", "Davet türünü ve istediğiniz tarzı seçip isimleri yazdığınızda, araç hazır söz kalıplarını sizin bilgilerinizle birleştirerek öneriler sunar. 'Yeni öneriler' ile farklı seçenekleri görebilir, beğendiğinizi kopyalayabilirsiniz."),
          ("Önerilen sözleri değiştirebilir miyim?", "Elbette. Sözü kopyalayıp dilediğiniz gibi düzenleyebilir ya da 'Bu sözle davetiye oluştur' ile doğrudan davetiye oluşturucuya aktarıp orada değiştirebilirsiniz."),
          ("Ücretli mi?", "Hayır, araç tamamen ücretsizdir ve üyelik gerektirmez.")]
SZ_GOVDE = """
<div class="arac">
  <div class="izgara">
    <div class="alan"><span>Davet türü</span><div class="seg" id="turSec"></div></div>
    <div class="alan"><span>Tarz</span><div class="seg" id="tarzSec"></div></div>
    <div class="iki">
      <label class="alan"><span>Gelin</span><input id="gelin" placeholder="Elif" maxlength="40"></label>
      <label class="alan"><span>Damat</span><input id="damat" placeholder="Burak" maxlength="40"></label>
    </div>
    <label class="alan"><span>Aile isimleri (isteğe bağlı)</span><input id="aile" placeholder="Yılmaz ve Demir aileleri" maxlength="80"></label>
  </div>
  <div class="dugmeler"><button class="btn pri kucuk" type="button" id="yeni">Yeni öneriler</button></div>
  <div class="metinler" id="oneriler" style="margin-top:16px"></div>
</div>
<div class="cta-kutu"><b>Sözünüz davetiyenizde</b><p>Beğendiğiniz sözün altındaki "Bu sözle davetiye oluştur"a dokunun; isimleriniz ve sözünüz hazır şekilde zarfı açılan dijital davetiyenizin önizlemesi açılsın.</p><a class="btn pri" href="/#olustur">Davetiyemi oluştur</a></div>
<section class="makale">
<h2>İyi bir davetiye sözü nasıl olmalı?</h2>
<ol>
<li><b>Kısa olsun.</b> Bir ya da iki cümle yeterli; tarih, saat ve mekân zaten davetiyede ayrıca yer alır.</li>
<li><b>Misafirinize uygun olsun.</b> Aile büyüklerinin ağırlıkta olduğu davetlerde klasik, arkadaş ağırlıklı davetlerde daha samimi bir dil seçin.</li>
<li><b>Size benzesin.</b> Önerileri başlangıç olarak kullanıp kendi hikâyenizden bir kelime eklemek sözü unutulmaz yapar.</li>
</ol>
<p>Daha fazla örnek için <a href="/dugun-davetiyesi-sozleri">düğün</a>, <a href="/nikah-davetiyesi-sozleri">nikah</a>, <a href="/kina-davetiyesi-sozleri">kına</a> ve <a href="/nisan-davetiyesi-sozleri">nişan</a> davetiyesi sözleri yazılarımıza göz atın. Tek satırlık sade örnekler arıyorsanız <a href="/kisa-davetiye-sozleri">kısa davetiye sözleri</a> rehberimiz işinize yarar. Daha eğlenceli bir dil isterseniz <a href="/komik-davetiye-sozleri">komik davetiye sözleri</a> yazımızdaki esprili ama saygılı örneklere bakabilirsiniz.</p>
<h2>Sıkça sorulanlar</h2>
""" + sss_html(SZ_SSS) + "</section>"
SZ_JS = r"""
const TURLER = { "Düğün": { olay: "düğünümüze", olayAd: "düğün", gun: "en güzel günümüzde", fiil: "evleniyoruz", yer: "düğün törenimize" },
  "Nişan": { olay: "nişan törenimize", olayAd: "nişan", gun: "bu özel günümüzde", fiil: "nişanlanıyoruz", yer: "nişan törenimize" },
  "Kına": { olay: "kına gecemize", olayAd: "kına gecesi", gun: "bu anlamlı gecede", fiil: "kınamızı yakıyoruz", yer: "kına gecemize" },
  "Söz": { olay: "söz törenimize", olayAd: "söz", gun: "bu güzel günümüzde", fiil: "söz kesiyoruz", yer: "söz törenimize" } };
const KALIP = {
  "Klasik": [
    "Ailelerimizin hayır dualarıyla {fiil}. {GUN} sizleri de aramızda görmekten onur duyarız.",
    "{GUN} mutluluğumuzu sizlerle paylaşmak istiyoruz. {YER} teşriflerinizi rica ederiz.",
    "Bir ömür boyu sürecek yolculuğumuzun ilk adımında dualarınız ve varlığınızla yanımızda olmanızı dileriz.",
    "Sevgi ve saygıyla attığımız bu adımda sizleri de {olay} bekliyoruz.",
    "{GUN} varlığınız bizi onurlandıracaktır. {YER} davetlisiniz.",
    "Mutluluğumuzu paylaşmak üzere {yer} sizleri de davet etmekten onur duyarız."],
  "Romantik": [
    "{gelin} ve {damat} olarak iki ayrı hikâyeyi tek bir masalda birleştiriyoruz. Masalımızın bu sayfasında sizi de görmek istiyoruz.",
    "Birlikte gülmeye, birlikte yaşlanmaya karar verdik. Bu kararı {olay} gelerek bizimle kutlayın.",
    "Kalplerimizin aynı ritimde attığı {gun} sevdiklerimizi yanımızda istiyoruz.",
    "Yıllar önce başlayan hikâyemizin en güzel bölümünü sizinle paylaşmak istiyoruz.",
    "Sevgimizi bir ömre taşıdığımız {gun} yanımızda olun.",
    "Aşkımızın en güzel kutlamasında sizi de aramızda görmek istiyoruz."],
  "Kısa": [
    "{GUN} yanımızda olun.",
    "Mutluluğumuza ortak olun; {olay} davetlisiniz.",
    "Biz {fiil}! {gelin} & {damat} olarak sizi de bekleriz.",
    "Sevincimizi sizinle paylaşmak istiyoruz.",
    "İki gönül, tek yol. {YER} bekliyoruz.",
    "Bu mutlu günde sizi de aramızda görmek isteriz."],
  "Aile ağzından": [
    "{AILE} olarak evlatlarımız {gelin} ile {damat} için en mutlu günümüzü yaşıyoruz. Sevincimize ortak olmanızı dileriz.",
    "Evlatlarımızın {gun} sevincimizi sizlerle paylaşmak istiyoruz. {YER} teşriflerinizi rica ederiz.",
    "{gelin} ile {damat} hayırlı bir yuvaya ilk adımını atıyor; dualarınızla yanımızda olun.",
    "Gözümüzün nuru evlatlarımızın {gun} aramızda olmanızı rica ederiz.",
    "{AILE} olarak çocuklarımızın {yer} sizleri de davet ediyoruz.",
    "İki ailenin tek bir aile olduğu {gun} varlığınız bizi mutlu edecek."],
  "Eğlenceli": [
    "Sonunda {fiil}! Sorularınıza son veriyoruz, {olay} bekleriz.",
    "Pasta bizden, dans sizden. Görüşmek üzere!",
    "{gelin} ve {damat} büyük bir karar verdi. Bu cesaretı kutlamaya bekleriz!",
    "Halay başı aranıyor! Başvurular {olayAd} günü kabul edilecektir.",
    "Biz {fiil}, siz eğleniyorsunuz. Bence adil bir anlaşma.",
    "Takvimlerinize not alın: bu sefer gerçekten oluyor!"]
};
const TARZLAR = Object.keys(KALIP);
let S = oku("lavie_soz", { tur: "Düğün", tarz: "Klasik" }), KARIS = 0;
const q = new URLSearchParams(location.search); if (TURLER[q.get("tur")]) S.tur = q.get("tur");
const buyuk = s => s ? s.charAt(0).toLocaleUpperCase("tr") + s.slice(1) : s;
function doldur(k){
  const t = TURLER[S.tur], g = $("gelin").value.trim() || "Elif", d = $("damat").value.trim() || "Burak", a = $("aile").value.trim() || "Yılmaz ve Demir aileleri";
  return k.replace(/\{gun\}/g, t.gun).replace(/\{GUN\}/g, buyuk(t.gun)).replace(/\{olay\}/g, t.olay).replace(/\{olayAd\}/g, t.olayAd)
    .replace(/\{fiil\}/g, t.fiil).replace(/\{yer\}/g, t.yer).replace(/\{YER\}/g, buyuk(t.yer)).replace(/\{gelin\}/g, g).replace(/\{damat\}/g, d)
    .replace(/\{AILE\}/g, buyuk(a)).replace(/cesaretı/g, "cesareti");
}
function seg(el, ogeler, secili, fn){ el.innerHTML = ogeler.map(k => `<button type="button" data-k="${k}" aria-pressed="${k===secili}">${k}</button>`).join(""); el.querySelectorAll("button").forEach(b => b.onclick = () => fn(b.dataset.k)); }
function ciz(){
  seg($("turSec"), Object.keys(TURLER), S.tur, k => { S.tur = k; yaz("lavie_soz", S); ciz(); });
  seg($("tarzSec"), TARZLAR, S.tarz, k => { S.tarz = k; KARIS = 0; yaz("lavie_soz", S); ciz(); });
  const liste = KALIP[S.tarz], n = liste.length, sec = [0,1,2,3].map(i => liste[(i + KARIS) % n]);
  $("oneriler").innerHTML = sec.map(k => { const m = doldur(k);
    const link = "/?" + new URLSearchParams({ tur: S.tur, gelin: $("gelin").value.trim(), damat: $("damat").value.trim(), aile: $("aile").value.trim(), not: m }).toString() + "#olustur";
    return `<div class="metin" style="grid-template-columns:1fr"><p>“${esc(m)}”</p><div style="display:flex;gap:6px;flex-wrap:wrap"><button type="button" data-m="${esc(m)}">Kopyala</button><a class="btn pri" style="padding:8px 14px;font-size:.8rem" href="${esc(link)}">Bu sözle davetiye oluştur</a></div></div>`; }).join("");
  $("oneriler").querySelectorAll("[data-m]").forEach(b => b.onclick = async () => { try { await navigator.clipboard.writeText(b.dataset.m); b.textContent = "Kopyalandı"; } catch { b.textContent = "Kopyalanamadı"; } setTimeout(() => b.textContent = "Kopyala", 1800); });
}
["gelin","damat","aile"].forEach(k => $(k).addEventListener("input", ciz));
$("yeni").onclick = () => { KARIS = (KARIS + 4) % KALIP[S.tarz].length; ciz(); };
ciz();
"""

# ---------------- 2027 düğün takvimi ----------------
TK_SSS = [("2027'de Ramazan Bayramı ve Kurban Bayramı ne zaman?", "Diyanet takvimine göre 2027 Ramazan Bayramı 9-11 Mart (arefe 8 Mart Pazartesi), Kurban Bayramı 16-19 Mayıs (arefe 15 Mayıs Cumartesi) tarihlerindedir. Ramazan ayı 8 Şubat Pazartesi günü başlar."),
          ("İki bayram arası düğün yapılır mı?", "Halk arasında Ramazan Bayramı ile Kurban Bayramı arasında düğün yapılmaması geleneği vardır. Dinî bir yasak değildir ve pek çok çift bu dönemde evlenir; ancak aileleriniz bu geleneğe önem veriyorsa 2027'de 12 Mart ile 15 Mayıs arası bu döneme denk gelir."),
          ("2027'de düğün için en uygun tarihler hangileri?", "Uzaktan gelecek misafirleriniz varsa resmî tatille birleşen hafta sonları avantajlıdır: 2-3 Ocak, 24-25 Nisan, 28-29 Ağustos ve 30-31 Ekim 2027. Haziran-Eylül cumartesileri en yoğun dönemdir; salonlar bu tarihler için aylar önceden dolar."),
          ("Düğün tarihini ne kadar önceden belirlemeliyiz?", "Yaz sezonu ve cumartesi günleri için salon rezervasyonunu 8-12 ay önceden yapmak gerekir. Tarih kesinleşince misafirlere 'tarihi kaydedin' mesajı, düğünden 4-6 hafta önce de davetiye gönderilir."),
          ("Düğün için hafta içi mi hafta sonu mu daha uygun?", "Cumartesi en çok tercih edilen ve en pahalı gündür. Cuma ve pazar akşamları salonlarda genellikle daha uygun fiyat bulunur; hafta içi düğünler en ekonomik seçenektir ancak çalışan misafirler için katılımı zorlaştırabilir.")]
TK_GOVDE = """
<div class="arac">
  <div class="iki tek" style="align-items:end">
    <label class="alan"><span>Düşündüğünüz tarih</span><input id="tarih" type="date" min="2027-01-01" max="2027-12-31" value="2027-06-19"></label>
    <div class="seg" id="filtre"></div>
  </div>
  <div class="durum" id="sonuc" aria-live="polite"></div>
  <div class="lejant" id="lejant"></div>
  <div class="aylar" id="aylar"></div>
  <p class="not">Dinî gün tarihleri Diyanet İşleri Başkanlığı'nın 2027 takvimine dayanır. Bayram öncesi veya sonrası verilebilecek ek idari izin günleri henüz açıklanmadığı için takvimde yer almaz.</p>
</div>
<h2 style="font-size:1.6rem;margin-top:44px">2027 resmî tatiller ve dinî bayramlar</h2>
<div class="satirlar">
  <div class="satir"><div><b>1 Ocak, Cuma</b><small>Yılbaşı · 2-3 Ocak uzun hafta sonu</small></div></div>
  <div class="satir"><div><b>22 Ocak, Cuma</b><small>Berat Kandili</small></div></div>
  <div class="satir"><div><b>8 Şubat - 8 Mart</b><small>Ramazan ayı (Kadir Gecesi 5 Mart Cuma)</small></div></div>
  <div class="satir"><div><b>9-11 Mart, Salı-Perşembe</b><small>Ramazan Bayramı · arefe 8 Mart Pazartesi</small></div></div>
  <div class="satir"><div><b>23 Nisan, Cuma</b><small>Ulusal Egemenlik ve Çocuk Bayramı · 24-25 Nisan uzun hafta sonu</small></div></div>
  <div class="satir"><div><b>1 Mayıs, Cumartesi</b><small>Emek ve Dayanışma Günü</small></div></div>
  <div class="satir"><div><b>16-19 Mayıs, Pazar-Çarşamba</b><small>Kurban Bayramı · arefe 15 Mayıs Cumartesi · 19 Mayıs aynı gün</small></div></div>
  <div class="satir"><div><b>15 Temmuz, Perşembe</b><small>Demokrasi ve Millî Birlik Günü</small></div></div>
  <div class="satir"><div><b>30 Ağustos, Pazartesi</b><small>Zafer Bayramı · 28-29 Ağustos uzun hafta sonu</small></div></div>
  <div class="satir"><div><b>28 Ekim yarım gün, 29 Ekim Cuma</b><small>Cumhuriyet Bayramı · 30-31 Ekim uzun hafta sonu</small></div></div>
</div>
<h2 style="font-size:1.6rem;margin-top:44px">Tarih seçerken dikkat edilecekler</h2>
<div class="makale">
<p><b>Ramazan ayı (8 Şubat - 8 Mart 2027):</b> Oruç tutan misafirler nedeniyle düğün ve kına genellikle yapılmaz. Nişan ve söz törenleri iftar sonrasına alınabilir.</p>
<p><b>İki bayram arası (12 Mart - 15 Mayıs 2027):</b> Bazı aileler bu dönemde düğün yapmamayı tercih eder. Dinî bir yasak değildir; aile büyüklerinize danışmanız yeterli.</p>
<p><b>Uzun hafta sonları:</b> Şehir dışından gelecek misafirleriniz çoksa resmî tatille birleşen hafta sonları katılımı artırır.</p>
<p><b>Yaz cumartesileri (Haziran-Eylül):</b> En yoğun ve en pahalı dönemdir. Salon ve fotoğrafçıyı erken ayırtın, davetiyeyi düğünden 4-6 hafta önce gönderin.</p>
<p><b>Özel tarih:</b> 07.07.2027 Çarşamba gününe denk gelir; akılda kalan tarih isteyen çiftler için hafta içi bir seçenek.</p>
<p>Tarihi seçtikten sonra mekândan davetiyeye kadar yapılacakları aylara yaymak için <a href="/dugun-hazirlik-listesi">düğün hazırlık listesi</a> rehberimizi kullanabilirsiniz.</p>
</div>
<div class="cta-kutu"><b>Tarihiniz belli mi?</b><p>Dijital davetiyenizi hemen hazırlayın: geri sayım, konum ve katılım formu tek linkte. Misafirleriniz WhatsApp'tan tek dokunuşla açar.</p><a class="btn pri" href="/?tur=Düğün#olustur">Davetiyemi oluştur</a></div>
""" + sss_html(TK_SSS)
TK_JS = r"""
const AY = ["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"];
const GUN = ["Pazar","Pazartesi","Salı","Çarşamba","Perşembe","Cuma","Cumartesi"];
const T = {
  "2027-01-01":["tatil","Yılbaşı"], "2027-01-22":["kandil","Berat Kandili"],
  "2027-03-05":["ramazan","Kadir Gecesi"], "2027-03-08":["bayram","Ramazan Bayramı arefesi"],
  "2027-03-09":["bayram","Ramazan Bayramı 1. gün"], "2027-03-10":["bayram","Ramazan Bayramı 2. gün"], "2027-03-11":["bayram","Ramazan Bayramı 3. gün"],
  "2027-04-23":["tatil","23 Nisan Ulusal Egemenlik ve Çocuk Bayramı"], "2027-05-01":["tatil","1 Mayıs Emek ve Dayanışma Günü"],
  "2027-05-15":["bayram","Kurban Bayramı arefesi"], "2027-05-16":["bayram","Kurban Bayramı 1. gün"], "2027-05-17":["bayram","Kurban Bayramı 2. gün"],
  "2027-05-18":["bayram","Kurban Bayramı 3. gün"], "2027-05-19":["bayram","Kurban Bayramı 4. gün · 19 Mayıs"],
  "2027-07-15":["tatil","15 Temmuz Demokrasi ve Millî Birlik Günü"], "2027-08-30":["tatil","30 Ağustos Zafer Bayramı"],
  "2027-10-28":["tatil","Cumhuriyet Bayramı arefesi (yarım gün)"], "2027-10-29":["tatil","29 Ekim Cumhuriyet Bayramı"]
};
const UZUN = {"2027-01-02":"Yılbaşı","2027-01-03":"Yılbaşı","2027-04-24":"23 Nisan","2027-04-25":"23 Nisan","2027-08-28":"30 Ağustos","2027-08-29":"30 Ağustos","2027-10-30":"29 Ekim","2027-10-31":"29 Ekim"};
const ACIK = {
  bayram:["Bayram","Aileler bayramda ziyaretlerde ve memlekette olur; düğün yapılmaz."],
  ramazan:["Ramazan · kandil","Oruç nedeniyle düğün ve kına genellikle yapılmaz."],
  ikiBayram:["İki bayram arası","Bazı aileler bu dönemde düğün yapmamayı tercih eder (gelenek, dinî yasak değil)."],
  tatil:["Resmî tatil","Misafirler izinli; tatile çıkanlar olabilir."],
  kandil:["Kandil","Bazı aileler kandil gecelerinde düğün yapmamayı tercih eder."],
  uzun:["Uzun hafta sonu","Şehir dışından gelecek misafirler için ideal."],
  yogun:["Yoğun sezon","Yaz cumartesisi: salonlar aylar önceden dolar, erken ayırtın."],
  uygun:["Uygun","Bilinen bir engel yok."]
};
const iso = d => d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0");
function tur(s){
  if (T[s]) return T[s][0];
  if (s >= "2027-02-08" && s <= "2027-03-07") return "ramazan";
  if (UZUN[s]) return "uzun";
  if (s >= "2027-03-12" && s <= "2027-05-14") return "ikiBayram";
  const d = new Date(s+"T12:00"); if (d.getDay()===6 && d.getMonth()>=5 && d.getMonth()<=8) return "yogun";
  return "uygun";
}
let F = oku("lavie_tk", "Hafta sonu");
function seg(){ $("filtre").innerHTML = ["Hafta sonu","Tüm günler"].map(k=>`<button type="button" aria-pressed="${k===F}">${k}</button>`).join("");
  $("filtre").querySelectorAll("button").forEach(b=>b.onclick=()=>{F=b.textContent;yaz("lavie_tk",F);seg();takvim();}); }
function takvim(){
  $("lejant").innerHTML = ["uygun","uzun","yogun","ikiBayram","ramazan","bayram","tatil"].map(k=>`<span><i class="g ${k}"></i>${ACIK[k][0]}</span>`).join("");
  let h = "";
  for (let m=0;m<12;m++){
    const ilk = new Date(2027,m,1), bos = (ilk.getDay()+6)%7, son = new Date(2027,m+1,0).getDate();
    h += `<div class="ay"><b>${AY[m]}</b><div class="hg">${"PSÇPCCP".split("").map(x=>`<i>${x}</i>`).join("")}${"<span></span>".repeat(bos)}`;
    for (let g=1; g<=son; g++){ const d=new Date(2027,m,g), s=iso(d), t=tur(s), hs=d.getDay()===0||d.getDay()===6;
      const sol = F==="Hafta sonu" && !hs && !T[s] ? " sol" : "";
      h += `<button type="button" class="g ${t}${sol}${s===$("tarih").value?" sec":""}" data-s="${s}" aria-label="${g} ${AY[m]} ${GUN[d.getDay()]}: ${ACIK[t][0]}">${g}</button>`; }
    h += `</div></div>`;
  }
  $("aylar").innerHTML = h;
  $("aylar").querySelectorAll("button").forEach(b=>b.onclick=()=>{$("tarih").value=b.dataset.s;sonuc();takvim();});
}
function sonuc(){
  const s = $("tarih").value; if (!s) { $("sonuc").hidden = true; return; }
  const d = new Date(s+"T12:00"), t = tur(s), [ad, ac] = ACIK[t];
  const ek = T[s] ? T[s][1] + ". " : UZUN[s] ? UZUN[s] + " tatiliyle birleşen hafta sonu. " : "";
  const kalan = Math.round((d - new Date(new Date().toDateString())) / 864e5);
  $("sonuc").hidden = false;
  $("sonuc").className = "durum " + (["bayram","ramazan"].includes(t) ? "asim" : ["ikiBayram","kandil","tatil","yogun"].includes(t) ? "orta" : "iyi");
  $("sonuc").innerHTML = `<b>${d.getDate()} ${AY[d.getMonth()]} 2027, ${GUN[d.getDay()]}</b> · ${ad}<br>${esc(ek + ac)}${kalan>0?`<br><small>Bugünden ${kalan.toLocaleString("tr-TR")} gün sonra.</small>`:""}`;
}
$("tarih").addEventListener("change", ()=>{sonuc();takvim();});
seg(); takvim(); sonuc();
"""

# ---------------- Düğün hashtag oluşturucu ----------------
HS_SSS = [("Düğün hashtag'i ne işe yarar?", "Misafirlerin düğün, nişan ya da kına gecesinde çektiği fotoğrafları Instagram'da aynı etiketle paylaşmasını sağlar. Böylece etikete dokunarak herkesin paylaştığı kareleri tek yerde görürsünüz."),
          ("Hashtag'de Türkçe karakter kullanılır mı?", "Instagram Türkçe harfleri kabul eder; ancak #düğün ile #dugun iki ayrı etikettir. Misafirlerin bir kısmı ş, ğ, ı harflerini, bir kısmı s, g, i harflerini yazarsa fotoğraflar iki etikete dağılır. Bu yüzden araç varsayılan olarak Türkçe karaktersiz öneriler üretir; isterseniz Türkçe karakterli hâle geçebilirsiniz."),
          ("Büyük harf kullanmak fark eder mi?", "Hayır. Instagram etiketlerinde büyük-küçük harf ayrımı yoktur; #ElifIleBurak ile #elifileburak aynı etikettir. Kelimelerin baş harflerini büyük yazmak yalnızca okumayı kolaylaştırır."),
          ("Seçtiğim hashtag'i başkası kullanmış mı, nasıl anlarım?", "Beğendiğiniz etiketi Instagram'ın arama bölümünde aratın. Hiç gönderi çıkmıyorsa ya da çok az ve ilgisiz gönderi varsa sizin için uygundur. Kalabalık bir etiketse soyadınızı ya da tarihinizi ekleyen bir seçeneği tercih edin."),
          ("Hashtag'i misafirlere nasıl duyururum?", "Dijital davetiyenizin not bölümüne, masa kartlarına, karşılama panosuna ve fotoğraf köşesine yazabilirsiniz. Düğünden önce WhatsApp'ta paylaşacağınız hatırlatma mesajına eklemek de işe yarar."),
          ("Girdiğim isimler kaydediliyor mu?", "Hayır, araç tamamen tarayıcınızda çalışır; yazdığınız isimler bize gönderilmez. Son girdiğiniz bilgiler yalnızca bu cihazda hatırlanır.")]
HS_GOVDE = """
<div class="arac">
  <div class="izgara">
    <div class="alan"><span>Davet türü</span><div class="seg" id="turSec"></div></div>
    <div class="iki">
      <label class="alan"><span>Gelin</span><input id="gelin" placeholder="Elif" maxlength="30" autocomplete="off"></label>
      <label class="alan"><span>Damat</span><input id="damat" placeholder="Burak" maxlength="30" autocomplete="off"></label>
    </div>
    <div class="iki">
      <label class="alan"><span>Soyad</span><input id="soyad" placeholder="İsteğe bağlı, örn. Kaya" maxlength="30" autocomplete="off"></label>
      <label class="alan"><span>Tarih</span><input id="tarih" type="date" aria-label="Tarih (isteğe bağlı)"></label>
    </div>
    <div class="iki tek">
      <div class="alan"><span>Harfler</span><div class="seg" id="harfSec"></div></div>
      <div class="alan"><span>Yazım</span><div class="seg" id="yazimSec"></div></div>
    </div>
  </div>
  <div class="etiketler" id="etiketler" aria-live="polite"></div>
  <div class="dugmeler"><button class="btn pri kucuk" type="button" id="hepsi">Tümünü kopyala</button></div>
  <p class="not">Beğendiğiniz etiketi seçmeden önce Instagram'da aratın; daha önce kullanılmamış olması fotoğraflarınızın karışmamasını sağlar.</p>
</div>
<div class="cta-kutu"><b>Hashtag'inizi davetiyenize ekleyin</b><p>Bir etiketin altındaki "Davetiyeye ekle"ye dokunun; isimleriniz ve "Fotoğraflarınızı #etiket ile paylaşın" notu hazır şekilde zarfı açılan dijital davetiyenizin önizlemesi açılsın.</p><a class="btn pri" id="ctaLink" href="/?tur=Düğün#olustur">Davetiyemi oluştur</a></div>
<section class="makale">
<h2>İyi bir düğün hashtag'i nasıl seçilir?</h2>
<ol>
<li><b>Kısa ve kolay yazılsın.</b> Misafirler etiketi telefonda ezbere yazacak; uzun ve karmaşık etiketler yanlış yazılır.</li>
<li><b>Size özel olsun.</b> Yalnızca isimlerden oluşan etiketler başkaları tarafından kullanılmış olabilir; soyad, tarih ya da yıl eklemek etiketi benzersiz yapar.</li>
<li><b>Türkçe karakterde tek yol seçin.</b> ş, ğ, ı gibi harfler farklı yazıldığında ayrı etiket oluşur. Karaktersiz yazım en güvenli seçenektir.</li>
<li><b>Önceden aratın.</b> Seçtiğiniz etiketi Instagram'da aratıp boş olduğundan emin olun.</li>
<li><b>Her yerde aynısını kullanın.</b> Davetiye, masa kartı, karşılama panosu ve fotoğraf köşesinde aynı etiketi yazın.</li>
</ol>
<p>Davetiyenize yazacağınız metin için <a href="/davetiye-sozu-olusturucu">davetiye sözü oluşturucu</a>, tarih seçimi için <a href="/2027-dugun-takvimi">2027 düğün takvimi</a> aracımıza göz atabilirsiniz.</p>
<h2>Sıkça sorulanlar</h2>
""" + sss_html(HS_SSS) + "</section>"
HS_JS = r"""
const TURLER = {
  "Düğün": { ad: "Düğün", ek: ["Düğünü"], fiil: "Evleniyor", gece: "Düğün" },
  "Nişan": { ad: "Nişan", ek: ["Nişanı"], fiil: "Nişanlanıyor", gece: "Nişan" },
  "Kına": { ad: "Kına", ek: ["Kınası"], fiil: "Kına Gecesi", gece: "Kına Gecesi" },
  "Söz": { ad: "Söz", ek: ["Sözü"], fiil: "Sözlendi", gece: "Söz" } };
const AY = ["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"];
let S = Object.assign({ tur: "Düğün", harf: "karaktersiz", yazim: "buyuk", gelin: "", damat: "", soyad: "", tarih: "" }, oku("lavie_hashtag", {}));
{ const q = new URLSearchParams(location.search);
  if (TURLER[q.get("tur")]) S.tur = q.get("tur");
  ["gelin","damat","soyad"].forEach(k => { if (q.get(k)) S[k] = q.get(k).slice(0, 30); }); }
["gelin","damat","soyad","tarih"].forEach(k => $(k).value = S[k] || "");
const TR = { "ç":"c","ğ":"g","ı":"i","ö":"o","ş":"s","ü":"u","Ç":"C","Ğ":"G","İ":"I","Ö":"O","Ş":"S","Ü":"U","â":"a","î":"i","û":"u","Â":"A","Î":"I","Û":"U" };
// Kelimeyi tek parçaya çevirir: Türkçe kurallarıyla büyük/küçük harf, sonra istenirse karaktersiz yazım
function kelime(w){
  w = String(w).replace(/[^\p{L}\p{N}]/gu, "");
  if (!w) return "";
  w = S.yazim === "buyuk" ? w.charAt(0).toLocaleUpperCase("tr") + w.slice(1).toLocaleLowerCase("tr") : w.toLocaleLowerCase("tr");
  return harfDuzelt(w);
}
function harfDuzelt(w){ return S.harf === "karaktersiz" ? w.replace(/[çğıöşüÇĞİÖŞÜâîûÂÎÛ]/g, c => TR[c]) : w; }
const parca = s => String(s || "").trim().split(/[\s\-']+/).filter(Boolean);
const etiket = (...ps) => "#" + ps.flatMap(p => parca(p)).map(kelime).join("");
// İyelik eki (Elif'in, Burak'ın, Ayşe'nin, Onur'un, Gül'ün) ünlü uyumuna göre
function iyelik(ad){
  const k = ad.toLocaleLowerCase("tr"), unluler = k.match(/[aeıioöuü]/g);
  if (!unluler) return ad + "in";
  const son = unluler[unluler.length - 1], e = { a:"ın", ı:"ın", e:"in", i:"in", o:"un", u:"un", ö:"ün", ü:"ün" }[son];
  return ad + (/[aeıioöuü]$/.test(k) ? "n" : "") + e;
}
const bas = s => parca(s).map(w => w.charAt(0).toLocaleUpperCase("tr")).join("");
function oneriler(){
  const g = S.gelin.trim() || "Elif", d = S.damat.trim() || "Burak", s = S.soyad.trim(), t = TURLER[S.tur];
  const L = [
    etiket(g, "ve", d), etiket(g, "ile", d), etiket(d, "ve", g), etiket(g, d, t.ad),
    S.tur === "Kına" ? etiket(iyelik(g), "Kınası") : etiket(g, "ve", d, t.fiil),
    etiket("Sonunda", g, "ve", d), S.tur === "Kına" ? etiket(g, d, "Kına Gecesi") : etiket(g, "ile", iyelik(d), t.ek[0]), etiket("Bir Ömür", g, d),
    "#" + harfDuzelt(S.yazim === "buyuk" ? bas(g) + bas(d) : (bas(g) + bas(d)).toLocaleLowerCase("tr")) + etiket(t.ad).slice(1), etiket(g, "ve", d, "Hikayesi"), etiket(g, d, "İçin Geri Sayım")
  ];
  if (S.tarih) {
    const [y, a, gun] = S.tarih.split("-");
    if (y && a && gun) {
      L.push(etiket(g, d, y), etiket(g, "ve", d, y), etiket(g, d, gun + a + y.slice(2)), etiket(+gun + "", AY[+a - 1], g, d));
    }
  }
  if (s) {
    L.push(etiket(g, s, "Oluyor"), etiket(s, t.ek[0]), etiket(s, "Çifti"), etiket("Mr And Mrs", s), etiket("Yeni", s, "Ailesi"));
    if (S.tarih) L.push(etiket(s, S.tarih.slice(0, 4)));
  }
  return [...new Set(L.filter(x => x.length > 2 && !/^#\d+$/.test(x)))];
}
function seg(el, ogeler, secili, fn){ el.innerHTML = ogeler.map(([k,v]) => `<button type="button" data-k="${k}" aria-pressed="${k===secili}">${v}</button>`).join(""); el.querySelectorAll("button").forEach(b => b.onclick = () => fn(b.dataset.k)); }
async function kopyala(metin, b, eski){
  try { await navigator.clipboard.writeText(metin); b.textContent = "Kopyalandı"; }
  catch { const t = document.createElement("textarea"); t.value = metin; document.body.appendChild(t); t.select(); let ok = false; try { ok = document.execCommand("copy"); } catch {} t.remove(); b.textContent = ok ? "Kopyalandı" : "Kopyalanamadı"; }
  setTimeout(() => b.textContent = eski, 1600);
}
function davetLink(h){
  return "/?" + new URLSearchParams({ tur: S.tur, gelin: S.gelin.trim(), damat: S.damat.trim(), not: `Bu özel günde çektiğiniz fotoğrafları ${h} etiketiyle paylaşmayı unutmayın!` }).toString() + "#olustur";
}
function ciz(){
  yaz("lavie_hashtag", S);
  seg($("turSec"), Object.keys(TURLER).map(k => [k, k]), S.tur, k => { S.tur = k; ciz(); });
  seg($("harfSec"), [["karaktersiz","Türkçe karaktersiz"],["turkce","Türkçe karakterli"]], S.harf, k => { S.harf = k; ciz(); });
  seg($("yazimSec"), [["buyuk","BaşHarfBüyük"],["kucuk","hepsiküçük"]], S.yazim, k => { S.yazim = k; ciz(); });
  const L = oneriler();
  $("etiketler").innerHTML = L.map(h => `<div class="etiket"><b>${esc(h)}</b><div class="etiket-d"><button type="button" data-h="${esc(h)}">Kopyala</button><a href="${esc(davetLink(h))}">Davetiyeye ekle</a></div></div>`).join("");
  $("etiketler").querySelectorAll("button[data-h]").forEach(b => b.onclick = () => kopyala(b.dataset.h, b, "Kopyala"));
  $("ctaLink").href = davetLink(L[0]);
  $("hepsi").onclick = () => kopyala(L.join(" "), $("hepsi"), "Tümünü kopyala");
}
["gelin","damat","soyad","tarih"].forEach(k => $(k).addEventListener("input", () => { S[k] = $(k).value; ciz(); }));
ciz();
"""

# ---------------- Düğün geri sayım ----------------
GS_SSS = [("Geri sayım linkini nasıl paylaşırım?", "Tarihi, saati ve isimleri girdikten sonra 'Linki kopyala' ya da 'WhatsApp'ta paylaş' düğmesine dokunun. Oluşan link bilgilerinizi içerir; linki açan herkes aynı geri sayımı canlı olarak görür. Linki aile grubunuza, sevgilinize ya da arkadaşlarınıza gönderebilirsiniz."),
          ("Geri sayım hangi saat dilimine göre hesaplanıyor?", "Girdiğiniz saat Türkiye saati olarak kabul edilir. Böylece linki yurt dışındaki bir yakınınız açsa bile geri sayım, düğününüzün Türkiye'deki başlangıç anına göre doğru işler."),
          ("Girdiğim bilgiler kaydediliyor mu?", "Hayır, araç tamamen tarayıcınızda çalışır; isimler ve tarih bize gönderilmez. Son girdiğiniz bilgiler yalnızca bu cihazda hatırlanır. Paylaştığınız linkte isimler ve tarih yer aldığı için linki yalnızca görmesini istediğiniz kişilere gönderin."),
          ("Düğünü takvimime nasıl eklerim?", "'Takvime ekle' düğmesi bir takvim dosyası (.ics) indirir. Bu dosyayı açtığınızda iPhone Takvim, Google Takvim ya da Outlook düğününüzü etkinlik olarak ekler."),
          ("Düğün davetiyesi kaç gün kala gönderilmeli?", "Düğün davetiyeleri genellikle düğünden 4-6 hafta önce gönderilir; şehir dışından gelecek misafirler varsa 8 hafta öncesi daha rahattır. Nişan, kına ve söz için 2-4 hafta önce yeterlidir. Araçtaki hazırlık takvimi bu tarihleri sizin düğün gününüze göre hesaplar."),
          ("Dijital davetiyede de geri sayım var mı?", "Evet. LaVie dijital davetiyelerinde misafirleriniz davetiyeyi açtığında canlı geri sayımı, programı, konumu ve katılım formunu görür.")]
GS_GOVDE = """
<div class="arac">
  <div class="izgara">
    <div class="alan"><span>Davet türü</span><div class="seg" id="turSec"></div></div>
    <div class="iki">
      <label class="alan"><span>Gelin</span><input id="gelin" placeholder="Elif" maxlength="30" autocomplete="off"></label>
      <label class="alan"><span>Damat</span><input id="damat" placeholder="Burak" maxlength="30" autocomplete="off"></label>
    </div>
    <div class="iki">
      <label class="alan"><span>Tarih</span><input id="tarih" type="date"></label>
      <label class="alan"><span>Saat</span><input id="saat" type="time" value="19:00"></label>
    </div>
  </div>
  <div class="sayac-kutu" aria-live="polite">
    <p class="sayac-baslik" id="baslik"></p>
    <div class="ozet sayac" id="sayac"></div>
    <p class="sayac-alt" id="altYazi"></p>
  </div>
  <div class="dugmeler">
    <button class="btn pri kucuk" type="button" id="kopyala">Linki kopyala</button>
    <a class="btn sec kucuk" id="wa" target="_blank" rel="noopener">WhatsApp'ta paylaş</a>
    <button class="btn sec kucuk" type="button" id="ics">Takvime ekle</button>
  </div>
  <p class="not">Saat, Türkiye saatine göre hesaplanır. Paylaşılan linki açan herkes aynı geri sayımı görür.</p>
</div>
<h2 style="font-size:1.5rem;margin-top:38px">Hazırlık takviminiz</h2>
<p style="color:var(--muted);margin-top:4px" id="takvimAciklama">Seçtiğiniz tarihe göre davetiye ve katılım (LCV) için önerilen günler:</p>
<div class="satirlar" id="adimlar"></div>
<div class="cta-kutu"><b>Geri sayım davetiyenizde de olsun</b><p>Dijital davetiyenizi açan misafirleriniz canlı geri sayımı, programı ve konumu görür; katılım durumunu tek dokunuşla bildirir. İsimleriniz hazır olarak aktarılır.</p><a class="btn pri" id="ctaLink" href="/?tur=Düğün#olustur">Bu bilgilerle davetiye oluştur</a></div>
<section class="makale">
<h2>Düğün geri sayımı nasıl kullanılır?</h2>
<ol>
<li><b>Tarihi ve saati girin.</b> Nikâh ya da düğünün başlayacağı saati yazın; geri sayım gün, saat, dakika ve saniye olarak hemen başlar.</li>
<li><b>Linki paylaşın.</b> Oluşan link bilgilerinizi içerir; WhatsApp'ta aile grubuna ya da arkadaşlarınıza gönderebilirsiniz.</li>
<li><b>Takviminize ekleyin.</b> Takvim dosyasıyla düğün günü telefonunuzda etkinlik olarak görünür.</li>
<li><b>Hazırlık takvimini izleyin.</b> Davetiyeyi ne zaman göndereceğinizi, LCV'yi ne zaman kapatacağınızı tarihleriyle görün.</li>
</ol>
<p>Davetiyeyi göndermenin doğru zamanı için <a href="/davetiye-ne-zaman-gonderilir">davetiye ne zaman gönderilir</a> rehberimize, tarih seçmeden önce <a href="/2027-dugun-takvimi">2027 düğün takvimi</a> aracımıza, davetlilerinizi toplamak için <a href="/davetli-listesi">davetli listesi</a> aracımıza göz atabilirsiniz.</p>
<h2>Sıkça sorulanlar</h2>
""" + sss_html(GS_SSS) + "</section>"
GS_JS = r"""
const TURLER = { "Düğün": "düğününe", "Nişan": "nişanına", "Kına": "kına gecesine", "Söz": "söz törenine" };
const AY = ["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"];
const GUN = ["Pazar","Pazartesi","Salı","Çarşamba","Perşembe","Cuma","Cumartesi"];
const ADIMLAR = {
  "Düğün": [[56,"Davetli listesini netleştirin, telefon numaralarını toplayın"],[42,"Davetiyeyi hazırlayıp gönderin"],[21,"Yanıt vermeyenlere nazik bir hatırlatma yapın"],[10,"LCV'yi kapatın, kesin sayıyı salona bildirin"],[1,"Konum ve saat için kısa bir hatırlatma mesajı atın"]],
  "diger": [[35,"Davetli listesini netleştirin"],[28,"Davetiyeyi hazırlayıp gönderin"],[10,"Yanıt vermeyenlere nazik bir hatırlatma yapın"],[5,"Katılımı kesinleştirin, sayıyı mekâna bildirin"],[1,"Konum ve saat için kısa bir hatırlatma mesajı atın"]] };
const TARIH_RE = /^\d{4}-\d{2}-\d{2}$/, SAAT_RE = /^\d{2}:\d{2}$/;
function varsayilanTarih(){ const d = new Date(Date.now() + 180 * 864e5); return d.toISOString().slice(0, 10); }
let S = Object.assign({ tur: "Düğün", gelin: "", damat: "", tarih: varsayilanTarih(), saat: "19:00" }, oku("lavie_gerisayim", {}));
{ const q = new URLSearchParams(location.search);
  if (TURLER[q.get("tur")]) S.tur = q.get("tur");
  ["gelin","damat"].forEach(k => { if (q.has(k)) S[k] = q.get(k).slice(0, 30); });
  if (TARIH_RE.test(q.get("tarih") || "")) S.tarih = q.get("tarih");
  if (SAAT_RE.test(q.get("saat") || "")) S.saat = q.get("saat"); }
["gelin","damat","tarih","saat"].forEach(k => $(k).value = S[k] || "");
// Girilen saat Türkiye saati (UTC+3) kabul edilir
function hedef(){
  if (!TARIH_RE.test(S.tarih)) return null;
  const [y, a, g] = S.tarih.split("-").map(Number), [sa, dk] = (SAAT_RE.test(S.saat) ? S.saat : "00:00").split(":").map(Number);
  const t = Date.UTC(y, a - 1, g, sa - 3, dk);
  return isNaN(t) ? null : t;
}
function tarihYazi(){ const [y, a, g] = S.tarih.split("-").map(Number), d = new Date(Date.UTC(y, a - 1, g)); return `${g} ${AY[a - 1]} ${y} ${GUN[d.getUTCDay()]}`; }
function ciftAd(){ const g = S.gelin.trim(), d = S.damat.trim(); return g && d ? `${g} & ${d}` : (g || d); }
function iyelik(ad){
  const k = ad.toLocaleLowerCase("tr"), u = k.match(/[aeıioöuü]/g);
  if (!u) return ad + "'in";
  const e = { a:"ın", ı:"ın", e:"in", i:"in", o:"un", u:"un", ö:"ün", ü:"ün" }[u[u.length - 1]];
  return ad + "'" + (/[aeıioöuü]$/.test(k) ? "n" : "") + e;
}
function paylasLink(){
  const p = new URLSearchParams({ tarih: S.tarih, saat: S.saat, tur: S.tur });
  if (S.gelin.trim()) p.set("gelin", S.gelin.trim());
  if (S.damat.trim()) p.set("damat", S.damat.trim());
  return location.origin + location.pathname + "?" + p.toString();
}
function kalanGun(){ const h = hedef(); return h === null ? null : Math.floor((h - Date.now()) / 864e5); }
function waMetin(){
  const g = S.gelin.trim(), d = S.damat.trim(), n = kalanGun();
  const ne = g && d ? `${g} ile ${iyelik(d)} ${TURLER[S.tur]}` : (g || d) ? `${iyelik(g || d)} ${TURLER[S.tur]}` : "Büyük güne";
  const kalan = n === null ? "" : n > 1 ? `${n} gün kaldı!` : n === 1 ? "yarın!" : n === 0 ? "bugün!" : "";
  return `${ne.charAt(0).toLocaleUpperCase("tr") + ne.slice(1)} ${kalan} Geri sayımı buradan izleyebilirsiniz: ${paylasLink()}`.replace(/\s+/g, " ");
}
const iki = n => String(n).padStart(2, "0");
function sayacCiz(){
  const h = hedef();
  if (h === null) { $("sayac").innerHTML = ""; $("baslik").textContent = "Bir tarih seçin"; $("altYazi").textContent = ""; return; }
  let fark = h - Date.now();
  const ad = ciftAd();
  $("baslik").innerHTML = ad ? `<b>${esc(ad)}</b> · ${esc(S.tur)}` : `<b>${esc(S.tur)}</b> gününe`;
  $("altYazi").textContent = tarihYazi() + ", saat " + (SAAT_RE.test(S.saat) ? S.saat : "00:00");
  if (fark <= 0) {
    const gecen = Math.floor(-fark / 864e5);
    $("sayac").innerHTML = `<div class="tam"><b>${gecen < 1 ? "Bugün büyük gün!" : gecen + " gün önce"}</b><span>${gecen < 1 ? "Mutluluklar dileriz" : "Bu tarih geçti; yeni bir tarih seçebilirsiniz"}</span></div>`;
    return;
  }
  const g = Math.floor(fark / 864e5); fark -= g * 864e5;
  const s = Math.floor(fark / 36e5); fark -= s * 36e5;
  const d = Math.floor(fark / 6e4), sn = Math.floor((fark - d * 6e4) / 1000);
  $("sayac").innerHTML = [[g, "gün"], [iki(s), "saat"], [iki(d), "dakika"], [iki(sn), "saniye"]].map(([v, t]) => `<div><b>${v}</b><span>${t}</span></div>`).join("");
}
function adimCiz(){
  const h = hedef();
  if (h === null) { $("adimlar").innerHTML = `<div class="bos">Hazırlık takvimi için tarih seçin.</div>`; return; }
  const [y, a, g] = S.tarih.split("-").map(Number), bugun = new Date(); bugun.setHours(0, 0, 0, 0);
  const L = ADIMLAR[S.tur === "Düğün" ? "Düğün" : "diger"];
  $("adimlar").innerHTML = L.map(([gun, is]) => {
    const d = new Date(y, a - 1, g - gun), fark = Math.round((d - bugun) / 864e5);
    const etiket = fark < 0 ? "Tarihi geçti" : fark === 0 ? "Bugün" : fark + " gün sonra";
    return `<div class="satir adim${fark < 0 ? " gecti" : ""}"><div><b>${esc(is)}</b><small>${gun === 1 ? "1 gün önce" : gun % 7 === 0 ? gun / 7 + " hafta önce" : gun + " gün önce"} · ${d.getDate()} ${AY[d.getMonth()]}${d.getFullYear() !== bugun.getFullYear() ? " " + d.getFullYear() : ""} ${GUN[d.getDay()]}</small></div><span class="rozet-k">${etiket}</span><span></span></div>`;
  }).join("");
}
function ics(){
  const h = hedef(); if (h === null) return;
  const f = t => new Date(t).toISOString().replace(/[-:]/g, "").replace(/\.\d{3}/, "");
  const ad = ciftAd(), baslik = (ad ? ad + " - " : "") + S.tur;
  const kac = s => s.replace(/[\;,]/g, m => "\\" + m);
  const metin = ["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//LaVie Davetiye//Geri Sayim//TR","CALSCALE:GREGORIAN","BEGIN:VEVENT",
    "UID:" + h + "-" + Math.random().toString(36).slice(2) + "@laviedavetiye", "DTSTAMP:" + f(Date.now()), "DTSTART:" + f(h), "DTEND:" + f(h + 4 * 36e5),
    "SUMMARY:" + kac(baslik), "DESCRIPTION:" + kac("Geri sayım: " + paylasLink()), "END:VEVENT","END:VCALENDAR"].join("\r\n");
  const url = URL.createObjectURL(new Blob([metin], { type: "text/calendar;charset=utf-8" }));
  const a = document.createElement("a"); a.href = url; a.download = (S.tur === "Düğün" ? "dugun" : "davet") + "-" + S.tarih + ".ics";
  document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(url), 2000);
}
async function kopyala(metin, b, eski){
  try { await navigator.clipboard.writeText(metin); b.textContent = "Kopyalandı"; }
  catch { const t = document.createElement("textarea"); t.value = metin; document.body.appendChild(t); t.select(); let ok = false; try { ok = document.execCommand("copy"); } catch {} t.remove(); b.textContent = ok ? "Kopyalandı" : "Kopyalanamadı"; }
  setTimeout(() => b.textContent = eski, 1600);
}
function seg(el, ogeler, secili, fn){ el.innerHTML = ogeler.map(([k,v]) => `<button type="button" data-k="${k}" aria-pressed="${k===secili}">${v}</button>`).join(""); el.querySelectorAll("button").forEach(b => b.onclick = () => fn(b.dataset.k)); }
function ciz(){
  yaz("lavie_gerisayim", S);
  seg($("turSec"), Object.keys(TURLER).map(k => [k, k]), S.tur, k => { S.tur = k; ciz(); });
  sayacCiz(); adimCiz();
  $("wa").href = "https://wa.me/?text=" + encodeURIComponent(waMetin());
  const p = new URLSearchParams({ tur: S.tur });
  if (S.gelin.trim()) p.set("gelin", S.gelin.trim());
  if (S.damat.trim()) p.set("damat", S.damat.trim());
  $("ctaLink").href = "/?" + p.toString() + "#olustur";
}
["gelin","damat","tarih","saat"].forEach(k => $(k).addEventListener("input", () => { S[k] = $(k).value; ciz(); }));
$("kopyala").onclick = () => kopyala(paylasLink(), $("kopyala"), "Linki kopyala");
$("ics").onclick = ics;
ciz();
setInterval(sayacCiz, 1000);
"""

# ---------------- Tarihi kaydet (save the date) mesajı ----------------
TM_SSS = [("Tarihi kaydedin (save the date) mesajı nedir?", "Düğün, nişan ya da kına tarihiniz belli olduğunda, asıl davetiyeden önce yakınlarınıza gönderdiğiniz kısa bir ön haberdir. Amaç, misafirlerin o günü şimdiden ayırmasını sağlamaktır; saat, program ve katılım bilgisi daha sonra davetiyeyle gelir."),
          ("Tarihi kaydedin mesajı ne zaman gönderilir?", "Düğün için genellikle 3-6 ay önce gönderilir. Şehir dışından ya da yurt dışından gelecek misafirleriniz varsa, yolculuk ve izin planı yapabilmeleri için daha erken haber vermek iyi olur. Asıl davetiye ise çoğunlukla düğünden 4-6 hafta önce gönderilir."),
          ("Bu mesaj davetiyenin yerine geçer mi?", "Hayır. Tarihi kaydedin mesajı yalnızca bir ön haberdir. Saat, mekân, program ve katılım (LCV) bilgisi için daha sonra asıl davetiyeyi göndermeniz gerekir. Mesajlarda bu yüzden davetiyenin ayrıca geleceği belirtilir."),
          ("Herkese tarihi kaydedin mesajı göndermeli miyim?", "Yalnızca davet edeceğinizden emin olduğunuz kişilere gönderin. Bu mesajı alan herkes davetiyeyi de bekler; liste kesinleşmeden geniş bir gruba göndermek sonradan zor durumda kalmanıza yol açabilir."),
          ("Mesajı WhatsApp'ta nasıl gönderirim?", "Beğendiğiniz mesajın altındaki 'WhatsApp'ta gönder' düğmesine dokunun; WhatsApp mesaj hazır şekilde açılır, kişiyi ya da grubu seçip gönderirsiniz. Çok kişiye tek tek göndermek için WhatsApp'taki yayın listesi özelliğini kullanabilirsiniz; yayın listesi mesajları yalnızca numaranızı rehberine kaydetmiş kişilere ulaşır."),
          ("Girdiğim bilgiler kaydediliyor mu?", "Hayır, araç tamamen tarayıcınızda çalışır; isimler, tarih ve şehir bize gönderilmez. Son girdiğiniz bilgiler yalnızca bu cihazda hatırlanır.")]
TM_GOVDE = """
<div class="arac">
  <div class="izgara">
    <div class="alan"><span>Davet türü</span><div class="seg" id="turSec"></div></div>
    <div class="iki">
      <label class="alan"><span>Gelin</span><input id="gelin" placeholder="Elif" maxlength="30" autocomplete="off"></label>
      <label class="alan"><span>Damat</span><input id="damat" placeholder="Burak" maxlength="30" autocomplete="off"></label>
    </div>
    <div class="iki">
      <label class="alan"><span>Tarih</span><input id="tarih" type="date"></label>
      <label class="alan"><span>Saat</span><input id="saat" type="time" aria-label="Saat (isteğe bağlı)"></label>
    </div>
    <div class="iki">
      <label class="alan"><span>Şehir</span><input id="sehir" placeholder="İstanbul" maxlength="30" autocomplete="off"></label>
      <label class="alan"><span>Mekân</span><input id="mekan" placeholder="İsteğe bağlı" maxlength="60" autocomplete="off"></label>
    </div>
    <div class="alan"><span>Geri sayım linki</span><div class="seg" id="linkSec"></div></div>
  </div>
  <div class="mesajlar" id="mesajlar" aria-live="polite"></div>
  <p class="not">Saat ve mekân boş bırakılabilir; çoğu çift bu ayrıntıları asıl davetiyede paylaşır. Mesajları göndermeden önce dilediğiniz gibi düzenleyebilirsiniz.</p>
</div>
<div class="cta-kutu"><b>Sırada davetiye var</b><p>Tarihi duyurduktan sonra asıl davetiyeyi gönderme zamanı gelir. Dijital davetiyenizde misafirleriniz zarfı açar, programı, konumu ve canlı geri sayımı görür, katılımını tek dokunuşla bildirir. İsimleriniz hazır olarak aktarılır.</p><a class="btn pri" id="ctaLink" href="/?tur=Düğün#olustur">Bu bilgilerle davetiye oluştur</a></div>
<section class="makale">
<h2>Tarihi kaydedin mesajı nasıl hazırlanır?</h2>
<ol>
<li><b>Önce tarihi kesinleştirin.</b> Salon ya da mekân onaylanmadan tarih duyurmayın; sonradan değişiklik herkesin planını bozar. Tarih seçerken <a href="/2027-dugun-takvimi">2027 düğün takvimi</a> aracımız bayram ve tatilleri gösterir.</li>
<li><b>Kısa tutun.</b> İsimler, tarih ve şehir yeterlidir. Ayrıntılar davetiyede gelecek.</li>
<li><b>Davetiyenin geleceğini belirtin.</b> Böylece misafirler saat ve adres için ayrıca soru sormaz.</li>
<li><b>Hitabı kişiye göre seçin.</b> Aile büyüklerine daha saygılı, arkadaşlara daha samimi bir dil kullanın.</li>
<li><b>Listeyi önceden belirleyin.</b> Mesajı alan herkes davetiyeyi de bekleyecektir; <a href="/davetli-listesi">davetli listesi</a> aracımızla listenizi hazırlayabilirsiniz.</li>
</ol>
<p>Asıl davetiyeyi ne zaman göndereceğinizi <a href="/davetiye-ne-zaman-gonderilir">davetiye ne zaman gönderilir</a> rehberimizde, kime nasıl yazacağınızı <a href="/whatsapp-davetiye-gonderme">WhatsApp'tan davetiye gönderme</a> yazımızda bulabilirsiniz. Mesajınıza eklemek için <a href="/dugun-geri-sayim">düğün geri sayım</a> ve <a href="/dugun-hashtag-olusturucu">düğün hashtag oluşturucu</a> araçlarımızı da kullanabilirsiniz.</p>
<h2>Sıkça sorulanlar</h2>
""" + sss_html(TM_SSS) + "</section>"
TM_JS = r"""
const TURLER = {
  "Düğün": { haber: "Evleniyoruz!", biz: "düğünümüz", bizE: "düğünümüze", onlar: "düğünü", ad: "düğün" },
  "Nişan": { haber: "Nişanlanıyoruz!", biz: "nişanımız", bizE: "nişanımıza", onlar: "nişanı", ad: "nişan" },
  "Kına": { haber: "Kına gecemizin tarihi belli oldu!", biz: "kına gecemiz", bizE: "kına gecemize", onlar: "kına gecesi", ad: "kına gecesi" },
  "Söz": { haber: "Söz törenimizin tarihi belli oldu!", biz: "söz törenimiz", bizE: "söz törenimize", onlar: "söz töreni", ad: "söz töreni" } };
const AY = ["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"];
const GUN = ["Pazar","Pazartesi","Salı","Çarşamba","Perşembe","Cuma","Cumartesi"];
const TARIH_RE = /^\d{4}-\d{2}-\d{2}$/, SAAT_RE = /^\d{2}:\d{2}$/;
function varsayilanTarih(){ const d = new Date(Date.now() + 180 * 864e5); d.setDate(d.getDate() + (6 - d.getDay() + 7) % 7); return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }
let S = Object.assign({ tur: "Düğün", gelin: "", damat: "", tarih: varsayilanTarih(), saat: "", sehir: "", mekan: "", link: "yok" }, oku("lavie_tarihikaydet", {}));
{ const q = new URLSearchParams(location.search);
  if (TURLER[q.get("tur")]) S.tur = q.get("tur");
  ["gelin","damat","sehir"].forEach(k => { if (q.has(k)) S[k] = q.get(k).slice(0, 30); });
  if (TARIH_RE.test(q.get("tarih") || "")) S.tarih = q.get("tarih"); }
["gelin","damat","tarih","saat","sehir","mekan"].forEach(k => $(k).value = S[k] || "");
const buyuk = s => s ? s.charAt(0).toLocaleUpperCase("tr") + s.slice(1) : s;
// Türkçe ekler: Elif'in / Burak'ın, İstanbul'da / Sivas'ta, İzmir'e / Ankara'ya
function sonUnlu(ad){ const u = ad.toLocaleLowerCase("tr").match(/[aeıioöuü]/g); return u ? u[u.length - 1] : "e"; }
function iyelik(ad){
  const k = ad.toLocaleLowerCase("tr"), e = { a:"ın", ı:"ın", e:"in", i:"in", o:"un", u:"un", ö:"ün", ü:"ün" }[sonUnlu(ad)];
  return ad + "'" + (/[aeıioöuü]$/.test(k) ? "n" : "") + e;
}
const kalin = ad => "aıou".includes(sonUnlu(ad));
const bulunma = ad => ad + "'" + (/[fstkçşhp]$/.test(ad.toLocaleLowerCase("tr")) ? "t" : "d") + (kalin(ad) ? "a" : "e");
const yonelme = ad => ad + "'" + (/[aeıioöuü]$/.test(ad.toLocaleLowerCase("tr")) ? "y" : "") + (kalin(ad) ? "a" : "e");
function tarihBilgi(){
  if (!TARIH_RE.test(S.tarih)) return null;
  const [y, a, g] = S.tarih.split("-").map(Number), d = new Date(Date.UTC(y, a - 1, g));
  if (isNaN(d)) return null;
  return { uzun: `${g} ${AY[a - 1]} ${y} ${GUN[d.getUTCDay()]}`, kisa: `${String(g).padStart(2, "0")}.${String(a).padStart(2, "0")}.${y}` };
}
function geriSayimLink(){
  const p = new URLSearchParams({ tarih: S.tarih, tur: S.tur });
  if (SAAT_RE.test(S.saat)) p.set("saat", S.saat);
  if (S.gelin.trim()) p.set("gelin", S.gelin.trim());
  if (S.damat.trim()) p.set("damat", S.damat.trim());
  return location.origin + "/dugun-geri-sayim?" + p.toString();
}
function mesajlar(){
  const g = S.gelin.trim() || "Elif", d = S.damat.trim() || "Burak", T = TURLER[S.tur], t = tarihBilgi();
  if (!t) return [];
  const sehir = S.sehir.trim(), mekan = S.mekan.trim(), saat = SAAT_RE.test(S.saat) ? S.saat.replace(":", ".") : "";
  const cift = `${g} & ${d}`;
  const tarihSatir = "🗓 " + t.uzun + (saat ? ", " + saat : "");
  const yerSatir = mekan || sehir ? "📍 " + [mekan, sehir].filter(Boolean).join(", ") : "";
  const sehirde = sehir ? " " + bulunma(sehir) : "";
  const gunu = `${t.uzun} günü${sehirde}`;
  const onlarin = S.tur === "Kına" ? `kızımız ${iyelik(g)} kına gecesi` : `çocuklarımız ${g} ile ${iyelik(d)} ${T.onlar}`;
  const L = [
    ["Samimi", `Tarihi şimdiden kaydedin! 💍\n\n${cift}\n${T.haber}\n\n${tarihSatir}${yerSatir ? "\n" + yerSatir : ""}\n\nDavetiyemiz yakında geliyor. O gün sizi de yanımızda görmek bizi çok mutlu eder.`],
    ["Samimi", `Merhaba! Güzel bir haberimiz var: ${T.biz} ${gunu} olacak. 🤍\n\nDavetiyeyi daha sonra göndereceğiz ama bu tarihi şimdiden takviminize not etmenizi çok isteriz.\n\nSevgiyle, ${cift}`],
    ["Resmî", `Değerli dostlarımız,\n\n${buyuk(T.biz)} ${gunu} gerçekleşecektir. Bu mutlu günümüzde sizleri de aramızda görmekten onur duyarız. Davetiyemiz ayrıca gönderilecektir; şimdiden tarihi ajandanıza not etmenizi rica ederiz.\n\n${cift}`],
    ["Aile büyüklerine", `Sevgili büyüklerimiz,\n\n${buyuk(T.biz)} için tarih belli oldu: ${gunu}. Sizin duanız ve varlığınız bizim için çok kıymetli; o gün aramızda olmanızı çok isteriz. Davetiyemizi ayrıca ileteceğiz.\n\nEllerinizden öperiz.\n${cift}`],
    ["Aile adına", `Kıymetli dostlarımız,\n\n${buyuk(onlarin)} ${gunu} yapılacaktır. Bu mutlu günümüzde sizleri de aramızda görmekten mutluluk duyarız. Davetiye ayrıca gönderilecektir; şimdiden tarihi ayırmanızı rica ederiz.\n\nSevgi ve saygılarımızla`],
    ["İş arkadaşlarına", `Merhaba, ${T.biz} ${gunu} olacak. Davetiye kısa süre içinde gelecek; uygunsanız tarihi şimdiden ayırmanızı rica ederiz.\n\nSevgiler, ${cift}`],
    ["Kısa", `Tarihi kaydedin: ${cift} ${T.ad} · ${t.kisa}${sehir ? " · " + sehir : ""} 💍 Davetiye yakında!`],
    ["Kısa", `${t.kisa} tarihini boş bırakın! ${T.haber} 🤍 ${cift}`],
    ["Eğlenceli", `Bu bir tatbikat değildir! 🎉 ${T.haber}\n\n${t.uzun} için ajandanızı şimdiden boşaltın${sehir ? ", yolunuz " + yonelme(sehir) + " düşüyor" : ""}. Davetiye yakında yola çıkıyor, siz de dans ayakkabılarınızı hazırlayın! 💃🕺\n\n${cift}`],
    ["Eğlenceli", `Takvimler hazır mı? 📅 ${t.uzun} günü ${T.biz} var ve siz olmadan olmaz! Ayrıntılar davetiyede, tarih şimdiden sizin. 💌\n\n${cift}`]
  ];
  const ek = S.link === "var" ? "\n\nGeri sayım: " + geriSayimLink() : "";
  return L.map(([etk, m]) => [etk, m + ek]);
}
function seg(el, ogeler, secili, fn){ el.innerHTML = ogeler.map(([k,v]) => `<button type="button" data-k="${k}" aria-pressed="${k===secili}">${v}</button>`).join(""); el.querySelectorAll("button").forEach(b => b.onclick = () => fn(b.dataset.k)); }
async function kopyala(metin, b, eski){
  try { await navigator.clipboard.writeText(metin); b.textContent = "Kopyalandı"; }
  catch { const t = document.createElement("textarea"); t.value = metin; document.body.appendChild(t); t.select(); let ok = false; try { ok = document.execCommand("copy"); } catch {} t.remove(); b.textContent = ok ? "Kopyalandı" : "Kopyalanamadı"; }
  setTimeout(() => b.textContent = eski, 1600);
}
function ciz(){
  yaz("lavie_tarihikaydet", S);
  seg($("turSec"), Object.keys(TURLER).map(k => [k, k]), S.tur, k => { S.tur = k; ciz(); });
  seg($("linkSec"), [["yok","Ekleme"],["var","Mesaja ekle"]], S.link, k => { S.link = k; ciz(); });
  const L = mesajlar();
  $("mesajlar").innerHTML = L.length ? L.map(([etk, m], i) => `<div class="mesaj"><small>${esc(etk)}</small><p>${esc(m)}</p><div class="etiket-d"><button type="button" data-i="${i}">Kopyala</button><a href="https://wa.me/?text=${encodeURIComponent(m)}" target="_blank" rel="noopener">WhatsApp'ta gönder</a></div></div>`).join("")
    : `<div class="bos" style="border:1px solid var(--line);border-radius:14px">Mesajların hazırlanması için bir tarih seçin.</div>`;
  $("mesajlar").querySelectorAll("button[data-i]").forEach(b => b.onclick = () => kopyala(L[+b.dataset.i][1], b, "Kopyala"));
  const p = new URLSearchParams({ tur: S.tur });
  if (S.gelin.trim()) p.set("gelin", S.gelin.trim());
  if (S.damat.trim()) p.set("damat", S.damat.trim());
  $("ctaLink").href = "/?" + p.toString() + "#olustur";
}
["gelin","damat","tarih","saat","sehir","mekan"].forEach(k => $(k).addEventListener("input", () => { S[k] = $(k).value; ciz(); }));
ciz();
"""

# ---------------- Nikah şekeri notu ----------------
NS_SSS = [("Nikah şekeri notuna ne yazılır?", "Genellikle kısa bir teşekkür ya da güzel bir dilek, çiftin isimleri ve düğün tarihi yazılır. Etiket küçük olduğu için tek cümle yeterlidir: örneğin 'Mutluluğumuzu paylaştığınız için teşekkür ederiz' ve altında 'Elif & Burak · 12.06.2027'."),
          ("Nikah şekeri etiketi hangi boyutta olmalı?", "En çok kullanılanlar 4 ya da 5 cm çaplı yuvarlak etiketler ile 5×3 cm dikdörtgen kartlardır. Tül kese ve küçük kutular için 4 cm yuvarlak, kurdeleyle bağlanan kartlar ya da kavanozlar için 5×3 cm dikdörtgen uygundur. Araçtaki önizleme etiketleri gerçek boyutuna yakın gösterir."),
          ("Etiketleri evde nasıl basarım?", "Notu seçip etiket şeklini belirledikten sonra 'A4 sayfayı yazdır' düğmesine dokunun. Sayfa, seçtiğiniz boyutta etiketlerle dolu olarak yazdırılır. Yazıcı ayarlarında ölçeği %100 (gerçek boyut) seçin. Yapışkanlı A4 etiket kâğıdına basarsanız kesip doğrudan yapıştırabilir, kalın kâğıda basarsanız makas ya da daire zımbasıyla kesebilirsiniz."),
          ("Nişan ya da kına şekeri için de kullanabilir miyim?", "Evet. Davet türünden Nişan, Kına, Söz ya da Nikah seçtiğinizde notlar o güne göre değişir. Örneğin kına için 'Kına gecemizin tatlı hatırası' gibi öneriler gelir."),
          ("Notu kendim değiştirebilir miyim?", "Evet. Bir öneriye dokunduğunuzda metin 'Etiket metni' kutusuna gelir; orada dilediğiniz gibi düzenleyebilir ya da tamamen kendi cümlenizi yazabilirsiniz. Önizleme ve baskı sizin yazdığınız metni kullanır."),
          ("Girdiğim bilgiler bir yere gönderiliyor mu?", "Hayır, araç tamamen tarayıcınızda çalışır; isimler ve tarih bize gönderilmez. Son girdiğiniz bilgiler yalnızca bu cihazda hatırlanır.")]
NS_GOVDE = """
<div class="arac">
  <div class="izgara">
    <div class="alan"><span>Davet türü</span><div class="seg" id="turSec"></div></div>
    <div class="iki">
      <label class="alan"><span>Gelin</span><input id="gelin" placeholder="Elif" maxlength="24" autocomplete="off"></label>
      <label class="alan"><span>Damat</span><input id="damat" placeholder="Burak" maxlength="24" autocomplete="off"></label>
    </div>
    <div class="iki">
      <label class="alan"><span>Tarih</span><input id="tarih" type="date"></label>
      <label class="alan"><span>Tarih biçimi</span><select id="bicim"><option value="kisa">12.06.2027</option><option value="uzun">12 Haziran 2027</option><option value="yok">Tarih yazma</option></select></label>
    </div>
  </div>
  <div class="izgara" style="margin-top:18px">
    <label class="alan"><span>Etiket metni</span><textarea id="metin" rows="2" maxlength="90"></textarea></label>
    <div class="alan"><span>Etiket şekli</span><div class="seg" id="sekilSec"></div></div>
  </div>
  <div class="onizleme"><div id="onizleme"></div><p class="not" id="sigar"></p></div>
  <div class="dugmeler"><button type="button" class="btn pri" id="yazdir">A4 sayfayı yazdır</button><button type="button" class="btn" id="kopyalaB">Metni kopyala</button></div>
  <p class="not">Önizleme etiketi gerçek boyutuna yakın gösterir. Yazdırırken ölçeği %100 (gerçek boyut) seçin; yapışkanlı A4 etiket kâğıdı ya da kalın kâğıt kullanabilirsiniz.</p>
  <div class="alan" style="margin-top:20px"><span>Not önerileri: birini etikete koyun</span></div>
  <div class="mesajlar notlar" id="notlar" style="margin-top:8px"></div>
</div>
<div id="baski" aria-hidden="true"></div>
<div class="cta-kutu"><b>Şekerler hazır, sıra davetiyede</b><p>Nikah şekerinizdeki isimler ve tarihle dijital davetiyenizi de hazırlayın. Misafirleriniz zarfı açar, programı, konumu ve geri sayımı görür, katılımını tek dokunuşla bildirir. İsimleriniz hazır olarak aktarılır.</p><a class="btn pri" id="ctaLink" href="/?tur=Düğün#olustur">Bu bilgilerle davetiye oluştur</a></div>
<section class="makale">
<h2>Nikah şekeri notu nasıl hazırlanır?</h2>
<ol>
<li><b>Tek cümle yeter.</b> Etiket küçüktür; kısa bir teşekkür ya da dilek, uzun bir paragraftan daha şık durur.</li>
<li><b>İsimleri ve tarihi ekleyin.</b> Şeker yıllarca saklanmasa da etiket çoğu zaman saklanır; tarih o günün hatırası olur.</li>
<li><b>Şekli ambalaja göre seçin.</b> Tül kese ve küçük kutulara yuvarlak etiket, kurdeleyle bağlanan şekerlere dikdörtgen kart daha uygundur.</li>
<li><b>Önce bir deneme basın.</b> Tek sayfa basıp kesin ve ambalajın üzerinde deneyin; sonra kalanını çoğaltın.</li>
<li><b>Davetiyeyle uyumlu olsun.</b> Etiketteki isim yazımı ve tarih davetiyenizdekiyle aynı olmalı.</li>
</ol>
<p>Kaç adet şeker hazırlayacağınızı <a href="/davetli-listesi">davetli listesi</a> aracımızla, harcamalarınızı <a href="/dugun-butcesi-hesaplama">düğün bütçesi hesaplama</a> aracımızla planlayabilirsiniz. Davetiyeniz için hazır metinler <a href="/davetiye-sozu-olusturucu">davetiye sözü oluşturucu</a> ve <a href="/nikah-davetiyesi-sozleri">nikah davetiyesi sözleri</a> sayfalarında; etikete eklemek isterseniz <a href="/dugun-hashtag-olusturucu">düğün hashtag oluşturucu</a> da işinize yarar.</p>
<h2>Sıkça sorulanlar</h2>
""" + sss_html(NS_SSS) + "</section>"
NS_JS = r"""
const TURLER = {
  "Düğün": { un: "Düğünümüzün", de: "düğünümüzde", ad: "düğün" },
  "Nikah": { un: "Nikahımızın", de: "nikahımızda", ad: "nikah" },
  "Nişan": { un: "Nişanımızın", de: "nişanımızda", ad: "nişan" },
  "Kına": { un: "Kına gecemizin", de: "kına gecemizde", ad: "kına" },
  "Söz": { un: "Söz törenimizin", de: "söz törenimizde", ad: "söz" } };
const SEKILLER = { y40: { ad: "Yuvarlak 4 cm", w: 40, h: 40, r: 1 }, y50: { ad: "Yuvarlak 5 cm", w: 50, h: 50, r: 1 }, d53: { ad: "Dikdörtgen 5×3 cm", w: 50, h: 30, r: 0 }, k44: { ad: "Kare 4×4 cm", w: 40, h: 40, r: 0 } };
const AY = ["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"];
const TARIH_RE = /^\d{4}-\d{2}-\d{2}$/;
let S = Object.assign({ tur: "Düğün", gelin: "", damat: "", tarih: "", bicim: "kisa", sekil: "y40", metin: "" }, oku("lavie_nikahsekeri", {}));
if (!SEKILLER[S.sekil]) S.sekil = "y40";
{ const q = new URLSearchParams(location.search);
  if (TURLER[q.get("tur")]) S.tur = q.get("tur");
  ["gelin","damat"].forEach(k => { if (q.has(k)) S[k] = q.get(k).slice(0, 24); });
  if (TARIH_RE.test(q.get("tarih") || "")) S.tarih = q.get("tarih"); }
["gelin","damat","tarih","bicim","metin"].forEach(k => $(k).value = S[k] || "");
if (!$("bicim").value) $("bicim").value = S.bicim = "kisa";
function notlar(){
  const T = TURLER[S.tur], dugun = S.tur === "Düğün" || S.tur === "Nikah";
  const L = [
    ["Klasik", "Mutluluğumuzu paylaştığınız için teşekkür ederiz."],
    ["Klasik", "Bu güzel günde yanımızda olduğunuz için teşekkürler."],
    ["Hatıra", T.un + " tatlı hatırası."],
    ["Hatıra", "Bugünün tatlı bir anı olarak kalması dileğiyle."],
    ["Geleneksel", "Tatlı yiyelim, tatlı konuşalım."],
    ["Geleneksel", "Duanız ve sevginiz hep bizimle olsun."],
    ["Romantik", dugun ? "Bir ömür sürecek hikâyemizin ilk günü." : "Bir ömür sürecek hikâyemizin ilk adımı."],
    ["Romantik", "Aşkımız kadar tatlı olsun."],
    ["Kısa", "İyi ki geldiniz."],
    ["Kısa", "Sevgiyle teşekkürler."],
    ["Eğlenceli", dugun ? "Biz evet dedik, siz de bu tatlıya hayır demeyin!" : "Biz söz verdik, siz de bu tatlıya hayır demeyin!"],
    ["Eğlenceli", "Hayatımız tatlandı, sizinki de tatlansın!"],
    ["Teşekkür", T.de.charAt(0).toLocaleUpperCase("tr") + T.de.slice(1) + " bizi yalnız bırakmadığınız için teşekkür ederiz."],
    ["İngilizce", "Thank you for sharing our special day."],
    ["İngilizce", "Love is sweet."]
  ];
  return L;
}
function cift(){ const g = S.gelin.trim(), d = S.damat.trim(); return g && d ? g + " & " + d : (g || d || "Elif & Burak"); }
function tarihYazi(){
  if (S.bicim === "yok" || !TARIH_RE.test(S.tarih)) return "";
  const [y, a, g] = S.tarih.split("-").map(Number);
  if (!y || !a || !g || a > 12) return "";
  return S.bicim === "uzun" ? `${g} ${AY[a - 1]} ${y}` : `${String(g).padStart(2, "0")}.${String(a).padStart(2, "0")}.${y}`;
}
function etiketHTML(){
  const sk = SEKILLER[S.sekil], t = tarihYazi(), m = (S.metin.trim() || notlar()[0][1]);
  const olcek = sk.w >= 50 && sk.h >= 50 ? 1.2 : 1;
  return `<div class="etk${sk.r ? " yuv" : ""}" style="width:${sk.w}mm;height:${sk.h}mm;--o:${olcek}"><p class="etk-m">${esc(m)}</p><b class="etk-c">${esc(cift())}</b>${t ? `<small class="etk-t">${esc(t)}</small>` : ""}</div>`;
}
function sigan(){ const sk = SEKILLER[S.sekil], ara = 4; return Math.floor((190 + ara) / (sk.w + ara)) * Math.floor((277 + ara) / (sk.h + ara)); }
function seg(el, ogeler, secili, fn){ el.innerHTML = ogeler.map(([k,v]) => `<button type="button" data-k="${k}" aria-pressed="${k===secili}">${v}</button>`).join(""); el.querySelectorAll("button").forEach(b => b.onclick = () => fn(b.dataset.k)); }
async function kopyala(metin, b, eski){
  try { await navigator.clipboard.writeText(metin); b.textContent = "Kopyalandı"; }
  catch { const t = document.createElement("textarea"); t.value = metin; document.body.appendChild(t); t.select(); let ok = false; try { ok = document.execCommand("copy"); } catch {} t.remove(); b.textContent = ok ? "Kopyalandı" : "Kopyalanamadı"; }
  setTimeout(() => b.textContent = eski, 1600);
}
function tamMetin(m){ const t = tarihYazi(); return m + "\n" + cift() + (t ? " · " + t : ""); }
function ciz(){
  yaz("lavie_nikahsekeri", S);
  seg($("turSec"), Object.keys(TURLER).map(k => [k, k]), S.tur, k => { const eski = notlar().map(x => x[1]); S.tur = k; if (eski.includes(S.metin.trim())) { const i = eski.indexOf(S.metin.trim()); S.metin = notlar()[i][1]; $("metin").value = S.metin; } ciz(); });
  seg($("sekilSec"), Object.entries(SEKILLER).map(([k, v]) => [k, v.ad]), S.sekil, k => { S.sekil = k; ciz(); });
  const L = notlar(), secili = S.metin.trim() || L[0][1];
  $("notlar").innerHTML = L.map(([etk, m], i) => `<div class="mesaj${m === secili ? " secili" : ""}"><small>${esc(etk)}</small><p>${esc(m)}</p><div class="etiket-d"><button type="button" data-s="${i}">${m === secili ? "Seçildi" : "Etikete koy"}</button><button type="button" data-k="${i}">Kopyala</button></div></div>`).join("");
  $("notlar").querySelectorAll("button[data-s]").forEach(b => b.onclick = () => { S.metin = L[+b.dataset.s][1]; $("metin").value = S.metin; ciz(); $("onizleme").scrollIntoView({ behavior: "smooth", block: "center" }); });
  $("notlar").querySelectorAll("button[data-k]").forEach(b => b.onclick = () => kopyala(tamMetin(L[+b.dataset.k][1]), b, "Kopyala"));
  if (!S.metin.trim()) $("metin").placeholder = L[0][1];
  const h = etiketHTML();
  $("onizleme").innerHTML = h;
  const n = sigan();
  $("sigar").textContent = `${SEKILLER[S.sekil].ad}: bir A4 sayfaya ${n} etiket sığar.`;
  $("baski").innerHTML = h.repeat(n);
  const p = new URLSearchParams({ tur: TURLER[S.tur] && (S.tur === "Nikah" ? "Düğün" : S.tur) });
  if (S.gelin.trim()) p.set("gelin", S.gelin.trim());
  if (S.damat.trim()) p.set("damat", S.damat.trim());
  $("ctaLink").href = "/?" + p.toString() + "#olustur";
}
document.body.appendChild($("baski"));
document.body.classList.add("baski-var");
["gelin","damat","tarih","bicim","metin"].forEach(k => $(k).addEventListener("input", () => { S[k] = $(k).value; ciz(); }));
$("bicim").addEventListener("change", () => { S.bicim = $("bicim").value; ciz(); });
$("yazdir").onclick = () => window.print();
$("kopyalaB").onclick = () => kopyala(tamMetin(S.metin.trim() || notlar()[0][1]), $("kopyalaB"), "Metni kopyala");
ciz();
"""

# ---------------- Teşekkür mesajı ----------------
TS_SSS = [("Düğün sonrası teşekkür mesajı ne zaman gönderilir?", "En güzeli, düğünden sonraki ilk bir iki hafta içinde göndermektir; o günün heyecanı henüz taze olur. Balayına çıkıyorsanız döndüğünüzde göndermeniz de gayet doğaldır. Önemli olan, emeği geçenleri ve gelen misafirleri unutmamaktır."),
          ("Teşekkür mesajını herkese aynı mı göndermeliyim?", "Genel bir teşekkür mesajını gruplara gönderebilirsiniz, ama aile büyüklerine, hazırlıkta yardım eden arkadaşlarınıza ve hediye gönderenlere kişiye özel bir mesaj çok daha içten durur. Araçta 'Kime' seçeneğini değiştirip kişinin adını yazarak her biri için ayrı mesaj hazırlayabilirsiniz."),
          ("Takı takan ya da hediye gönderen misafire nasıl teşekkür edilir?", "Kısa ve içten bir mesaj yeterlidir: hediyesi ve dilekleri için teşekkür edip onu düşünmesinin sizin için değerli olduğunu söyleyin. Araçta 'Hediye / takı için' seçeneği bu durum için hazır metinler sunar; kişinin adını eklerseniz mesaj ona hitap ederek başlar."),
          ("Düğüne gelemeyenlere teşekkür mesajı atılır mı?", "Evet. Gelemeyip arayan, mesaj atan ya da hediye gönderen yakınlarınıza kısa bir teşekkür, ilgilerini fark ettiğinizi gösterir. 'Gelemeyenler' seçeneğinde bu durum için kibar metinler bulunur."),
          ("Mesaja düğün fotoğraflarının linkini ekleyebilir miyim?", "Evet. 'Fotoğraf albümü linki' alanına Google Fotoğraflar, Drive ya da başka bir paylaşım linkini yapıştırın; link tüm mesajların sonuna eklenir. Albümün paylaşım ayarının linke sahip olanların görebileceği şekilde açık olduğundan emin olun."),
          ("Girdiğim isimler bir yere gönderiliyor mu?", "Hayır, araç tamamen tarayıcınızda çalışır; isimler ve linkler bize gönderilmez. Son girdiğiniz bilgiler yalnızca bu cihazda hatırlanır.")]
TS_GOVDE = """
<div class="arac">
  <div class="izgara">
    <div class="alan"><span>Davet türü</span><div class="seg" id="turSec"></div></div>
    <div class="alan"><span>Kime</span><div class="seg" id="kimeSec"></div></div>
    <div class="iki">
      <label class="alan"><span>Gelin</span><input id="gelin" placeholder="Elif" maxlength="30" autocomplete="off"></label>
      <label class="alan"><span>Damat</span><input id="damat" placeholder="Burak" maxlength="30" autocomplete="off"></label>
    </div>
    <div class="iki tek">
      <label class="alan"><span>Kişi adı (isteğe bağlı)</span><input id="kisi" placeholder="Ayşe Teyze" maxlength="40" autocomplete="off"></label>
      <label class="alan"><span>Fotoğraf albümü linki (isteğe bağlı)</span><input id="album" type="url" inputmode="url" placeholder="https://..." maxlength="300" autocomplete="off"></label>
    </div>
  </div>
  <div class="mesajlar" id="mesajlar" aria-live="polite"></div>
  <p class="not" id="albumNot">Kişi adını yazarsanız mesaj ona hitap ederek başlar. Göndermeden önce mesajı dilediğiniz gibi düzenleyebilirsiniz.</p>
</div>
<div class="cta-kutu"><b>Sırada düğün mü var?</b><p>Nişanınız ya da söz töreniniz geride kaldıysa, düğün davetiyesi için de hazırsınız demektir. Dijital davetiyenizde misafirleriniz zarfı açar, programı, konumu ve geri sayımı görür, katılımını tek dokunuşla bildirir; kimin geleceğini panelinizden takip edersiniz. İsimleriniz hazır olarak aktarılır.</p><a class="btn pri" id="ctaLink" href="/?tur=Düğün#olustur">Bu bilgilerle davetiye oluştur</a></div>
<section class="makale">
<h2>Düğün sonrası teşekkür mesajı nasıl yazılır?</h2>
<ol>
<li><b>Çok bekletmeyin.</b> İlk bir iki hafta içinde göndermek en güzelidir; balayı dönüşü göndermek de doğaldır.</li>
<li><b>Kişiye göre yazın.</b> Aile büyüklerine dualarını ve emeklerini, arkadaşlarınıza o günü renklendirdiklerini, hediye gönderenlere düşünceliliklerini anın.</li>
<li><b>Adıyla hitap edin.</b> "Sevgili Ayşe Teyze" diye başlayan bir mesaj, toplu bir mesajdan çok daha samimi durur.</li>
<li><b>Gelemeyenleri unutmayın.</b> Arayıp tebrik eden ya da hediye gönderen yakınlarınıza da kısa bir teşekkür gönderin.</li>
<li><b>Fotoğrafları paylaşın.</b> Misafirleriniz o günün karelerini görmeyi sever; albüm linkini mesaja ekleyebilirsiniz.</li>
</ol>
<p>Kime mesaj göndereceğinizi <a href="/davetli-listesi">davetli listesi</a> aracınızdan takip edebilirsiniz; dijital davetiye kullandıysanız katılım bildiren misafirlerin listesi panelinizde zaten hazırdır. Misafir, aile büyükleri ve gelemeyenler için daha fazla hazır örneği <a href="/davetiye-tesekkur-mesajlari">davetiye ve düğün teşekkür mesajları</a> rehberimizde bulabilirsiniz. Sırada başka bir davet varsa <a href="/tarihi-kaydet-mesaji">tarihi kaydedin mesajı</a>, <a href="/davetiye-sozu-olusturucu">davetiye sözü oluşturucu</a> ve <a href="/whatsapp-davetiye-gonderme">WhatsApp'tan davetiye gönderme</a> sayfalarımız işinize yarar.</p>
<h2>Sıkça sorulanlar</h2>
""" + sss_html(TS_SSS) + "</section>"
TS_JS = r"""
const TURLER = {
  "Düğün": { biz: "düğünümüz", de: "düğünümüzde", e: "düğünümüze", onlar: "düğününe", dugun: 1 },
  "Nikah": { biz: "nikahımız", de: "nikahımızda", e: "nikahımıza", onlar: "nikahına", dugun: 1 },
  "Nişan": { biz: "nişanımız", de: "nişanımızda", e: "nişanımıza", onlar: "nişanına", dugun: 0 },
  "Kına": { biz: "kına gecemiz", de: "kına gecemizde", e: "kına gecemize", onlar: "kına gecesine", dugun: 0 },
  "Söz": { biz: "söz törenimiz", de: "söz törenimizde", e: "söz törenimize", onlar: "söz törenine", dugun: 0 } };
const KIME = { genel: "Tüm misafirler", aile: "Aile büyükleri", arkadas: "Arkadaşlar", is: "İş arkadaşları", hediye: "Hediye / takı için", gelemeyen: "Gelemeyenler" };
let S = Object.assign({ tur: "Düğün", kime: "genel", gelin: "", damat: "", kisi: "", album: "" }, oku("lavie_tesekkur", {}));
if (!TURLER[S.tur]) S.tur = "Düğün";
if (!KIME[S.kime]) S.kime = "genel";
{ const q = new URLSearchParams(location.search);
  if (TURLER[q.get("tur")]) S.tur = q.get("tur");
  if (KIME[q.get("kime")]) S.kime = q.get("kime");
  ["gelin","damat"].forEach(k => { if (q.has(k)) S[k] = q.get(k).slice(0, 30); }); }
["gelin","damat","kisi","album"].forEach(k => $(k).value = S[k] || "");
const buyuk = s => s ? s.charAt(0).toLocaleUpperCase("tr") + s.slice(1) : s;
function sonUnlu(ad){ const u = ad.toLocaleLowerCase("tr").match(/[aeıioöuü]/g); return u ? u[u.length - 1] : "e"; }
function iyelik(ad){
  const k = ad.toLocaleLowerCase("tr"), e = { a:"ın", ı:"ın", e:"in", i:"in", o:"un", u:"un", ö:"ün", ü:"ün" }[sonUnlu(ad)];
  return ad + "'" + (/[aeıioöuü]$/.test(k) ? "n" : "") + e;
}
function albumLink(){ const a = S.album.trim(); return /^https?:\/\/\S+\.\S+/i.test(a) ? a : ""; }
function mesajlar(){
  const g = S.gelin.trim() || "Elif", d = S.damat.trim() || "Burak", T = TURLER[S.tur], cift = `${g} & ${d}`;
  const kisi = S.kisi.trim();
  const h = (v, resmi) => (kisi ? (resmi ? "Değerli " : "Sevgili ") + kisi : v) + ",\n\n";
  const hk = () => kisi ? "Sevgili " + kisi + ", " : "";
  const L = {
    genel: [
      ["Samimi", `${h("Sevgili dostlarımız")}${buyuk(T.de)} yanımızda olduğunuz için çok teşekkür ederiz. 🤍 O günü bizim için unutulmaz kılan sizlerdiniz.\n\nSevgiyle, ${cift}`],
      ["Resmî", `${h("Değerli misafirlerimiz", 1)}${buyuk(T.biz)} için ayırdığınız zaman, gösterdiğiniz ilgi ve güzel dilekleriniz için içtenlikle teşekkür ederiz. Bu mutlu günümüzü sizlerle paylaşmak bizim için büyük bir onurdu.\n\nSaygılarımızla,\n${cift}`],
      ["Aile adına", `${h("Kıymetli dostlarımız", 1)}${S.tur === "Kına" ? `Kızımız ${iyelik(g)} kına gecesine` : `Çocuklarımız ${g} ile ${iyelik(d)} ${T.onlar}`} katılarak sevincimizi paylaştığınız, dualarınız ve güzel dilekleriniz için teşekkür ederiz.\n\nSevgi ve saygılarımızla`],
      ["Eğlenceli", `${h("Sevgili dostlarımız")}Pistte, sofrada, fotoğraf karelerinde… her yerde siz vardınız! 💃🕺 ${buyuk(T.biz)} sizinle çok güzeldi, iyi ki geldiniz.\n\n${cift}`],
      ["Kısa", `${hk()}${hk() ? T.de : buyuk(T.de)} bizimle olduğunuz için teşekkürler! 🤍 ${cift}`],
      ["Instagram paylaşımı", `${buyuk(T.biz)} geride kaldı ama mutluluğu sürüyor. 🤍 Bu güzel günde yanımızda olan, emeği geçen ve dualarını bizden esirgemeyen herkese sonsuz teşekkürler.`]
    ],
    aile: [
      ["Saygılı", `${h("Sevgili büyüklerimiz")}${buyuk(T.biz)} öncesinde ve o gün gösterdiğiniz emek, dualarınız ve sevginiz için ne kadar teşekkür etsek az. İyi ki varsınız.\n\nEllerinizden öperiz.\n${cift}`],
      ["Samimi", `${h("Canım ailemiz")}Bu güzel günü sizin desteğiniz olmadan yaşayamazdık. Her hazırlıkta yanımızda olduğunuz için sonsuz teşekkürler. 🤍\n\n${cift}`],
      ["Duygusal", `${h("Sevgili büyüklerimiz")}Bugüne kadar bize verdiğiniz sevgi ve emek, ${T.de} bir kez daha kalbimize dokundu. ${T.dugun ? "Yeni yuvamızda" : "Bundan sonra da"} dualarınızı hep yanımızda hissetmek istiyoruz.\n\nEllerinizden öperiz.\n${cift}`],
      ["Kısa", `${hk()}${hk() ? "d" : "D"}ualarınız ve emeğiniz için çok teşekkür ederiz, iyi ki varsınız. Ellerinizden öperiz. ${cift}`]
    ],
    arkadas: [
      ["Samimi", `${h("Canım arkadaşlarımız")}${buyuk(T.de)} bizimle birlikte coştuğunuz, dans ettiğiniz ve o günü renklendirdiğiniz için çok teşekkürler! 🥂 İyi ki varsınız.\n\n${cift}`],
      ["Emeği geçenlere", `${h("Canım arkadaşlarımız")}Hazırlıklarda koşturan, o gün yanımızdan ayrılmayan, fotoğraflarımızı çeken herkese kocaman teşekkürler. Sizin sayenizde her şey çok güzeldi! 💛\n\n${cift}`],
      ["Eğlenceli", `${h("Sevgili ekibimiz")}Ayaklarınız hâlâ ağrıyorsa sebebi biziz, özür dilemiyoruz! 😄 ${buyuk(T.biz)} sizinle bambaşkaydı, iyi ki geldiniz.\n\n${cift}`],
      ["Kısa", `${hk()}İyi ki geldiniz, iyi ki varsınız! 🥂 ${cift}`]
    ],
    is: [
      ["Resmî", `${h("Değerli çalışma arkadaşlarımız", 1)}${buyuk(T.e)} katılarak mutluluğumuzu paylaştığınız ve güzel dilekleriniz için çok teşekkür ederiz.\n\nSevgiler, ${cift}`],
      ["Samimi", `${h("Merhaba")}${buyuk(T.e)} gelip bizi yalnız bırakmadığınız için teşekkür ederiz. Güzel dilekleriniz için ayrıca teşekkürler, sizinle çalışmak bir şans.\n\n${cift}`],
      ["Kısa", `${hk()}${hk() ? T.de : buyuk(T.de)} bizimle olduğunuz için teşekkür ederiz. ${cift}`]
    ],
    hediye: [
      ["Hediye için", `${h("Sevgili dostlarımız")}Bizi düşünerek gönderdiğiniz hediye ve güzel dilekleriniz için çok teşekkür ederiz. ${T.dugun ? "Yeni yuvamızda bize hep sizi hatırlatacak." : "Bizi çok mutlu etti."} 🤍\n\n${cift}`],
      ["Takı için", `${h("Sevgili dostlarımız")}${buyuk(T.de)} taktığınız takı ve ettiğiniz dualar için çok teşekkür ederiz. Bizi düşünmeniz bizim için çok değerli.\n\n${cift}`],
      ["Resmî", `${h("Değerli dostlarımız", 1)}Nazik hediyeniz ve iyi dilekleriniz için içtenlikle teşekkür ederiz. Gösterdiğiniz incelik bizi çok mutlu etti.\n\nSaygılarımızla,\n${cift}`],
      ["Kısa", `${hk()}${hk() ? "g" : "G"}üzel hediyeniz ve dilekleriniz için çok teşekkürler! 🎁 ${cift}`]
    ],
    gelemeyen: [
      ["Samimi", `${h("Sevgili dostlarımız")}${buyuk(T.de)} aramızda olamasanız da güzel dilekleriniz ve ilginiz için çok teşekkür ederiz. Kalbiniz bizimleydi, bunu hissettik. 🤍\n\n${cift}`],
      ["İçten", `${h("Sevgili dostlarımız")}Gelemediğiniz için üzülmeyin; dualarınız ve mesajınız bize ulaştı. İlk fırsatta görüşmek dileğiyle, çok teşekkürler!\n\n${cift}`],
      ["Resmî", `${h("Değerli dostlarımız", 1)}${buyuk(T.e)} katılamasanız da bizi düşünüp tebriklerinizi ilettiğiniz için içtenlikle teşekkür ederiz.\n\nSaygılarımızla,\n${cift}`],
      ["Kısa", `${hk()}${hk() ? "a" : "A"}ramızda olamasanız da iyi dilekleriniz için teşekkürler! 🤍 ${cift}`]
    ] }[S.kime];
  const a = albumLink(), ek = a ? "\n\nO günün fotoğrafları: " + a : "";
  return L.map(([etk, m]) => [etk, m + ek]);
}
function seg(el, ogeler, secili, fn){ el.innerHTML = ogeler.map(([k,v]) => `<button type="button" data-k="${k}" aria-pressed="${k===secili}">${v}</button>`).join(""); el.querySelectorAll("button").forEach(b => b.onclick = () => fn(b.dataset.k)); }
async function kopyala(metin, b, eski){
  try { await navigator.clipboard.writeText(metin); b.textContent = "Kopyalandı"; }
  catch { const t = document.createElement("textarea"); t.value = metin; document.body.appendChild(t); t.select(); let ok = false; try { ok = document.execCommand("copy"); } catch {} t.remove(); b.textContent = ok ? "Kopyalandı" : "Kopyalanamadı"; }
  setTimeout(() => b.textContent = eski, 1600);
}
function ciz(){
  yaz("lavie_tesekkur", S);
  seg($("turSec"), Object.keys(TURLER).map(k => [k, k]), S.tur, k => { S.tur = k; ciz(); });
  seg($("kimeSec"), Object.entries(KIME), S.kime, k => { S.kime = k; ciz(); });
  const L = mesajlar();
  $("mesajlar").innerHTML = L.map(([etk, m], i) => `<div class="mesaj"><small>${esc(etk)}</small><p>${esc(m)}</p><div class="etiket-d"><button type="button" data-i="${i}">Kopyala</button><a href="https://wa.me/?text=${encodeURIComponent(m)}" target="_blank" rel="noopener">WhatsApp'ta gönder</a></div></div>`).join("");
  $("mesajlar").querySelectorAll("button[data-i]").forEach(b => b.onclick = () => kopyala(L[+b.dataset.i][1], b, "Kopyala"));
  $("albumNot").textContent = S.album.trim() && !albumLink() ? "Albüm linki https:// ile başlamalı; geçerli bir link yazınca mesajların sonuna eklenir." : "Kişi adını yazarsanız mesaj ona hitap ederek başlar. Göndermeden önce mesajı dilediğiniz gibi düzenleyebilirsiniz.";
  const p = new URLSearchParams({ tur: "Düğün" });
  if (S.gelin.trim()) p.set("gelin", S.gelin.trim());
  if (S.damat.trim()) p.set("damat", S.damat.trim());
  $("ctaLink").href = "/?" + p.toString() + "#olustur";
}
["gelin","damat","kisi","album"].forEach(k => $(k).addEventListener("input", () => { S[k] = $(k).value; ciz(); }));
ciz();
"""

# ---------------- Masa planı ----------------
MP_SSS = [("Düğün masa planı nasıl yapılır?", "Önce kesin katılım sayınızı ve salonun masa sayısıyla masa başına kişi sayısını öğrenin. Misafirleri hane hane (örneğin 'Kaya ailesi, 4 kişi') ekleyin, gelin ve damat tarafına ve gruplara ayırın. Ardından önce aile ve büyükleri, sonra akraba, arkadaş ve iş gruplarını kendi içinde bir arada kalacak şekilde masalara yerleştirin. Araçtaki 'Otomatik yerleştir' bu ilk taslağı sizin için çıkarır, siz de istediğiniz kişiyi başka masaya taşırsınız."),
          ("Bir masaya kaç kişi oturur?", "Bu, salonun kullandığı masaya göre değişir. Yuvarlak düğün masaları çoğunlukla 8 ile 12 kişi arasındadır, ama kesin sayıyı mutlaka salonunuza sorun. Araçta 'Kişi / masa' alanına salonun verdiği sayıyı yazın; tek tek masaların kapasitesini de + ve − düğmeleriyle ayrıca değiştirebilirsiniz."),
          ("Davetli listemi masa planına aktarabilir miyim?", "Evet. Davetli listesi aracımızı aynı cihazda ve aynı tarayıcıda kullandıysanız, 'Davetli listemden aktar' düğmesi oradaki isimleri, kişi sayılarını, tarafları ve grupları tek dokunuşla buraya getirir. Daha önce aktarılan kayıtlar ikinci kez eklenmez."),
          ("Masa planım nereye kaydediliyor?", "Planınız yalnızca bu cihazda, bu tarayıcıda saklanır; isimler bize ya da başka bir sunucuya gönderilmez. Başka bir cihazda açmak ya da salonla paylaşmak için 'Excel'e aktar' düğmesiyle planı indirebilirsiniz."),
          ("Otomatik yerleştir nasıl çalışır?", "Henüz masası olmayan misafirleri taraf ve gruba göre toplar, en kalabalık gruptan başlayarak önce aynı grubun oturduğu masalara, yer kalmazsa boş masalara yerleştirir. Masası olan kimsenin yerini değiştirmez. Sığmayan kayıt kalırsa size bildirir; masa ekleyerek ya da kapasiteyi artırarak yeniden deneyebilirsiniz."),
          ("Masa planını salona nasıl veririm?", "'Excel'e aktar' ile her misafirin masa numarasını gösteren bir dosya indirirsiniz; Excel, Numbers ya da Google E-Tablolar bu dosyayı doğrudan açar. İsterseniz 'Yazdır' ile sayfayı kâğıda ya da PDF'e de alabilirsiniz.")]
MP_GOVDE = """
<div class="arac">
  <div class="iki">
    <label class="alan"><span>Masa sayısı</span><input id="mSay" type="number" min="1" max="200" value="10" inputmode="numeric"></label>
    <label class="alan"><span>Kişi / masa</span><input id="mKap" type="number" min="1" max="40" value="10" inputmode="numeric"></label>
  </div>
  <div class="dugmeler" style="margin-top:10px">
    <button class="btn sec" type="button" id="ayarla">Masaları ayarla</button>
    <button class="btn sec" type="button" id="masaEkle">+ Masa ekle</button>
  </div>
  <form id="ekleForm" class="izgara" autocomplete="off" style="margin-top:18px;padding-top:16px;border-top:1px solid var(--line)">
    <div class="uc">
      <label class="alan genis"><span>Misafir / hane</span><input id="ad" placeholder="Örn. Kaya ailesi" maxlength="60" required></label>
      <label class="alan"><span>Kişi</span><input id="kisi" type="number" min="1" max="30" value="2" inputmode="numeric"></label>
      <label class="alan"><span>Grup</span><select id="grup"><option>Aile</option><option>Akraba</option><option>Arkadaş</option><option>İş</option><option>Komşu</option><option>Diğer</option></select></label>
    </div>
    <div class="alan"><span>Taraf</span><div class="seg" id="tarafSec"></div></div>
    <div class="dugmeler" style="margin-top:4px">
      <button class="btn pri kucuk" type="submit">+ Misafir ekle</button>
      <button class="btn sec" type="button" id="aktar">Davetli listemden aktar</button>
    </div>
  </form>
  <div class="ozet" id="ozet"></div>
  <div id="durum"></div>
  <div class="dugmeler">
    <button class="btn pri kucuk" type="button" id="otomatik">Otomatik yerleştir</button>
    <button class="btn sec" type="button" id="sifirla">Yerleşimi sıfırla</button>
  </div>
  <p class="not" id="bilgi" aria-live="polite"></p>
  <div class="bekleyen" id="bekleyen"></div>
  <div class="masalar" id="masalar"></div>
  <div class="dugmeler">
    <button class="btn sec" type="button" id="excel">Excel'e aktar</button>
    <button class="btn sec" type="button" id="yazdir">Yazdır</button>
    <button class="btn sec" type="button" id="temizle" style="color:#a14d4d">Her şeyi temizle</button>
  </div>
  <p class="not">Masa planınız yalnızca bu cihazda saklanır, bize gönderilmez. Masa adına dokunarak adını değiştirebilirsiniz (örn. "Gelin & damat masası").</p>
</div>
<div class="cta-kutu"><b>Masa planı, kesin katılımla başlar</b><p>Kimin kaç kişi geleceğini bilmeden masa düzeni sürekli değişir. Dijital davetiyenizde misafirleriniz katılım durumunu ve kişi sayısını tek dokunuşla bildirir; kimin geleceğini panelinizden takip edip planınızı ona göre kesinleştirirsiniz.</p><a class="btn pri" href="/?tur=Düğün#olustur">Davetiyemi oluştur</a></div>
<section class="makale">
<h2>Düğün masa planı hazırlarken 6 ipucu</h2>
<ol>
<li><b>Önce kesin sayıyı alın.</b> Masa planını davetiyeler gidip katılım cevapları geldikten sonra kesinleştirin; erken yapılan plan son haftada baştan yazılır.</li>
<li><b>Salonun masa düzenini öğrenin.</b> Masa sayısını, masa başına kişi sayısını ve masaların yerleşimini (sahne, pist, giriş) salondan isteyin.</li>
<li><b>Aileleri öne alın.</b> Anne babalar ve büyükler genellikle gelin-damat masasına ve sahneye yakın masalara oturtulur.</li>
<li><b>Grupları bölmeyin.</b> Birbirini tanıyan misafirleri aynı masaya koymak geceyi herkes için rahatlatır; tek gelen misafirleri tanıdıkları bir gruba katın.</li>
<li><b>Yaşlıları hoparlörden uzak tutun.</b> Büyükleri müziğin ve pistin dibine değil, rahat konuşabilecekleri ve kolay ulaşabilecekleri masalara yerleştirin.</li>
<li><b>Çocuklu aileleri düşünün.</b> Bebek arabası ya da mama sandalyesi için kenar masalar daha rahattır.</li>
</ol>
<p>Masaya oturacak herkesin listesini <a href="/davetli-listesi">davetli listesi</a> aracında tutuyorsanız tek dokunuşla buraya aktarabilirsiniz. Kişi başı maliyeti görmek için <a href="/dugun-butcesi-hesaplama">düğün bütçesi hesaplama</a>, hazırlıkları sıraya koymak için <a href="/dugun-hazirlik-listesi">düğün hazırlık listesi</a> sayfalarımıza da göz atın.</p>
<h2>Sıkça sorulanlar</h2>
""" + sss_html(MP_SSS) + "</section>"
MP_JS = r"""
const TARAFLAR = [["gelin","Gelin tarafı"],["damat","Damat tarafı"],["ortak","Ortak"]];
const yid = () => Date.now().toString(36) + Math.random().toString(36).slice(2,7);
const sinir = (n, a, b, v) => Math.max(a, Math.min(b, Math.round(+n) || v));
let S = oku("lavie_masa", null);
if (!S || !Array.isArray(S.masalar) || !Array.isArray(S.misafir)) S = { masalar: [], misafir: [] };
if (!S.masalar.length) S.masalar = Array.from({ length: 10 }, (_, i) => ({ id: yid(), ad: "Masa " + (i + 1), kap: 10 }));
let TARAF = "gelin";
const kaydet = () => yaz("lavie_masa", S);
const bilgi = t => { $("bilgi").textContent = t || ""; };
const masa = id => S.masalar.find(m => m.id === id);
const icinde = m => S.misafir.filter(g => g.masa === m.id);
const dolu = m => icinde(m).reduce((a, g) => a + g.kisi, 0);
const tarafAd = k => (TARAFLAR.find(t => t[0] === k) || [, ""])[1];
const anahtar = g => g.taraf + "|" + g.grup;
$("mSay").value = S.masalar.length; $("mKap").value = (S.masalar[0] || {}).kap || 10;
function seg(el, ogeler, secili, fn){ el.innerHTML = ogeler.map(([k,v]) => `<button type="button" data-k="${k}" aria-pressed="${k===secili}">${v}</button>`).join(""); el.querySelectorAll("button").forEach(b => b.onclick = () => fn(b.dataset.k)); }
function secenek(g){
  return `<select data-g="${g.id}" aria-label="${esc(g.ad)} için masa"><option value="">${g.masa ? "Masadan çıkar" : "Masa seç"}</option>`
    + S.masalar.map(m => `<option value="${m.id}"${m.id === g.masa ? " selected" : ""}>${esc(m.ad)} (${dolu(m)}/${m.kap})</option>`).join("") + "</select>";
}
const satir = g => `<li><span>${esc(g.ad)} <small>· ${g.kisi} kişi · ${esc(g.grup)}${g.taraf !== "ortak" ? " · " + esc(tarafAd(g.taraf).replace(" tarafı","")) : ""}</small></span><span class="mk-d">${secenek(g)}<button type="button" class="sil" data-a="gsil" data-id="${g.id}" aria-label="${esc(g.ad)} sil">×</button></span></li>`;
function ciz(){
  S.misafir.forEach(g => { if (g.masa && !masa(g.masa)) g.masa = ""; });
  seg($("tarafSec"), TARAFLAR, TARAF, k => { TARAF = k; ciz(); });
  const toplam = S.misafir.reduce((a, g) => a + g.kisi, 0);
  const bekl = S.misafir.filter(g => !g.masa), beklK = bekl.reduce((a, g) => a + g.kisi, 0);
  const kap = S.masalar.reduce((a, m) => a + m.kap, 0);
  $("ozet").innerHTML = `<div><b>${toplam}</b><span>Toplam kişi</span></div><div><b>${toplam - beklK}</b><span>Yerleşen</span></div><div><b>${beklK}</b><span>Masası yok</span></div><div><b>${kap}</b><span>Sandalye · ${S.masalar.length} masa</span></div>`;
  const tasan = S.masalar.filter(m => dolu(m) > m.kap);
  let d = "";
  if (toplam > kap) d = `<div class="durum asim">Misafir sayınız masa kapasitesini ${toplam - kap} kişi aşıyor. Masa ekleyin ya da masa başına kişi sayısını artırın.</div>`;
  else if (tasan.length) d = `<div class="durum asim">${tasan.map(m => esc(m.ad)).join(", ")} kapasitesini aşıyor. Bu masalardan birini başka masaya taşıyın.</div>`;
  else if (toplam && !beklK) d = `<div class="durum iyi">Herkesin masası hazır. ${kap - toplam} boş sandalyeniz var.</div>`;
  $("durum").innerHTML = d;
  $("bekleyen").innerHTML = bekl.length ? `<h3>Masası olmayanlar <small>${beklK} kişi</small></h3><ul class="mk">${bekl.map(satir).join("")}</ul>`
    : (S.misafir.length ? "" : `<div class="bos" style="border:1px solid var(--line);border-radius:14px;margin-top:12px">Henüz misafir eklemediniz. Yukarıdan ekleyin ya da davetli listenizi aktarın.</div>`);
  $("masalar").innerHTML = S.masalar.map((m, i) => { const n = dolu(m), ic = icinde(m);
    return `<div class="masa${n > m.kap ? " tasti" : n === m.kap ? " tam" : ""}" data-m="${m.id}"><div class="masa-b"><button type="button" class="masa-ad" data-a="ad" title="Adını değiştir">${esc(m.ad)}</button><small>${n}/${m.kap}</small></div>
      <div class="cubuk"><i style="width:${Math.min(100, m.kap ? n / m.kap * 100 : 0)}%"></i></div>
      ${ic.length ? `<ul class="mk">${ic.map(satir).join("")}</ul>` : `<p class="not" style="margin:8px 0 0">Boş masa</p>`}
      <div class="adet masa-d"><button type="button" data-a="-" aria-label="${esc(m.ad)} kapasite azalt">−</button><button type="button" data-a="+" aria-label="${esc(m.ad)} kapasite artır">+</button><button type="button" class="sil" data-a="msil" aria-label="${esc(m.ad)} sil">×</button></div></div>`; }).join("");
}
document.querySelector(".arac").addEventListener("change", ev => {
  const s = ev.target.closest("select[data-g]"); if (!s) return;
  const g = S.misafir.find(x => x.id === s.dataset.g); if (!g) return;
  g.masa = s.value; const m = masa(g.masa);
  bilgi(m ? `${g.ad} → ${m.ad}` + (dolu(m) > m.kap ? ` (masa kapasitesi aşıldı)` : "") : `${g.ad} masadan çıkarıldı.`);
  kaydet(); ciz();
});
document.querySelector(".arac").addEventListener("click", ev => {
  const b = ev.target.closest("button[data-a]"); if (!b) return;
  if (b.dataset.a === "gsil") { const g = S.misafir.find(x => x.id === b.dataset.id); if (!g || !confirm(g.ad + " plandan silinsin mi?")) return; S.misafir = S.misafir.filter(x => x !== g); kaydet(); ciz(); return; }
  const kutu = b.closest(".masa"); if (!kutu) return; const m = masa(kutu.dataset.m); if (!m) return;
  if (b.dataset.a === "ad") { const y = prompt("Masa adı", m.ad); if (y && y.trim()) m.ad = y.trim().slice(0, 40); }
  else if (b.dataset.a === "+") m.kap = Math.min(40, m.kap + 1);
  else if (b.dataset.a === "-") m.kap = Math.max(1, m.kap - 1);
  else if (b.dataset.a === "msil") { if (icinde(m).length && !confirm(m.ad + " silinsin mi? Masadaki misafirler 'Masası olmayanlar' listesine geçer.")) return; S.misafir.forEach(g => { if (g.masa === m.id) g.masa = ""; }); S.masalar = S.masalar.filter(x => x !== m); $("mSay").value = S.masalar.length; }
  kaydet(); ciz();
});
$("ekleForm").addEventListener("submit", ev => {
  ev.preventDefault();
  const ad = $("ad").value.trim(); if (!ad) return;
  S.misafir.push({ id: yid(), ad: ad.slice(0, 60), kisi: sinir($("kisi").value, 1, 30, 1), grup: $("grup").value, taraf: TARAF, masa: "" });
  kaydet(); bilgi(ad + " eklendi."); $("ad").value = ""; $("kisi").value = 2; $("ad").focus(); ciz();
});
$("aktar").onclick = () => {
  const D = oku("lavie_davetli", []);
  if (!Array.isArray(D) || !D.length) return bilgi("Bu cihazda kayıtlı bir davetli listesi bulunamadı. Misafirlerinizi buradan tek tek ekleyebilir ya da önce Davetli listesi aracını kullanabilirsiniz.");
  let n = 0;
  D.forEach(x => { if (!x || !x.ad || S.misafir.some(g => g.kaynak === x.id)) return; S.misafir.push({ id: yid(), kaynak: x.id, ad: String(x.ad).slice(0, 60), kisi: sinir(x.kisi, 1, 30, 1), grup: x.grup || "Diğer", taraf: TARAFLAR.some(t => t[0] === x.taraf) ? x.taraf : "ortak", masa: "" }); n++; });
  kaydet(); ciz(); bilgi(n ? `Davetli listenizden ${n} kayıt aktarıldı.` : "Davetli listenizdeki herkes zaten planda.");
};
$("ayarla").onclick = () => {
  const n = sinir($("mSay").value, 1, 200, 10), k = sinir($("mKap").value, 1, 40, 10);
  const giden = S.masalar.slice(n), etk = S.misafir.filter(g => giden.some(m => m.id === g.masa)).length;
  if (etk && !confirm(`${giden.length} masa kaldırılacak; bu masalardaki ${etk} kayıt 'Masası olmayanlar' listesine geçecek. Devam edilsin mi?`)) return;
  S.misafir.forEach(g => { if (giden.some(m => m.id === g.masa)) g.masa = ""; });
  S.masalar = S.masalar.slice(0, n);
  while (S.masalar.length < n) S.masalar.push({ id: yid(), ad: "Masa " + (S.masalar.length + 1), kap: k });
  S.masalar.forEach(m => m.kap = k);
  $("mSay").value = n; $("mKap").value = k;
  kaydet(); ciz(); bilgi(`${n} masa, masa başına ${k} kişi olarak ayarlandı.`);
};
$("masaEkle").onclick = () => {
  if (S.masalar.length >= 200) return;
  S.masalar.push({ id: yid(), ad: "Masa " + (S.masalar.length + 1), kap: sinir($("mKap").value, 1, 40, 10) });
  $("mSay").value = S.masalar.length; kaydet(); ciz();
};
$("otomatik").onclick = () => {
  const bekl = S.misafir.filter(g => !g.masa);
  if (!bekl.length) return bilgi(S.misafir.length ? "Herkesin masası zaten var." : "Önce misafir ekleyin.");
  const gr = {}; bekl.forEach(g => (gr[anahtar(g)] = gr[anahtar(g)] || []).push(g));
  const top = l => l.reduce((a, g) => a + g.kisi, 0);
  let kalan = 0;
  Object.values(gr).sort((a, b) => top(b) - top(a)).forEach(l => l.sort((a, b) => b.kisi - a.kisi).forEach(g => {
    const puan = m => { const ic = icinde(m); return ic.some(x => anahtar(x) === anahtar(g)) ? 3 : !ic.length ? 2 : ic.some(x => x.taraf === g.taraf) ? 1 : 0; };
    const aday = S.masalar.filter(m => m.kap - dolu(m) >= g.kisi).sort((a, b) => puan(b) - puan(a));
    if (aday.length) g.masa = aday[0].id; else kalan++;
  }));
  kaydet(); ciz();
  bilgi(kalan ? `${kalan} kayıt hiçbir masaya sığmadı; masa ekleyin ya da kapasiteyi artırıp yeniden deneyin.` : "Misafirler gruplarına göre masalara yerleştirildi. Dilediğiniz kişiyi listeden başka masaya taşıyabilirsiniz.");
};
$("sifirla").onclick = () => { if (S.misafir.some(g => g.masa) && confirm("Tüm misafirler masalardan çıkarılsın mı? Misafir listesi silinmez.")) { S.misafir.forEach(g => g.masa = ""); kaydet(); ciz(); bilgi("Yerleşim sıfırlandı."); } };
$("temizle").onclick = () => { if (confirm("Tüm misafirler ve masalar silinsin mi? Bu geri alınamaz.")) { S = { masalar: Array.from({ length: 10 }, (_, i) => ({ id: yid(), ad: "Masa " + (i + 1), kap: 10 })), misafir: [] }; $("mSay").value = 10; $("mKap").value = 10; kaydet(); ciz(); bilgi(""); } };
$("excel").onclick = () => {
  if (!S.misafir.length) return bilgi("Plan boş; önce misafir ekleyin.");
  const h = s => `"${String(s ?? "").replace(/"/g,'""')}"`;
  const sira = [];
  S.masalar.forEach(m => icinde(m).forEach(g => sira.push([m.ad, g.ad, g.kisi, tarafAd(g.taraf), g.grup])));
  S.misafir.filter(g => !g.masa).forEach(g => sira.push(["Masası yok", g.ad, g.kisi, tarafAd(g.taraf), g.grup]));
  const csv = "﻿" + [["Masa","Misafir","Kişi","Taraf","Grup"], ...sira].map(r => r.map(h).join(";")).join("\r\n");
  const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([csv], { type: "text/csv;charset=utf-8" })); a.download = "masa-plani.csv"; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 2000);
};
$("yazdir").onclick = () => window.print();
ciz();
"""

# ---------------- Takı listesi ----------------
TL_SSS = [("Düğünde takı listesi nasıl tutulur?", "Takı töreninden önce bu sayfayı güvendiğiniz birinin telefonunda açın. Her takı takıldığında kişinin ya da ailenin adını, tarafını ve ne taktığını (çeyrek, yarım, tam, bilezik, para, döviz) girin. Aynı kişi birden fazla şey taktıysa ayrı ayrı ekleyebilirsiniz. Tören bitince listeyi Excel'e aktarıp saklayın."),
          ("Listem nereye kaydediliyor, başkası görebilir mi?", "Liste yalnızca listeyi tuttuğunuz telefonda ya da bilgisayarda, bu tarayıcıda saklanır. İsimler ve takılar bize ya da başka bir sunucuya gönderilmez; sayfayı başka bir cihazda açan kimse sizin listenizi göremez."),
          ("Tarayıcı geçmişini silersem ya da telefonu değiştirirsem liste kaybolur mu?", "Tarayıcının site verilerini temizlerseniz ya da gizli sekmede çalışırsanız liste silinebilir. Bu yüzden tören biter bitmez 'Excel'e aktar' düğmesiyle listeyi indirin ve dosyayı kendinize ya da eşinize gönderin; yeni cihazda bu dosya sizin kalıcı kaydınız olur."),
          ("Takı listesini kim tutmalı?", "Gelin ve damadın kendisi tören sırasında yazamayacağı için bu işi genellikle güvenilir bir kardeş, kuzen ya da yakın arkadaş üstlenir. Misafirleri tanıyan biri olması isimleri doğru yazmayı kolaylaştırır; gerekirse iki taraftan birer kişi birlikte tutabilir."),
          ("Araç altınların değerini hesaplıyor mu?", "Hayır. Altın ve döviz fiyatları her gün değiştiği için araç fiyat göstermez; çeyrek, yarım, tam, Cumhuriyet altını ve bilezik adetlerini, nakit toplamını ve döviz tutarlarını ayrı ayrı toplar. Güncel değeri öğrenmek için bu adetleri kuyumcunuzun o günkü fiyatıyla çarpabilirsiniz."),
          ("Davetli listemdeki isimleri kullanabilir miyim?", "Evet. Davetli listesi aracımızı aynı cihazda ve aynı tarayıcıda kullandıysanız, isim alanına yazmaya başladığınızda oradaki isimler öneri olarak çıkar; dokunup seçmeniz yeterlidir.")]
TL_GOVDE = """
<div class="arac">
  <form id="ekleForm" class="izgara" autocomplete="off">
    <label class="alan"><span>Kim taktı?</span><input id="ad" list="isimler" placeholder="Örn. Ayşe Teyze ya da Kaya ailesi" maxlength="60" required><datalist id="isimler"></datalist></label>
    <div class="alan"><span>Taraf</span><div class="seg" id="tarafSec"></div></div>
    <div class="alan"><span>Ne taktı?</span><div class="seg" id="turSec"></div></div>
    <div class="iki">
      <label class="alan"><span id="miktarAd">Adet</span><input id="miktar" type="number" min="1" step="1" value="1" inputmode="numeric"></label>
      <label class="alan" id="dovizAlan" hidden><span>Döviz</span><select id="doviz"><option>€</option><option>$</option><option>£</option><option>Diğer</option></select></label>
      <label class="alan" id="notAlan"><span>Not (isteğe bağlı)</span><input id="not" maxlength="80" placeholder="Örn. 22 ayar, 15 gr"></label>
    </div>
    <div class="dugmeler" style="margin-top:4px">
      <button class="btn pri kucuk" type="submit" id="kaydetBtn">+ Listeye ekle</button>
      <button class="btn sec" type="button" id="vazgec" hidden>Vazgeç</button>
    </div>
  </form>
  <p class="not" id="bilgi" aria-live="polite"></p>
  <div class="ozet" id="ozet"></div>
  <div class="ara"><input id="ara" type="search" placeholder="İsimde ara"><div class="seg" id="filtre"></div></div>
  <div class="seg" id="siralama" style="margin-top:8px"></div>
  <div class="satirlar" id="liste"></div>
  <div class="dugmeler">
    <button class="btn sec" type="button" id="excel">Excel'e aktar</button>
    <button class="btn sec" type="button" id="yazdir">Yazdır</button>
    <button class="btn sec" type="button" id="temizle" style="color:#a14d4d">Listeyi temizle</button>
  </div>
  <p class="not">Takı listeniz yalnızca bu cihazda, bu tarayıcıda saklanır; isimler ve takılar bize gönderilmez. Tören bitince listeyi Excel'e aktarıp saklamayı unutmayın.</p>
</div>
<div class="cta-kutu"><b>Takıdan önce davet gelir</b><p>Dijital davetiyenizde misafirleriniz katılım durumunu ve kaç kişi geleceğini tek dokunuşla bildirir; kimin geleceğini panelinizden takip eder, takı töreninde kimseyi atlamazsınız. Tek link, WhatsApp'tan herkese.</p><a class="btn pri" href="/?tur=Düğün#olustur">Bu düğün için davetiye oluştur</a></div>
<section class="makale">
<h2>Takı listesi neden tutulur?</h2>
<p>Takı töreni birkaç dakikada onlarca kişinin sırayla geçtiği, kalabalık ve heyecanlı bir andır. O sırada kimin ne taktığını akılda tutmak mümkün değildir. Liste, düğünden sonra misafirlerinize doğru teşekkür etmenizi sağlar; ileride onların düğününe gittiğinizde de elinizde bir hatırlatma olur.</p>
<h2>Takı töreninde listeyi tutarken 5 ipucu</h2>
<ol>
<li><b>Yazacak kişiyi önceden belirleyin.</b> Misafirleri tanıyan, gece boyunca gelin ve damadın yakınında duracak birine bu sayfayı açtırın.</li>
<li><b>Tarafı mutlaka seçin.</b> Gelin ve damat tarafını ayırmak, aileler sonradan listeye baktığında işi kolaylaştırır.</li>
<li><b>Aynı anda iki şey takıldıysa iki kayıt girin.</b> Örneğin bir aile hem bilezik hem çeyrek taktıysa ikisini ayrı satırlara yazın; toplamlar doğru çıkar.</li>
<li><b>Zarfları ayrıca not edin.</b> Zarfla verilen parayı açtığınızda tutarı ilgili kişinin adına "Para" olarak ekleyin.</li>
<li><b>Gece biterken listeyi dışa aktarın.</b> "Excel'e aktar" ile dosyayı indirip kendinize gönderin; telefon değişse de kaydınız kalır.</li>
</ol>
<p>Düğünden sonra takı takan misafirlerinize göndereceğiniz mesajlar için <a href="/tesekkur-mesaji-olusturucu">teşekkür mesajı oluşturucu</a>, misafirlerinizi önceden toplamak için <a href="/davetli-listesi">davetli listesi</a> ve <a href="/masa-plani">düğün masa planı</a> araçlarımıza da göz atın.</p>
<h2>Sıkça sorulanlar</h2>
""" + sss_html(TL_SSS) + "</section>"
TL_JS = r"""
const TARAFLAR = [["gelin","Gelin tarafı"],["damat","Damat tarafı"],["ortak","Ortak"]];
const TURLER = [["ceyrek","Çeyrek altın","adet"],["yarim","Yarım altın","adet"],["tam","Tam altın","adet"],["cumhuriyet","Cumhuriyet altını","adet"],["bilezik","Bilezik","adet"],["kolye","Kolye / set","adet"],["para","Para","tl"],["doviz","Döviz","doviz"],["diger","Diğer","adet"]];
const ALTIN = ["ceyrek","yarim","tam","cumhuriyet"];
const yid = () => Date.now().toString(36) + Math.random().toString(36).slice(2,7);
const sayi = n => (+n || 0).toLocaleString("tr-TR");
const tur = k => TURLER.find(t => t[0] === k) || TURLER[TURLER.length - 1];
const tarafAd = k => (TARAFLAR.find(t => t[0] === k) || [, ""])[1];
let L = oku("lavie_taki", []); if (!Array.isArray(L)) L = [];
let TARAF = "gelin", TUR = "ceyrek", FILTRE = "hepsi", SIRA = "yeni", DUZ = "";
const kaydet = () => yaz("lavie_taki", L);
const bilgi = t => { $("bilgi").textContent = t || ""; };
const miktarYazi = x => { const t = tur(x.tur); return t[2] === "tl" ? sayi(x.miktar) + " TL" : t[2] === "doviz" ? sayi(x.miktar) + " " + (x.doviz || "") : (x.miktar > 1 ? x.miktar + " × " : "") + t[1]; };
function seg(el, ogeler, secili, fn){ el.innerHTML = ogeler.map(([k,v]) => `<button type="button" data-k="${k}" aria-pressed="${k===secili}">${v}</button>`).join(""); el.querySelectorAll("button").forEach(b => b.onclick = () => fn(b.dataset.k)); }
function formCiz(){
  seg($("tarafSec"), TARAFLAR, TARAF, k => { TARAF = k; formCiz(); });
  seg($("turSec"), TURLER, TUR, k => { const once = tur(TUR)[2]; TUR = k; if (tur(k)[2] !== once) $("miktar").value = tur(k)[2] === "adet" ? 1 : ""; formCiz(); });
  const b = tur(TUR)[2];
  $("miktarAd").textContent = b === "tl" ? "Tutar (TL)" : b === "doviz" ? "Tutar" : "Adet";
  $("miktar").placeholder = b === "adet" ? "1" : "Örn. 1000";
  $("dovizAlan").hidden = b !== "doviz";
  $("kaydetBtn").textContent = DUZ ? "Değişikliği kaydet" : "+ Listeye ekle";
  $("vazgec").hidden = !DUZ;
}
function ciz(){
  const altin = L.filter(x => ALTIN.includes(x.tur)).reduce((a, x) => a + x.miktar, 0);
  const nakit = L.filter(x => x.tur === "para").reduce((a, x) => a + x.miktar, 0);
  const kisi = new Set(L.map(x => x.ad.toLocaleLowerCase("tr").trim())).size;
  const dokum = [];
  TURLER.forEach(([k, ad, b]) => { const l = L.filter(x => x.tur === k); if (!l.length) return;
    if (b === "tl") dokum.push(`${ad}: <b>${sayi(nakit)} TL</b>`);
    else if (b === "doviz") { const d = {}; l.forEach(x => d[x.doviz] = (d[x.doviz] || 0) + x.miktar); dokum.push(`${ad}: <b>${Object.entries(d).map(([c, n]) => sayi(n) + " " + esc(c)).join(", ")}</b>`); }
    else dokum.push(`${ad}: <b>${l.reduce((a, x) => a + x.miktar, 0)}</b>`); });
  const tk = t => L.filter(x => x.taraf === t).length;
  $("ozet").innerHTML = `<div><b>${L.length}</b><span>Kayıt · ${kisi} kişi / aile</span></div><div><b>${altin}</b><span>Altın adedi (çeyrek, yarım, tam)</span></div><div class="para"><b>${sayi(nakit)}</b><span>Nakit (TL)</span></div><div><b>${tk("gelin")} / ${tk("damat")}</b><span>Gelin / damat tarafı kayıt</span></div>`
    + (dokum.length ? `<div style="grid-column:1/-1;background:#fff"><span>${dokum.join(" · ").replace(/<b>/g, '<b style="display:inline;font-family:inherit;font-size:.95rem">')}</span></div>` : "");
  seg($("filtre"), [["hepsi","Hepsi"], ...TARAFLAR.map(([k,v]) => [k, v.replace(" tarafı","")])], FILTRE, k => { FILTRE = k; ciz(); });
  seg($("siralama"), [["yeni","Son eklenen"],["isim","İsme göre"]], SIRA, k => { SIRA = k; ciz(); });
  const q = $("ara").value.trim().toLocaleLowerCase("tr");
  let g = L.filter(x => (FILTRE === "hepsi" || x.taraf === FILTRE) && (!q || (x.ad + " " + (x.not || "")).toLocaleLowerCase("tr").includes(q)));
  if (SIRA === "isim") g = g.slice().sort((a, b) => a.ad.localeCompare(b.ad, "tr"));
  $("liste").innerHTML = g.length ? g.map(x => `<div class="satir taki" data-id="${x.id}"><div><b>${esc(x.ad)}</b><span class="tk-m">${esc(miktarYazi(x))}</span><small>${esc(tarafAd(x.taraf))}${x.not ? " · " + esc(x.not) : ""}</small></div>
      <div class="tk-d"><button type="button" class="duz" data-a="duz" aria-label="${esc(x.ad)} kaydını düzenle">✎</button><button type="button" class="sil" data-a="sil" aria-label="${esc(x.ad)} kaydını sil">×</button></div></div>`).join("")
    : `<div class="bos">${L.length ? "Aramanıza uyan kayıt yok." : "Henüz kayıt yok. Takı töreninde ilk takıyı yukarıdan ekleyin."}</div>`;
}
function formSifirla(){ DUZ = ""; $("ad").value = ""; $("not").value = ""; $("miktar").value = tur(TUR)[2] === "adet" ? 1 : ""; formCiz(); }
$("ekleForm").addEventListener("submit", ev => {
  ev.preventDefault();
  const ad = $("ad").value.trim(); if (!ad) return;
  const b = tur(TUR)[2], m = b === "adet" ? Math.max(1, Math.min(999, Math.round(+$("miktar").value) || 1)) : Math.max(0, Math.round((+String($("miktar").value).replace(",", ".") || 0) * 100) / 100);
  if (b !== "adet" && !m) { bilgi("Lütfen tutarı yazın."); $("miktar").focus(); return; }
  const kayit = { ad: ad.slice(0, 60), taraf: TARAF, tur: TUR, miktar: m, doviz: b === "doviz" ? $("doviz").value : "", not: $("not").value.trim().slice(0, 80) };
  if (DUZ) { const x = L.find(y => y.id === DUZ); if (x) Object.assign(x, kayit); bilgi(ad + " kaydı güncellendi."); }
  else { L.unshift({ id: yid(), zaman: new Date().toISOString(), ...kayit }); bilgi(`${ad}: ${miktarYazi(kayit)} eklendi.`); }
  kaydet(); formSifirla(); $("ad").focus(); ciz();
});
$("vazgec").onclick = () => { formSifirla(); bilgi(""); };
$("liste").addEventListener("click", ev => {
  const b = ev.target.closest("button[data-a]"); if (!b) return;
  const id = b.closest(".satir").dataset.id, x = L.find(y => y.id === id); if (!x) return;
  if (b.dataset.a === "sil") { if (!confirm(x.ad + " (" + miktarYazi(x) + ") silinsin mi?")) return; L = L.filter(y => y.id !== id); if (DUZ === id) formSifirla(); kaydet(); ciz(); return; }
  DUZ = id; TARAF = x.taraf; TUR = x.tur; $("ad").value = x.ad; $("miktar").value = x.miktar; $("not").value = x.not || "";
  if (x.doviz) $("doviz").value = x.doviz;
  formCiz(); bilgi(x.ad + " kaydını düzenliyorsunuz."); $("ekleForm").scrollIntoView({ behavior: "smooth", block: "start" });
});
$("ara").addEventListener("input", ciz);
$("excel").onclick = () => {
  if (!L.length) return bilgi("Liste boş; önce kayıt ekleyin.");
  const h = s => `"${String(s ?? "").replace(/"/g,'""')}"`;
  const sira = L.slice().reverse().map((x, i) => { const b = tur(x.tur)[2];
    return [i + 1, x.ad, tarafAd(x.taraf), tur(x.tur)[1], String(x.miktar).replace(".", ","), b === "tl" ? "TL" : b === "doviz" ? x.doviz : "adet", x.not || "", x.zaman ? new Date(x.zaman).toLocaleString("tr-TR", { dateStyle: "short", timeStyle: "short" }) : ""]; });
  const csv = "﻿" + [["Sıra","Kim taktı","Taraf","Ne taktı","Adet / tutar","Birim","Not","Kayıt zamanı"], ...sira].map(r => r.map(h).join(";")).join("\r\n");
  const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([csv], { type: "text/csv;charset=utf-8" })); a.download = "taki-listesi.csv"; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 2000);
};
$("yazdir").onclick = () => window.print();
$("temizle").onclick = () => { if (L.length && confirm("Tüm takı listesi silinsin mi? Bu geri alınamaz. Önce Excel'e aktarmanızı öneririz.")) { L = []; kaydet(); formSifirla(); ciz(); bilgi("Liste temizlendi."); } };
(() => { const D = oku("lavie_davetli", []); if (Array.isArray(D)) $("isimler").innerHTML = [...new Set(D.map(x => x && x.ad).filter(Boolean))].map(n => `<option value="${esc(n)}">`).join(""); })();
formCiz(); ciz();
"""

# ---------------- Çeyiz listesi ----------------
CY_KATEGORILER = [
 ("mutfak", "Mutfak", ["Yemek takımı", "Kahvaltı takımı", "Çay takımı ve çay bardakları", "Türk kahvesi fincan takımı", "Su ve meşrubat bardakları", "Çatal, kaşık, bıçak takımı", "Tencere seti", "Düdüklü tencere", "Tava seti", "Çaydanlık", "Cezve", "Bıçak seti ve kesme tahtası", "Saklama kapları", "Fırın kapları ve kek kalıbı", "Servis tabakları ve kâseler", "Kepçe, spatula, süzgeç ve rende seti", "Mutfak havlusu ve önlük"]),
 ("aletler", "Küçük ev aletleri", ["Çay makinesi", "Türk kahvesi makinesi", "Su ısıtıcısı (kettle)", "Tost makinesi", "Blender seti", "Mikser", "Ütü", "Elektrikli süpürge", "Saç kurutma makinesi"]),
 ("beyaz", "Beyaz eşya ve elektronik", ["Buzdolabı", "Çamaşır makinesi", "Bulaşık makinesi", "Fırın ve ocak", "Davlumbaz ya da aspiratör", "Televizyon"]),
 ("yatak", "Yatak odası", ["Nevresim takımı", "Yedek nevresim takımı", "Yatak örtüsü / pike", "Battaniye", "Yorgan", "Yastıklar", "Alez (yatak koruyucu)"]),
 ("banyo", "Banyo", ["Bornoz takımı", "Havlu seti", "Banyo paspası", "Banyo aksesuar seti", "Kirli sepeti"]),
 ("salon", "Salon ve ev tekstili", ["Perdeler", "Halı", "Kırlentler", "Koltuk örtüsü / şal", "Masa örtüsü ve runner", "Vazo ve dekoratif objeler"]),
 ("bohca", "Gelin ve damat bohçası", ["Gecelik ve sabahlık takımı", "Pijama takımları", "Ev terlikleri", "Damat için pijama takımı", "Damat için tıraş seti", "Bohça havluları"]),
 ("temizlik", "Temizlik ve düzen", ["Kova ve mop seti", "Çamaşır kurutmalığı", "Ütü masası", "Elbise askıları", "Toz bezleri ve temizlik fırçaları"]),
 ("diger", "Diğer", []),
]
CY_SSS = [("Çeyiz listesi nasıl hazırlanır?", "En kolay yol, evi oda oda düşünmektir: mutfak, yatak odası, banyo, salon, küçük ev aletleri ve beyaz eşya. Bu araç sizin için hazır bir başlangıç listesi açar; ihtiyacınız olmayanları silin, eksik olanları ekleyin, aldıklarınızın yanındaki kutuyu işaretleyin. Böylece neyin alındığını, neyin kaldığını her an görürsünüz."),
          ("Çeyiz listem nereye kaydediliyor?", "Listeniz yalnızca kendi telefonunuzda ya da bilgisayarınızda, bu tarayıcıda saklanır. Bize ya da başka bir sunucuya hiçbir bilgi gönderilmez. Tarayıcı verilerini temizlerseniz liste silinebileceği için ara ara 'Excel'e aktar' ile yedek almanızı öneririz."),
          ("Çeyizi kim alır, gelin tarafı mı damat tarafı mı?", "Bu konuda herkes için geçerli tek bir kural yok; yöreye ve ailelere göre değişir. Bazı ailelerde mutfak ve ev tekstili gelin tarafından, beyaz eşya ve mobilya damat tarafından alınır, bazılarında masraflar ortak karşılanır. En sağlıklısı bunu baştan iki aileyle konuşmaktır. Araçta her eşya için 'Kim alıyor?' seçeneğini işaretleyerek paylaşımı netleştirebilirsiniz."),
          ("Çeyiz alışverişine ne zaman başlanmalı?", "Kesin bir süre yok; tarihiniz ve bütçeniz belirler. Tekstil ve mutfak eşyaları gibi bozulmayan ürünleri kampanyaları takip ederek zamana yayarak almak bütçeyi rahatlatır. Beyaz eşya ve elektronik gibi garantili ürünleri ise eve taşınma tarihine yakın almak ve teslimatı o tarihe göre planlamak daha pratiktir."),
          ("Listeyi eşimle ya da ailemle nasıl paylaşırım?", "'Alınacakları WhatsApp'ta gönder' düğmesi, henüz alınmamış eşyaları oda oda sıralanmış bir mesaj olarak WhatsApp'a aktarır. Tüm listeyi paylaşmak için 'Excel'e aktar' ile dosyayı indirip gönderebilirsiniz. Liste her cihazda ayrı tutulduğu için bir kişinin listeyi güncel tutması karışıklığı önler."),
          ("Hazır listede olmayan bir eşyayı ekleyebilir miyim?", "Evet. Üstteki formdan odayı seçip eşyanın adını yazmanız yeterli; isterseniz kimin alacağını ve 'marka, renk, adet' gibi bir not da ekleyebilirsiniz. Hazır listedeki her eşyayı düzenleyebilir ya da silebilirsiniz.")]
CY_GOVDE = """
<div class="arac">
  <form id="ekleForm" class="izgara" autocomplete="off">
    <div class="iki tek">
      <label class="alan"><span>Oda / kategori</span><select id="kat"></select></label>
      <label class="alan"><span>Eşya</span><input id="ad" placeholder="Örn. Waffle makinesi" maxlength="60" required></label>
    </div>
    <div class="alan"><span>Kim alıyor?</span><div class="seg" id="kimSec"></div></div>
    <label class="alan"><span>Not (isteğe bağlı)</span><input id="not" maxlength="80" placeholder="Örn. 6 kişilik, beyaz, kampanyayı bekle"></label>
    <div class="dugmeler" style="margin-top:4px">
      <button class="btn pri kucuk" type="submit" id="kaydetBtn">+ Listeye ekle</button>
      <button class="btn sec" type="button" id="vazgec" hidden>Vazgeç</button>
    </div>
  </form>
  <p class="not" id="bilgi" aria-live="polite"></p>
  <div class="ozet" id="ozet"></div>
  <div class="ara"><input id="ara" type="search" placeholder="Eşyada ara"><div class="seg" id="filtre"></div></div>
  <div id="kategoriler"></div>
  <div class="dugmeler">
    <button class="btn pri kucuk" type="button" id="wa">Alınacakları WhatsApp'ta gönder</button>
    <button class="btn sec" type="button" id="kopyala">Alınacakları kopyala</button>
    <button class="btn sec" type="button" id="excel">Excel'e aktar</button>
    <button class="btn sec" type="button" id="yazdir">Yazdır</button>
    <button class="btn sec" type="button" id="sifirla" style="color:#a14d4d">Listeyi sıfırla</button>
  </div>
  <p class="not">Çeyiz listeniz yalnızca bu cihazda, bu tarayıcıda saklanır; hiçbir bilgi bize gönderilmez. Hazır liste bir başlangıç önerisidir, kendi evinize göre silip ekleyin.</p>
</div>
<div class="cta-kutu"><b>Çeyiz tamam, sıra davetiyede</b><p>Ev hazırlanırken davetiyeyi de dert etmeyin: LaVie dijital davetiyesi dakikalar içinde hazır olur; zarfı açılan, müzikli, konumlu ve katılım formlu. Tek link, WhatsApp'tan herkese.</p><a class="btn pri" href="/?tur=Düğün#olustur">Düğün davetiyemi oluştur</a></div>
<section class="makale">
<h2>Çeyiz listesi neden tutulur?</h2>
<p>Çeyiz hazırlığı aylara yayılan, iki ailenin de katkı verdiği bir alışveriştir. Liste tutulmadığında aynı eşya iki kez alınabilir, bir oda unutulabilir ya da kimin neyi üstlendiği karışabilir. Oda oda ayrılmış bir liste, neyin alındığını ve neyin kaldığını tek bakışta gösterir; mağazaya giderken de elinizin altındadır.</p>
<h2>Çeyiz listesi hazırlarken 5 ipucu</h2>
<ol>
<li><b>Önce evinizi tanıyın.</b> Mutfağın dolap sayısı, banyonun büyüklüğü ya da evde ankastre ürünler olup olmadığı listeyi baştan değiştirir. Hazır listeden ihtiyacınız olmayanları silin.</li>
<li><b>Kimin neyi alacağını baştan konuşun.</b> Her eşya için "Kim alıyor?" seçeneğini işaretlemek iki aile arasındaki paylaşımı netleştirir.</li>
<li><b>Ölçüleri not edin.</b> Perde, halı, nevresim ve beyaz eşya için ölçüyü not alanına yazın; mağazada tahmin yürütmezsiniz.</li>
<li><b>Bütçeyi listeyle birlikte düşünün.</b> Çeyiz için ayırdığınız payı <a href="/dugun-butcesi-hesaplama">düğün bütçesi hesaplama</a> aracında diğer kalemlerle birlikte planlayın.</li>
<li><b>Ara ara yedek alın.</b> "Excel'e aktar" ile listenin bir kopyasını kendinize gönderin; telefon değişse de listeniz kaybolmaz.</li>
</ol>
<p>Düğün öncesi yapılacakların tamamı için <a href="/dugun-hazirlik-listesi">düğün hazırlık listesi</a> rehberimize, nişan aşamasındaysanız <a href="/nisan-hazirliklari">nişan hazırlıkları</a> yazımıza, misafirlerinizi toplamak için <a href="/davetli-listesi">davetli listesi</a> aracımıza göz atın.</p>
<h2>Sıkça sorulanlar</h2>
""" + sss_html(CY_SSS) + "</section>"
CY_JS = "const KATEGORILER = " + json.dumps([{"k":k,"ad":a,"l":l} for k,a,l in CY_KATEGORILER], ensure_ascii=False) + ";\n" + r"""
const KIM = [["","Belirsiz"],["gelin","Gelin tarafı"],["damat","Damat tarafı"],["ortak","Ortak"],["hediye","Hediye"]];
const yid = () => Date.now().toString(36) + Math.random().toString(36).slice(2,7);
const katAd = k => (KATEGORILER.find(c => c.k === k) || KATEGORILER[KATEGORILER.length - 1]).ad;
const kimAd = k => (KIM.find(x => x[0] === k) || KIM[0])[1];
const varsayilan = () => KATEGORILER.flatMap(c => c.l.map(ad => ({ id: yid(), k: c.k, ad, ok: false, kim: "", not: "" })));
let L = oku("lavie_ceyiz", null); if (!Array.isArray(L)) L = varsayilan();
let KAPALI = new Set(oku("lavie_ceyiz_kapali", []));
let KIMS = "", FILTRE = "hepsi", DUZ = "";
const kaydet = () => yaz("lavie_ceyiz", L);
const bilgi = t => { $("bilgi").textContent = t || ""; };
function seg(el, ogeler, secili, fn){ el.innerHTML = ogeler.map(([k,v]) => `<button type="button" data-k="${k}" aria-pressed="${k===secili}">${v}</button>`).join(""); el.querySelectorAll("button").forEach(b => b.onclick = () => fn(b.dataset.k)); }
$("kat").innerHTML = KATEGORILER.map(c => `<option value="${c.k}">${esc(c.ad)}</option>`).join("");
function formCiz(){
  seg($("kimSec"), KIM, KIMS, k => { KIMS = k; formCiz(); });
  $("kaydetBtn").textContent = DUZ ? "Değişikliği kaydet" : "+ Listeye ekle";
  $("vazgec").hidden = !DUZ;
}
function ciz(){
  const top = L.length, ok = L.filter(x => x.ok).length, yuzde = top ? Math.round(ok / top * 100) : 0;
  const kimSay = KIM.slice(1).map(([k, v]) => [v, L.filter(x => x.kim === k).length]).filter(x => x[1]);
  $("ozet").innerHTML = `<div><b>${top}</b><span>Listedeki eşya</span></div><div><b>${ok}</b><span>Alındı</span></div><div><b>${top - ok}</b><span>Alınacak</span></div><div><b>%${yuzde}</b><span>Tamamlandı</span></div>`
    + (kimSay.length ? `<div style="grid-column:1/-1;background:#fff"><span>${kimSay.map(([v, n]) => esc(v) + ": " + n).join(" · ")}</span></div>` : "");
  seg($("filtre"), [["hepsi","Hepsi"],["kalan","Alınacaklar"],["alinan","Alınanlar"]], FILTRE, k => { FILTRE = k; ciz(); });
  const q = $("ara").value.trim().toLocaleLowerCase("tr");
  const uy = x => (FILTRE === "hepsi" || (FILTRE === "kalan" ? !x.ok : x.ok)) && (!q || (x.ad + " " + (x.not || "")).toLocaleLowerCase("tr").includes(q));
  const html = KATEGORILER.map(c => {
    const hep = L.filter(x => x.k === c.k); if (!hep.length) return "";
    const g = hep.filter(uy); if (!g.length && (q || FILTRE !== "hepsi")) return "";
    const a = hep.filter(x => x.ok).length, kapali = KAPALI.has(c.k) && !q;
    return `<section class="cy-kat" data-k="${c.k}"><button type="button" class="cy-bas" aria-expanded="${!kapali}"><span><b>${esc(c.ad)}</b><small>${a} / ${hep.length} alındı</small></span><i aria-hidden="true">${kapali ? "▸" : "▾"}</i></button>
      <div class="cubuk"><i style="width:${Math.round(a / hep.length * 100)}%"></i></div>
      <div class="satirlar"${kapali ? " hidden" : ""}>${g.length ? g.map(x => `<div class="satir cy${x.ok ? " gecti" : ""}" data-id="${x.id}"><label class="cy-l"><input type="checkbox"${x.ok ? " checked" : ""} aria-label="${esc(x.ad)} alındı"><span><b>${esc(x.ad)}</b>${x.kim || x.not ? `<small>${[x.kim ? kimAd(x.kim) : "", x.not || ""].filter(Boolean).map(esc).join(" · ")}</small>` : ""}</span></label>
        <div class="tk-d"><button type="button" class="duz" data-a="duz" aria-label="${esc(x.ad)} düzenle">✎</button><button type="button" class="sil" data-a="sil" aria-label="${esc(x.ad)} sil">×</button></div></div>`).join("") : `<div class="bos">Bu odada aramanıza uyan eşya yok.</div>`}</div></section>`;
  }).join("");
  $("kategoriler").innerHTML = html || `<div class="satirlar"><div class="bos">${L.length ? "Aramanıza uyan eşya yok." : "Liste boş. Yukarıdan eşya ekleyin ya da 'Listeyi sıfırla' ile hazır listeyi geri getirin."}</div></div>`;
}
function formSifirla(){ DUZ = ""; $("ad").value = ""; $("not").value = ""; KIMS = ""; formCiz(); }
$("ekleForm").addEventListener("submit", ev => {
  ev.preventDefault();
  const ad = $("ad").value.trim(); if (!ad) return;
  const kayit = { k: $("kat").value, ad: ad.slice(0, 60), kim: KIMS, not: $("not").value.trim().slice(0, 80) };
  if (DUZ) { const x = L.find(y => y.id === DUZ); if (x) Object.assign(x, kayit); bilgi(ad + " güncellendi."); }
  else { L.push({ id: yid(), ok: false, ...kayit }); KAPALI.delete(kayit.k); yaz("lavie_ceyiz_kapali", [...KAPALI]); bilgi(`${ad}, ${katAd(kayit.k)} listesine eklendi.`); }
  kaydet(); formSifirla(); $("ad").focus(); ciz();
});
$("vazgec").onclick = () => { formSifirla(); bilgi(""); };
$("kategoriler").addEventListener("change", ev => {
  if (ev.target.type !== "checkbox") return;
  const x = L.find(y => y.id === ev.target.closest(".satir").dataset.id); if (!x) return;
  x.ok = ev.target.checked; kaydet(); ciz();
});
$("kategoriler").addEventListener("click", ev => {
  const bas = ev.target.closest(".cy-bas");
  if (bas) { const k = bas.closest(".cy-kat").dataset.k; KAPALI.has(k) ? KAPALI.delete(k) : KAPALI.add(k); yaz("lavie_ceyiz_kapali", [...KAPALI]); ciz(); return; }
  const b = ev.target.closest("button[data-a]"); if (!b) return;
  const id = b.closest(".satir").dataset.id, x = L.find(y => y.id === id); if (!x) return;
  if (b.dataset.a === "sil") { if (!confirm(x.ad + " listeden silinsin mi?")) return; L = L.filter(y => y.id !== id); if (DUZ === id) formSifirla(); kaydet(); ciz(); return; }
  DUZ = id; KIMS = x.kim || ""; $("kat").value = x.k; $("ad").value = x.ad; $("not").value = x.not || "";
  formCiz(); bilgi(x.ad + " eşyasını düzenliyorsunuz."); $("ekleForm").scrollIntoView({ behavior: "smooth", block: "start" });
});
$("ara").addEventListener("input", ciz);
function kalanMetin(sinir){
  const kalan = L.filter(x => !x.ok); if (!kalan.length) return "";
  let t = "Çeyiz listemizde alınacaklar:\n", n = 0;
  for (const c of KATEGORILER) {
    const l = kalan.filter(x => x.k === c.k); if (!l.length) continue;
    const blok = "\n*" + c.ad + "*\n" + l.map(x => "- " + x.ad + (x.not ? " (" + x.not + ")" : "")).join("\n") + "\n";
    if (sinir && t.length + blok.length > sinir) { t += "\n…ve " + (kalan.length - n) + " eşya daha"; break; }
    t += blok; n += l.length;
  }
  return t.trim() + "\n\nlaviedavetiye.com/ceyiz-listesi";
}
$("wa").onclick = () => { const t = kalanMetin(1800); if (!t) return bilgi("Alınacak eşya kalmadı, tebrikler!"); window.open("https://wa.me/?text=" + encodeURIComponent(t), "_blank", "noopener"); };
$("kopyala").onclick = async () => {
  const t = kalanMetin(0); if (!t) return bilgi("Alınacak eşya kalmadı, tebrikler!");
  try { await navigator.clipboard.writeText(t); bilgi("Alınacaklar listesi kopyalandı."); }
  catch { const a = document.createElement("textarea"); a.value = t; document.body.appendChild(a); a.select(); try { document.execCommand("copy"); bilgi("Alınacaklar listesi kopyalandı."); } catch { bilgi("Kopyalanamadı."); } a.remove(); }
};
$("excel").onclick = () => {
  if (!L.length) return bilgi("Liste boş; önce eşya ekleyin.");
  const h = s => `"${String(s ?? "").replace(/"/g,'""')}"`;
  const satir = KATEGORILER.flatMap(c => L.filter(x => x.k === c.k).map(x => [c.ad, x.ad, x.kim ? kimAd(x.kim) : "", x.ok ? "Alındı" : "Alınacak", x.not || ""]));
  const csv = "﻿" + [["Oda / kategori","Eşya","Kim alıyor","Durum","Not"], ...satir].map(r => r.map(h).join(";")).join("\r\n");
  const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([csv], { type: "text/csv;charset=utf-8" })); a.download = "ceyiz-listesi.csv"; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 2000);
};
$("yazdir").onclick = () => window.print();
$("sifirla").onclick = () => { if (confirm("Liste hazır başlangıç listesine döndürülsün mü? Eklediğiniz eşyalar ve işaretleriniz silinir. Önce Excel'e aktarmanızı öneririz.")) { L = varsayilan(); KAPALI = new Set(); yaz("lavie_ceyiz_kapali", []); kaydet(); formSifirla(); ciz(); bilgi("Liste sıfırlandı."); } };
formCiz(); ciz();
"""

# ---------------- Düğün programı (akış) oluşturucu ----------------
DP_AKISLAR = {
 "Düğün": ("19:00", [("Misafirlerin karşılanması", 30, 1), ("Gelin ve damadın girişi", 10, 1), ("İlk dans", 10, 1), ("Nikâh töreni", 20, 1), ("Tebrik ve aile fotoğrafları", 20, 0),
                    ("Akşam yemeği", 60, 1), ("Pasta kesimi", 15, 1), ("Takı töreni", 45, 1), ("Eğlence", 75, 1), ("Uğurlama", 15, 0)]),
 "Nişan": ("18:00", [("Misafirlerin karşılanması", 30, 1), ("Çiftin girişi", 10, 1), ("Ailelerin tanışması ve ikram", 30, 0), ("Yüzük takma ve kurdele kesimi", 15, 1),
                    ("Nişan pastası", 15, 1), ("Takı töreni", 30, 1), ("Yemek", 45, 1), ("Eğlence", 60, 1), ("Uğurlama", 15, 0)]),
 "Kına": ("19:30", [("Misafirlerin karşılanması", 30, 1), ("Gelinin girişi", 10, 1), ("Eğlence ve halaylar", 60, 1), ("Kına yakma", 30, 1),
                   ("Takı töreni", 30, 1), ("İkram", 30, 1), ("Eğlence", 60, 1), ("Uğurlama", 15, 0)]),
 "Söz": ("15:00", [("Misafirlerin karşılanması", 20, 1), ("Tanışma ve sohbet", 30, 0), ("Söz yüzüğü takma ve kurdele kesimi", 15, 1), ("Dua", 10, 0),
                  ("Çikolata ve şerbet ikramı", 20, 1), ("Aile fotoğrafları", 20, 1), ("Uğurlama", 15, 0)]),
}
DP_SSS = [("Düğün programı nasıl hazırlanır?", "Önce salonla başlangıç ve bitiş saatini netleştirin. Ardından karşılama, giriş, ilk dans, nikâh, yemek, pasta, takı ve eğlence gibi bölümleri sıraya koyun ve her birine bir süre verin. Bu araç sizin için hazır bir akışla başlar; adımların adını, sırasını ve süresini değiştirdikçe saatler kendiliğinden yeniden hesaplanır."),
          ("Araçtaki süreler kesin mi?", "Hayır, araçtaki süreler yalnızca başlangıç için konmuş örnek değerlerdir. Takı töreninin ne kadar süreceği misafir sayınıza, yemeğin süresi menüye ve servis düzenine göre değişir. Kesin süreleri salonunuz, DJ'iniz ve fotoğrafçınızla konuşup kendi akışınıza göre düzenleyin."),
          ("Davetiyede programın tamamı yazmalı mı?", "Gerekmez. Misafirleri ilgilendiren ana saatleri (karşılama, nikâh, yemek, eğlence gibi) yazmak yeterlidir. Gelin hazırlığı, aile fotoğrafları ya da uğurlama gibi iç adımları yalnızca ekip için tutabilirsiniz. Araçta her adımın yanındaki 'Davetiyede' kutusuyla bunu seçersiniz."),
          ("Programı dijital davetiyeme nasıl eklerim?", "'Programı kopyala ve davetiyeye geç' düğmesine dokunun. Program 'saat ve adım' satırları hâlinde kopyalanır; davetiye formundaki 'Program' alanına yapıştırmanız yeterlidir. Dijital davetiyenizde misafirler akışı saatleriyle birlikte görür; saatler değişirse panelinizden güncelleyebilirsiniz."),
          ("Takı töreni ne zaman yapılır?", "Düğünlerde takı töreni genellikle yemekten ve pasta kesiminden sonra, eğlence bölümünden önce ya da araya yerleştirilir; böylece misafirler yemekten kalkmadan sıra beklemez. Nişanda çoğunlukla yüzük takıldıktan sonra yapılır. Bu sıra bir gelenek değil tercih meselesidir, ailelerinizle birlikte karar verin."),
          ("Girdiğim program kaydediliyor mu?", "Programınız yalnızca bu cihazda, tarayıcınızda saklanır; bize hiçbir bilgi gönderilmez. Başka bir cihaza taşımak için metni kopyalayıp kendinize gönderebilir ya da yazdırabilirsiniz.")]
DP_GOVDE = """
<div class="arac">
  <div class="izgara">
    <div class="alan"><span>Davet türü</span><div class="seg" id="turSec"></div></div>
    <div class="iki">
      <label class="alan"><span>Başlangıç saati</span><input id="bas" type="time"></label>
      <div class="alan"><span>Hazır akış</span><button class="btn sec kucuk" type="button" id="sifirla" style="min-height:46px">Örnek akışı yükle</button></div>
    </div>
  </div>
  <div class="ozet" id="ozet" aria-live="polite"></div>
  <div class="akis" id="akis"></div>
  <form class="ara" id="ekleForm" autocomplete="off">
    <input id="yeniAd" placeholder="Yeni adım (ör. Gelin arabası, Havai fişek)" maxlength="60" aria-label="Yeni adım">
    <input id="yeniSure" type="number" min="0" max="600" step="5" value="15" aria-label="Süre (dakika)" style="flex:0 0 84px">
    <button class="btn pri kucuk" type="submit">Ekle</button>
  </form>
  <p class="not">Saatler, başlangıç saatine adımların süreleri eklenerek kendiliğinden hesaplanır. Okları kullanarak sırayı değiştirin. Süreler örnektir; salonunuz ve ekibinizle konuşup düzenleyin.</p>
  <div class="mesajlar" style="grid-template-columns:1fr">
    <div class="mesaj"><small>Davetiyede görünecek program</small><p id="cikti"></p>
      <div class="etiket-d"><button type="button" id="kopyala">Kopyala</button><a id="wa" target="_blank" rel="noopener">WhatsApp'ta paylaş</a><button type="button" id="yazdir">Ekip için yazdır</button></div></div>
  </div>
  <p class="not" id="bilgi" aria-live="polite"></p>
</div>
<div id="baski"></div>
<div class="cta-kutu"><b>Programınız davetiyenizde dursun</b><p>Dijital davetiyenizde misafirleriniz akışı saatleriyle görür, konuma tek dokunuşla gider, katılımını bildirir. Kopyaladığınız programı davetiye formundaki 'Program' alanına yapıştırmanız yeterli; saatler değişirse panelinizden güncellersiniz.</p><a class="btn pri" id="ctaLink" href="/?tur=Düğün#olustur">Programı kopyala ve davetiyeye geç</a></div>
<section class="makale">
<h2>Düğün programı hazırlarken dikkat edilecekler</h2>
<ol>
<li><b>Salonun saatlerini öğrenin.</b> Başlangıç ve kapanış saati, yemek servisinin ne zaman başlayacağı ve müziğin ne zamana kadar sürebileceği salona göre değişir.</li>
<li><b>Misafiri bekletmeyin.</b> Karşılama ile ilk büyük an (giriş ya da nikâh) arasında uzun boşluk bırakmamak, salonun havasını canlı tutar.</li>
<li><b>Takı töreni için gerçekçi süre ayırın.</b> Süre büyük ölçüde misafir sayınıza bağlıdır; kalabalık düğünlerde takıyı masalara gelerek ya da IBAN ile almayı düşünenler için <a href="/dugunde-taki-yerine-iban">düğünde takı yerine IBAN</a> yazımıza göz atın. Takıları kayda geçirmek için <a href="/taki-listesi">takı listesi</a> aracımızı kullanabilirsiniz.</li>
<li><b>Ekibe tam akışı verin.</b> DJ'e, fotoğrafçıya ve salon yetkilisine notlu tam programı yazdırıp verin; misafire ise yalnızca ana saatleri gösterin.</li>
<li><b>Programı davetiyeye ekleyin.</b> Saatleri bilen misafir zamanında gelir. Programı ne zaman paylaşacağınızı <a href="/davetiye-ne-zaman-gonderilir">davetiye ne zaman gönderilir</a> rehberimizde anlattık.</li>
</ol>
<p>Hazırlığın geri kalanı için <a href="/dugun-hazirlik-listesi">düğün hazırlık listesi</a>, <a href="/masa-plani">düğün masa planı</a> ve <a href="/dugun-geri-sayim">düğün geri sayım</a> sayfalarımıza bakabilirsiniz. Kına gecesi için ayrıntılı öneriler <a href="/kina-gecesi-nasil-yapilir">kına gecesi nasıl yapılır</a> yazımızda.</p>
<h2>Sıkça sorulanlar</h2>
""" + sss_html(DP_SSS) + "</section>"
DP_JS = "const AKISLAR = " + json.dumps({k: {"bas": b, "l": [{"ad": a, "dk": d, "g": g, "not": ""} for a, d, g in l]} for k, (b, l) in DP_AKISLAR.items()}, ensure_ascii=False) + ";\n" + r"""
const SAAT_RE = /^\d{2}:\d{2}$/;
const kopya = o => JSON.parse(JSON.stringify(o));
let D = oku("lavie_dugunprogrami", {});
let tur = "Düğün";
{ const q = new URLSearchParams(location.search); if (AKISLAR[q.get("tur")]) tur = q.get("tur"); else if (AKISLAR[D._tur]) tur = D._tur; }
function aktif(){ if (!D[tur] || !Array.isArray(D[tur].l)) D[tur] = kopya(AKISLAR[tur]); return D[tur]; }
const kaydet = () => { D._tur = tur; yaz("lavie_dugunprogrami", D); };
const dk2 = m => { m = ((m % 1440) + 1440) % 1440; return String(Math.floor(m / 60)).padStart(2, "0") + ":" + String(m % 60).padStart(2, "0"); };
const saatDk = s => { const [h, m] = s.split(":").map(Number); return h * 60 + m; };
const sureYaz = m => { const h = Math.floor(m / 60), d = m % 60; return [h ? h + " sa" : "", d || !h ? d + " dk" : ""].filter(Boolean).join(" "); };
function hesapla(){ const A = aktif(); let t = saatDk(SAAT_RE.test(A.bas) ? A.bas : "19:00"); return A.l.map(x => { const s = t; t += Math.max(0, +x.dk || 0); return s; }).concat([t]); }
function seg(el, ogeler, secili, fn){ el.innerHTML = ogeler.map(([k,v]) => `<button type="button" data-k="${k}" aria-pressed="${k===secili}">${v}</button>`).join(""); el.querySelectorAll("button").forEach(b => b.onclick = () => fn(b.dataset.k)); }
function metin(){ const A = aktif(), S = hesapla(); return A.l.map((x, i) => x.g && x.ad.trim() ? dk2(S[i]) + " " + x.ad.trim() : null).filter(Boolean).join("\n"); }
function bilgi(m){ $("bilgi").textContent = m; clearTimeout(bilgi.t); bilgi.t = setTimeout(() => $("bilgi").textContent = "", 3000); }
async function panoya(m){
  try { await navigator.clipboard.writeText(m); return true; }
  catch { const t = document.createElement("textarea"); t.value = m; document.body.appendChild(t); t.select(); let ok = false; try { ok = document.execCommand("copy"); } catch {} t.remove(); return ok; }
}
function ozetCiz(){
  const A = aktif(), S = hesapla(), top = S[S.length - 1] - S[0];
  $("ozet").innerHTML = `<div><b>${dk2(S[0])}</b><span>Başlangıç</span></div><div><b>${dk2(S[S.length - 1])}</b><span>Bitiş${S[S.length - 1] >= 1440 ? " (ertesi gün)" : ""}</span></div><div><b style="font-size:1.45rem">${sureYaz(top)}</b><span>Toplam süre</span></div><div><b>${A.l.length}</b><span>Adım</span></div>`;
  const m = metin(); $("cikti").textContent = m || "Davetiyede gösterilecek adım seçilmedi.";
  $("wa").href = "https://wa.me/?text=" + encodeURIComponent(tur + " programımız\n\n" + m);
  const ad = $("akis").querySelectorAll(".ak-saat"); ad.forEach((el, i) => el.textContent = dk2(S[i]));
}
function ciz(){
  kaydet();
  seg($("turSec"), Object.keys(AKISLAR).map(k => [k, k]), tur, k => { tur = k; $("bas").value = aktif().bas; ciz(); });
  const A = aktif();
  $("akis").innerHTML = A.l.length ? A.l.map((x, i) => `<div class="ak-s">
    <b class="ak-saat"></b>
    <input class="ak-ad" data-i="${i}" data-k="ad" value="${esc(x.ad)}" maxlength="60" aria-label="Adım adı">
    <div class="ak-alt">
      <label class="ak-sure"><input type="number" min="0" max="600" step="5" data-i="${i}" data-k="dk" value="${+x.dk || 0}" aria-label="Süre (dakika)"><span>dk</span></label>
      <label class="ak-g"><input type="checkbox" data-i="${i}" data-k="g" ${x.g ? "checked" : ""}><span>Davetiyede</span></label>
    </div>
    <span class="tk-d ak-d"><button type="button" class="duz" data-y="-1" data-i="${i}" aria-label="Yukarı taşı" ${i ? "" : "disabled"}>↑</button><button type="button" class="duz" data-y="1" data-i="${i}" aria-label="Aşağı taşı" ${i < A.l.length - 1 ? "" : "disabled"}>↓</button><button type="button" class="sil" data-sil="${i}" aria-label="Sil">×</button></span>
    <input class="ak-not" data-i="${i}" data-k="not" value="${esc(x.not || "")}" maxlength="120" placeholder="Not: DJ, fotoğrafçı, salon için (isteğe bağlı)" aria-label="Not">
  </div>`).join("") : `<div class="bos" style="border:1px solid var(--line);border-radius:14px">Henüz adım yok. Aşağıdan ekleyin ya da örnek akışı yükleyin.</div>`;
  $("akis").querySelectorAll("input[data-k]").forEach(el => el.addEventListener(el.type === "checkbox" ? "change" : "input", () => {
    const x = A.l[+el.dataset.i], k = el.dataset.k;
    x[k] = k === "g" ? el.checked : k === "dk" ? Math.min(600, Math.max(0, parseInt(el.value, 10) || 0)) : el.value;
    kaydet(); ozetCiz(); }));
  $("akis").querySelectorAll("button[data-y]").forEach(b => b.onclick = () => { const i = +b.dataset.i, j = i + +b.dataset.y; if (j < 0 || j >= A.l.length) return; [A.l[i], A.l[j]] = [A.l[j], A.l[i]]; ciz(); });
  $("akis").querySelectorAll("button[data-sil]").forEach(b => b.onclick = () => { A.l.splice(+b.dataset.sil, 1); ciz(); });
  const p = new URLSearchParams({ tur }); $("ctaLink").href = "/?" + p.toString() + "#olustur";
  ozetCiz();
}
$("bas").value = aktif().bas;
$("bas").addEventListener("input", () => { if (SAAT_RE.test($("bas").value)) { aktif().bas = $("bas").value; kaydet(); ozetCiz(); } });
$("ekleForm").onsubmit = ev => { ev.preventDefault(); const ad = $("yeniAd").value.trim(); if (!ad) { $("yeniAd").focus(); return; }
  aktif().l.push({ ad, dk: Math.min(600, Math.max(0, parseInt($("yeniSure").value, 10) || 0)), g: true, not: "" }); $("yeniAd").value = ""; ciz(); bilgi("Adım eklendi; sırasını oklarla değiştirebilirsiniz."); };
$("sifirla").onclick = () => { if (confirm(tur + " için örnek akış yüklensin mi? Bu türdeki değişiklikleriniz silinir.")) { D[tur] = kopya(AKISLAR[tur]); $("bas").value = D[tur].bas; ciz(); bilgi("Örnek akış yüklendi."); } };
$("kopyala").onclick = async () => { const ok = await panoya(metin()); bilgi(ok ? "Program kopyalandı." : "Kopyalanamadı; metni seçip kopyalayabilirsiniz."); };
$("ctaLink").addEventListener("click", async ev => { ev.preventDefault(); const href = $("ctaLink").href; const ok = await panoya(metin()); bilgi(ok ? "Program kopyalandı; davetiye formundaki 'Program' alanına yapıştırın." : ""); setTimeout(() => location.href = href, ok ? 900 : 0); });
$("yazdir").onclick = () => {
  const A = aktif(), S = hesapla();
  $("baski").innerHTML = `<div class="pr-sayfa"><h2>${esc(tur)} programı</h2><p>${dk2(S[0])} – ${dk2(S[S.length - 1])} · ${sureYaz(S[S.length - 1] - S[0])}</p><table><thead><tr><th>Saat</th><th>Adım</th><th>Süre</th><th>Not</th></tr></thead><tbody>${A.l.map((x, i) => `<tr><td>${dk2(S[i])}</td><td>${esc(x.ad)}${x.g ? "" : " <small>(iç akış)</small>"}</td><td>${+x.dk || 0} dk</td><td>${esc(x.not || "")}</td></tr>`).join("")}</tbody></table></div>`;
  document.body.classList.add("baski-var"); window.print(); setTimeout(() => document.body.classList.remove("baski-var"), 500);
};
window.addEventListener("afterprint", () => document.body.classList.remove("baski-var"));
ciz();
"""

ARACLAR = [
 dict(slug="davetli-listesi", ad="Davetli listesi", title="Ücretsiz Düğün Davetli Listesi Hazırlama Aracı (Excel'e Aktar) | LaVie",
      desc="Düğün, nişan ve kına davetli listenizi ücretsiz hazırlayın: gelin ve damat tarafı, gruplar, kişi sayısı, toplamlar ve Excel'e aktarma. Üyelik gerekmez.",
      h1=("Davetli", "listesi"), giris="Misafirlerinizi ekleyin; gelin ve damat tarafına, gruplara göre toplam kişi sayınızı anında görün. Listenizi Excel'e aktarın ya da yazdırın. Ücretsiz, üyelik gerekmez.",
      govde=DL_GOVDE, js=DL_JS, sss=DL_SSS),
 dict(slug="dugun-butcesi-hesaplama", ad="Düğün bütçesi hesaplama", title="Düğün Bütçesi Hesaplama Aracı: Kalem Kalem Plan, Kişi Başı Maliyet | LaVie",
      desc="Ücretsiz düğün bütçesi hesaplayıcı: toplam bütçenizi salon, kıyafet, fotoğraf, takı gibi kalemlere dağıtın, kişi başı maliyeti ve kâğıt-dijital davetiye farkını görün.",
      h1=("Düğün bütçesi", "hesaplama"), giris="Toplam bütçenizi ve davetli sayınızı girin; kalem kalem planlayın, kişi başı maliyetinizi ve kalan bütçenizi anında görün. Ücretsiz, üyelik gerekmez.",
      govde=BT_GOVDE, js=BT_JS, sss=BT_SSS),
 dict(slug="davetiye-sozu-olusturucu", ad="Davetiye sözü oluşturucu", title="Davetiye Sözü Oluşturucu: İsimlerinize Özel Düğün, Nişan, Kına Sözleri | LaVie",
      desc="Ücretsiz davetiye sözü oluşturucu: davet türünü ve tarzı seçin, isimleri yazın; size özel düğün, nişan, kına ve söz davetiyesi sözleri anında hazır.",
      h1=("Davetiye sözü", "oluşturucu"), giris="Davet türünü ve tarzını seçin, isimleri yazın; size özel davetiye sözleri anında hazırlansın. Beğendiğinizi kopyalayın ya da doğrudan davetiyenize aktarın.",
      govde=SZ_GOVDE, js=SZ_JS, sss=SZ_SSS),
 dict(slug="2027-dugun-takvimi", ad="2027 düğün takvimi", title="2027 Düğün Takvimi: Bayramlar, Ramazan, Uzun Hafta Sonları ve Uygun Tarihler | LaVie",
      desc="2027 düğün takvimi: Ramazan ve Kurban Bayramı, Ramazan ayı, iki bayram arası, resmî tatiller ve uzun hafta sonları tek takvimde. Düğün tarihinizin uygun olup olmadığını hemen görün.",
      h1=("2027 düğün", "takvimi"), giris="Düğün, nişan ya da kına için düşündüğünüz tarihi seçin; bayram, Ramazan, iki bayram arası, resmî tatil ve yoğun sezon bilgisini anında görün. Uzaktan gelecek misafirler için uzun hafta sonlarını da işaretledik.",
      govde=TK_GOVDE, js=TK_JS, sss=TK_SSS),
 dict(slug="dugun-hashtag-olusturucu", ad="Düğün hashtag oluşturucu", title="Düğün Hashtag Oluşturucu: İsimlerinize Özel Instagram Etiketi | LaVie",
      desc="Ücretsiz düğün hashtag oluşturucu: gelin ve damat adlarını yazın, düğün, nişan, kına ve söz için size özel Instagram etiketi önerileri alın. Türkçe karakter dönüşümü, tek dokunuşla kopyala.",
      h1=("Düğün hashtag", "oluşturucu"), giris="Gelin ve damadın adını yazın; düğün, nişan, kına ya da söz için size özel hashtag önerileri anında hazırlansın. Türkçe karakterleri doğru dönüştürür, beğendiğinizi tek dokunuşla kopyalarsınız.",
      govde=HS_GOVDE, js=HS_JS, sss=HS_SSS),
 dict(slug="dugun-geri-sayim", ad="Düğün geri sayım", title="Düğün Geri Sayım: Düğününüze Kaç Gün Kaldı? Paylaşılabilir Sayaç | LaVie",
      desc="Ücretsiz düğün geri sayım sayacı: tarih ve saati seçin, düğününüze kaç gün kaldığını canlı görün. WhatsApp'ta paylaşılabilir link, takvime ekleme ve hazırlık takvimi.",
      h1=("Düğün", "geri sayım"), giris="Düğün, nişan, kına ya da söz tarihinizi ve saatini seçin; kaç gün, saat ve dakika kaldığını canlı görün. Geri sayım linkinizi WhatsApp'ta paylaşın, düğünü takviminize ekleyin.",
      govde=GS_GOVDE, js=GS_JS, sss=GS_SSS),
 dict(slug="tarihi-kaydet-mesaji", ad="Tarihi kaydedin mesajı", title="Tarihi Kaydedin (Save the Date) Mesajı: WhatsApp İçin Hazır Metinler | LaVie",
      desc="Ücretsiz save the date mesajı oluşturucu: isim, tarih ve şehri yazın; düğün, nişan, kına ve söz için WhatsApp'a hazır 'tarihi kaydedin' mesajları alın.",
      h1=("Tarihi kaydedin", "mesajı"), giris="İsimleri, tarihi ve şehri yazın; samimi, resmî, kısa ve eğlenceli 'tarihi kaydedin' mesajlarınız anında hazırlansın. Beğendiğinizi kopyalayın ya da tek dokunuşla WhatsApp'ta gönderin.",
      govde=TM_GOVDE, js=TM_JS, sss=TM_SSS),
 dict(slug="nikah-sekeri-notu-olusturucu", ad="Nikah şekeri notu oluşturucu", title="Nikah Şekeri Notu Oluşturucu: İsim ve Tarihli Etiket, A4 Yazdır | LaVie",
      desc="Ücretsiz nikah şekeri notu oluşturucu: isim ve tarihi yazın, düğün, nişan, kına ve söz şekeri için kısa notlar seçin; yuvarlak ya da dikdörtgen etiketleri A4'e yazdırın.",
      h1=("Nikah şekeri notu", "oluşturucu"), giris="İsimleri ve tarihi yazın; nikah şekeri, nişan ya da kına hediyeliği için kısa notlardan birini seçin ya da kendiniz yazın. Etiketi gerçek boyutunda görün, A4 sayfaya dizip evde yazdırın.",
      govde=NS_GOVDE, js=NS_JS, sss=NS_SSS),
 dict(slug="tesekkur-mesaji-olusturucu", ad="Teşekkür mesajı oluşturucu", title="Düğün Teşekkür Mesajı Oluşturucu: Misafirlere WhatsApp İçin Hazır Metinler | LaVie",
      desc="Ücretsiz düğün sonrası teşekkür mesajı oluşturucu: düğün, nişan, kına ve söz için misafirlere, aile büyüklerine, hediye gönderenlere ve gelemeyenlere WhatsApp'a hazır teşekkür mesajları.",
      h1=("Teşekkür mesajı", "oluşturucu"), giris="Davet türünü ve mesajı kime göndereceğinizi seçin, isimleri yazın; misafirlerinize, aile büyüklerinize, hediye gönderenlere ve gelemeyenlere özel teşekkür mesajları anında hazırlansın. Kopyalayın ya da tek dokunuşla WhatsApp'ta gönderin.",
      govde=TS_GOVDE, js=TS_JS, sss=TS_SSS),
 dict(slug="masa-plani", ad="Düğün masa planı", title="Düğün Masa Planı Hazırlama Aracı: Misafirleri Masalara Yerleştir | LaVie",
      desc="Ücretsiz düğün masa planı aracı: masa sayısını ve kapasitesini girin, misafirleri tarafa ve gruba göre masalara yerleştirin, otomatik yerleşim alın, Excel'e aktarın. Üyelik gerekmez.",
      h1=("Düğün masa", "planı"), giris="Masa sayısını ve masa başına kişi sayısını girin, misafirlerinizi ekleyin ya da davetli listenizden aktarın; tarafa ve gruba göre masalara yerleştirin, dolu ve boş sandalyeleri anında görün. Planınızı Excel'e aktarıp salonla paylaşın.",
      govde=MP_GOVDE, js=MP_JS, sss=MP_SSS),
 dict(slug="taki-listesi", ad="Düğün takı listesi", title="Düğün Takı Listesi: Kim Ne Taktı? Ücretsiz Takı Defteri, Excel'e Aktar | LaVie",
      desc="Ücretsiz düğün takı listesi: takı töreninde kim ne taktı kaydedin; çeyrek, yarım, tam, bilezik, para ve döviz toplamlarını görün, Excel'e aktarın. Veriler cihazınızda kalır.",
      h1=("Düğün takı", "listesi"), giris="Takı töreninde kimin ne taktığını telefondan anında kaydedin: gelin ve damat tarafına göre çeyrek, yarım, tam altın, bilezik, para ve döviz toplamlarını görün, listeyi Excel'e aktarın. Ücretsiz, üyelik gerekmez; isimler cihazınızdan çıkmaz.",
      govde=TL_GOVDE, js=TL_JS, sss=TL_SSS),
 dict(slug="ceyiz-listesi", ad="Çeyiz listesi", title="Çeyiz Listesi: Oda Oda Hazır Liste, Alındı İşaretle, Excel'e Aktar | LaVie",
      desc="Ücretsiz çeyiz listesi: mutfak, yatak odası, banyo, salon, beyaz eşya ve bohça için hazır liste. Aldıklarınızı işaretleyin, kimin alacağını yazın, Excel'e aktarın.",
      h1=("Çeyiz", "listesi"), giris="Oda oda hazır çeyiz listesiyle başlayın: aldıklarınızı işaretleyin, ihtiyacınız olmayanları silin, eksikleri ekleyin. Kimin alacağını not edin, alınacakları WhatsApp'ta paylaşın, listeyi Excel'e aktarın. Ücretsiz, üyelik gerekmez; listeniz cihazınızda kalır.",
      govde=CY_GOVDE, js=CY_JS, sss=CY_SSS),
 dict(slug="dugun-programi-olusturucu", ad="Düğün programı oluşturucu", title="Düğün Programı Oluşturucu: Saat Saat Düğün Akışı, Davetiyeye Ekle | LaVie",
      desc="Ücretsiz düğün programı oluşturucu: düğün, nişan, kına ve söz için hazır akışla başlayın, adımları ve süreleri düzenleyin; saatler kendiliğinden hesaplansın. Kopyalayın, yazdırın, davetiyenize ekleyin.",
      h1=("Düğün programı", "oluşturucu"), giris="Başlangıç saatini seçin; karşılama, giriş, nikâh, yemek, pasta, takı ve eğlence adımlarının saatleri kendiliğinden hesaplansın. Adımları ve süreleri düzenleyin, misafire gösterilecek programı kopyalayın, ekibiniz için notlu tam akışı yazdırın. Ücretsiz, üyelik gerekmez.",
      govde=DP_GOVDE, js=DP_JS, sss=DP_SSS),
]

def araclar_ana():
    kart = "".join(f'<a class="kart" href="/{a["slug"]}" style="text-decoration:none;display:block"><h3>{e(a["ad"])}</h3><p>{e(a["desc"])}</p></a>' for a in ARACLAR)
    url = U + "/araclar"
    return f"""<!doctype html>
<html lang="tr"><head><meta charset="utf-8"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-48.png" sizes="48x48" type="image/png"><link rel="apple-touch-icon" href="/favicon-180.png"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Ücretsiz Düğün Araçları: Davetli Listesi, Bütçe Hesaplama | LaVie</title>
<meta name="description" content="Düğün hazırlığı için ücretsiz araçlar: davetli listesi, masa planı, takı listesi, çeyiz listesi, düğün bütçesi hesaplama, davetiye sözü ve düğün hashtag oluşturucu, tarihi kaydedin mesajı, nikah şekeri notu, teşekkür mesajı, düğün programı, düğün geri sayım, 2027 düğün takvimi. Üyelik gerekmez.">
<link rel="canonical" href="{url}"><meta name="theme-color" content="#f6f3f1">
<meta property="og:type" content="website"><meta property="og:title" content="Ücretsiz düğün araçları · LaVie"><meta property="og:url" content="{url}"><meta property="og:image" content="{og_gorsel('araclar')}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Italiana&family=Pinyon+Script&family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Jost:wght@400;500&display=swap" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Italiana&family=Pinyon+Script&family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Jost:wght@400;500&display=swap"></noscript>
{hub_ld("araclar", "Ücretsiz düğün araçları", "Düğün hazırlığı için ücretsiz araçlar: davetli listesi, masa planı, takı listesi, çeyiz listesi, düğün bütçesi hesaplama, davetiye sözü ve düğün hashtag oluşturucu, tarihi kaydedin mesajı, nikah şekeri notu, teşekkür mesajı, düğün programı, düğün geri sayım, 2027 düğün takvimi.", [(a["slug"], a["ad"]) for a in ARACLAR])}
<style>{CSS}{YENI_CSS}</style></head><body>
<a class="ust-serit" href="https://instagram.com/la.viecreative" target="_blank" rel="noopener"><div class="in">{IG}<span>Instagram'da biz: <b>@la.viecreative</b></span></div></a>
<header class="nav"><div class="in"><a href="/" aria-label="LaVie Davetiye ana sayfa"><img src="/logo.svg" alt="La Vie Creative Studio" width="630" height="165"></a><a class="btn pri" href="/#olustur">Davetiyemi oluştur</a></div></header>
<main class="in" style="padding-bottom:60px"><div class="yol"><a href="/">Ana sayfa</a> › Ücretsiz araçlar</div>
<div class="eyebrow" style="margin-top:26px">Ücretsiz</div><h1>Düğün <em>araçları</em></h1>
<p class="lead">Düğün hazırlığını kolaylaştıran ücretsiz araçlar. Üyelik gerekmez, bilgileriniz yalnızca kendi cihazınızda saklanır.</p>
{yeni_eklenenler()}
<div class="kartlar">{kart}</div>
<h2 style="font-size:1.6rem;margin-top:48px">Davetiye rehberi</h2><div class="diger">{"".join(f'<a href="/{y["slug"]}">{e(y["kisa"])}</a>' for y in YAZILAR)}</div></main>
<footer><div class="in"><a href="/" aria-label="LaVie Davetiye"><img src="/logo-acik.svg" alt="La Vie Creative Studio" width="630" height="165"></a><span>© 2026 LaVie Davetiye</span></div></footer>
<script src="/ayarlar.js"></script></body></html>
"""

def yaz_hepsi():
    for a in ARACLAR:
        open(os.path.join(KOK, a["slug"] + ".html"), "w", encoding="utf8").write(kabuk(a["slug"], a["title"], a["desc"], a["h1"], a["giris"], a["govde"], a["js"], (sss_ld(a["sss"]),)))
    open(os.path.join(KOK, "araclar.html"), "w", encoding="utf8").write(araclar_ana())
    from kurumsal import SLUGLAR as KURUMSAL
    site_haritasi(["dijital-davetiye-ornekleri", "ozel-gun-davetiyesi", "rehber"] + [y["slug"] for y in YAZILAR] + ["araclar"] + [a["slug"] for a in ARACLAR] + KURUMSAL + ["cekilis", "planner"])

if __name__ == "__main__":
    yaz_hepsi()
    print("ok", [a["slug"] for a in ARACLAR])
