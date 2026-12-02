# Kurumsal sayfalar (Hakkımızda, İletişim, Satış ve İade Koşulları, Gizlilik): python3 araclar/kurumsal.py
import html, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from tur_sayfalari import U, KOK, CSS, IG, WA
from rehber import YAZI_CSS

e = html.escape
GUNCEL = "28 Kasım 2026"

# Her bölüm: (başlık, [paragraflar], [madde listesi] ya da None)
SAYFALAR_K = [
 dict(slug="hakkimizda", kisa="Hakkımızda", title="Hakkımızda | LaVie Davetiye",
  desc="LaVie Davetiye, İstanbul'da kurulan ve nişan, düğün, kına ve söz için dijital davetiye hazırlayan bir tasarım stüdyosudur.",
  h1=("Hakkımızda", ""),
  giris="LaVie Davetiye (La Vie Creative Studio), İstanbul'da kurulan küçük bir tasarım stüdyosudur. Nişan, düğün, kına ve söz için zarfı açılan, müzikli ve katılım formlu dijital davetiyeler hazırlıyoruz.",
  bolumler=[
   ("Ne yapıyoruz?", ["Kağıt davetiyenin yerine, misafirlerinize tek linkle WhatsApp'tan gönderebileceğiniz bir davetiye sayfası hazırlıyoruz. Davetiyede zarf açılışı, geri sayım, program, konum, katılım (LCV) formu ve hatıra defteri bulunur.",
     "Tasarımlarımızı kendimiz çiziyor ve hazırlıyoruz. Her davetiye, çiftin isimleri, tarihi ve mekânıyla kişiselleştirilir."], None),
   ("Nasıl çalışıyoruz?", [], [
     "Sitemizde tasarımı seçer, bilgilerinizi yazar ve davetiyenizi ödeme yapmadan önce canlı olarak görürsünüz.",
     "Kartla ödemede ödeme Shopier altyapısıyla 3D Secure doğrulamasıyla alınır ve davetiyeniz kendiliğinden yayına girer.",
     "Size özel panelden bilgileri dilediğiniz zaman değiştirir, katılım yanıtlarını ve hatıra defterini takip edersiniz.",
     "Etkinlikten sonra davetiyeniz kapanır ve verileriniz gizliliğiniz için silinir."]),
   ("Bize ulaşın", ["Her sorunuz için WhatsApp destek hattımızdan ve Instagram hesabımızdan (@la.viecreative) bize yazabilirsiniz. Ayrıntılar İletişim sayfamızda."], None)]),
 dict(slug="iletisim", kisa="İletişim", title="İletişim | LaVie Davetiye",
  desc="LaVie Davetiye ile WhatsApp destek hattı ve Instagram üzerinden iletişime geçin.",
  h1=("İletişim", ""),
  giris="Sipariş öncesi sorularınız, davetiyenizle ilgili değişiklikler ve destek için bize aşağıdaki kanallardan ulaşabilirsiniz.",
  iletisim=True,
  bolumler=[
   ("Ne zaman yanıt veriyoruz?", ["Mesajlarınızı en kısa sürede yanıtlıyoruz. Gece saatlerinde yazdığınız mesajlara ertesi gün dönüş yapıyoruz."], None),
   ("Siparişinizle ilgili yazarken", ["Mesajınızda davetiye kodunuzu (panel linkinizdeki çift adı, örneğin elif-burak) belirtirseniz size daha hızlı yardımcı olabiliriz. Panel linkinizi ve şifre niteliğindeki anahtarınızı kimseyle paylaşmayın; biz sizden kart bilgisi ya da şifre istemeyiz."], None)]),
 dict(slug="satis-ve-iade-kosullari", kisa="Satış ve İade Koşulları", title="Satış ve İade Koşulları | LaVie Davetiye",
  desc="LaVie Davetiye dijital davetiye hizmetinin kapsamı, fiyatı, ödeme, teslim, iptal ve iade koşulları.",
  h1=("Satış ve İade", "Koşulları"),
  giris="Bu sayfa, laviedavetiye.com üzerinden satın alınan dijital davetiye hizmetinin koşullarını açıklar. Sipariş oluşturarak bu koşulları okuduğunuzu ve kabul ettiğinizi beyan etmiş olursunuz.",
  bolumler=[
   ("Hizmetin kapsamı", ["Satın alınan hizmet, seçtiğiniz tasarımla hazırlanan ve internet üzerinden yayınlanan dijital davetiye sayfasıdır. Fiziksel bir ürün gönderilmez."],
    ["Davetiye sayfası (zarf açılışı, geri sayım, program, konum, müzik)",
     "Misafirlerin katılım bildirdiği LCV formu ve hatıra defteri",
     "Bilgileri değiştirebildiğiniz, yanıtları ve mesajları görebildiğiniz çift paneli",
     "Davetiye yayında kaldığı sürece WhatsApp üzerinden destek"]),
   ("Fiyat ve ödeme", ["Fiyatlar Türk lirası olarak sitede belirtilir ve tek seferliktir; abonelik ya da gizli ücret yoktur.",
     "Kartla ödemeler Shopier ödeme altyapısı üzerinden 3D Secure doğrulamasıyla alınır. Kart bilgileriniz LaVie Davetiye tarafından görülmez ve saklanmaz. Dilerseniz havale/EFT ile de ödeyebilirsiniz; bu durumda ödeme bilgileri WhatsApp üzerinden iletilir."], None),
   ("Teslim", ["Kartla ödemede ödeme onaylandığı anda davetiyeniz yayına girer ve davetiye ile panel linkleriniz ekranda gösterilir. Havale/EFT ile ödemede davetiyeniz, ödemenin hesabımıza geçtiği gün yayına alınır ve linkler WhatsApp'tan iletilir."], None),
   ("İptal ve iade", ["Davetiyeniz yayına alınmadan önce siparişinizi iptal edebilirsiniz; ödemeniz varsa tamamı iade edilir.",
     "Davetiyeniz yayına alındıktan sonra hizmet elektronik ortamda anında ifa edilmiş olur. Mesafeli Sözleşmeler Yönetmeliği uyarınca elektronik ortamda anında ifa edilen hizmetlerde cayma hakkı kullanılamaz.",
     "Buna karşın davetiyenizde bizden kaynaklanan bir hata ya da teknik sorun olursa ücretsiz düzeltiriz; düzeltilemeyen bir sorun olursa ücretinizi iade ederiz. İsim, tarih, saat, mekân, program ve tasarım gibi bilgileri panelinizden dilediğiniz kadar ücretsiz değiştirebilirsiniz.",
     "İade, ödemenin yapıldığı yönteme (karta ya da hesabınıza) en geç 14 gün içinde yapılır. Karta yapılan iadenin hesabınıza yansıma süresi bankanıza bağlıdır."], None),
   ("Yayın süresi", ["Davetiyeniz, etkinlik tarihinden 30 gün sonra misafirlere kapanır. Etkinlikten 45 gün sonra davetiye bilgileri, misafir yanıtları ve hatıra defteri gizliliğiniz için kalıcı olarak silinir. Bu süre dolmadan panelinizden misafir listenizi ve hatıra defterinizi indirebilirsiniz."], None),
   ("Sorumluluk", ["Davetiyeye yazılan bilgilerin (isim, tarih, adres vb.) doğruluğu sipariş veren kişinin sorumluluğundadır. Davetiye linkinin kimlerle paylaşılacağına çift karar verir."], None),
   ("Şikâyet ve uyuşmazlık", ["Her türlü talep ve şikâyetiniz için önce WhatsApp destek hattımızdan bize yazın; çözmek için elimizden geleni yaparız. Uyuşmazlık durumunda, ilgili mevzuatta belirlenen parasal sınırlar dahilinde tüketici hakem heyetlerine ya da tüketici mahkemelerine başvurabilirsiniz."], None)]),
 dict(slug="gizlilik", kisa="Gizlilik ve KVKK", title="Gizlilik ve Kişisel Veriler (KVKK) | LaVie Davetiye",
  desc="LaVie Davetiye'nin hangi bilgileri neden topladığı, ne kadar sakladığı ve kişisel verilerinizle ilgili haklarınız.",
  h1=("Gizlilik ve", "Kişisel Veriler"),
  giris="Davetiyeniz sizin ve misafirlerinizin özel bilgilerini içerir. Bu sayfada hangi bilgileri neden topladığımızı, ne kadar sakladığımızı ve 6698 sayılı Kişisel Verilerin Korunması Kanunu (KVKK) kapsamındaki haklarınızı açıklıyoruz.",
  bolumler=[
   ("Topladığımız bilgiler", [], [
     "Sipariş verenden: davetiyede yer alacak isimler, etkinlik tarihi, saati, mekânı ve programı ile iletişim için telefon numarası.",
     "Misafirlerden: katılım formunda yazılan isim ve kişi sayısı ile hatıra defterine bırakılan mesajlar.",
     "Ziyaretlerden: sayfa ziyaretlerinin yalnızca toplam sayıları (hangi sayfa, hangi kaynaktan geldiği, mobil mi masaüstü mü). IP adresi, isim ya da davetiye adresi bu istatistiklerde tutulmaz; reklam ya da takip çerezi kullanılmaz."]),
   ("Bilgileri ne için kullanıyoruz?", ["Bilgiler yalnızca davetiyenizi hazırlamak ve yayınlamak, siparişinizle ilgili sizinle iletişim kurmak ve size destek vermek için kullanılır. Bilgilerinizi satmayız, reklam amacıyla kullanmayız ve üçüncü kişilerle paylaşmayız."], None),
   ("Ödeme bilgileri", ["Kartla ödemeler Shopier altyapısı üzerinden alınır. Kart bilgileriniz doğrudan ödeme kuruluşuna iletilir; LaVie Davetiye kart bilgilerinizi görmez ve saklamaz."], None),
   ("Bilgiler nerede ve ne kadar süre saklanır?", ["Bilgiler, sitenin barındırıldığı Cloudflare altyapısında saklanır. Davetiye bilgileri, misafir yanıtları ve hatıra defteri etkinlik tarihinden 45 gün sonra kalıcı olarak silinir. Sitede yayınlanmasına izin verdiğiniz müşteri yorumu (yalnızca ilk isimlerle) silinmeden kalabilir; dilerseniz bize yazarak kaldırılmasını isteyebilirsiniz.",
     "Sitedeki yazı tipleri Google Fonts üzerinden yüklenir; bu sırada tarayıcınız Google sunucularına bağlanır."], None),
   ("Haklarınız", ["KVKK'nın 11. maddesi uyarınca kişisel verilerinizin işlenip işlenmediğini öğrenme, bilgi talep etme, düzeltilmesini ya da silinmesini isteme ve işlenmesine itiraz etme haklarına sahipsiniz. Taleplerinizi WhatsApp destek hattımızdan iletebilirsiniz; en geç 30 gün içinde yanıtlarız. Davetiyenizi ve tüm bilgilerinizi süre dolmadan silmemizi de isteyebilirsiniz."], None)]),
]

def sayfa(s):
    url = f"{U}/{s['slug']}"
    govde = ""
    if s.get("iletisim"):
        govde += """<div class="kanallar">
<a class="kanal" id="kWa" target="_blank" rel="noopener"><b>WhatsApp destek hattı</b><span id="kWaNo">Mesaj gönderin</span></a>
<a class="kanal" href="https://instagram.com/la.viecreative" target="_blank" rel="noopener"><b>Instagram</b><span>@la.viecreative</span></a>
<a class="kanal" href="https://www.tiktok.com/@laviedavetiye" target="_blank" rel="noopener"><b>TikTok</b><span>@laviedavetiye</span></a>
<a class="kanal" href="https://www.pinterest.com/LaViedavetiye/" target="_blank" rel="noopener"><b>Pinterest</b><span>LaViedavetiye</span></a>
<a class="kanal" href="https://x.com/laviedavetiye" target="_blank" rel="noopener"><b>X (Twitter)</b><span>@laviedavetiye</span></a>
<a class="kanal" href="https://g.page/r/CUJTQlHCrw0UEBM" target="_blank" rel="noopener"><b>Google İşletme Profili</b><span>Yorumlarımızı okuyun</span></a>
</div>"""
    for baslik, paragraflar, liste in s["bolumler"]:
        govde += f"<h2>{e(baslik)}</h2>" + "".join(f"<p>{e(p)}</p>" for p in paragraflar)
        if liste: govde += '<ul class="liste">' + "".join(f"<li>{e(x)}</li>" for x in liste) + "</ul>"
    diger = "".join(f'<a href="/{x["slug"]}">{e(x["kisa"])}</a>' for x in SAYFALAR_K if x is not s)
    ilk, son = s["h1"]
    tip = {"hakkimizda": "AboutPage", "iletisim": "ContactPage"}.get(s["slug"], "WebPage")
    sayfa_ld = {"@context":"https://schema.org","@type":tip,"name":s["title"].split(" | ")[0],"description":s["desc"],"url":url,"inLanguage":"tr-TR",
                "publisher":{"@type":"Organization","name":"LaVie Davetiye","url":U+"/"}}
    bc = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Ana sayfa","item":U+"/"},{"@type":"ListItem","position":2,"name":s["kisa"],"item":url}]}
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in (sayfa_ld, bc))
    return f"""<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-48.png" sizes="48x48" type="image/png"><link rel="apple-touch-icon" href="/favicon-180.png">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(s['title'])}</title>
<meta name="description" content="{e(s['desc'])}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#f6f3f1">
{ld}
<meta property="og:type" content="website"><meta property="og:locale" content="tr_TR"><meta property="og:site_name" content="LaVie Davetiye">
<meta property="og:title" content="{e(s['title'].split(' | ')[0])}"><meta property="og:description" content="{e(s['desc'])}"><meta property="og:url" content="{url}"><meta property="og:image" content="{U}/og/lavie.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Italiana&family=Pinyon+Script&family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Jost:wght@400;500&display=swap" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Italiana&family=Pinyon+Script&family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Jost:wght@400;500&display=swap"></noscript>
<style>{CSS}{YAZI_CSS}
.kanallar{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;margin:22px 0 8px}}
.kanal{{display:grid;gap:2px;padding:16px 18px;border:1px solid var(--line);border-radius:14px;background:#fff;text-decoration:none;color:inherit}}
.kanal b{{font-weight:500}}.kanal span{{color:var(--muted);font-size:.92rem}}
.kurumsal-alt{{display:flex;flex-wrap:wrap;gap:8px 14px;font-size:.9rem}}
</style>
</head>
<body>
<a class="ust-serit" href="https://instagram.com/la.viecreative" target="_blank" rel="noopener"><div class="in">{IG}<span>Instagram'da biz: <b>@la.viecreative</b></span></div></a>
<header class="nav"><div class="in"><a href="/" aria-label="LaVie Davetiye ana sayfa"><img src="/logo.svg" alt="La Vie Creative Studio" width="630" height="165"></a><a class="btn pri" href="/#olustur">Davetiyemi oluştur</a></div></header>
<main class="in makale" style="padding-bottom:60px">
<div class="yol"><a href="/">Ana sayfa</a> › {e(s['kisa'])}</div>
<div class="eyebrow" style="margin-top:26px">LaVie Davetiye</div>
<h1>{e(ilk)}{(' <em>' + e(son) + '</em>') if son else ''}</h1>
<p class="meta">Son güncelleme: {GUNCEL}</p>
<p class="lead" style="font-size:1.1rem">{e(s['giris'])}</p>
{govde}
<h2 style="font-size:1.4rem">Diğer sayfalar</h2>
<div class="diger">{diger}<a href="/">Ana sayfa</a></div>
</main>
<footer><div class="in"><a href="/" aria-label="LaVie Davetiye"><img src="/logo-acik.svg" alt="La Vie Creative Studio" width="630" height="165"></a><span>© <span id="yil">2026</span> LaVie Davetiye</span></div></footer>
<a class="destek" id="destek" target="_blank" rel="noopener" aria-label="WhatsApp destek hattı">{WA}</a>
<script src="/ayarlar.js"></script>
<script>
document.getElementById("yil").textContent = new Date().getFullYear();
const wa = "https://wa.me/" + window.LAVIE_AYAR.WHATSAPP + "?text=" + encodeURIComponent("Merhaba LaVie, bilgi almak istiyorum.");
document.getElementById("destek").href = wa;
const k = document.getElementById("kWa"); if (k) {{ k.href = wa; const n = window.LAVIE_AYAR.WHATSAPP.replace(/^90(\\d{{3}})(\\d{{3}})(\\d{{2}})(\\d{{2}})$/, "0$1 $2 $3 $4"); document.getElementById("kWaNo").textContent = n; }}
</script>
</body>
</html>
"""

SLUGLAR = [s["slug"] for s in SAYFALAR_K]

if __name__ == "__main__":
    for s in SAYFALAR_K:
        open(os.path.join(KOK, s["slug"] + ".html"), "w", encoding="utf8").write(sayfa(s))
    print("ok", SLUGLAR)
