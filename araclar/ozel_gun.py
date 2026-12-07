# Özel gün davetiyesi sayfası: python3 araclar/ozel_gun.py
# Ana sayfadaki (index.html) oluşturucuyu temel alır; sünnet, doğum günü, baby shower ve mevlit
# türleri ile bu türlere ait ayrı tasarımları gösterir (düğün/nişan/kına/söz tasarımlarına karışmaz).
import json, os, re

KOK = os.path.join(os.path.dirname(__file__), "..", "public")
U = "https://laviedavetiye.com"
SLUG = "ozel-gun-davetiyesi"
TURLER = [("Sünnet", "S%C3%BCnnet"), ("Doğum Günü", "Do%C4%9Fum%20G%C3%BCn%C3%BC"), ("Baby Shower", "Baby%20Shower"), ("Mevlit", "Mevlit")]

SSS = [
    ("Hangi etkinlikler için davetiye hazırlıyorsunuz?", "Sünnet düğünü, doğum günü partisi, baby shower ve mevlit için dijital davetiye hazırlıyoruz. Her türün kendine özel tasarımları var; düğün ve nişan davetiyelerimiz ise ana sayfamızda."),
    ("Davetiyem ne kadar sürede hazır olur?", "Siparişiniz ve ödemeniz onaylandıktan sonra davetiye linkiniz genellikle aynı gün açılır. Kartla ödemede davetiyeniz otomatik olarak yayına girer."),
    ("Misafirler katılımını nasıl bildiriyor?", "Davetiyedeki katılım formundan, gelip gelmeyeceğini ve kaç kişi olacağını iki dokunuşla bildirir. Tüm yanıtları size özel panelinizden takip eder, listeyi Excel'e aktarabilirsiniz."),
    ("Davetiyeye IBAN ekleyebilir miyim?", "Evet. Panelinizden isteğe bağlı olarak hesap sahibi adını ve IBAN'ı eklediğinizde davetiyenizde “IBAN'ı kopyala” düğmeli bir hediye bölümü görünür. Boş bırakırsanız bu bölüm hiç görünmez."),
    ("Misafirlerin uygulama indirmesi gerekir mi?", "Hayır. Davetiye bir link olarak WhatsApp, SMS ya da sosyal medyadan paylaşılır ve telefonun tarayıcısında açılır. Misafirler tek dokunuşla etkinliği takvimlerine de ekleyebilir."),
    ("Fiyatı ne kadar?", "Davetiye sitesi 500 TL, tek seferlik ödeme; abonelik yoktur. Kişiye özel tasarım isterseniz Profesyonel Tasarım paketimiz 2.000 TL'den başlar."),
]

def degistir(s, eski, yeni, adet=1):
    assert s.count(eski) == adet, (eski[:70], s.count(eski))
    return s.replace(eski, yeni)

def uret():
    # Ana sayfa yeniden tasarlandığı için özel gün sayfası kendi şablonundan üretilir (araclar/ozel_sablon.html)
    s = open(os.path.join(os.path.dirname(__file__), "ozel_sablon.html"), encoding="utf-8").read()

    # --- head: başlık, açıklama, yapısal veri ---
    bas = s.index("<title>")
    son = s.index('<meta name="twitter:card" content="summary_large_image">')
    urun = {"@context": "https://schema.org", "@type": "Product", "name": "Dijital Özel Gün Davetiyesi",
            "description": "Sünnet, doğum günü, baby shower ve mevlit için zarfı açılan, müzikli dijital davetiye; katılım (LCV) formu, konum, program ve panel dahil.",
            "brand": {"@type": "Brand", "name": "LaVie Davetiye"}, "image": [f"{U}/og/sehzade.jpg", f"{U}/og/balon.jpg", f"{U}/og/nur.jpg"], "url": f"{U}/{SLUG}",
            "offers": {"@type": "Offer", "price": "500.00", "priceCurrency": "TRY", "availability": "https://schema.org/InStock", "url": f"{U}/{SLUG}#paketler", "seller": {"@type": "Organization", "name": "LaVie Davetiye"},
                       "hasMerchantReturnPolicy": {"@type": "MerchantReturnPolicy", "applicableCountry": "TR", "returnPolicyCategory": "https://schema.org/MerchantReturnNotPermitted", "merchantReturnLink": f"{U}/satis-ve-iade-kosullari"},
                       "shippingDetails": {"@type": "OfferShippingDetails", "shippingRate": {"@type": "MonetaryAmount", "value": "0", "currency": "TRY"}, "shippingDestination": {"@type": "DefinedRegion", "addressCountry": "TR"},
                                           "deliveryTime": {"@type": "ShippingDeliveryTime", "handlingTime": {"@type": "QuantitativeValue", "minValue": 0, "maxValue": 1, "unitCode": "DAY"}, "transitTime": {"@type": "QuantitativeValue", "minValue": 0, "maxValue": 0, "unitCode": "DAY"}}}}}
    sss = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in SSS]}
    iz = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "LaVie Davetiye", "item": f"{U}/"}, {"@type": "ListItem", "position": 2, "name": "Özel gün davetiyesi", "item": f"{U}/{SLUG}"}]}
    j = lambda o: json.dumps(o, ensure_ascii=False)
    head = f'''<title>Dijital Sünnet, Doğum Günü, Baby Shower ve Mevlit Davetiyesi | LaVie</title>
<meta name="description" content="Sünnet düğünü, doğum günü, baby shower ve mevlit için zarfı açılan, müzikli dijital davetiye. Katılım (LCV) takibi, konum, takvime ekle ve IBAN bölümü dahil. 500 TL, tek seferlik ödeme.">
<meta name="theme-color" content="#f6f3f1">
<link rel="canonical" href="{U}/{SLUG}">
<script type="application/ld+json">{j(urun)}</script>
<script type="application/ld+json">{j(sss)}</script>
<script type="application/ld+json">{j(iz)}</script>
<link rel="manifest" href="/manifest.webmanifest"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="LaVie"><meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta property="og:url" content="{U}/{SLUG}">
<meta property="og:locale" content="tr_TR">
<meta property="og:site_name" content="LaVie Davetiye">
<meta property="og:title" content="Dijital Sünnet, Doğum Günü ve Mevlit Davetiyesi · LaVie">
<meta property="og:description" content="Zarfı açılan, müzikli dijital davetiye. Katılım takibi, konum ve hatıra defteri dahil.">
<meta property="og:type" content="website">
<meta property="og:image" content="{U}/og/sehzade.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
'''
    s = s[:bas] + head + s[son:]

    # --- gövde metinleri ---
    cipler = "".join(f'<a href="/{SLUG}?tur={k}" data-tur="{t}">{t}</a>' for t, k in TURLER)
    s = re.sub(r'(<div class="tur-sec" id="turSec" role="group" aria-label="Davet türü">).*?(</div>)', lambda m: m.group(1) + cipler + m.group(2), s, count=1)
    s = degistir(s, '<h1 id="heroBaslik">Dijital nişan davetiyeniz, sevdiklerinizin <em>cebinde</em></h1>', '<h1 id="heroBaslik">Dijital sünnet davetiyeniz, sevdiklerinizin <em>cebinde</em></h1>')
    s = re.sub(r'<p class="lead" id="heroLead">.*?</p>', '<p class="lead" id="heroLead">Zarfı açılan, müzikli ve geri sayımlı şık bir dijital sünnet düğünü davetiyesi. Misafirleriniz katılımını tek dokunuşla bildirir; siz de herkesi size özel panelinizden takip edersiniz. Doğum günü, baby shower ve mevlit için de aynı kolaylık.</p>', s, count=1)
    s = degistir(s, '<div class="dene-b">Kendi isimlerinizle deneyin</div>', '<div class="dene-b">İsimle deneyin</div>')
    s = degistir(s, '''<input id="deneGelin" maxlength="20" placeholder="Gelin" aria-label="Gelinin adı" enterkeyhint="next">
          <span aria-hidden="true">&amp;</span>
          <input id="deneDamat" maxlength="20" placeholder="Damat" aria-label="Damadın adı" enterkeyhint="go">''',
        '''<input id="deneGelin" maxlength="20" placeholder="Örn. Emir" aria-label="İsim" enterkeyhint="go">
          <input id="deneDamat" type="hidden" value="">''')
    s = degistir(s, 'id="deneWa" target="_blank" rel="noopener">Eşinize gönderin</a>', 'id="deneWa" target="_blank" rel="noopener">Ailenize gönderin</a>')
    s = degistir(s, '<a class="btn sec" href="/d?c=ornek" target="_blank"', '<a class="btn sec" href="/d?c=ornek&amp;tur=S%C3%BCnnet&amp;t=sehzade" target="_blank"')
    s = degistir(s, '<iframe id="demoIframe" src="/d?c=ornek"', '<iframe id="demoIframe" src="/d?c=ornek&amp;tur=S%C3%BCnnet&amp;t=sehzade"')
    TUR_SAYFA = ["sunnet-davetiyesi", "dogum-gunu-davetiyesi", "baby-shower-davetiyesi", "mevlit-davetiyesi"]
    bant = "".join(f'\n    <a class="tur" href="/{ts}"><b>{t}</b><span>{a}</span></a>' for (t, k), a, ts in zip(TURLER, ["Sünnet düğünümüze davetlisiniz", "Doğum günü partimize davetlisiniz", "Baby shower'ımıza davetlisiniz", "Mevlid-i Şerif'e davetlisiniz"], TUR_SAYFA))
    s = re.sub(r'(<div class="band" aria-label="Davet türleri">\s*<div class="in">).*?(\n  </div>\n</div>)', lambda m: m.group(1) + bant + m.group(2), s, count=1, flags=re.S)
    s = degistir(s, '"Hatıra defteri","14 özel tasarım, size özel link"]', '"Hatıra defteri","IBAN ve takvime ekle","Size özel tasarımlar ve link"]')
    s = degistir(s, "ya da düğününüzün konseptine göre sıfırdan tasarlanan bir davetiye.", "ya da etkinliğinizin konseptine göre sıfırdan tasarlanan bir davetiye.")
    s = degistir(s, '<div class="ust"><b>Elif &amp; Burak</b><span>Panel</span></div>', '<div class="ust"><b>Emir · Sünnet</b><span>Panel</span></div>')
    s = degistir(s, '<div class="eyebrow">Çiftlerimizden</div>', '<div class="eyebrow">Müşterilerimizden</div>')
    s = degistir(s, "<p class=\"lead\">Çiftlerimizin Instagram ve WhatsApp üzerinden bize yazdıkları, izinleriyle.</p>", "<p class=\"lead\">Müşterilerimizin Instagram ve WhatsApp üzerinden bize yazdıkları, izinleriyle.</p>")
    s = degistir(s, "Sadece 4 bilgi yeter.", "Sadece 3 bilgi yeter.")
    s = degistir(s, '<label class="label" for="gelin">Gelin</label><input id="gelin" placeholder="Örn. Elif" data-ornek="Elif"', '<label class="label" for="gelin">İsim</label><input id="gelin" placeholder="Örn. Emir" data-ornek="Emir"')
    s = degistir(s, '<label class="label" for="damat">Damat</label><input id="damat" placeholder="Örn. Burak" data-ornek="Burak"', '<label class="label" for="damat">Alt satır <small>(isteğe bağlı)</small></label><input id="damat" placeholder="" data-ornek=""')
    s = degistir(s, '<label class="label" for="aile">Aile isimleri</label><input id="aile" placeholder="Örn. Yılmaz ve Demir aileleri" data-ornek="Yılmaz ve Demir aileleri"', '<label class="label" for="aile">Aile</label><input id="aile" placeholder="Örn. Yılmaz ailesi" data-ornek="Yılmaz ailesi"')
    # SSS
    sss_html = "\n".join(f"      <details><summary>{q}</summary><p>{a}</p></details>" for q, a in SSS)
    s = re.sub(r'(<div class="sss">\n).*?(\n    </div>\n  </div>\n</section>)', lambda m: m.group(1) + sss_html + m.group(2), s, count=1, flags=re.S)
    s = degistir(s, '<li><a href="/dijital-nisan-davetiyesi">Nişan davetiyesi</a></li>', '<li><a href="/">Düğün ve nişan davetiyesi</a></li>\n        <li><a href="/dijital-nisan-davetiyesi">Nişan davetiyesi</a></li>')
    s = degistir(s, '<a class="logo img" href="#" aria-label="LaVie Davetiye"><img src="logo.svg"', '<a class="logo img" href="/" aria-label="LaVie Davetiye"><img src="/logo.svg"')
    s = degistir(s, '<img src="logo-acik.svg"', '<img src="/logo-acik.svg"')
    # Göreli dosya yolları (sayfa kökte olduğu için zaten çalışır, yine de sabitle)
    s = degistir(s, '<script src="ayarlar.js"></script>', '<script>window.LAVIE_OZEL = true;</script>\n<script src="/ayarlar.js"></script>')
    s = degistir(s, '<script src="davetiye.js"></script>', '<script src="/davetiye.js"></script>')
    s = degistir(s, '<script src="muzik.js"></script>', '<script src="/muzik.js"></script>')
    s = degistir(s, '<link rel="stylesheet" href="davetiye.css">', '<link rel="stylesheet" href="/davetiye.css">')
    open(os.path.join(KOK, SLUG + ".html"), "w", encoding="utf-8").write(s)
    print("yazıldı:", SLUG + ".html")

if __name__ == "__main__":
    uret()
