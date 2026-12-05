# Rehber yazılarını üretir: python3 araclar/rehber.py  (public/ içine yazar, site haritasını günceller)
import json, html, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from tur_sayfalari import U, KOK, CSS, IG, WA, SAYFALAR, site_haritasi, og_gorsel, yeni_eklenenler, YENI_CSS, hub_ld

e = html.escape
TARIH = "2026-10-12"

# Her yazı: bölümler (başlık, paragraflar, örnek sözler, madde listesi)
YAZILAR = [
 dict(slug="dijital-davetiye-mi-kagit-davetiye-mi", kisa="Dijital davetiye mi, kâğıt davetiye mi?", tur="Düğün",
  guncel=("2026-12-04", "4 Aralık 2026"),
  ilgili=[("davetli-listesi","Davetli listesi aracı"),("dugun-butcesi-hesaplama","Düğün bütçesi hesaplama"),("davetiye-sozu-olusturucu","Davetiye sözü oluşturucu"),("dijital-davetiye-ornekleri","Dijital davetiye örnekleri")],
  cta=("Dijital davetiyenizi ödemeden önce görün", "Bilgilerinizi girin; zarfı açılan, konumlu, müzikli ve katılım formlu davetiyenizi telefon önizlemesinde baştan sona inceleyin. Beğenirseniz sipariş verin: 500 TL, tek seferlik; misafir sınırı yok."),
  title="Dijital Davetiye mi Kağıt Davetiye mi? Karşılaştırma | LaVie",
  desc="Dijital davetiye mi kağıt davetiye mi? Maliyet, hazırlık süresi, sonradan değiştirme, LCV ve çevre açısından iki seçeneği tabloyla karşılaştırdık.",
  h1=("Dijital Davetiye mi,", "Kâğıt Davetiye mi?"),
  giris="Düğün, nişan ya da kına tarihi netleşince sorulan ilk sorulardan biri budur: davetiye bastıracak mıyız, yoksa telefona link olarak mı göndereceğiz? İki seçeneğin de güçlü yanları var ve doğru cevap her aile için aynı değil. Bu rehberde iki seçeneği maliyet, hazırlık süresi, sonradan değiştirebilme, katılım takibi (LCV) ve çevre açısından yan yana koyuyor; hangi durumda hangisinin, ne zaman da ikisinin birlikte mantıklı olduğunu anlatıyoruz. Başka firmaların fiyatlarını burada vermiyoruz; kâğıt davetiye için yalnızca hesaba katmanız gereken kalemleri sıralıyoruz.",
  tablo=(0, ["Konu", "Kâğıt davetiye", "Dijital davetiye"], [
    ["Maliyet", "Baskı, zarf, süsleme ve dağıtım masrafı; adet arttıkça toplam büyür", "Çoğunlukla davetli sayısından bağımsız tek ücret (LaVie'de 500 TL, tek seferlik)"],
    ["Hazırlık süresi", "Tasarım onayı, baskı ve zarflama için matbaanın süresi kadar beklenir", "Bilgiler girildiği gün hazır olur, hemen gönderilebilir"],
    ["Dağıtım", "Elden ya da kargoyla; şehir dışı misafirlere ulaştırmak zaman alır", "WhatsApp, SMS ya da e-postayla aynı anda herkese ulaşır"],
    ["Sonradan değiştirme", "Basıldıktan sonra değişmez; hata ya da saat değişikliği yeniden baskı demektir", "Davetiye sitesinde bilgi güncellenir, misafirin elindeki link aynı kalır"],
    ["Katılım takibi (LCV)", "Yanıtlar telefonla ya da mesajla tek tek toplanır", "Katılım formuyla yanıtlar tek listede toplanır"],
    ["Konum ve yol tarifi", "Adres yazılır, misafir haritada kendisi arar", "Konum düğmesiyle harita uygulaması tek dokunuşla açılır"],
    ["Hatıra değeri", "Elde tutulur, saklanır; büyükler için anlamlıdır", "Telefonda kalır; hatıra defteri gibi bölümlerle anı biriktirir"],
    ["Çevre", "Kâğıt, mürekkep ve dağıtım için yol gerektirir", "Baskı ve taşıma gerektirmez"],
  ]),
  bolumler=[
   ("Kısa karşılaştırma tablosu", ["Ayrıntılara girmeden önce iki seçeneğin temel farklarını tek bakışta görmek isteyenler için sade bir özet hazırladık. Tablodaki dijital davetiye satırları, linkle açılan ve katılım formu olan bir davetiye sitesini anlatıyor; WhatsApp'tan gönderilen tek bir resim, kâğıt davetiyenin dijital kopyası gibidir ve sonradan değiştirme ya da LCV avantajlarını taşımaz."], None, None),
   ("Maliyet: hangi kalemleri hesaplamalısınız?", ["Kâğıt davetiyenin fiyatı yalnızca birim fiyattan ibaret değildir. Toplam tutarı; seçtiğiniz kâğıt ve baskı türü, adet, zarf ve süslemeler ile davetiyeleri misafirlere ulaştırmanın maliyeti birlikte belirler. Davetli sayısı arttıkça bu kalemlerin hepsi büyür. Dijital davetiyede ise ücret çoğu hizmette davetli sayısından bağımsızdır; davetiyeyi beş kişiye de gönderseniz beş yüz kişiye de gönderseniz aynı tutarı ödersiniz.",
     "Karşılaştırma yaparken kâğıt davetiye için şu kalemleri tek tek yazın, dijital teklif için de neyin fiyata dahil olduğunu sorun. Ayrıntılı bir fiyat rehberi için [dijital davetiye fiyatları](/dijital-davetiye-fiyatlari) yazımıza, kalemleri bütçenize yerleştirmek için [düğün bütçesi hesaplama](/dugun-butcesi-hesaplama) aracımıza bakabilirsiniz."],
    None, ["Tasarım ve baskı (adet arttıkça toplam artar)", "Zarf, mühür, kurdele, isim etiketi gibi ek malzemeler", "Son dakika eklenen misafirler için ek baskı", "Elden dağıtım için harcanan zaman, yol ya da kargo ücreti", "Bilgi değişirse yeniden baskı ihtimali", "LCV'yi telefonla toplamak için harcanan zaman"]),
   ("Hazırlık süresi ve dağıtım", ["Kâğıt davetiyede süreç birkaç adımdan oluşur: model seçimi, metnin yazılması, tasarımın onaylanması, baskı, zarflama ve en sonunda dağıtım. Baskı süresi matbaaya ve yoğunluğa göre değişir; düğün sezonunda bu süre uzayabilir. Dağıtım ise çoğu zaman en yorucu kısımdır: akrabaları tek tek ziyaret etmek, şehir dışındaki misafirlere kargo göndermek haftalar alabilir.",
     "Dijital davetiyede bilgileri girdiğiniz anda davetiye hazırdır; linki WhatsApp'tan, SMS'le ya da e-postayla aynı gün tüm listeye ulaştırırsınız. Yurt dışındaki bir akrabanız da davetiyeyi yakınınızdaki komşunuzla aynı dakikada alır. Gönderim zamanlaması için [davetiye ne zaman gönderilir](/davetiye-ne-zaman-gonderilir) rehberimize, toplu gönderimin pratik yolları için [WhatsApp'tan davetiye gönderme](/whatsapp-davetiye-gonderme) yazımıza göz atabilirsiniz."], None, None),
   ("Sonradan değiştirebilme", ["Düğün planlarında değişiklik sanıldığından sık olur: salon saati kayar, mekân değişir, kına gecesinin günü öne alınır ya da davetiyede bir isim yanlış yazılmış çıkar. Kâğıt davetiyede bunun tek çözümü ya yeniden baskı ya da herkesi tek tek arayıp haber vermektir.",
     "Linkle açılan bir dijital davetiyede ise bilgiyi siz güncellediğinizde değişiklik herkesin telefonunda anında görünür; misafirlerin elindeki link değişmez. LaVie'de saat, mekân, program, davet notu, tasarım ya da müziği panelinizden kendiniz düzeltirsiniz ve bunun için ek ücret ödemezsiniz. Önemli bir değişiklikte misafirlere kısa bir hatırlatma mesajı göndermek yine de iyi bir inceliktir."], None, None),
   ("Katılım takibi (LCV)", ["Salon, yemek sayısı ve masa düzeni kesin misafir sayısına göre planlanır; bu yüzden kimin geleceğini bilmek, davetiyenin en önemli işlerinden biridir. Kâğıt davetiyede LCV için genellikle bir telefon numarası yazılır, ancak yanıtların önemli bir kısmı gelmez ve çift ya da aileler son haftalarda misafirleri tek tek aramak zorunda kalır.",
     "Dijital davetiyedeki katılım formu bu işi kolaylaştırır: misafir davetiyeyi açtığı ekranda gelip gelmeyeceğini ve kaç kişi olacağını işaretler, yanıt doğrudan size ulaşır. LaVie'de gelecek ve gelemeyecek kişi sayılarını panelden canlı takip eder, listeyi Excel'e aktarabilirsiniz. LCV'nin anlamı ve nasıl yazıldığı için [LCV nedir](/lcv-nedir) yazımızı, listeyi baştan düzenlemek için [davetli listesi](/davetli-listesi) aracımızı kullanabilirsiniz."], None, None),
   ("Gelenek, hatıra ve aile büyükleri", ["Kâğıt davetiyenin dijital davetiyeye göre en güçlü yanı, elde tutulabilen bir hatıra olmasıdır. Pek çok ailede davetiyenin elden verilmesi bir saygı göstergesi olarak görülür; özellikle aile büyükleri, davetiyeyi bir ziyaretle almayı önemser. Davetiyeyi yıllarca saklayan, çerçeveleten çiftler de vardır.",
     "Bu duyguyu küçümsememek gerekir. Öte yandan telefonu rahatça kullanan misafirlerin çoğu için dijital davetiye daha pratiktir: konum, saat ve program hep elinin altındadır. Dijital davetiyede de hatıra tarafı tamamen kaybolmaz; hatıra defteri bölümüne misafirlerin bıraktığı iyi dilekler, düğünden sonra da okuyabileceğiniz bir anıya dönüşür."], None, None),
   ("Çevre açısından", ["Kâğıt davetiye; kâğıt, mürekkep, zarf ve dağıtım için yol gerektirir. Davetiyelerin büyük kısmı düğünden sonra saklanmaz. Dijital davetiye ise baskı ve taşıma gerektirmediği için bu açıdan daha sade bir seçenektir. Çevreye duyarlı olmak isteyen ama kâğıt davetiyeden tamamen vazgeçmek istemeyen aileler, baskı adedini azaltarak ortalama bir yol bulabilir."], None, None),
   ("Hangisi kime uygun?", ["Doğru seçim; davetinizin büyüklüğüne, misafirlerinizin yaşına ve nerede yaşadıklarına, zamanınıza ve bütçenize göre değişir. Aşağıdaki durumlar karar vermenize yardımcı olabilir:"],
    None, ["Davetli listeniz kalabalıksa ve kesin misafir sayısına ihtiyacınız varsa: dijital davetiye", "Misafirlerinizin bir kısmı şehir dışında ya da yurt dışındaysa: dijital davetiye", "Tarih yakınsa ve baskıyı bekleyecek vaktiniz yoksa: dijital davetiye", "Programda değişiklik ihtimali varsa (mekân, saat, kına günü): dijital davetiye", "Ailenizde davetiyeyi elden vermek önemli bir gelenekse: kâğıt davetiye ya da karma kullanım", "Davetiyeyi hatıra olarak saklamak istiyorsanız: az sayıda kâğıt davetiye", "Küçük ve samimi bir söz ya da nişan için: kısa bir dijital davetiye çoğu zaman yeterlidir"]),
   ("İkisini birlikte kullanmak", ["Birçok aile artık iki seçeneği birlikte kullanıyor: davetli listesinin büyük bölümüne dijital davetiye gönderiliyor, aile büyükleri ve hatıra için az sayıda kâğıt davetiye bastırılıyor. Böylece baskı adedi ve dağıtım yükü azalırken geleneksel incelik de korunmuş olur.",
     "Karma kullanımda kâğıt davetiyenin üzerine dijital davetiyenizin linkini ya da karekodunu eklemek iki dünyayı birleştirir: davetiyeyi elden alan misafir de konuma, programa ve katılım formuna telefonundan ulaşır. Tasarım fikri almak için [dijital davetiye örnekleri](/dijital-davetiye-ornekleri) sayfamızdaki canlı örnekleri inceleyebilir, davetiye metnini [düğün davetiyesi sözleri](/dugun-davetiyesi-sozleri) rehberimizden seçebilirsiniz."], None, None),
  ],
  sss=[("Dijital davetiye kaba ya da saygısız bulunur mu?", "Telefonla iletişimin bu kadar yaygın olduğu bir dönemde dijital davetiye pek çok çevrede olağan karşılanıyor. Yine de bazı aile büyükleri davetiyenin elden verilmesini önemseyebilir. Bu kişilere ayrıca telefon ederek ya da az sayıda kâğıt davetiye vererek hem pratik hem de özenli bir yol izleyebilirsiniz."),
       ("Kâğıt davetiye mi daha ucuz, dijital davetiye mi?", "Kâğıt davetiyenin toplam maliyeti adet, kâğıt ve baskı türü, zarf, süsleme ve dağıtıma göre değişir ve davetli sayısıyla birlikte artar. Dijital davetiyede ücret çoğunlukla davetli sayısından bağımsızdır. LaVie'de hazır tasarımlı dijital davetiye 500 TL tek seferliktir; kişiye özel Profesyonel Tasarım paketi 2.000 TL'den başlar."),
       ("Hem kâğıt hem dijital davetiye kullanabilir miyim?", "Evet, birçok aile böyle yapıyor. Listenin büyük kısmına dijital davetiye gönderip aile büyükleri ve hatıra için az sayıda kâğıt davetiye bastırabilirsiniz. Kâğıt davetiyeye dijital davetiyenin linkini ya da karekodunu eklerseniz herkes katılım formuna ve konuma ulaşabilir."),
       ("Dijital davetiyeyi gönderdikten sonra bilgileri değiştirebilir miyim?", "Linkle açılan bir davetiye sitesinde evet. LaVie'de saat, mekân, program, davet notu, tasarım ya da müziği panelinizden kendiniz güncellersiniz; misafirlerinizin elindeki link aynı kalır ve ek ücret ödemezsiniz. Resim olarak gönderilen davetiyelerde ise yeni bir görsel hazırlayıp yeniden göndermeniz gerekir."),
       ("Yaşlı misafirler dijital davetiyeyi açabilir mi?", "WhatsApp kullanabilen herkes linke dokunarak davetiyeyi açabilir; ayrıca uygulama yüklemesi gerekmez. Telefon kullanmayan ya da davetiyeyi elden almak isteyecek misafirleriniz varsa onlar için birkaç kâğıt davetiye bastırmak ya da telefonla davet etmek en güzel çözümdür.")]),
 dict(slug="dugun-davetiyesi-sozleri", kisa="Düğün davetiyesi sözleri", tur="Düğün",
  title="Düğün Davetiyesi Sözleri: 48 Kısa, Anlamlı ve Dualı Örnek | LaVie",
  desc="48 düğün davetiyesi sözü: kısa, klasik, dualı, modern, aile ağzından ve esprili örnekler. Tek tıkla kopyalayın, dijital düğün davetiyenize ekleyin.",
  guncel=("2026-10-19", "19 Ekim 2026"),
  cta=("Seçtiğiniz sözle düğün davetiyenizi hazırlayın", "Sözü kopyalayın, LaVie'de “Davet notu” alanına yapıştırın; zarfı açılan, müzikli, konumlu ve katılım formlu dijital düğün davetiyenizde anında görün. 500 TL, tek seferlik."),
  ilgili=[("davetiye-sozu-olusturucu","Davetiye sözü oluşturucu"),("davetli-listesi","Davetli listesi aracı"),("dugun-geri-sayim","Düğün geri sayım")],
  h1=("Düğün Davetiyesi", "Sözleri"),
  giris="Davetiyedeki birkaç cümle, misafirinizin düğününüzle ilgili ilk izlenimidir. Aşağıda farklı tarzlarda 48 düğün davetiyesi sözü bulacaksınız. Beğendiğinizi kopyalayabilir, isimleri ve ayrıntıları kendinize göre değiştirebilirsiniz.",
  bolumler=[
   ("Kısa düğün davetiyesi sözleri", ["Davetiyeniz sade bir tasarıma sahipse ya da tek satırlık bir cümle istiyorsanız kısa sözler en iyi seçimdir."],
    ["Bir ömür boyu sürecek mutluluğumuza sizi de bekliyoruz.",
     "En güzel günümüzde yanımızda olun.",
     "Hayatımızı birleştiriyoruz; sevincimize ortak olmanızı dileriz.",
     "İki gönül, tek yol. Düğünümüze davetlisiniz.",
     "Mutluluğumuzu sizinle paylaşmak istiyoruz.",
     "Bu güzel günde sizi de aramızda görmek isteriz.",
     "Evet dedik! Düğünümüzde sizi bekliyoruz.",
     "Sevgimizi bir ömre taşıdığımız günde yanımızda olun."], None),
   ("Klasik ve resmi düğün davetiyesi sözleri", ["Aile büyüklerinin de okuyacağı, geleneksel bir dil tercih ediyorsanız bu sözler uygundur."],
    ["Ailelerimizin hayır dualarıyla hayatımızı birleştiriyoruz. Bu mutlu günümüzde sizleri de aramızda görmekten onur duyarız.",
     "Evlatlarımızın mutluluğunu sizlerle paylaşmak istiyoruz. Düğün törenimize teşriflerinizi rica ederiz.",
     "Bir ömür boyu sürecek yolculuğumuzun ilk adımında, dualarınız ve varlığınızla yanımızda olmanızı dileriz.",
     "Hayatımızın en anlamlı gününde sizleri de aramızda görmekten mutluluk duyarız.",
     "Sevgi ve saygıyla kurduğumuz yuvanın ilk gününe şahitlik etmeniz dileğiyle.",
     "Mutluluğumuzu paylaşmak üzere düğün törenimize sizleri de davet etmekten onur duyarız.",
     "Allah'ın izni ve ailelerimizin rızasıyla evleniyoruz. Bu mutlu günümüzde sizleri de aramızda görmek isteriz.",
     "Bir yastıkta kocamaya niyet ettiğimiz bu günde dualarınızı bekliyoruz."], None),
   ("Dualı ve manevi düğün davetiyesi sözleri", ["Dini nikâh, mevlit ya da dua ile başlayan bir düğün planlıyorsanız davetiyede de bu manevi havayı yansıtan sözler tercih edebilirsiniz."],
    ["Rabbimin takdiri ve ailelerimizin duasıyla kurduğumuz yuvanın ilk gününde sizleri de aramızda görmek isteriz.",
     "Hayırlı bir yuva kurmak niyetiyle çıktığımız bu yolda dualarınızla yanımızda olmanızı rica ederiz.",
     "Allah'ın izniyle birleşen hayatlarımızın ilk adımında sizleri de sevincimize ortak etmek isteriz.",
     "Sevgi ve merhamet üzerine kurmaya niyet ettiğimiz yuvamız için dualarınızı ve varlığınızı bekliyoruz.",
     "Nikâhımızın hayırlara vesile olması dileğiyle, bu mübarek günümüzde sizleri de aramızda görmekten onur duyarız.",
     "Bir ömür boyu birbirimize yoldaş olmaya niyet ettik. Bu güzel niyetimize âmin demeniz için sizleri de bekliyoruz.",
     "Rabbim yuvamızı huzurla doldursun diye dua ederken bu dualara sizin de katılmanızı isteriz.",
     "Hayırlı bir başlangıç için dualarınızı esirgemeyin; düğün merasimimize teşriflerinizi bekleriz."], None),
   ("Modern ve romantik düğün davetiyesi sözleri", ["Daha kişisel ve duygusal bir dil, özellikle genç çiftlerin davetiyelerinde çok sevilir."],
    ["İki ayrı hikâye bu akşam tek bir masalda buluşuyor. Masalımızın ilk sayfasında sizi de görmek istiyoruz.",
     "Birlikte gülmeye, birlikte yaşlanmaya karar verdik. Bu kararı sizinle kutlamak istiyoruz.",
     "Aşkımızın en güzel kutlamasında yanımızda olmanız bizi çok mutlu edecek.",
     "Yıllar önce tanıştık, bugün bir ömre söz veriyoruz. Bu anı sizinle paylaşmak istiyoruz.",
     "Hayat birlikte daha güzel. Bunu kutlarken sizi de aramızda istiyoruz.",
     "Kalplerimizin aynı ritimde attığı bu günde dans pistinde sizi bekliyoruz.",
     "Sonsuza kadar sürecek bir 'evet' için sizi de bekliyoruz.",
     "En güzel hikâyemizin başladığı gün; sevdiklerimizle birlikte olmak istiyoruz."], None),
   ("Aile ağzından düğün davetiyesi sözleri", ["Davetiyeyi anne ve babalar adına yazmak, özellikle geniş ailelerde sıcak bir etki bırakır."],
    ["Kızımız Elif ile oğlumuz Burak'ın mutluluğuna ortak olmanızı dileriz.",
     "Evlatlarımızı dünya evine uğurlarken sevincimizi sizlerle paylaşmak istiyoruz.",
     "Yılmaz ve Demir aileleri olarak çocuklarımızın düğün törenine sizleri de davet ediyoruz.",
     "Bir ömür boyu mutluluk dilediğimiz evlatlarımızın düğününde varlığınız bizi onurlandıracaktır.",
     "Gözümüzün nuru evlatlarımızın en mutlu gününde aramızda olmanızı rica ederiz.",
     "İki ailenin tek bir aile olduğu bu güzel günde sizleri de bekliyoruz.",
     "Mutluluklarına şahit olmanız dileğiyle, düğünümüze teşrif etmenizi rica ederiz.",
     "Çocuklarımızın kurduğu yuvanın ilk gününde dualarınızla yanımızda olun."], None),
   ("Esprili ve eğlenceli düğün davetiyesi sözleri", ["Yakın arkadaş çevresine hitap eden ya da eğlenceli bir düğün planlıyorsanız biraz mizah iyi gider."],
    ["Sonunda evleniyoruz! Annemizin de sizin de sorularına son veriyoruz.",
     "Pasta bizden, dans sizden. Düğünümüzde görüşmek üzere!",
     "Kumandayı paylaşmaya karar verdik. Bu cesur kararı kutlamaya bekleriz.",
     "Bekârlığa veda ediyoruz; vedalaşmaya siz de gelin.",
     "Halay başı aranıyor! Başvurular düğün gecesi kabul edilecektir.",
     "Bu sefer gerçekten oluyor. Takvimlerinize not alın!",
     "Biz evleniyoruz, siz eğleniyorsunuz. Adil bir anlaşma.",
     "Sizsiz olmaz; masanız hazır, ayakkabılarınızı dans için seçin."], None),
   ("Davetiye metnine eklenebilecek notlar", ["Davetiyenin altına eklenen kısa notlar misafirlerinize yol gösterir. LaVie davetiyelerinde bu notları katılım formunun hemen üstüne ekleyebilirsiniz."],
    None, ["Çocuklarımıza iyi uykular dileriz.", "Lütfen katılım durumunuzu düğünden bir hafta önce bildiriniz.", "Davetiyemiz kişiye özeldir.", "Kıyafet önerisi: şık ve açık renkler.", "Otopark mekânın arka girişindedir."]),
   ("Düğün davetiyesine neler yazılmalı?", ["İyi bir düğün davetiyesinde şu bilgiler eksiksiz yer almalıdır. Dijital davetiyede bunlar ayrı bölümlerde düzenli görünür, misafir aradığını hemen bulur."],
    None, ["Gelin ve damadın adları", "İsteğe bağlı olarak ailelerin adları", "Tarih, gün ve saat", "Mekânın adı ve açık adresi", "Kısa bir davet sözü", "Varsa program akışı (nikâh, yemek, eğlence)", "Katılım bildirme (LCV) yöntemi ve tarihi"]),
  ],
  sss=[("Düğün davetiyesine en çok hangi söz yazılır?", "En çok tercih edilenler 'Hayatımızın en güzel gününde sizleri de aramızda görmekten mutluluk duyarız' gibi sade ve sıcak cümlelerdir. Aile büyüklerine de hitap ettiği için geniş davetli listelerinde güvenli bir seçimdir."),
       ("Davetiye sözü ne kadar uzun olmalı?", "Bir ya da iki cümle yeterlidir. Asıl bilgiler (tarih, saat, mekân) ayrıca yer aldığı için davet sözünün kısa ve akılda kalıcı olması daha etkilidir."),
       ("Dijital davetiyede de bu sözleri kullanabilir miyim?", "Evet. LaVie'de sözü 'Davet notu' alanına yapıştırmanız yeterli; yazdığınız anda telefondaki önizlemede görünür ve sonradan panelinizden değiştirebilirsiniz."),
       ("Davetiyede gelinin adı mı damadın adı mı önce yazılır?", "Kesin bir kural yoktur. Yaygın kullanımda gelinin adı önce yazılır; aile adları kullanılıyorsa kız ve erkek tarafı aynı düzende sıralanır. Önemli olan iki ailenin de bu sıralamayı benimsemesidir; dijital davetiyede isimlerin sırasını dilediğiniz zaman değiştirebilirsiniz."),
       ("Düğüne çocuk getirilmemesi davetiyede kibarca nasıl belirtilir?", "Doğrudan yasak dili yerine nazik bir not tercih edin: 'Çocuklarımıza iyi uykular dileriz' ya da 'Bu gece yalnızca yetişkin misafirlerimizi ağırlayacağız' gibi. Notu davet sözünün altına ayrı bir satır olarak eklemek, sözün sıcaklığını bozmadan mesajı iletir."),
       ("Davet sözüne kendi hikâyemizi yazabilir miyiz?", "Elbette. Tanışma yılınız, ilk buluştuğunuz şehir ya da ortak bir esprinizle başlayan bir cümle davetiyeyi kişisel kılar. İsterseniz ücretsiz davetiye sözü oluşturucuyla isimlerinize özel taslaklar üretip üzerinde değişiklik yapabilirsiniz.")]),

 dict(slug="kina-davetiyesi-sozleri", kisa="Kına davetiyesi sözleri", tur="Kına",
  title="Kına Davetiyesi Sözleri: 30 Duygusal, Kısa ve Eğlenceli Örnek | LaVie",
  desc="Kına gecesi davetiyesi için 30 söz: duygusal, geleneksel, kısa, eğlenceli ve gelinin ağzından. Kopyalayın, dijital kına davetiyenize tek tıkla ekleyin.",
  guncel=("2026-10-20", "20 Ekim 2026"),
  cta=("Seçtiğiniz sözle kına davetiyenizi hazırlayın", "Sözü kopyalayın, LaVie'de “Davet notu” alanına yapıştırın; bindallı renklerine uygun, zarfı açılan, müzikli ve katılım formlu dijital kına davetiyenizde anında görün. 500 TL, tek seferlik."),
  ilgili=[("davetiye-sozu-olusturucu","Davetiye sözü oluşturucu"),("davetli-listesi","Davetli listesi aracı"),("tarihi-kaydet-mesaji","Tarihi kaydedin mesajı"),("dugun-geri-sayim","Düğün geri sayım")],
  h1=("Kına Davetiyesi", "Sözleri"),
  giris="Kına gecesi, gelinin baba evinden uğurlandığı hem hüzünlü hem neşeli bir gecedir. Davetiyedeki söz de bu duyguyu taşımalı. Aşağıdaki örnekleri olduğu gibi kullanabilir ya da kendinize göre değiştirebilirsiniz.",
  bolumler=[
   ("Duygusal kına davetiyesi sözleri", ["Gelinin ailesinden uğurlanışını anlatan sözler kına gecesinin ruhuna en çok yakışanlardır."],
    ["Kızımızı baba evinden uğurlarken bu anlamlı gecede yanımızda olmanızı dileriz.",
     "Ellerimize kına, gönlümüze sevinç yakacağımız gecede sizi de bekliyoruz.",
     "Bir kız çocuğunun gelinliğe uzandığı bu gecede dualarınızla yanımızda olun.",
     "Annemizin gözyaşı, babamızın gururu; kına gecemizde siz de olun.",
     "Yuvamızdan yeni bir yuvaya uğurladığımız kızımızın kına gecesine davetlisiniz.",
     "Kınamız yakılırken sevdiklerimizi yanımızda görmek istiyoruz."], None),
   ("Geleneksel kına davetiyesi sözleri", ["Aile büyüklerinin ve komşuların da okuyacağı davetiyelerde geleneksel bir dil tercih edilir."],
    ["Kızımızın kına gecesinde sizleri de aramızda görmekten mutluluk duyarız.",
     "Hayırlı bir yuvanın ilk adımı olan kına gecemize teşriflerinizi rica ederiz.",
     "Gelinimizin kınasını birlikte yakmak üzere sizleri de davet ediyoruz.",
     "Ailelerimizin hayır dualarıyla kına gecemizi kutluyoruz. Varlığınız bizi mutlu edecek.",
     "Bu güzel gecede türkülerimize, dualarımıza ortak olmanızı dileriz."], None),
   ("Kısa kına davetiyesi sözleri", ["Sade tasarımlar ve hikâye paylaşımları için tek satırlık sözler:"],
    ["Kınamız var, sizi de bekleriz!",
     "Bu gece kına, yarın düğün. Bu gece bizimle olun.",
     "Ellerimiz kınalı, gönlümüz sizinle.",
     "Kına gecemizde sizi aramızda görmek isteriz.",
     "Bindallılar hazır, sıra sizde!",
     "Kınalı ellerle mutluluğa ilk adım."], None),
   ("Eğlenceli kına davetiyesi sözleri", ["Arkadaş ağırlıklı, temalı ya da eğlenceli bir kına planlıyorsanız:"],
    ["Halaylar, türküler ve bolca kahkaha. Kına gecemizde dans etmeye hazır olun!",
     "Gelin ağlatmaya değil, gelinle eğlenmeye geliyoruz!",
     "Bu gece kına yakılacak, pist yanacak. Kaçırmayın!",
     "Bekârlığın son gecesi, eğlencenin ilk gecesi.",
     "Kına bizden, eğlence sizden. Görüşmek üzere!",
     "Kınayı yakarız, sizi de beklerken çayı demleriz."], None),
   ("Gelinin ağzından kına davetiyesi sözleri", ["Davetiyeyi gelin kendi adına gönderiyorsa, özellikle arkadaşlarına ve kuzenlerine, birinci tekil ağızdan yazılmış samimi bir söz daha sıcak durur:"],
    ["Avucuma kına, kalbime sevinç yakılacak; o gece yanımda olmanı çok isterim.",
     "Baba evindeki son gecemde en sevdiklerimle olmak istiyorum. Kınama bekliyorum.",
     "Yıllardır her anımı paylaştığın gibi kına gecemi de benimle paylaş.",
     "Bindallımı giyip ağlayacağım, sonra da sabaha kadar oynayacağım. Sen de gel!",
     "Kınam yakılırken elimi tutacak dostlarımı arıyorum; ilk sen geldin aklıma.",
     "Annemin dualarıyla, dostlarımın kahkahalarıyla uğurlanmak istiyorum. Kına gecemde buluşalım.",
     "Bir avuç kına, bir ömürlük hatıra. O hatırada sen de ol."], None),
   ("Kına davetiyesine eklenebilecek notlar", ["Kına gecelerinde sık kullanılan notlar. LaVie'de katılım formunun üstüne ekleyebilirsiniz:"],
    None, ["Bindallı ya da kına kıyafetinizle gelebilirsiniz.", "Çocuklarımıza iyi uykular dileriz.", "Lütfen katılım durumunuzu bir hafta önce bildiriniz.", "Gece kadınlara özeldir."]),
  ],
  sss=[("Kına davetiyesi ne zaman gönderilir?", "Genellikle kına gecesinden 2-4 hafta önce gönderilir. Düğün davetiyesiyle birlikte de gönderilebilir."),
       ("Kına ve düğün için ayrı davetiye gerekir mi?", "Farklı gün ya da mekânda yapılıyorsa ayrı davetiye misafirlerin karıştırmasını önler. Aynı tasarımı seçerek iki davetiyeyi birbirine uyumlu yapabilirsiniz."),
       ("Kına davetiyesinde neler yazmalı?", "Gelinin ve ailenin adı, tarih, saat, adres ve kısa bir davet sözü yeterlidir. Kıyafet önerisi gibi notlar da eklenebilir."),
       ("Kına davetiyesini kim gönderir: gelin mi, aile mi?", "Geleneksel kınalarda davet genellikle gelinin ailesi adına yapılır ve sözde “kızımız” gibi ifadeler kullanılır. Arkadaş ağırlıklı kınalarda gelinin kendi ağzından yazılmış samimi bir söz de tercih edilebilir. İki gruba da aynı davetiyeyi gönderecekseniz aile adına yazılmış, sıcak bir dil herkese uyar."),
       ("Kına davetiyesi WhatsApp'tan gönderilebilir mi?", "Evet. Dijital kına davetiyesi bir bağlantı olarak WhatsApp'tan gönderilir; misafir bağlantıya dokunduğunda davetiye açılır, konuma tek dokunuşla yol tarifi alır ve katılım durumunu formdan bildirir. Büyükler için kısa ve nazik bir eşlik mesajı eklemek iyi olur; örnek mesajlar rehberimizdeki WhatsApp'tan davetiye gönderme yazısında yer alıyor.")]),

 dict(slug="nisan-davetiyesi-sozleri", kisa="Nişan davetiyesi sözleri", tur="Nişan",
  title="Nişan Davetiyesi Sözleri: 33 Resmi, Romantik ve Kısa Örnek | LaVie",
  desc="Nişan davetiyesi için 33 söz: resmi, romantik, kısa, modern ve aile ağzından. Davetiyede ne yazılır, kimin adı geçer? Kopyalayıp hemen kullanın.",
  guncel=("2026-10-21", "21 Ekim 2026"),
  cta=("Seçtiğiniz sözle nişan davetiyenizi hazırlayın", "Sözü kopyalayın, LaVie'de “Davet notu” alanına yapıştırın; iki ailenin adı, yüzük töreni saati ve konumuyla zarfı açılan, müzikli ve katılım formlu dijital nişan davetiyeniz anında hazır. 500 TL, tek seferlik."),
  ilgili=[("davetiye-sozu-olusturucu","Davetiye sözü oluşturucu"),("davetli-listesi","Davetli listesi aracı"),("tarihi-kaydet-mesaji","Tarihi kaydedin mesajı"),("2027-dugun-takvimi","2027 düğün takvimi")],
  h1=("Nişan Davetiyesi", "Sözleri"),
  giris="Nişan, iki ailenin bir araya geldiği ve çiftin birbirine resmen söz verdiği ilk büyük adımdır. Davetiyedeki sözün de bu ciddiyeti ve sevinci birlikte taşıması güzel olur. İşte farklı tarzlarda 33 örnek ve davetiyeye neler yazılacağına dair kısa bir kontrol listesi.",
  bolumler=[
   ("Resmi nişan davetiyesi sözleri", ["Aile büyüklerinin davetli olduğu nişanlar için:"],
    ["Ailelerimizin uygun görmesiyle hayatımızı birleştirmeye ilk adımı atıyoruz. Nişan törenimizde sizleri de aramızda görmekten mutluluk duyarız.",
     "Evlatlarımızın nişan törenine teşriflerinizi rica ederiz.",
     "Yüzüklerimizi takacağımız bu özel günde dualarınızla yanımızda olmanızı dileriz.",
     "Hayırlı bir başlangıcın ilk adımında sizleri de aramızda görmek isteriz.",
     "İki ailenin bir araya geldiği bu güzel günde sizleri de bekliyoruz.",
     "Nişan törenimize katılarak bizleri onurlandırmanızı rica ederiz."], None),
   ("Romantik nişan davetiyesi sözleri", ["Daha kişisel ve sıcak bir dil isteyen çiftler için:"],
    ["Sevgimizi yüzüklerle taçlandırıyoruz. Bu mutlu anımızda yanımızda olun.",
     "Bir ömre uzanan yolun başındayız; ilk adımımızı sizinle atmak istiyoruz.",
     "Kalbimiz çoktan evet dedi, şimdi sıra yüzüklerde.",
     "Aşkımıza ilk resmi imzayı atıyoruz. Bu güzel anı sizinle paylaşmak istiyoruz.",
     "Birlikte geçecek bir ömrün ilk sözünü veriyoruz.",
     "Hikâyemizin yeni sayfasını sevdiklerimizle açmak istiyoruz."], None),
   ("Kısa nişan davetiyesi sözleri", ["Tek satırlık, sade sözler:"],
    ["Nişanlanıyoruz! Sizi de bekliyoruz.",
     "Yüzükler takılıyor, mutluluğumuza ortak olun.",
     "Bir söz, iki yüzük, sonsuz mutluluk.",
     "Nişan törenimize davetlisiniz.",
     "Mutluluğumuzu sizinle paylaşmak istiyoruz.",
     "İlk adımımızda yanımızda olun."], None),
   ("Aile ağzından nişan davetiyesi sözleri", ["Davetiyeyi aileler adına göndermek isteyenler için:"],
    ["Kızımız ile oğlumuzun nişan törenine sizleri de davet ediyoruz.",
     "Evlatlarımızın mutluluğunu paylaşmak üzere nişan törenimize bekleriz.",
     "Çocuklarımızın hayırlı bir yuvaya ilk adımında dualarınızla yanımızda olun.",
     "İki aile olarak bu sevinçli günümüzü sizlerle paylaşmak istiyoruz.",
     "Nişanlarına şahitlik etmeniz dileğiyle, varlığınız bizi onurlandıracaktır.",
     "Sevincimize ortak olmanızı dileriz.",
     "Yüzüklerini takacağımız evlatlarımız için dualarınızı bekliyoruz."], None),
   ("Modern ve samimi nişan davetiyesi sözleri", ["Davetlilerin çoğu arkadaşlarınızsa ya da daha rahat bir kutlama planlıyorsanız, gündelik dile yakın sözler daha içten durur:"],
    ["Uzun zamandır beklenen haber geldi: nişanlanıyoruz! Bu akşam bizimle kutlayın.",
     "Önce bir kahveyle başladı, şimdi yüzüklerle devam ediyor. Nişanımızda görüşmek üzere.",
     "Soru soruldu, cevap evet. Sıra sizi aramızda görmekte.",
     "Yüzükler hazır, müzik hazır, tek eksik sizsiniz.",
     "Bir hayatı paylaşmaya karar verdik; ilk kutlamayı sizinle yapmak istiyoruz.",
     "Nişanlı olarak ilk fotoğrafımızda sizin de olmanızı isteriz.",
     "Söz verdik, yüzüğü takıyoruz. Gelin, bu mutluluğu birlikte büyütelim.",
     "Takvimlerinizi işaretleyin: el ele verdiğimiz günde sizi de bekliyoruz."], None),
   ("Nişan davetiyesinde neler yazmalı?", ["Söz kadar önemli olan, misafirin aklında soru bırakmamaktır. Nişan davetiyesinde şu bilgilerin bulunması yeterlidir:"],
    None, ["Çiftin adları; isterseniz iki ailenin soyadları ya da anne-baba adları",
           "Tarih ve saat; yüzük töreni ayrı bir saatteyse o saati de belirtin",
           "Mekânın adı ve açık adresi; dijital davetiyede tek dokunuşla yol tarifi",
           "Kısa bir davet sözü (yukarıdaki örneklerden biri)",
           "Katılım bildirimi: hangi tarihe kadar ve nasıl bildirileceği",
           "Gerekiyorsa kıyafet önerisi, çocuklarla ilgili not ya da otopark bilgisi"]),
  ],
  sss=[("Nişan davetiyesi ne zaman gönderilir?", "Genellikle nişandan 2-4 hafta önce gönderilir. Kısa sürede planlanan nişanlarda dijital davetiye aynı gün ulaştığı için büyük kolaylık sağlar."),
       ("Nişan davetiyesinde aile isimleri yazılmalı mı?", "Zorunlu değildir ama nişan iki ailenin buluşması olduğu için aile isimlerini yazmak yaygın ve şık bir tercihtir."),
       ("Nişan ve düğün davetiyesi aynı tasarımda olabilir mi?", "Evet. Aynı tasarımı iki davetiyede de kullanmak bütünlük sağlar; LaVie'de davet türünü değiştirdiğinizde başlık kendiliğinden güncellenir."),
       ("Nişan davetiyesini kim gönderir?", "Geleneksel nişanlarda davet çoğunlukla kız tarafı ya da iki aile adına yapılır ve sözde “evlatlarımız” gibi ifadeler kullanılır. Çiftin kendi düzenlediği, arkadaş ağırlıklı nişanlarda ise davetin çiftin ağzından yazılması daha doğal durur. Önemli olan iki ailenin de bu konuda önceden anlaşmasıdır."),
       ("Nişan davetiyesi WhatsApp'tan gönderilebilir mi?", "Evet. Dijital nişan davetiyesi tek bir bağlantıdır; WhatsApp'tan gönderildiğinde misafir bağlantıya dokunup davetiyeyi açar, konuma yol tarifi alır ve katılımını formdan bildirir. Aile büyükleri için bağlantının üstüne kısa, nazik bir mesaj eklemek iyi olur."),
       ("Nişan davetiyesine söz kesimi ya da yüzük töreni yazılır mı?", "Yüzük töreni nişanın kendisidir; ayrıca belirtmek isterseniz “Yüzük töreni saat 20.00'de” gibi bir not ekleyebilirsiniz. Söz kesimi ayrı bir gün yapılıyorsa onun için ayrı bir söz davetiyesi göndermek karışıklığı önler.")]),

 dict(slug="lcv-nedir", kisa="LCV nedir?", tur="Düğün",
  guncel=("2026-10-22", "22 Ekim 2026"),
  ilgili=[("davetli-listesi","Davetli listesi aracı"),("masa-plani","Düğün masa planı"),("tarihi-kaydet-mesaji","Tarihi kaydedin mesajı"),("dugun-geri-sayim","Düğün geri sayım")],
  cta=("LCV'yi telefonla değil, davetiyenizle toplayın", "LaVie dijital davetiyenizde katılım formu hazır gelir: misafir adını ve kaç kişi geleceğini yazar, yanıt anında panelinize düşer, listeyi Excel'e aktarırsınız. 500 TL, tek seferlik."),
  title="LCV Nedir, Açılımı Ne? Davetiyede LCV Nasıl Yazılır | LaVie",
  desc="LCV açılımı: Lütfen Cevap Veriniz. Davetiyede LCV nasıl yazılır, misafir nasıl cevap verir, son tarih ne olmalı? Hazır LCV ve hatırlatma mesajı örnekleri.",
  h1=("LCV", "nedir?"),
  giris="Davetiyelerin altında sık sık gördüğünüz 'LCV' kısaltması, 'Lütfen Cevap Veriniz' anlamına gelir. Fransızcadaki RSVP (répondez s'il vous plaît) ifadesinin Türkçe karşılığıdır. Davet sahibinin, misafirden gelip gelmeyeceğini bildirmesini rica ettiğini gösterir.",
  bolumler=[
   ("LCV neden önemli?", ["Düğün, nişan ya da kına gibi kalabalık davetlerde kaç kişinin geleceğini bilmek; salon, masa düzeni, yemek ve ikram sayısını belirlemek için gereklidir. Fazla sipariş israfa, eksik sipariş ise misafirlerin mağdur olmasına yol açar.",
     "LCV aynı zamanda misafire karşı bir nezakettir: davetin ciddi ve planlı olduğunu, katılımının önemsendiğini gösterir."], None, None),
   ("Davetiyede LCV nasıl yazılır?", ["Klasik kâğıt davetiyelerde LCV genellikle davetiyenin alt köşesine, bir veya iki telefon numarasıyla yazılır. Örnekler:"],
    ["LCV: Ayşe Yılmaz 0532 000 00 00",
     "Katılım durumunuzu 1 Haziran'a kadar bildirmenizi rica ederiz.",
     "Lütfen katılım durumunuzu düğünden bir hafta önce bildiriniz.",
     "Gelip gelemeyeceğinizi bize bildirirseniz çok seviniriz."], None),
   ("LCV toplamanın zorlukları", ["Telefonla LCV toplamak yüzlerce davetlide çok zaman alır. Mesajlar karışır, kimin kaç kişiyle geleceği not edilmeyi unutulur, son hafta herkes tek tek aranır."],
    None, ["Yanıtlar farklı kişilere (anne, baba, çift) dağınık gelir", "Kaç kişi gelineceği çoğu zaman belirsiz kalır", "Yanıt vermeyenleri takip etmek zordur", "Son dakika değişiklikleri listeye işlenmez"]),
   ("Dijital davetiyede LCV nasıl çalışır?", ["Dijital davetiyede LCV bir form olarak davetiyenin içindedir. Misafir davetiyeyi açtığında adını yazar, gelip gelmeyeceğini ve kaç kişi olacağını iki dokunuşla bildirir. Yanıt anında davet sahibinin paneline düşer.",
     "LaVie davetiyelerinde panelinizde gelecek ve gelemeyecek kişi sayılarını, toplam kişi sayısını ve isim listesini canlı görürsünüz; listeyi tek tuşla Excel'e aktarıp salon ve catering firmasıyla paylaşabilirsiniz."], None, None),
   ("LCV için son tarih ne olmalı?", ["Salon ve catering firmaları genellikle kesin sayıyı düğünden 7-10 gün önce ister. LCV son tarihini bundan birkaç gün öncesine koymak, yanıt vermeyenlere hatırlatma yapmak için size zaman kazandırır."], None, None),
   ("Yanıt vermeyenlere LCV hatırlatma mesajı örnekleri", ["Son tarih yaklaştığında yanıt vermeyen misafirlere kısa ve nazik bir hatırlatma göndermek yeterlidir. Suçlayıcı değil, davet eden bir dil kullanın; davetiye bağlantısını mesajın altına yeniden ekleyin:"],
    ["Merhaba, düğünümüz için hazırlıklar hızlandı. Katılım durumunuzu davetiyedeki formdan bu hafta içinde bildirirseniz çok seviniriz.",
     "Sevgili misafirimiz, masa düzenini tamamlamak üzereyiz. Gelip gelemeyeceğinizi ve kaç kişi olacağınızı bize iletebilir misiniz?",
     "Küçük bir hatırlatma: Kına gecemiz için katılım yanıtlarını cuma gününe kadar topluyoruz. Sizi aramızda görmeyi çok isteriz.",
     "Merhaba, yoğunlukta gözden kaçmış olabilir diye yazıyoruz. Davetiyemize aşağıdaki bağlantıdan ulaşıp katılım durumunuzu iki dokunuşla bildirebilirsiniz.",
     "Değerli büyüğümüz, nişanımızda sizi de aramızda görmek isteriz. Gelebilecekseniz kısa bir mesajla haber vermeniz yeterli."], None),
   ("Misafir olarak LCV'ye nasıl cevap verilir?", ["Davetiyede LCV gördüyseniz, son tarihi beklemeden kısa bir yanıt vermek en nazik davranıştır. Gelecekseniz kaç kişi olacağınızı mutlaka yazın; davetiyede adı geçmeyen birini getirmek istiyorsanız önce davet sahibine sorun. Gelemeyecekseniz bunu da bildirin; sessiz kalmak, davet sahibinin sizi gelecek gibi saymasına yol açabilir."],
    ["Davetiniz için çok teşekkür ederiz, eşimle birlikte 2 kişi olarak katılacağız.",
     "Bu güzel gününüzde yanınızda olmayı çok isterdik ama o tarihte şehir dışında olacağız. Şimdiden mutluluklar dileriz.",
     "Davetinizi aldık, çok sevindik! Ben tek başıma geleceğim; görüşmek üzere.",
     "Katılmayı çok istiyoruz ama programımız henüz kesinleşmedi. En geç bu hafta sonu kesin haber vereceğiz."], None),
  ],
  sss=[("LCV açılımı nedir?", "LCV, 'Lütfen Cevap Veriniz' ifadesinin kısaltmasıdır. Uluslararası karşılığı RSVP'dir."),
       ("LCV'ye cevap vermek zorunlu mu?", "Zorunlu değildir ama nezaket gereği beklenir. Davet sahibinin hazırlık yapabilmesi için gelip gelmeyeceğinizi bildirmeniz önemlidir."),
       ("Dijital davetiyede LCV nasıl toplanır?", "Davetiyenin içindeki katılım formuyla. Misafir formu doldurur, yanıt davet sahibinin paneline anında düşer; telefonla tek tek aramaya gerek kalmaz."),
       ("LCV ile RSVP arasında fark var mı?", "Anlam olarak fark yoktur. RSVP Fransızca “répondez s'il vous plaît” ifadesinin, LCV ise Türkçe “Lütfen Cevap Veriniz” ifadesinin kısaltmasıdır. Türkçe davetiyelerde LCV yazmak daha anlaşılırdır."),
       ("LCV'ye cevap vermeyen misafir sayılmalı mı?", "Kesin sayıyı salona bildirmeden önce yanıt vermeyenlere bir kez nazikçe hatırlatma yapın. Yine de dönüş olmazsa, yakın akraba ve arkadaşları gelecek, uzak tanıdıkları gelmeyecek gibi düşünmek pratik bir yaklaşımdır; son kararı salonunuzun esneklik payına göre verin."),
       ("Davetiyeye kaç LCV numarası yazılmalı?", "Bir ya da iki numara yeterlidir; genellikle gelin ve damat tarafından birer kişi yazılır. Daha fazla numara, yanıtların dağılmasına yol açar. Dijital davetiyede numara yazmak yerine katılım formunu kullanırsanız bütün yanıtlar tek bir listede toplanır.")]),

 dict(slug="davetiye-ne-zaman-gonderilir", kisa="Davetiye ne zaman gönderilir?", tur="Düğün",
  guncel=("2026-11-28", "28 Kasım 2026"),
  ilgili=[("2027-dugun-takvimi","2027 düğün takvimi"),("tarihi-kaydet-mesaji","Tarihi kaydedin mesajı"),("davetli-listesi","Davetli listesi aracı"),("dugun-geri-sayim","Düğün geri sayım"),("tesekkur-mesaji-olusturucu","Teşekkür mesajı oluşturucu")],
  cta=("Davetiyenizi bugün hazırlayın, doğru günde gönderin", "LaVie dijital davetiyesi dakikalar içinde hazır olur; bağlantıyı istediğiniz gün WhatsApp'tan paylaşırsınız. Saat ya da mekân değişirse panelden düzeltirsiniz, katılım yanıtları anında listenize düşer. 500 TL, tek seferlik."),
  title="Davetiye Ne Zaman Gönderilir? Düğün, Nişan, Kına Takvimi | LaVie",
  desc="Düğün davetiyesi ne zaman gönderilir? Düğün, nişan ve kına için önerilen süreler, örnek takvim, LCV son tarihi ve hazır gönderim ve hatırlatma mesajları.",
  h1=("Davetiye ne zaman", "gönderilir?"),
  giris="Davetiyeyi çok erken göndermek unutulmasına, çok geç göndermek ise misafirlerin plan yapamamasına yol açar. Aşağıda düğün, nişan ve kına için önerilen zamanları ve dijital davetiyenin bu takvime getirdiği kolaylıkları bulacaksınız.",
  bolumler=[
   ("Düğün davetiyesi: 4-6 hafta önce", ["Düğün davetiyeleri genellikle düğünden 4-6 hafta önce gönderilir. Şehir dışından ya da yurt dışından gelecek misafirleriniz varsa 8 hafta öncesi daha uygun olur; böylece yol ve konaklama planı yapabilirler.",
     "Kâğıt davetiyede baskı ve dağıtım 2-4 hafta sürebildiği için hazırlığa düğünden 2-3 ay önce başlamak gerekir. Dijital davetiye ise aynı gün hazırlanıp tek mesajla herkese ulaşır."], None, None),
   ("Nişan ve söz davetiyesi: 2-4 hafta önce", ["Nişan ve söz genellikle daha dar bir çevreyle ve daha kısa sürede planlanır. 2-4 hafta önce göndermek yeterlidir."], None, None),
   ("Kına davetiyesi: 2-4 hafta önce", ["Kına davetiyesi çoğunlukla düğün davetiyesiyle birlikte ya da kınadan 2-4 hafta önce gönderilir. İki davet farklı yerlerde yapılıyorsa ayrı davetiye göndermek karışıklığı önler."], None, None),
   ("Örnek takvim", ["Bir düğün için davetiye takvimini şöyle planlayabilirsiniz:"],
    None, ["8 hafta önce: Davetli listesini netleştirin, telefon numaralarını toplayın", "6 hafta önce: Davetiyeyi hazırlayıp gönderin", "3 hafta önce: Yanıt vermeyenlere nazik bir hatırlatma yapın", "10 gün önce: LCV'yi kapatın, kesin sayıyı salona bildirin", "1 gün önce: Konum ve saat için kısa bir hatırlatma mesajı atın"]),
   ("Davetiyeyi erkenden göndermeniz gereken durumlar", ["Bazı durumlarda 4-6 haftalık süre yetmez; misafirlerinizin izin alması, bilet ya da otel ayırması gerekebilir. Bu durumlarda davetiyeyi 8 hafta önce göndermek, hatta önce kısa bir “tarihi kaydedin” mesajı atmak iyi olur."],
    None, ["Düğün yaz sezonunda ya da bir bayram tatiline denk geliyorsa: Misafirlerin tatil planı yapmadan önce haberdar olması gerekir", "Şehir dışında ya da başka bir ülkede yaşayan çok misafiriniz varsa: Yol ve konaklama için 2-3 ay önceden tarihi kaydedin mesajı atın", "Düğün başka bir şehirde, örneğin memlekette yapılıyorsa: Ulaşım planı için davetiyeyi 8 hafta önce gönderin", "Hafta içi bir güne düğün yapıyorsanız: Misafirlerin izin alabilmesi için en az 6 hafta önce haber verin"]),
   ("Dijital davetiyenin takvime katkısı", ["Dijital davetiye anında ulaştığı için son dakika davetleri de mümkündür. Saat ya da mekân değişirse panelden düzeltirsiniz; herkesin elindeki link aynı kalır, bilgi anında güncellenir. Katılım yanıtları da panelinize düştüğü için 3. ve 10. gün adımlarını telefonla uğraşmadan halledersiniz."], None, None),
   ("Davetiyeyle birlikte gönderilecek mesaj örnekleri", ["Davetiye bağlantısını tek başına göndermek yerine üstüne kısa, kişisel bir mesaj yazmak daveti daha sıcak kılar. Aşağıdaki metinleri kendi isimlerinize göre uyarlayabilirsiniz:"],
    ["Merhaba, 14 Haziran'da evleniyoruz ve bu mutlu günümüzde sizi de aramızda görmek istiyoruz. Davetiyemiz aşağıdaki bağlantıda; katılım durumunuzu oradan bildirebilirsiniz.",
     "Sevgili ailemiz, kızımız Elif ile oğlumuz Can'ın düğününe sizleri davet etmekten onur duyarız. Davetiyemizi aşağıdaki bağlantıdan görebilirsiniz.",
     "Değerli büyüğümüz, nişanımızda duanız ve varlığınızla yanımızda olmanızı çok isteriz. Davetiyemiz ve konum bilgisi bağlantıda.",
     "Kızlar, kına gecemiz belli oldu! Tüm detaylar ve konum davetiyede; gelip gelemeyeceğinizi formdan iki dokunuşla bildirin.",
     "Merhaba, uzun zamandır beklediğimiz gün geliyor. Düğün davetiyemizi paylaşıyoruz; yol planınızı yapabilmeniz için erkenden göndermek istedik."], None),
   ("Düğünden bir gün önce hatırlatma mesajı örnekleri", ["Düğünden bir gün önce gönderilen kısa bir hatırlatma, misafirlerin saati ve konumu kolayca bulmasını sağlar. Davetiye bağlantısını yeniden eklemeniz yeterlidir; konum ve saat zaten içinde yer alır."],
    ["Yarın görüşüyoruz! Saat ve konum davetiyemizde; yol tarifi için aşağıdaki bağlantıya dokunmanız yeterli.",
     "Küçük bir hatırlatma: Düğünümüz yarın saat 19.00'da. Sizi aramızda görmek için sabırsızlanıyoruz.",
     "Kına gecemiz yarın akşam! Konum ve saat bilgisi davetiyede, şimdiden hepinize teşekkür ederiz."], None),
  ],
  sss=[("Düğün davetiyesi en geç ne zaman gönderilmeli?", "En geç düğünden 3 hafta önce gönderilmesi önerilir. Daha geç gönderilen davetiyelerde misafirlerin planları çakışabilir."),
       ("Davetiyeyi WhatsApp'tan göndermek ayıp mı?", "Artık oldukça yaygın. Özenli tasarlanmış bir dijital davetiye linki, kişisel bir mesajla gönderildiğinde saygılı ve şık bir davet olarak karşılanır. İsterseniz yaşlı büyükleriniz için birkaç kâğıt davetiye de bastırabilirsiniz."),
       ("Davetiyeyi gönderdikten sonra bilgi değişirse ne yapmalıyım?", "Kâğıt davetiyede herkese tek tek haber vermek gerekir. Dijital davetiyede bilgiyi panelden güncellemeniz yeterlidir; link değişmeden herkes yeni bilgiyi görür."),
       ("Davetiye çok erken gönderilirse ne olur?", "Düğünden 3 ay ya da daha önce gönderilen davetiye çoğu misafir tarafından unutulabilir. Tarihi erkenden duyurmak istiyorsanız önce kısa bir “tarihi kaydedin” mesajı atın, asıl davetiyeyi ise 4-8 hafta önce gönderin."),
       ("Düğün ve kına davetiyesi aynı anda gönderilebilir mi?", "Evet. İki davet aynı hafta içindeyse birlikte göndermek pratiktir. Ancak kına daha dar bir çevreyle yapılıyorsa kına davetiyesini yalnızca o misafirlere ayrı göndermek, kimin hangi davete çağrıldığı konusundaki karışıklığı önler."),
       ("Davetiyeyi günün hangi saatinde göndermek uygundur?", "Mesai saatleri dışında, akşamüstü ya da hafta sonu gündüz göndermek iyi bir tercihtir; misafirler mesajı sakin bir anda açıp davetiyeye göz atabilir. Gece geç saatlerde ve sabah çok erken göndermekten kaçının.")]),

 dict(slug="soz-davetiyesi-sozleri", kisa="Söz davetiyesi sözleri", tur="Söz",
  guncel=("2026-11-29", "29 Kasım 2026"),
  ilgili=[("davetiye-sozu-olusturucu","Davetiye sözü oluşturucu"),("davetli-listesi","Davetli listesi aracı"),("tarihi-kaydet-mesaji","Tarihi kaydedin mesajı"),("tesekkur-mesaji-olusturucu","Teşekkür mesajı oluşturucu")],
  cta=("Seçtiğiniz sözle söz davetiyenizi hazırlayın", "Sözü kopyalayın, LaVie'de “Davet notu” alanına yapıştırın; evinizin konumu, tören saati ve katılım formuyla zarfı açılan, müzikli dijital söz davetiyeniz hazır olsun. Kimin geleceğini panelden görür, ikramı ona göre hazırlarsınız. 500 TL, tek seferlik."),
  title="Söz Davetiyesi Sözleri: 36 Kısa, Resmi ve Romantik Örnek | LaVie",
  desc="Söz davetiyesi sözleri: kısa, resmi, romantik, aile ağzından, kız isteme ile aynı gün için 36 örnek, hazır davetiye notları ve davetiyeye yazılacak bilgiler.",
  h1=("Söz Davetiyesi", "Sözleri"),
  giris="Söz töreni, kız isteme sonrasında iki ailenin evliliğe ilk resmî onayını verdiği, yüzüklerin kırmızı kurdeleyle bağlanıp kesildiği samimi bir buluşmadır. Genellikle dar bir aile çevresiyle yapıldığı için davetiyesinin de sıcak ve içten olması yakışır. Aşağıda farklı tarzlarda 36 söz davetiyesi sözü, hazır davetiye notları ve davetiyenizi hazırlarken işinize yarayacak pratik bilgiler bulacaksınız.",
  bolumler=[
   ("Kısa söz davetiyesi sözleri", ["Tek satırlık bir cümle, özellikle telefondan gönderilen davetiyelerde hem şık hem okunaklı durur. İsimleri ve tarihi ayrıca yazacağınız için sözün kısa olması yeterlidir."],
    ["Kurdelemizi sizinle kesmek istiyoruz.",
     "Birbirimize söz veriyoruz; şahidimiz olur musunuz?",
     "Bir ömrün ilk sözü için sizi de aramızda bekliyoruz.",
     "Kalplerimiz anlaştı, şimdi sıra ailelerimizde. Söz törenimize davetlisiniz.",
     "Yüzüklerimiz bağlanırken yanımızda olun.",
     "Küçük bir tören, büyük bir mutluluk. Sizi de bekliyoruz."], None),
   ("Geleneksel ve resmi söz davetiyesi sözleri", ["Aile büyüklerine hitap eden, ölçülü ve saygılı bir dil tercih ediyorsanız bu cümleler uygun olur. Özellikle davetiyeyi ailelerin göndereceği durumlarda tercih edilir."],
    ["Ailelerimizin rızası ve büyüklerimizin hayır dualarıyla söz takıyoruz. Bu güzel günümüzde sizleri de aramızda görmekten mutluluk duyarız.",
     "Hayırlı bir yolun ilk adımını atarken dualarınızı ve varlığınızı bekliyoruz.",
     "Büyüklerimizin huzurunda birbirimize söz vereceğimiz bu anlamlı günde teşriflerinizi rica ederiz.",
     "İki ailenin gönül birliğini taçlandıracağımız söz törenimize sizleri de davet etmekten onur duyarız.",
     "Hayırlısıyla verilecek sözümüze şahitlik etmeniz bizi çok mutlu edecektir.",
     "Allah'ın izniyle başlayan bu yolda ilk sözümüzü veriyoruz; sevincimize ortak olmanızı dileriz."], None),
   ("Romantik söz davetiyesi sözleri", ["Davetiyeyi çift olarak kendi ağzınızdan yazmak istiyorsanız daha kişisel ve duygusal cümleler seçebilirsiniz."],
    ["Bir kurdelenin iki ucunda başlayan hikâyemiz, bugün aynı yüzükte buluşuyor.",
     "Seni seçtim, sen de beni. Şimdi bu sözü sevdiklerimizin önünde vermek istiyoruz.",
     "Birlikte kurduğumuz hayallerin ilk adımını sizinle paylaşmak istiyoruz.",
     "Gözlerimizle çoktan verdiğimiz sözü bu kez herkesin önünde veriyoruz.",
     "Aynı yöne bakmaya karar verdik. Bu kararın ilk kutlamasında yanımızda olun.",
     "Parmağımızdaki kurdele kesildiğinde, hikâyemizin en güzel bölümü başlayacak. O anı sizinle yaşamak istiyoruz."], None),
   ("Aile ağzından söz davetiyesi sözleri", ["Söz töreni çoğu zaman kız evinde, ailelerin ev sahipliğinde yapılır. Davetiyeyi anne ve babaların adına yazmak bu yüzden oldukça yerinde olur."],
    ["Kızımız Zeynep ile oğlumuz Emre'nin söz törenine sizleri de bekliyoruz.",
     "Evlatlarımızın mutluluğa attığı ilk adımda sevincimize ortak olmanızı dileriz.",
     "Aksoy ve Kaya aileleri olarak çocuklarımızın söz merasimine teşriflerinizi rica ederiz.",
     "Evimizin kapısını bu kez çok güzel bir haber için açıyoruz. Söz törenimizde aramızda olmanızı isteriz.",
     "Gönülden dilediğimiz bu birlikteliğin ilk sözünde dualarınızla yanımızda olun."], None),
   ("Samimi ve eğlenceli söz davetiyesi sözleri", ["Davetliler çoğunlukla yakın akrabalar ve dostlarsa biraz neşe katmaktan çekinmeyin."],
    ["Kahveler içildi, cevap 'evet' oldu! Şimdi sıra kurdele kesmekte.",
     "Tuzlu kahveyi içen damadımız sınavı geçti; söz törenine bekleriz!",
     "Kurdele makası hazır, çikolatalar paketlendi. Bir tek siz eksiksiniz.",
     "Resmen söz kesiyoruz! Bu tarihi anı kaçırmayın."], None),
   ("Kız isteme ile söz aynı gün yapılıyorsa", ["Birçok aile kız isteme ve söz törenini aynı akşam, tek bir buluşmada yapıyor. Böyle bir davetiyede iki adımı birlikte anan, sade ve saygılı bir cümle seçmek misafirlerin akşamın akışını baştan bilmesini sağlar."],
    ["Kız isteme ve söz merasimimizi aynı akşam, aile arasında yapıyoruz. Varlığınız bize mutluluk verir.",
     "Önce kahveler pişecek, sonra sözler verilecek. Bu güzel akşamda yanımızda olun.",
     "İzin istenecek, dualar edilecek, kurdele kesilecek; hepsi aynı akşam. Sizi de aramızda bekliyoruz.",
     "Bir fincan kahveyle başlayıp bir kurdeleyle taçlanacak akşamımıza sizleri de davet ediyoruz.",
     "Hayırlı bir niyetle kapımızı çalacak misafirlerimizi ağırlarken sizleri de yanımızda görmek isteriz."], None),
   ("Söz davetiyesi için hazır notlar", ["Davet sözünün altına ekleyeceğiniz kısa bir not, ev töreninde misafirlerin en çok merak ettiği soruları baştan yanıtlar. Dijital davetiyede bu notları katılım formunun üstündeki alana yazabilirsiniz."],
    ["Törenimiz aile arasında, evimizde yapılacaktır. Katılımınızı bildirirseniz hazırlığımızı ona göre yaparız.",
     "Evimizi ilk kez ziyaret edecekseniz konum bağlantısını kullanmanızı öneririz; kapıda sizi karşılıyor olacağız.",
     "Küçük misafirlerimizi de aramızda görmekten mutluluk duyarız.",
     "Söz törenimiz sade bir aile buluşması olacak; hediye zahmetine girmeyin, dualarınız bize yeter."], None),
   ("Söz davetiyesine neler yazılmalı?", ["Söz töreni daha küçük bir buluşma olsa da davetiyede temel bilgilerin eksiksiz olması misafirlerinizin işini kolaylaştırır. Tören evde yapılıyorsa adresi kat, daire ve tarif bilgisiyle yazmak özellikle önemlidir."],
    None, ["Çiftin adları (isteğe bağlı olarak ailelerin adları)", "Tarih, gün ve saat", "Törenin yapılacağı yer: ev adresi ya da mekânın adı ve açık adresi", "Kısa bir davet sözü", "Haritada konum bağlantısı", "Katılım bildirme (LCV) yöntemi ve son tarihi", "Varsa kısa notlar: otopark, kıyafet önerisi ya da 'tören aile arasında yapılacaktır' gibi"]),
   ("Söz, kız isteme ve nişan arasındaki fark", ["Bu üç adım bölgeden bölgeye ve aileden aileye farklı yaşanabilir; aşağıdaki açıklama en yaygın uygulamayı özetler.",
     "Kız isteme, damat tarafının kız evine gidip izin istediği ilk ziyarettir. Söz, bu iznin ardından iki ailenin evliliğe onay verdiğini gösteren törendir; genellikle bir kurdeleyle birbirine bağlanmış yüzükler takılır ve kurdeleyi ailenin bir büyüğü keser. Bazı aileler kız isteme ile sözü aynı gün yapar. Nişan ise daha kalabalık bir davetli listesiyle, çoğunlukla bir salonda ya da bahçede düzenlenen, takıların takıldığı daha büyük bir kutlamadır.",
     "Söz töreni küçük olduğu için çoğu çift ayrı bir davetiye bastırmaz; telefonla haber vermek ya da kısa bir mesaj göndermek yaygındır. Dijital davetiye bu iki seçeneğin arasında güzel bir yol sunar: özenli bir davetiye hazırlarsınız ama baskı ve dağıtım uğraşına girmezsiniz."], None, None),
  ],
  sss=[("Söz töreni için davetiye gerekli mi?", "Zorunlu değildir. Söz genellikle dar bir çevreyle yapıldığı için birçok aile telefonla davet eder. Ancak tarih, saat ve adresi tek bir yerde toplayan bir davetiye, özellikle evi ilk kez görecek misafirler için karışıklığı önler."),
       ("Söz davetiyesi ne zaman gönderilmeli?", "Genellikle törenden 2-3 hafta önce göndermek yeterlidir. Söz kısa sürede planlandıysa bir hafta önce gönderilen dijital davetiye de misafirlerinize rahatça ulaşır."),
       ("Söz davetiyesini kim gönderir?", "Geleneksel olarak tören kız evinde yapıldığı için davet çoğunlukla kız tarafı ailesinden gelir. Günümüzde çiftin kendi ağzından yazdığı ya da iki ailenin adının birlikte yer aldığı davetiyeler de yaygındır."),
       ("Söz davetiyesinde aile isimleri nasıl yazılır?", "Davet aileler adına yapılıyorsa genellikle soyadlarıyla yazılır: “Aksoy ve Kaya aileleri” ya da anne ve babanın adlarıyla “Ayşe ve Mehmet Aksoy”. Tören kız evinde yapılıyorsa çoğu zaman önce kız tarafının adı gelir. Çift kendi ağzından davet ediyorsa yalnızca kendi adlarını yazması yeterlidir."),
       ("Söz töreninde kurdeleyi kim keser?", "Genellikle ailenin sözü dinlenen bir büyüğü keser; bu çoğu zaman tarafların babası, dedesi ya da amcasıdır. Uygulama bölgeye ve aileye göre değişir, bu yüzden kurdeleyi kimin keseceğini önceden konuşmak tören anında tereddüdü önler."),
       ("Söz, nişan ve düğün davetiyesinde aynı tasarımı kullanabilir miyim?", "Evet. Söz için seçtiğiniz tasarımı nişan ve düğün davetiyelerinizde de seçebilirsiniz. Her etkinlik için ayrı bir davetiye hazırlanır; misafirleriniz üç davette de aynı tarzı görür ve davetiyeler birbirini tamamlar."),
       ("Bu sözleri dijital davetiyede kullanabilir miyim?", "Evet. LaVie'de söz türünü seçip beğendiğiniz cümleyi 'Davet notu' alanına yapıştırmanız yeterli; telefondaki önizlemede anında görünür ve sonradan panelinizden değiştirebilirsiniz.")]),

 dict(slug="dijital-davetiye-nasil-yapilir", kisa="Dijital davetiye nasıl yapılır?", tur="Düğün",
  guncel=("2026-11-30", "30 Kasım 2026"),
  ilgili=[("davetiye-sozu-olusturucu","Davetiye sözü oluşturucu"),("davetli-listesi","Davetli listesi aracı"),("tarihi-kaydet-mesaji","Tarihi kaydedin mesajı"),("dugun-geri-sayim","Düğün geri sayım"),("dugun-hashtag-olusturucu","Düğün hashtag oluşturucu"),("tesekkur-mesaji-olusturucu","Teşekkür mesajı oluşturucu")],
  cta=("Davetiyenizi şimdi oluşturun, ödemeden önce görün", "Davet türünü ve tasarımı seçin, isimleri, tarihi ve konumu yazın; davetiyeniz yanındaki telefon önizlemesinde anında belirir. Beğenirseniz 500 TL tek seferlik ödemeyle linkinizi alırsınız."),
  title="Dijital Davetiye Nasıl Yapılır? 7 Adımda Hazırlama Rehberi | LaVie",
  desc="Dijital davetiye nasıl yapılır? Gereken bilgiler, tasarım ve söz seçimi, konum ve program ekleme, WhatsApp'tan paylaşım ve LCV takibi: 7 adımda anlatım.",
  h1=("Dijital Davetiye", "Nasıl Yapılır?"),
  giris="Dijital davetiye; telefonla açılan, içinde tarih, saat, konum, program ve katılım formu bulunan bir davetiye sayfasıdır. Misafir linke dokunur, davetiye tarayıcıda açılır; uygulama indirmesi gerekmez. Hazırlamak için tasarım bilgisine de ihtiyacınız yok. Bu rehberde düğün, nişan, kına ya da söz için dijital davetiyeyi baştan sona nasıl hazırlayacağınızı, LaVie oluşturucusu üzerinden adım adım anlatıyoruz.",
  bolumler=[
   ("Başlamadan önce: hazır etmeniz gereken bilgiler", ["Oluşturucuyu açmadan önce aşağıdaki bilgileri bir kenara not etmek işinizi çok hızlandırır. Bilgiler hazırsa davetiyenin ilk hâlini birkaç dakikada çıkarabilirsiniz; eksik kalanları sonradan da ekleyebilirsiniz.",
     "Özellikle mekân adresini ve saati aileyle bir kez daha teyit edin. Dijital davetiyede bilgiyi sonradan düzeltmek kolaydır ama misafirin ilk gördüğü bilginin doğru olması her zaman daha iyidir."],
    None, ["Davet türü: düğün, nişan, kına ya da söz", "Gelin ve damadın adları, isteniyorsa ailelerin adları", "Tarih ve saat", "Mekânın adı ve açık adresi", "Mekânın Google Haritalar bağlantısı", "Program akışı (karşılama, nikâh, yemek, eğlence gibi)", "Kısa bir davet sözü", "Varsa katılım formunun üstünde görünecek bir not (son yanıt tarihi, kıyafet önerisi gibi)"]),
   ("1. adım: Davet türünü, tasarımı ve davet sözünü seçin", ["LaVie'de önce davet türünü seçersiniz; davetiyenin başlığı seçiminize göre 'Evleniyoruz', 'Nişanlanıyoruz' ya da 'Kına gecemize davetlisiniz' şeklinde kendiliğinden değişir. Ardından tasarımlar arasından size yakışanı seçin. Her tasarım gerçek bir davetiye olarak açılır; zarfına dokunup müziğini dinleyerek nasıl görüneceğini önceden görebilirsiniz.",
     "Sonra isimlerinizi yazın ve isimler için bir yazı stili seçin. 'Davet notu' alanına da davetiyenin kalbi olan kısa sözü yazın. Bir ya da iki cümle yeterlidir; tarih ve mekân zaten ayrı bölümlerde göründüğü için sözü bilgiyle doldurmanıza gerek yok. Fikir isterseniz aşağıdaki cümlelerden birini kullanabilir ya da rehberimizdeki söz yazılarına göz atabilirsiniz."],
    ["Hayatımızı birleştirdiğimiz bu güzel günde sizi de yanımızda görmek istiyoruz.",
     "Sevdiklerimizle paylaşmadan eksik kalacak bir mutluluğa sizi davet ediyoruz.",
     "Ailelerimizin dualarıyla çıktığımız bu yolun ilk gününde aramızda olun.",
     "Bir ömürlük hikâyemizin ilk sayfasını sizinle birlikte açmak istiyoruz."], None),
   ("2. adım: Tarih, saat, mekân ve konumu ekleyin", ["Tarih ve saati girdiğiniz anda davetiyedeki geri sayım da çalışmaya başlar. Mekân adını ve açık adresi yazdıktan sonra konum bağlantısını eklemeyi unutmayın: misafirleriniz davetiyeden tek dokunuşla yol tarifi alabilir. Bu, özellikle şehir dışından gelenler ve mekânı ilk kez görecek misafirler için büyük kolaylıktır.",
     "Google Haritalar bağlantısını almak için şu adımları izleyin:"],
    None, ["Google Haritalar'da mekânın adını aratıp açın", "'Paylaş' düğmesine dokunun", "'Bağlantıyı kopyala' seçeneğiyle linki kopyalayın", "Kopyaladığınız linki oluşturucudaki 'Konum linki' alanına yapıştırın", "Önizlemede konum düğmesine dokunup doğru yeri açtığını kontrol edin"]),
   ("3. adım: Program akışını ve katılım notunu yazın", ["Program bölümü, misafirlerin gecenin nasıl ilerleyeceğini bilmesini sağlar; kimin hangi saatte gelmesi gerektiği konusundaki soruları da azaltır. Oluşturucuda her satıra bir program maddesi yazmanız yeterlidir. Saatleri gerçekçi tutun; misafirler çoğunlukla davetiyedeki ilk saate göre yola çıkar.",
     "Katılım notu ise katılım formunun hemen üstünde görünür. Buraya son yanıt tarihini ya da misafirin bilmesi gereken kısa bir bilgiyi yazabilirsiniz. Oluşturucudaki hazır cümlelerden birine dokunabilir ya da kendi notunuzu yazabilirsiniz. Örnek bir program şöyle görünebilir:"],
    None, ["19:30 Karşılama", "20:00 Nikâh töreni", "20:30 Akşam yemeği", "22:00 Eğlence"]),
   ("4. adım: Müziği seçin ve önizlemede kontrol edin", ["Davetiye zarfı açıldığında seçtiğiniz müzik çalmaya başlar. Listeden parçalara dokunarak dinleyebilir, davetinizin havasına uyanı seçebilirsiniz.",
     "Yazdığınız her şey ekranın yanındaki telefon önizlemesinde anında görünür; isterseniz önizlemeyi tam ekran açabilirsiniz. Siparişi vermeden önce davetiyeyi bir misafirin gözüyle baştan sona gezin. Şu noktaları kontrol etmenizi öneririz:"],
    None, ["İsimlerin yazımı ve Türkçe karakterler doğru mu?", "Tarih, gün ve saat birbiriyle uyumlu mu?", "Adres eksiksiz, konum düğmesi doğru yeri açıyor mu?", "Program saatleri mekânla konuştuğunuz saatlerle aynı mı?", "Davet sözü ve katılım notunda yazım hatası var mı?", "Müzik davetin havasına uyuyor mu?"]),
   ("5. adım: Siparişi tamamlayın ve linkinizi alın", ["Davetiyenizi beğendiğinizde telefon numaranızı yazıp siparişi oluşturursunuz. LaVie'de önce davetiyeyi görür, beğendikten sonra ödersiniz; ödeme 500 TL ve tek seferliktir, abonelik yoktur. Kartla (Shopier güvencesiyle) ya da havale/EFT ile ödeyebilirsiniz. Kartla ödemede davetiyeniz otomatik olarak açılır; havalede ödeme onaylandıktan sonra linkiniz genellikle aynı gün yayına girer.",
     "Ödemenin ardından iki link alırsınız: misafirlerinize göndereceğiniz davetiye linki ve yalnızca sizin kullanacağınız panel linki. Panel linkini misafirlerle paylaşmayın; katılım listesi ve düzenleme ayarları oradadır.",
     "Konsepti, renkleri ya da düzeni tamamen size özel bir davetiye istiyorsanız Profesyonel Tasarım paketini de seçebilirsiniz. Bu pakette ayrıntıları WhatsApp'tan konuşur, tasarımı sınırsız revizyonla birlikte hazırlarız; fiyat tasarımın kapsamına göre 2.000 TL'den başlar."], None, None),
   ("6. adım: Davetiyeyi paylaşın", ["Davetiye linkini WhatsApp, SMS ya da sosyal medya üzerinden dilediğiniz kadar kişiye gönderebilirsiniz; misafir sayısında bir sınır yoktur. Linki çıplak göndermek yerine kısa ve kişisel bir mesajla göndermek davete sıcaklık katar. Aile büyüklerine göndermeden önce bir telefonla haber vermek de hâlâ çok makbul bir inceliktir.",
     "Linki göndermeden önce kendi telefonunuzdan bir kez açıp denemenizi öneririz. Örnek paylaşım mesajları:"],
    ["Sevgili Ayşe Teyze, hayatımızın en güzel gününde sizi de aramızda görmek istiyoruz. Davetiyemiz bu linkte, katılımınızı da buradan bildirebilirsiniz.",
     "Merhaba! Düğünümüze davetlisin. Tarih, konum ve program davetiyede; gelip gelemeyeceğini formdan bildirirsen çok seviniriz.",
     "Değerli komşularımız, kızımızın kına gecesine sizleri de bekliyoruz. Ayrıntılar davetiyemizde."], None),
   ("7. adım: Katılımları panelden takip edin", ["Misafirleriniz davetiyedeki formdan gelip gelmeyeceğini ve kaç kişi olacağını bildirir; her yanıt anında panelinize düşer. Gelecek, gelemeyecek ve toplam kişi sayısını tek bakışta görür, isim listesini Excel'e aktarıp salon ya da catering firmasıyla paylaşabilirsiniz. Misafirlerin hatıra defterine bıraktığı güzel sözler de panelinizde saklanır.",
     "Bir bilgi değişirse, örneğin saat kayarsa ya da program güncellenirse, panelden kendiniz düzeltirsiniz. Davetiyenin linki değişmez; daha önce linki alan herkes yeni bilgiyi görür. Yine de saat ya da mekân gibi önemli bir değişiklikte misafirlere kısa bir bilgilendirme mesajı atmak iyi olur. Yanıt vermeyenlere de son tarihten birkaç gün önce nazik bir hatırlatma yapabilirsiniz."], None, None),
   ("Düğün, nişan, kına ve söz davetiyesinde farklar", ["Adımlar her davet türünde aynıdır; değişen, davetiyeye yazdığınız bilgiler ve gönderme zamanıdır. Türünüze göre şu ayrıntılara dikkat etmeniz davetiyeyi daha kullanışlı yapar:"],
    None, ["Düğün: Nikâh ve yemek ayrı mekânlardaysa iki adresi de açıkça yazın, program akışında hangi saatte nerede olunacağını belirtin. Davetiyeyi genellikle düğünden 4-6 hafta önce gönderin; şehir dışından gelecek misafirler varsa 8 hafta önce.",
           "Nişan: İsimlerin yanında iki ailenin adını yazmak gelenektir. Yüzük töreninin saatini program akışında ayrıca belirtin. Nişan davetiyesi çoğunlukla 2-4 hafta önce gönderilir.",
           "Kına: Davet çoğunlukla gelin tarafının çevresine gider; davet notunda ailenin adına davet edildiğini belirtmek yerinde olur. Kıyafet önerisi (bindallı, kırmızı aksesuar gibi) varsa katılım notuna yazın. Düğün davetiyesiyle birlikte ya da kınadan 2-4 hafta önce gönderilebilir.",
           "Söz: Genellikle evde ve yakın çevreyle yapıldığı için davetli sayısı azdır; ev adresinin konum linkini mutlaka ekleyin, apartman ve daire bilgisini adrese yazın. 2-4 hafta önce göndermek yeterlidir.",
           "Hepsi için: Birden fazla davetiniz varsa her biri için ayrı bir davetiye hazırlanır; aynı tasarımı seçerek davetiyelerin birbirini tamamlamasını sağlayabilirsiniz."]),
   ("Davetiyeden önce ve sonra: işinizi kolaylaştıran araçlar", ["Davetiye hazırlığı tek başına bir iş değildir; öncesinde davetli listesi ve tarih duyurusu, sonrasında teşekkür mesajları vardır. Bu adımlar için sitemizdeki ücretsiz araçları kullanabilirsiniz; hiçbiri üyelik ya da ödeme istemez.",
     "Davetiyeyi kime göndereceğinizi netleştirmek için önce davetli listesi aracında listenizi çıkarın. Tarih kesinleştiyse ama davetiye henüz hazır değilse tarihi kaydedin mesajı aracıyla yakınlarınıza kısa bir ön haber gönderebilirsiniz. Davet notu için ilham ararsanız davetiye sözü oluşturucu isimlerinizle hazır cümleler üretir. Düğün geçtikten sonra da teşekkür mesajı oluşturucuyla misafirlerinize gönderilecek mesajları hazırlayabilirsiniz. Tüm araçların bağlantılarını sayfanın sonunda bulabilirsiniz."], None, None),
   ("Sık yapılan hatalar", ["Dijital davetiye hazırlamak kolaydır ama birkaç küçük ayrıntı gözden kaçabiliyor. Göndermeden önce bunlara dikkat edin:"],
    None, ["Konum linkini eklememek ya da yanlış şubenin konumunu eklemek", "Davet sözünü çok uzun tutmak; asıl bilgiler gölgede kalır", "Katılım için son tarih belirtmemek", "Panel linkini yanlışlıkla misafir grubuna göndermek", "Linki kendi telefonunda denemeden toplu göndermek", "Davetiyeyi çok erken ya da çok geç göndermek; düğünler için genellikle 4-6 hafta önce gönderilir"]),
  ],
  sss=[("Dijital davetiye hazırlamak ne kadar sürer?", "Bilgileriniz hazırsa davetiyenin ilk hâlini birkaç dakikada oluşturabilirsiniz. LaVie'de ödeme onaylandıktan sonra davetiye linkiniz genellikle aynı gün açılır; kartla ödemede otomatik olarak açılır."),
       ("Dijital davetiyeyi ücretsiz yapabilir miyim?", "Ücretsiz görsel davetiye şablonları bulunabilir; ancak bunlar genellikle tek bir resimden ibarettir. Katılım formu, panel, konum, geri sayım ve sonradan düzenleme gibi özellikler isterseniz LaVie'de davetiyeyi ödeme yapmadan önce canlı önizlemede ücretsiz deneyebilir, beğenirseniz 500 TL tek seferlik ödemeyle yayına alabilirsiniz."),
       ("Misafirlerin dijital davetiyeyi açmak için uygulama indirmesi gerekir mi?", "Hayır. Davetiye bir link olarak paylaşılır ve telefonun tarayıcısında açılır. Akıllı telefonu olan herkes linke dokunarak davetiyeyi görebilir."),
       ("Davetiyeyi gönderdikten sonra bilgileri değiştirebilir miyim?", "Evet. Saat, mekân, program, davet notu, tasarım, yazı stili ve müziği panelinizden dilediğiniz zaman değiştirebilirsiniz. Link aynı kaldığı için davetiyeyi yeniden göndermeniz gerekmez."),
       ("Nişan ve düğün için aynı dijital davetiyeyi kullanabilir miyim?", "Her etkinlik için ayrı bir davetiye hazırlanır; çünkü tarih, mekân, program ve katılım listesi her davette farklıdır. İsterseniz nişanda seçtiğiniz tasarımı düğün davetiyenizde de seçebilirsiniz; böylece misafirleriniz iki davette de aynı tarzı görür."),
       ("Kâğıt davetiye bastıracaksam dijital davetiyeye yine de ihtiyacım olur mu?", "Birçok çift ikisini birlikte kullanıyor: aile büyüklerine ve hatıra olarak az sayıda kâğıt davetiye bastırıp listenin geri kalanına dijital davetiye gönderiyor. Kâğıt davetiyenin üzerine dijital davetiyenizin linkini ya da linkten ürettiğiniz bir karekodu eklerseniz, kâğıt davetiyeyi alan misafirler de konuma ve katılım formuna ulaşabilir."),
       ("Dijital davetiyeyi kendim uğraşmadan hazırlatabilir miyim?", "Evet. Hazır tasarımlarla kendiniz oluşturmak istemiyorsanız Profesyonel Tasarım paketini seçebilirsiniz. Konseptinizi ve renklerinizi WhatsApp'tan konuşur, davetiyenizi sınırsız revizyonla hazırlar ve onayınızdan sonra yayına alırız. Fiyat tasarımın kapsamına göre 2.000 TL'den başlar.")]),

 dict(slug="dijital-davetiye-fiyatlari", kisa="Dijital davetiye fiyatları", tur="Düğün",
  guncel=("2026-12-01", "1 Aralık 2026"),
  ilgili=[("dugun-butcesi-hesaplama","Düğün bütçesi hesaplama"),("davetli-listesi","Davetli listesi aracı"),("davetiye-sozu-olusturucu","Davetiye sözü oluşturucu"),("tarihi-kaydet-mesaji","Tarihi kaydedin mesajı")],
  cta=("500 TL'ye neler aldığınızı kendi davetiyenizde görün", "Bilgilerinizi girin, zarfı açılan, müzikli, konumlu ve katılım formlu davetiyenizi telefon önizlemesinde baştan sona inceleyin. Beğenirseniz sipariş verin: 500 TL, tek seferlik; abonelik ve misafir sınırı yok."),
  title="Dijital Davetiye Fiyatları: Ne Kadar, Neye Göre Değişir? | LaVie",
  desc="Dijital davetiye fiyatları neye göre değişir? Görsel davetiye ile davetiye sitesi farkı, abonelik, gizli maliyetler ve LaVie'de 500 TL tek seferlik fiyat.",
  h1=("Dijital Davetiye", "Fiyatları"),
  giris="Dijital davetiye ararken çok farklı fiyatlarla karşılaşırsınız: bir yanda ücretsiz şablonlar, öbür yanda kişiye özel tasarlanan davetiye siteleri. Bu farkın sebebi çoğu zaman ilk bakışta görünmez. Bu rehberde dijital davetiyenin fiyatını hangi unsurların belirlediğini, teklifleri karşılaştırırken nelere bakmanız gerektiğini ve LaVie'de neyin ne kadar tuttuğunu açıkça anlatıyoruz. Başka firmaların fiyatlarını burada listelemiyoruz; fiyatlar sık değiştiği için en doğrusu her teklifi aşağıdaki sorularla kendiniz değerlendirmenizdir.",
  bolumler=[
   ("Dijital davetiye fiyatını belirleyen unsurlar", ["İki dijital davetiye aynı görünse bile içerdikleri özellikler çok farklı olabilir. Fiyatı asıl belirleyen, davetiyenin ne kadar 'iş' yaptığıdır: yalnızca bilgi mi veriyor, yoksa katılımları toplayıp size bir liste mi sunuyor? Teklifleri karşılaştırırken şu başlıklara bakın:"],
    None, ["Biçim: tek bir resim ya da video mu, yoksa linkle açılan bir davetiye sayfası mı?", "Tasarım: hazır şablon mu, size özel hazırlanan bir tasarım mı?", "Katılım formu (LCV) ve yanıtları gördüğünüz bir panel var mı?", "Konum, geri sayım, program akışı ve müzik gibi bölümler dahil mi?", "Gönderdikten sonra bilgileri düzeltebiliyor musunuz, bunun ek ücreti var mı?", "Misafir ya da paylaşım sayısında sınır var mı?", "Ödeme tek seferlik mi, aylık ya da yıllık mı?", "Revizyon hakkı ve destek nasıl veriliyor?"]),
   ("Görsel davetiye ile davetiye sitesi arasındaki fark", ["Fiyat farkının en büyük kaynağı biçimdir. Görsel davetiye; WhatsApp'tan resim ya da kısa video olarak gönderilen, kâğıt davetiyenin dijital bir kopyası gibi düşünülebilecek bir dosyadır. Hazırlaması kolaydır, bu yüzden ücretsiz ya da düşük ücretli seçenekleri çoktur. Ancak gönderildikten sonra değiştirilemez; saat kayarsa yeni bir görsel hazırlayıp herkese yeniden göndermeniz gerekir. Katılım bilgisini de yine telefonla ya da mesajla tek tek toplarsınız.",
     "Davetiye sitesi ise misafirin telefonunda açılan bir sayfadır. İçinde konum düğmesi, geri sayım, program, müzik ve katılım formu bulunur; misafirin yanıtı doğrudan size ulaşır. Bilgiyi siz güncellediğinizde herkesin elindeki link aynı kalır, yeni bilgi anında görünür. Arkasında çalışan bir sistem olduğu için fiyatı görsel davetiyeden yüksektir; karşılığında LCV toplama, liste tutma ve değişiklik duyurma gibi işlerden sizi kurtarır.",
     "Hangisinin size uygun olduğu davetinizin büyüklüğüne bağlıdır. Yirmi kişilik bir söz töreni için bir görsel yeterli olabilir; yüzlerce kişinin davetli olduğu bir düğünde ise katılım takibinin kazandırdığı zaman çoğu zaman fiyat farkından daha değerlidir."], None, None),
   ("Tek seferlik ödeme mi, abonelik mi?", ["Bazı hizmetler davetiyeyi tek seferlik bir ücretle verir, bazıları ise aylık ya da yıllık abonelikle çalışır. Abonelikte ilk görülen fiyat düşük görünebilir; ancak davetiyeyi düğünden birkaç ay önce hazırlayıp düğünden sonra da hatıra defterine bakmak isteyeceğiniz için toplam tutarı hesaplamak önemlidir.",
     "Abonelik seçeneğini değerlendiriyorsanız iptal koşullarını, otomatik yenileme olup olmadığını ve abonelik bittiğinde davetiyenin ve katılım listesinin ne olacağını mutlaka sorun. Tek seferlik ödemede ise ödemenin neleri kapsadığını ve linkin ne kadar süre açık kalacağını öğrenmeniz yeterlidir."], None, None),
   ("Gizli maliyetlere dikkat: sormanız gereken sorular", ["İlan edilen fiyat her zaman ödeyeceğiniz toplam tutar olmayabilir. Ek ücretler genellikle sonradan ihtiyaç duyulan özelliklerde ortaya çıkar. Sipariş vermeden önce şu soruları sormanız sürprizleri önler:"],
    None, ["Katılım formu ve panel fiyata dahil mi, yoksa ayrı bir paket mi?", "Gönderdikten sonra saat, mekân ya da program değişirse düzeltme ücretli mi?", "Misafir sayısı ya da linkin açılma sayısı sınırlı mı?", "Müzik, ek tasarım ya da ek sayfa için ayrıca ücret alınıyor mu?", "Davet türü değişirse (örneğin nişandan düğüne) yeni bir davetiye mi almak gerekiyor?", "Katılım listesini Excel gibi bir dosyaya aktarabiliyor musunuz?", "Ödemeden önce davetiyenin son hâlini görebiliyor musunuz?"]),
   ("Hazır şablon mu, kişiye özel tasarım mı?", ["Hazır şablonlu davetiyelerde tasarım önceden yapılmıştır; siz yalnızca bilgilerinizi girersiniz. Bu yüzden daha hızlı ve daha uygun fiyatlıdır. İyi hazırlanmış bir şablon çoğu düğün, nişan ve kına için fazlasıyla yeterlidir.",
     "Kişiye özel tasarımda ise renkler, süslemeler ve düzen düğününüzün konseptine göre hazırlanır; tasarımcıyla yazışma, önizleme ve düzeltme turları olur. Harcanan emek arttığı için fiyat da yükselir ve genellikle tasarımın kapsamına göre değişir. Konseptli bir düğün planlıyorsanız ya da davetiyenin salon süslemesi, masa kartları gibi diğer unsurlarla uyumlu olmasını istiyorsanız bu seçenek mantıklıdır. Teklif alırken kaç revizyon hakkınız olduğunu ve tasarımı onaylamadan önce görüp göremeyeceğinizi sorun."], None, None),
   ("LaVie'de dijital davetiye fiyatları", ["LaVie'de iki seçenek var. Standart pakette hazır tasarımlarımızdan birini seçip davetiyenizi kendiniz oluşturursunuz; ücret 500 TL'dir ve tek seferliktir, abonelik ya da yenileme ücreti yoktur. Ödemeden önce davetiyenizi kendi bilgilerinizle canlı önizlemede görürsünüz; beğenmezseniz hiçbir ödeme yapmazsınız.",
     "Bu ücrete katılım formu ve size özel panel, gelecek ve gelemeyecek kişi sayılarının canlı takibi, listeyi Excel'e aktarma, hatıra defteri, konum düğmesi, geri sayım, program akışı ve müzik dahildir. Davetiyeyi dilediğiniz kadar kişiyle paylaşabilirsiniz; misafir sınırı yoktur. Gönderdikten sonra saat, mekân, program, davet notu, tasarım ya da müziği panelinizden kendiniz değiştirirsiniz; link aynı kalır. Ödemeyi kartla (Shopier güvencesiyle) ya da havale/EFT ile yapabilirsiniz.",
     "Tamamen size özel bir davetiye isterseniz Profesyonel Tasarım paketini seçebilirsiniz. Bu pakette düğününüzün konseptini, renklerini ve beğendiğiniz örnekleri WhatsApp'tan konuşur, size özel şablon koleksiyonumuzu gösterir ya da sıfırdan bir tasarım hazırlarız. Önizlemeyi gönderir, sınırsız revizyonla istediğiniz hâle getirir ve onayınızdan sonra yayına alırız. Fiyat, tasarımın kapsamına göre 2.000 TL'den başlar; kesin tutarı konuştuktan sonra size bildiririz."], None, None),
   ("Kâğıt davetiyeyle maliyeti karşılaştırırken", ["Dijital davetiyeyi kâğıt davetiyeyle karşılaştırırken yalnızca birim fiyata bakmak yanıltıcı olabilir. Kâğıt davetiyede toplam maliyet; adet, kâğıt ve baskı türü, zarf ve süslemeler gibi seçimlere göre değişir ve davetli sayısı arttıkça büyür. Buna dağıtım için harcanan zaman ve yol da eklenir. Dijital davetiyede ise ücret çoğunlukla davetli sayısından bağımsızdır.",
     "Hesaplarken şu kalemleri de göz önünde bulundurun:"],
    None, ["Baskı adedi ve son dakika eklenen misafirler için ek baskı", "Zarf, mühür, kurdele gibi ek malzemeler", "Elden dağıtım için harcanan zaman ya da kargo ücretleri", "Bilgi değişirse yeniden baskı ihtimali", "LCV'yi telefonla toplamak için harcanan zaman", "Şehir dışındaki ve yurt dışındaki misafirlere ulaştırma"]),
   ("Davetiye bütçesini düğün bütçesine yerleştirmek", ["Davetiye, düğün bütçesinin küçük ama erken ödenen kalemlerinden biridir; çoğu çift onu salon ve organizasyon kararlarından hemen sonra, davetli listesi netleşirken ayarlar. Bütçeyi sağlıklı planlamak için davetiye kararını tek başına değil, listenizle ve diğer kalemlerle birlikte verin:"],
    None, ["Önce davetli listenizi çıkarın: kaç kişiye ulaşacağınızı bilmeden kâğıt, dijital ya da karma seçeneği karşılaştıramazsınız. Ücretsiz davetli listesi aracımız bu adımda işinizi kolaylaştırır.", "Davetiyeyi bütçe tablonuza ayrı bir kalem olarak yazın; kâğıt davetiye bastıracaksanız zarf, dağıtım ve ek baskıyı da aynı satıra ekleyin. Düğün bütçesi hesaplama aracında bu kalemleri kişi başı maliyetle birlikte görebilirsiniz.", "Karma kullanacaksanız kâğıt davetiye adedini yalnızca gerçekten basılı isteyen misafirlere göre belirleyin; listenin geri kalanı dijital davetiyeyle aynı gün haberdar olur.", "Davet sözünü önceden hazırlayın: sözü ve programı netleştirmek, sonradan düzeltme ihtiyacını ve olası ek ücretleri azaltır.", "Nişan, kına ve düğün gibi birden fazla davetiniz varsa her birini ayrı kalem olarak planlayın; her etkinliğin tarihi, mekânı ve katılım listesi farklıdır."]),
   ("İkisini birlikte kullanmak", ["Birçok aile iki seçeneği birlikte kullanıyor: davetli listesinin büyük bölümüne dijital davetiye gönderip, aile büyükleri ve hatıra olarak saklamak istedikleri için az sayıda kâğıt davetiye bastırıyor. Böylece baskı adedi azalırken büyüklerinize karşı geleneksel incelik de korunmuş olur. Kâğıt davetiyenin üzerine dijital davetiyenizin linkini ya da karekodunu eklerseniz, kâğıt davetiyeyi alan misafirler de konuma ve katılım formuna kolayca ulaşır."], None, None),
  ],
  sss=[("Dijital davetiye ne kadar?", "Fiyat; davetiyenin bir görsel mi yoksa katılım formlu bir davetiye sitesi mi olduğuna, hazır şablon mu kişiye özel tasarım mı olduğuna ve ödemenin tek seferlik mi abonelik mi olduğuna göre değişir. LaVie'de hazır tasarımlı davetiye sitesi 500 TL tek seferlik, kişiye özel Profesyonel Tasarım paketi ise 2.000 TL'den başlayan fiyatlarla sunulur."),
       ("Ücretsiz dijital davetiye yeterli olur mu?", "Küçük ve samimi bir davet için ücretsiz bir görsel davetiye yeterli olabilir. Ancak bu davetiyeler genellikle sonradan değiştirilemez ve katılım toplamaz. Davetli sayınız kalabalıksa ve LCV takibi, konum ya da sonradan düzenleme istiyorsanız davetiye sitesi işinizi daha çok kolaylaştırır."),
       ("Dijital davetiyede misafir sayısı fiyatı etkiler mi?", "Hizmete göre değişir; bazı hizmetler misafir ya da görüntülenme sayısına göre paket sunar. LaVie'de misafir sınırı yoktur; davetiyenizi dilediğiniz kadar kişiyle paylaşabilirsiniz ve fiyat değişmez."),
       ("Ödemeyi yapmadan önce davetiyeyi görebilir miyim?", "LaVie'de evet. Davetiyenizi kendi bilgilerinizle oluşturur, telefon önizlemesinde baştan sona görürsünüz; beğenirseniz sipariş verip ödersiniz. Profesyonel Tasarım paketinde de önizlemeyi onayınıza sunar, onaylamadan yayına almayız."),
       ("500 TL'lik pakete katılım formu ve panel dahil mi?", "Evet. Standart pakette katılım formu, yanıtları canlı gördüğünüz panel, listeyi Excel'e aktarma, hatıra defteri, konum düğmesi, geri sayım, program akışı ve müzik ayrı ücret alınmadan gelir. Ek paket ya da yükseltme satın almanız gerekmez."),
       ("Davetiyeyi gönderdikten sonra bilgileri değiştirmek ücretli mi?", "LaVie'de hayır. Saat, mekân, program, davet notu, tasarım ya da müzik değişirse panelinizden kendiniz düzeltirsiniz; misafirlerinizin elindeki link aynı kalır ve yeni bilgi anında görünür."),
       ("Profesyonel Tasarım fiyatı neye göre değişir?", "Tasarımın kapsamına göre değişir: size özel şablon koleksiyonumuzdan uyarlama mı yapılacağı, yoksa konseptinize göre sıfırdan bir tasarım mı hazırlanacağı gibi. Fiyat 2.000 TL'den başlar; konseptinizi WhatsApp'tan konuştuktan sonra kesin tutarı size bildiririz.")]),
 dict(slug="dugunde-taki-yerine-iban", kisa="Düğünde takı yerine IBAN", tur="Düğün",
  guncel=("2026-12-04", "4 Aralık 2026"),
  ilgili=[("taki-listesi","Düğün takı listesi"),("davetiye-sozu-olusturucu","Davetiye sözü oluşturucu"),("dugun-butcesi-hesaplama","Düğün bütçesi hesaplama"),("tesekkur-mesaji-olusturucu","Teşekkür mesajı oluşturucu")],
  cta=("IBAN'ı davetiyenize zarifçe ekleyin", "LaVie davetiyelerinde panelinizden isteğe bağlı bir hediye bölümü açabilirsiniz: hesap sahibinin adı, IBAN ve “IBAN'ı kopyala” düğmesi. İstemezseniz bölüm hiç görünmez. Davetiye 500 TL, tek seferlik."),
  title="Düğünde Takı Yerine IBAN: Ayıp mı, Davetiyeye Nasıl Yazılır? | LaVie",
  desc="Düğün davetiyesine IBAN yazmak ayıp mı? Takı yerine IBAN paylaşırken dikkat edilecekler, kibar örnek cümleler ve dijital davetiyeye IBAN ekleme.",
  h1=("Düğünde Takı Yerine", "IBAN"),
  giris="Son yıllarda pek çok çift, düğünde takı ya da nakit yerine misafirlerine hesap bilgisi paylaşmayı tercih ediyor. Banknotların hızla değer kaybetmesi, yanında yüklü nakit taşımanın zorluğu ve takıların sonradan bozdurulması gibi nedenlerle bu yöntem giderek yaygınlaşıyor. Yine de pek çok kişinin aklında aynı soru var: Davetiyeye IBAN yazmak ayıp mı? Bu rehberde IBAN paylaşmanın inceliklerini, kibar ve sade örnek cümleleri ve dijital davetiyeye hesap bilgisini nasıl ekleyebileceğinizi anlatıyoruz.",
  bolumler=[
   ("Takı yerine IBAN neden yaygınlaşıyor?", ["Takı merasimi düğünlerin en eski geleneklerinden biri ve birçok aile için hâlâ çok kıymetli. Ancak günümüzde misafirlerin önemli bir kısmı, takı ya da nakit almak yerine hediyelerini doğrudan hesaba göndermeyi daha pratik buluyor. Bunun birkaç sebebi var:"],
    None, ["Nakit taşımak zahmetli ve güvenlik açısından riskli; büyük tutarlar zarfla elden ele dolaşıyor.", "Banknotların değeri hızla değiştiği için çoğu misafir tutarı son anda ayarlamak istiyor.", "Şehir dışından ya da yurt dışından gelemeyen misafirler de hediyelerini kolayca ulaştırabiliyor.", "Çift için takı listesi tutmak, nakit saymak ve bankaya yatırmak gibi düğün sonrası işler azalıyor.", "Takıları sonradan bozdurma ihtiyacı ve buna bağlı kayıplar ortadan kalkıyor."]),
   ("Davetiyeye IBAN yazmak ayıp mı?", ["Bu konuda herkesin aynı fikirde olduğu tek bir doğru yok; aileden aileye, çevreden çevreye bakış açısı değişiyor. Bazı misafirler IBAN görmeyi pratik ve düşünceli bulurken, bazıları bunu hediye istemek gibi algılayabiliyor. Belirleyici olan çoğu zaman IBAN'ın kendisi değil, nasıl ve nerede paylaşıldığı.",
     "Hesap bilgisini davetiyenin en başına, isimlerin hemen altına koymak ya da “lütfen takı yerine buraya gönderin” gibi buyurgan bir dille yazmak kaba görünebilir. Buna karşılık davetiyenin sonunda, isteğe bağlı olduğunu açıkça belli eden sıcak bir cümleyle paylaşılan IBAN çoğu misafir için rahatsız edici değildir. Kısacası: ön planda davet, arka planda seçenek olmalı."], None, None),
   ("IBAN paylaşırken dikkat edilecekler", ["IBAN'ı paylaşmaya karar verdiyseniz aşağıdaki küçük ayrıntılar hem misafirlerinizi rahat ettirir hem de olası karışıklıkları önler:"],
    None, ["Hesap sahibinin adını mutlaka yazın; misafir gönderirken isim eşleşmesini görmek ister.", "IBAN'ı dörtlü gruplar hâlinde, okunaklı yazın ve tek tek kontrol edin; tek bir rakam hatası paranın yanlış yere gitmesine yol açar.", "Mümkünse kopyalanabilir biçimde paylaşın; uzun bir numarayı elle yazmak hem zor hem hataya açıktır.", "Hediyenin isteğe bağlı olduğunu açıkça belirtin; davete katılmayı asla hediyeye bağlamayın.", "Kart numarası, şifre ya da bankacılık bilgisi gibi başka hiçbir bilgiyi paylaşmayın; IBAN yeterlidir.", "Aile büyüklerinin hassasiyetini önceden konuşun; bazı aileler takı merasimini korumak isteyebilir, ikisi birlikte de yapılabilir."]),
   ("Kibar IBAN cümlesi örnekleri", ["Aşağıdaki cümleleri olduğu gibi kullanabilir ya da kendi üslubunuza göre değiştirebilirsiniz. Hepsinde ortak nokta, hediyenin bir zorunluluk değil, isteyenler için bir kolaylık olarak sunulması:"],
    ["Bizim için en güzel hediye, o gün yanımızda olmanız. Yine de hediye göndermek isteyenler için hesap bilgimizi paylaşıyoruz.",
     "Varlığınız bize yeter. Takı yerine dilerseniz aşağıdaki hesaba gönderebilirsiniz.",
     "Uzakta olup da bu mutluluğumuza ortak olmak isteyen sevdiklerimiz için hesap bilgimiz aşağıdadır.",
     "Yeni yuvamızı kurarken bize destek olmak isteyenler için IBAN bilgimizi bırakıyoruz. Gelmeniz en büyük hediyemiz.",
     "Hediye konusunda hiç dert etmeyin; isteyenler için hesap bilgimiz aşağıda, gelmeniz bizim için her şeyden kıymetli."], None),
   ("Dijital davetiyeye IBAN nasıl eklenir?", ["Kâğıt davetiyede IBAN yazmak hem yer kaplar hem de misafirin numarayı elle yazmasını gerektirir. Dijital davetiyede ise hesap bilgisi ayrı ve sade bir bölümde durabilir; misafir tek dokunuşla kopyalayıp bankacılık uygulamasına yapıştırır.",
     "LaVie davetiyelerinde bu bölüm tamamen isteğe bağlıdır. Size özel panelinizde “Hediye / IBAN” alanına hesap sahibinin adını ve IBAN'ı yazdığınızda, davetiyenizin katılım formundan sonra “IBAN'ı kopyala” düğmeli zarif bir hediye bölümü belirir. IBAN'ın doğruluğu yazarken kontrol edilir; hatalı bir numara kaydedilmez. İsterseniz bölümün üstündeki cümleyi de kendiniz yazabilirsiniz. Alanı boş bırakırsanız davetiyenizde hiçbir hediye bilgisi görünmez; dilediğiniz zaman ekleyip kaldırabilirsiniz.",
     "Davetiyenin geri kalanı ise aynı kalır: zarf açılışı, müzik, geri sayım, konum, program ve katılım formu. Böylece IBAN, davetin önüne geçmeden, yalnızca arayanın bulacağı bir yerde durur. Düğün sonrası gelen hediyeleri ve takıları takip etmek için ücretsiz [takı listesi aracımızı](/taki-listesi) da kullanabilirsiniz."], None, None),
   ("Takı merasimi ve IBAN birlikte olur mu?", ["Elbette. Birçok çift, aile büyüklerinin önem verdiği takı merasimini korurken davetiyede de isteğe bağlı bir IBAN bölümü bulunduruyor. Böylece takı takmak isteyen misafirler merasime katılıyor, nakit taşımak istemeyenler ya da düğüne gelemeyenler hediyelerini hesaba gönderiyor. Önemli olan, iki seçeneğin de misafire bir zorunluluk gibi değil, bir kolaylık olarak sunulması."], None, None),
  ],
  sss=[("Düğün davetiyesine IBAN yazmak ayıp mı?", "Tek bir doğru yok; aileden aileye değişir. IBAN'ı davetiyenin sonunda, isteğe bağlı olduğunu belli eden sıcak bir cümleyle paylaşmak çoğu misafir için rahatsız edici değildir. Davetiyenin başına koymak ya da buyurgan bir dille yazmak ise kaba görünebilir."),
       ("IBAN'ın yanına ne yazılır?", "Hesap sahibinin adı soyadı ve kısa, kibar bir cümle yeterlidir. Örneğin: “Bizim için en güzel hediye, o gün yanımızda olmanız. Yine de hediye göndermek isteyenler için hesap bilgimizi paylaşıyoruz.”"),
       ("Kimin hesabı yazılmalı?", "Genellikle gelinin ya da damadın, yeni kurulan ortak bir hesap varsa o hesabın bilgisi yazılır. Hesap sahibinin adını mutlaka ekleyin; misafir gönderim sırasında isim eşleşmesini görmek ister."),
       ("Dijital davetiyede IBAN güvenli mi?", "IBAN yalnızca para almak için kullanılan bir numaradır; tek başına hesabınızdan para çekilmesine izin vermez. Yine de yalnızca IBAN ve hesap sahibi adını paylaşın; kart numarası, şifre ya da başka bankacılık bilgisi asla paylaşmayın."),
       ("LaVie davetiyesine IBAN eklemek ücretli mi?", "Hayır. Hediye / IBAN bölümü 500 TL'lik davetiyeye dahildir ve tamamen isteğe bağlıdır. Panelinizden dilediğiniz zaman ekleyip kaldırabilirsiniz."),
       ("Sünnet, doğum günü ya da mevlit davetiyesine de IBAN eklenir mi?", "Evet. Özel gün davetiyelerimizde de aynı hediye bölümü vardır; mevlit davetiyelerinde bu bölüm “Hayır ve bağış” başlığıyla görünür.")]),
 dict(slug="whatsapp-davetiye-gonderme", kisa="WhatsApp'tan davetiye gönderme", tur="Düğün",
  guncel=("2026-12-02", "2 Aralık 2026"),
  ilgili=[("davetli-listesi","Davetli listesi aracı"),("davetiye-sozu-olusturucu","Davetiye sözü oluşturucu"),("tarihi-kaydet-mesaji","Tarihi kaydedin mesajı"),("tesekkur-mesaji-olusturucu","Teşekkür mesajı oluşturucu"),("dugun-geri-sayim","Düğün geri sayım")],
  cta=("WhatsApp'ta tek linkle gönderilen davetiyenizi hazırlayın", "LaVie davetiyesi WhatsApp'ta tek bir link olarak gider; misafiriniz dokununca zarf açılır, müzik çalar, konuma tek dokunuşla ulaşır ve katılımını formdan bildirir. Bilgi değişirse panelden düzeltirsiniz, link aynı kalır. 500 TL, tek seferlik."),
  title="WhatsApp'tan Davetiye Gönderme: Örnek Mesajlar ve Kurallar | LaVie",
  desc="WhatsApp'tan davetiye nasıl gönderilir? Büyüklere, arkadaşlara ve iş çevresine hazır davet mesajları, grup mu bire bir mi, hatırlatma ve teşekkür örnekleri.",
  h1=("WhatsApp'tan Davetiye", "Gönderme"),
  giris="Düğün, nişan ve kına davetlerinin büyük kısmı artık WhatsApp üzerinden yapılıyor. Hızlı ve pratik olduğu kesin; ama aynı link, nasıl ve kime gönderildiğine göre ya çok içten ya da aceleye getirilmiş bir davet gibi algılanabiliyor. Bu rehberde WhatsApp'tan davetiye gönderirken dikkat edilecek nezaket kurallarını, kime nasıl bir mesaj yazacağınızı ve doğrudan kopyalayıp kullanabileceğiniz örnek mesajları bulacaksınız.",
  bolumler=[
   ("WhatsApp'tan davetiye göndermek ayıp mı?", ["Hayır; özenle hazırlanmış bir davetiye, kişisel bir mesajla gönderildiğinde bugün gayet saygılı bir davet olarak karşılanıyor. Misafirleriniz davetiyeyi telefonlarında saklıyor, konuma tek dokunuşla ulaşıyor ve tarihi kolayca hatırlıyor. Özellikle şehir dışında ya da yurt dışında yaşayan yakınlarınız için en hızlı ve en güvenilir yol bu.",
     "Önemli olan davetin özensiz görünmemesi. Linki tek başına ve açıklamasız göndermek, toplu bir duyuru gibi algılanabilir. Kişinin adıyla başlayan, sizin ağzınızdan çıkmış birkaç cümle ise aynı daveti içten hâle getirir. Aile büyükleri söz konusu olduğunda geleneksel inceliği korumak için mesajdan önce ya da sonra kısa bir telefon açmak hâlâ çok makbuldür."], None, None),
   ("Göndermeden önce hazırlık", ["Mesajları göndermeye başlamadan önce birkaç küçük hazırlık, hem sizi hem misafirlerinizi yanlış anlaşılmalardan korur:"],
    None, ["Davetli listenizi netleştirin; kime bireysel mesaj, kime telefon, kime kâğıt davetiye gideceğini işaretleyin", "Eksik ya da eski telefon numaralarını aileden önceden toplayın", "Linki önce kendinize gönderin (WhatsApp'ta kendi numaranıza mesaj atabilirsiniz) ve telefonda açılıp açılmadığını, tarih, saat ve konumun doğru olduğunu kontrol edin", "Davetiyenin kime hitap ettiğini netleştirin: tek kişi mi, aile mi, çocuklar dahil mi?", "Katılım için son yanıt tarihini belirleyin ve mesajda belirtin", "Örnek mesajlarınızı bir not dosyasında hazır tutun; her kişiye adını ekleyip kopyalayın"]),
   ("Bire bir mi, grup mu, toplu mesaj listesi mi?", ["En kişisel yol, davetiyeyi herkese ayrı ayrı göndermektir. Zaman alır ama her misafir kendisinin özel olarak davet edildiğini hisseder. Aile büyükleri, yakın akrabalar ve en yakın arkadaşlar için bunu öneririz.",
     "WhatsApp gruplarına göndermek hızlıdır ancak dikkat ister: grupta davet edilmeyen kişiler varsa kırgınlık yaratabilir, mesaj da kısa sürede diğer yazışmaların arasında kaybolur. Grubun tamamı davetliyse, örneğin bir arkadaş grubu ya da iş yerindeki ekibiniz, grup mesajı uygundur.",
     "WhatsApp'ın toplu mesaj (yayın) listesi özelliği ise ikisinin arasında bir yoldur: mesaj herkese ayrı ayrı, bire bir sohbet olarak ulaşır ve alıcılar birbirini görmez. Yalnız bu özellikte mesaj sadece sizin numaranızı rehberine kaydetmiş kişilere iletilir; numaranızı kaydetmemiş birine davetiye gitmeyebilir. Bu yüzden önemli misafirleri listeye güvenmek yerine ayrıca kontrol edin."],
    None, ["Aile büyükleri ve yakın akraba: bire bir mesaj, mümkünse önce telefon", "Yakın arkadaşlar: bire bir mesaj", "Tamamı davetli arkadaş ya da iş grubu: grup mesajı", "Kalabalık ama dağınık liste: toplu mesaj listesi, ardından kontrol"]),
   ("Aile büyüklerine örnek davet mesajları", ["Büyüklerinize yazarken saygılı bir hitap, kısa ve açık cümleler kullanın. Mesajın sonuna davetiye linkini eklemeniz yeterli:"],
    ["Sevgili teyzeciğim, hayatımızın en güzel gününde sizi de aramızda görmek bizi çok mutlu edecek. Düğün davetiyemizi aşağıdaki linkte bulabilirsiniz; tarih, saat ve konum bilgileri içinde. Hürmetlerimizle.",
     "Kıymetli amcacığım, ailelerimizin rızası ve duasıyla evleniyoruz. Bu mutlu günümüzde sizin de bulunmanız bizim için çok değerli. Davetiyemiz bu linkte, ellerinizden öperiz.",
     "Sevgili büyüklerimiz, düğünümüze sizi ailecek davet etmekten onur duyarız. Davetiyede konum ve program bilgisi var; gelip gelemeyeceğinizi davetiyedeki formdan bildirebilir ya da bize bir telefon açabilirsiniz.",
     "Canım anneannem, düğün davetiyemizi sana da göndermek istedik. Linke dokununca açılıyor; açamazsan hemen ara, birlikte bakalım."], None),
   ("Akraba ve arkadaşlara örnek davet mesajları", ["Yakın çevrenize daha samimi bir dil kullanabilirsiniz. Kısa, sıcak ve davetin ne olduğunu hemen anlatan mesajlar en iyi sonucu verir:"],
    ["Merhaba canım, büyük gün geldi! Düğünümüzde seni de yanımızda görmek istiyoruz. Davetiyemiz bu linkte; katılımını içindeki formdan bildirirsen çok seviniriz.",
     "Sevgili kuzenim, evleniyoruz! Bu mutluluğu seninle paylaşmadan olmazdı. Tüm detaylar davetiyede, şimdiden takvimine not et.",
     "Yıllardır her güzel anımızda yanımızdaydın, bu günde de olmanı istiyoruz. Düğün davetiyemiz aşağıda, yanıtını bekliyoruz.",
     "Hazırlıklar bitmek üzere ve en önemli eksiğimiz sensin. Davetiyemizi gönderiyoruz; gelirsen bizi çok mutlu edersin.",
     "Merhaba! Düğün tarihimiz kesinleşti, davetiyemiz bu linkte. Konum ve saat bilgisi içinde; kaç kişi geleceğinizi formdan bildirmeyi unutmayın."], None),
   ("İş arkadaşları ve daha resmi davetler için örnekler", ["İş çevrenize, öğretmenlerinize ya da ailenizin tanıdıklarına yazarken resmi ama sıcak bir dil uygundur:"],
    ["Merhaba, sizi düğünümüze davet etmekten mutluluk duyarız. Tarih, saat ve konum bilgilerini aşağıdaki davetiyede bulabilirsiniz. Katılımınızı davetiyedeki formdan bildirirseniz seviniriz.",
     "Değerli hocam, evliliğimizin ilk adımında sizi de aramızda görmek bize onur verir. Davetiyemizi bilgilerinize sunarız.",
     "Sevgili ekip arkadaşlarım, düğünümüze hepinizi davet ediyorum. Davetiye linkini paylaşıyorum; gelebilecekler formdan bildirirse organizasyonu planlamamız kolaylaşır."], None),
   ("Nişan, söz ve kına için örnek mesajlar", ["Daha küçük ve aile içi davetlerde mesaj da kısa ve samimi olabilir:"],
    ["Ailelerimizin huzurunda nişanlanıyoruz! Bu güzel günde sizi de aramızda görmek isteriz. Nişan davetiyemiz bu linkte.",
     "Söz törenimiz için sizi evimize bekliyoruz. Adres ve saat bilgisi davetiyede; gelip gelemeyeceğinizi bildirirseniz seviniriz.",
     "Kınamızda kızlar bir araya geliyoruz! Kına davetiyemizi gönderiyorum; kıyafet notunu da içinde bulabilirsin.",
     "Kına gecemizde sizin de bulunmanızı çok isteriz. Konum ve program davetiyede, şimdiden hoş geldiniz."], None),
   ("Hatırlatma ve katılım (LCV) mesajları", ["Davetiyeyi gönderdikten sonra yanıt vermeyenlere nazik bir hatırlatma yapmak tamamen normaldir; çoğu zaman misafir mesajı görmüş ama yanıtlamayı unutmuştur. Hatırlatmayı düğünden yaklaşık iki üç hafta önce, yalnızca yanıt vermeyen kişilere bire bir gönderin. Düğünden bir gün önce de konum bilgisini içeren kısa bir mesaj atabilirsiniz:"],
    ["Merhaba, düğün davetiyemizi görebildin mi? Salona kesin sayıyı bildirmemiz gerekiyor; gelip gelemeyeceğini davetiyedeki formdan ya da buradan yazarsan çok seviniriz.",
     "Küçük bir hatırlatma: katılım bilgisi için son günümüz yaklaşıyor. Davetiye linki aşağıda, yanıtını bekliyoruz.",
     "Yarın görüşüyoruz! Salonun konumu davetiyede, yol tarifi için konum düğmesine dokunman yeterli. Şimdiden hoş geldin.",
     "Davetimize katılacağını bildirdiğin için çok teşekkür ederiz, seni görmek için sabırsızlanıyoruz!"], None),
   ("Tarihi kaydedin ve düğün sonrası teşekkür mesajları", ["WhatsApp yalnızca davetiye için değil, davetten önceki ve sonraki küçük mesajlar için de en pratik yol. Tarih kesinleşir kesinleşmez kısa bir “tarihi kaydedin” mesajı, özellikle şehir dışındaki misafirlerin plan yapmasını kolaylaştırır; davetiyenin kendisi ise daha sonra gelir. Düğünden sonraki birkaç gün içinde gönderilen kişisel bir teşekkür mesajı da daveti güzel bir şekilde kapatır. Daha fazla hazır metin için ücretsiz tarihi kaydedin ve teşekkür mesajı araçlarımıza bakabilirsiniz:"],
    ["Müjdemizi vermek istedik: düğün tarihimiz kesinleşti! Davetiyemiz yakında gelecek, şimdiden takviminde o günü bizim için ayırır mısın?",
     "Sevgili büyüklerimiz, düğün tarihimiz belli oldu. Davetiyemizi ayrıca göndereceğiz; şehir dışından gelecekseniz planınızı şimdiden yapabilmeniz için haber vermek istedik.",
     "Dün gece yanımızda olduğun için çok teşekkür ederiz. Seni aramızda görmek günümüzü daha da güzelleştirdi.",
     "Kıymetli teyzeciğim, düğünümüze gelip duanızı esirgemediğiniz için ellerinizden öperiz. Hayır dualarınızla yeni hayatımıza başladık.",
     "Gelemesen de mesajın ve güzel dileklerin bize ulaştı, çok teşekkür ederiz. En kısa zamanda bir araya gelip fotoğraflara birlikte bakalım."], None),
   ("Kaçınılması gereken hatalar", ["WhatsApp'tan davet ederken en sık yapılan hatalar küçük görünür ama misafirin daveti nasıl algıladığını doğrudan etkiler:"],
    None, ["Linki hiçbir açıklama yazmadan, tek başına göndermek", "Aile büyüklerine yalnızca grup mesajıyla davet göndermek", "Davetsiz kişilerin de bulunduğu bir gruba davetiye atmak", "Gece geç saatlerde ya da çok erken saatlerde mesaj göndermek", "Linki göndermeden önce kendi telefonunuzda denememek", "Aynı kişiye farklı gruplardan defalarca aynı daveti göndermek", "Bilgi değiştiğinde yeni bir görsel hazırlayıp herkesin kafasını karıştırmak; davetiye sitesinde bilgiyi güncellemek yeterlidir", "Yanıt vermeyenlere ısrarcı ya da sitemli bir dille hatırlatma yapmak"]),
  ],
  sss=[("WhatsApp'tan davetiye göndermek kaba kaçar mı?", "Kişisel bir mesajla ve özenle hazırlanmış bir davetiyeyle gönderildiğinde kaba kaçmaz; bugün en yaygın davet yollarından biridir. Aile büyükleri için mesajın yanında kısa bir telefon açmak ya da birkaç kâğıt davetiye vermek inceliği tamamlar."),
       ("Davetiye WhatsApp gruplarına mı, kişilere tek tek mi gönderilmeli?", "Mümkünse tek tek göndermek en kişisel yoldur. Grubun tamamı davetliyse grup mesajı uygundur; davet edilmeyen kişilerin de bulunduğu gruplara davetiye göndermemeye dikkat edin. Toplu mesaj listesi kullanırsanız mesajın yalnızca numaranızı kaydetmiş kişilere ulaştığını unutmayın."),
       ("Davetiye mesajına ne yazılır?", "Kişinin adıyla başlayan bir hitap, davetin ne olduğu (düğün, nişan, kına), onu aranızda görmek istediğinizi anlatan bir cümle ve davetiye linki yeterlidir. Katılım bekliyorsanız yanıt vermesini rica eden kısa bir not ekleyin."),
       ("Davetiyeyi gönderdikten sonra bilgi değişirse herkese yeniden mesaj mı atmalıyım?", "Görsel bir davetiye gönderdiyseniz yeni görseli herkese yeniden göndermeniz gerekir. Davetiye sitesi kullanıyorsanız bilgiyi panelden güncellemeniz yeterlidir; link aynı kalır. Önemli bir değişiklikse misafirlere kısa bir bilgilendirme mesajı atmak yine de iyi olur."),
       ("WhatsApp'tan davetiye ne zaman gönderilmeli?", "Düğün davetiyeleri genellikle düğünden 4-6 hafta önce gönderilir; şehir dışından ya da yurt dışından gelecek misafirler için daha erken davranmak iyi olur. Mesajları gündüz ya da akşamüstü, makul saatlerde göndermek, aile büyükleri için de önceden kısa bir telefon açmak inceliği tamamlar."),
       ("Misafir davetiye linkini açamazsa ne yapmalıyım?", "Önce linki kendinize göndererek doğru kopyalandığından emin olun. Misafirinizin telefonunda link açılmıyorsa ya da teknolojiyle arası iyi değilse, tarih, saat ve adresi kısa bir mesajla ayrıca yazın veya telefonla arayın; özellikle aile büyükleri için bu küçük destek çok değerlidir."),
       ("Davetiyeyi görüp yanıt vermeyenlere nasıl hatırlatma yapılır?", "Katılım için belirlediğiniz son tarihten birkaç gün önce, yalnızca yanıt vermeyen kişilere bire bir ve nazik bir mesaj atın. Sitem etmeden, salona sayı bildirmeniz gerektiğini söyleyip davetiye linkini yeniden eklemeniz yeterlidir. Davetiye sitesinde katılım formu varsa yanıtlar listenize kendiliğinden düşer; kimin yanıt vermediğini kolayca görürsünüz.")]),
 dict(slug="nikah-davetiyesi-sozleri", kisa="Nikah davetiyesi sözleri", tur="Düğün",
  guncel=("2026-12-03", "3 Aralık 2026"),
  ilgili=[("davetiye-sozu-olusturucu","Davetiye sözü oluşturucu"),("tarihi-kaydet-mesaji","Tarihi kaydedin mesajı"),("nikah-sekeri-notu-olusturucu","Nikah şekeri notu oluşturucu"),("davetli-listesi","Davetli listesi aracı"),("2027-dugun-takvimi","2027 düğün takvimi"),("tesekkur-mesaji-olusturucu","Teşekkür mesajı oluşturucu")],
  cta=("Seçtiğiniz sözle nikah davetiyenizi hazırlayın", "Sözü kopyalayın, LaVie'de “Davet notu” alanına yapıştırın; nikah salonunun konumu, tören saati ve katılım formuyla birlikte zarfı açılan, müzikli dijital nikah davetiyenizi anında önizleyin. Kokteyl ya da yemek varsa ikinci adresi de ekleyin. 500 TL, tek seferlik."),
  title="Nikah Davetiyesi Sözleri: 33 Resmi, Modern ve Romantik Örnek | LaVie",
  desc="Nikah davetiyesi sözleri: resmi, modern, romantik, esprili, sade ve aile ağzından 33 örnek; nikah + kokteyl metinleri ve davetiyeye yazılması gerekenler.",
  h1=("Nikah Davetiyesi", "Sözleri"),
  giris="Nikah, evliliğin resmî olarak başladığı andır; pek çok çift için de düğünden bile daha duygusal bir an. Kimi çiftler yalnızca nikah töreni yapıp ardından küçük bir kokteyl ya da yemek veriyor, kimileri nikahı düğünle aynı gün kıyıyor, kimileri de nikahı ayrı bir günde, yakın çevresiyle sade biçimde gerçekleştiriyor. Hangisini seçerseniz seçin, davetiyenizdeki söz misafirlerinize bu günün havasını ilk anlatan cümle olacak. Bu rehberde klasik, modern, romantik ve aile ağzından yazılmış, doğrudan kopyalayıp kullanabileceğiniz nikah davetiyesi sözlerini ve davetiyeye yazılması gereken bilgileri bulacaksınız.",
  bolumler=[
   ("Nikah davetiyesi ile düğün davetiyesi arasındaki fark", ["Düğün davetiyesi genellikle uzun bir kutlamaya, yemeğe ve eğlenceye çağırır. Nikah davetiyesi ise daha kısa ve daha resmî bir anın, yani nikahın kıyılıp imzaların atılacağı törenin davetidir. Bu yüzden nikah davetiyelerinde dil çoğu zaman daha sade, daha ağırbaşlı ve daha net olur.",
     "Bir diğer fark da zamanlamadır. Nikah salonlarında törenler randevu saatine göre art arda yapıldığı için saat bilgisinin doğruluğu çok önemlidir; misafirlerin törenin başlangıcını kaçırmaması gerekir. Nikahın ardından bir kokteyl, yemek ya da düğün varsa bunu da davetiyede açıkça belirtmek, misafirin gününü planlamasını kolaylaştırır."], None, None),
   ("Nikah davetiyesine neler yazılır?", ["Söz ne kadar güzel olursa olsun, davetiyenin asıl görevi misafire doğru bilgiyi vermektir. Göndermeden önce şu bilgilerin eksiksiz olduğundan emin olun:"],
    None, ["Gelin ve damadın adları", "Davet eden aileler; geleneksel davetiyelerde iki tarafın aile adları yazılır", "Nikahın tarihi, günü ve saati", "Nikah salonunun ya da mekânın adı ve açık adresi", "Nikahın ardından kokteyl, yemek ya da düğün varsa bunun yeri ve saati", "Katılım (LCV) için son yanıt tarihi ve iletişim bilgisi", "Gerekliyse kıyafet, otopark ya da çocuk katılımıyla ilgili kısa bir not"]),
   ("Klasik ve resmi nikah davetiyesi sözleri", ["Aile büyüklerine, iş çevresine ve kalabalık bir davetli listesine hitap eden davetiyelerde ölçülü ve saygılı bir dil en güvenli tercihtir:"],
    ["Hayatlarımızı birleştireceğimiz nikah törenimizde sizleri de aramızda görmekten mutluluk duyarız.",
     "Ailelerimizin rızası ve dualarıyla nikahımızı kıyıyoruz. Bu anlamlı günde bizleri onurlandırmanızı rica ederiz.",
     "Evliliğimize ilk adımı atacağımız nikah törenimize teşrifinizi bekleriz.",
     "Yeni bir hayata “evet” diyeceğimiz bu güzel günde varlığınız bizim için en değerli hediye olacaktır.",
     "Nikah törenimizde sizleri de aramızda görmek, mutluluğumuzu tamamlayacaktır. Katılımınızı rica ederiz.",
     "Birlikte çıktığımız bu yolun ilk imzasını atarken sevdiklerimizin yanımızda olmasını diliyoruz. Nikahımıza davetlisiniz."], None),
   ("Modern ve kısa nikah davetiyesi sözleri", ["Arkadaş çevresine gönderilecek ya da sade bir tasarımla kullanılacak davetiyelerde kısa ve samimi cümleler daha iyi durur:"],
    ["Evet demeye hazırız! Nikahımızda sizi de görmek istiyoruz.",
     "Bir imza, bir ömür. Nikahımıza bekleriz.",
     "Resmî olarak “biz” oluyoruz. Bu anda yanımızda olur musunuz?",
     "Kısa bir tören, büyük bir mutluluk. Nikahımıza davetlisiniz.",
     "Yüzükler hazır, kalemler hazır; eksik olan bir tek sizsiniz.",
     "Aşkımızı resmîleştiriyoruz! Nikahımızda sizi aramızda görmekten mutluluk duyarız."], None),
   ("Romantik ve duygusal nikah davetiyesi sözleri", ["Hikâyenizi anlatan, biraz daha şiirsel bir dil istiyorsanız bu örneklerden ilham alabilirsiniz:"],
    ["Bir tesadüfle başlayan hikâyemize bu kez bilerek ve isteyerek imza atıyoruz. Bu anı bizimle paylaşmanızı isteriz.",
     "Aynı yöne bakmayı öğrendik; şimdi aynı yolda yürümeye karar verdik. Nikahımızda yanımızda olun.",
     "Kalplerimiz çoktan söz verdi, şimdi sıra imzalarımızda. Nikah törenimize davetlisiniz.",
     "Birbirimize “iyi ki” dediğimiz her günün en güzelini sizinle paylaşmak istiyoruz.",
     "Ömür boyu sürecek bir yolculuğun ilk sayfasını açıyoruz. O sayfada sizin de adınız olsun."], None),
   ("Aile ağzından nikah davetiyesi sözleri", ["Davetiyeyi ailelerin göndermesi, özellikle geleneksel davetlerde ve aile büyüklerinin tanıdıklarına gidecek davetiyelerde hâlâ çok yaygındır:"],
    ["Kızımız ile oğlumuzun nikah törenlerinde sizleri de aramızda görmekten şeref duyarız.",
     "Evlatlarımızın mutluluğunu sevdiklerimizle paylaşmak istiyoruz. Nikah törenlerine teşriflerinizi rica ederiz.",
     "Çocuklarımızın hayatlarını birleştirdiği bu mutlu günde sizleri de aramızda görmek bizleri onurlandıracaktır.",
     "Allah'ın izniyle evlatlarımızın nikahını kıyıyoruz. Bu hayırlı günde dualarınızla yanımızda olmanızı dileriz."], None),
   ("Sade nikah ve yalnızca yakınlarla tören için sözler", ["Büyük bir düğün yerine küçük, samimi bir nikah planlayan çiftler için davetiyede bu tercihi nazikçe hissettirmek iyi olur; misafir neyle karşılaşacağını bilir:"],
    ["Nikahımızı en yakınlarımızla, sade bir törenle kıyıyoruz. O küçük kalabalığın içinde sizin de olmanızı çok isteriz.",
     "Büyük bir düğün değil, içten bir an planladık. Nikahımızda yanımızda olmanız bizim için yeterli.",
     "Az ama öz bir davet: Nikahımıza yalnızca kalbimize en yakın olanları çağırıyoruz, siz de onlardan birisiniz.",
     "Gösterişsiz, samimi ve tamamen bizden bir gün. Nikah törenimizde sizi de aramızda görmek isteriz."], None),
   ("Esprili nikah davetiyesi sözleri", ["Arkadaş çevreniz geniş ve davetin havası neşeliyse, hafif bir espri davetiyeyi akılda kalıcı yapar. Aile büyüklerine giden davetiyeler için yine de daha ölçülü bir metin seçmenizi öneririz:"],
    ["Uzun bir deneme sürecinin ardından sözleşmeyi imzalamaya karar verdik. Nikahımıza bekleriz!",
     "Nikah memuru hazır, kalemler hazır, biz hazırız; alkışları sizden bekliyoruz.",
     "“Evet” demeyi aylardır prova ediyoruz, sonunda sahneye çıkıyoruz. Nikahımızı kaçırmayın!",
     "Bu işi artık resmîleştiriyoruz. İmzaları atarken en önde sizin alkışınızı duymak istiyoruz."], None),
   ("Nikah + kokteyl, nikah + yemek ve nikah + düğün için sözler", ["Nikahın ardından bir kutlama varsa, sözün içinde bunu da anmak misafirin programını netleştirir. Saat ve mekân bilgisini sözün altına ayrıca yazmayı unutmayın:"],
    ["Nikah törenimizin ardından vereceğimiz kokteylde sizleri de aramızda görmekten mutluluk duyarız.",
     "Nikahımızı kıydıktan sonra sevdiklerimizle küçük bir yemekte buluşmak istiyoruz. Bu güzel günde bize eşlik etmenizi dileriz.",
     "Nikah törenimizi ve ardından gelecek düğün kutlamamızı sizinle paylaşmak istiyoruz. Hepinizi bekliyoruz.",
     "Önce imzalar, sonra kutlama! Nikahımıza ve ardından gelecek kokteylimize davetlisiniz."], None),
   ("Doğru sözü seçerken ve davetiyeyi hazırlarken dikkat edilecekler", ["Nikah davetiyesi kısa bir metin olduğu için küçük ayrıntılar fark yaratır. Göndermeden önce şu noktaları gözden geçirin:"],
    None, ["Sözün tonunu davetin havasıyla eşleştirin; resmî bir salon nikahı için fazla esprili bir dil, aile büyükleri arasında yadırganabilir", "Birden fazla davetli grubunuz varsa (aile büyükleri, arkadaşlar) farklı tonda iki davetiye metni hazırlamayı düşünün", "Saati yazarken misafirlerin birkaç dakika erken gelmesi gerektiğini nazikçe belirtin; nikah salonlarında törenler genellikle zamanında başlar", "Nikah ve kutlama farklı mekânlardaysa iki adresi de ayrı ayrı ve açıkça yazın", "Sözü, isimleri ve tarihi yüksek sesle okuyarak kontrol edin; yazım hatası en çok bu kısa metinlerde göze batar", "Şiir ya da şarkı sözü kullanacaksanız, başkasının eserini kendi sözünüz gibi göstermeyin; kendi cümlelerinizle yazmak hem daha samimi hem daha güvenlidir"]),
  ],
  sss=[("Nikah davetiyesi ne zaman gönderilir?", "Misafirlerin gününü planlayabilmesi için davetiyeyi nikahtan birkaç hafta önce göndermek iyi olur; şehir dışından gelecek misafirler için daha erken haber vermek gerekir. Tarih erken kesinleştiyse önce kısa bir “tarihi kaydedin” mesajı gönderip davetiyeyi sonra iletebilirsiniz."),
       ("Nikah ve düğün aynı gündeyse iki ayrı davetiye mi hazırlanmalı?", "Gerekmez. Tek bir davetiyede önce nikahın, ardından düğünün saatini ve yerini ayrı satırlarda yazmanız yeterlidir. Yalnızca bazı misafirleri nikaha, herkesi düğüne çağırıyorsanız iki farklı davetiye metni hazırlamak karışıklığı önler."),
       ("Nikah şahitlerinin adı davetiyeye yazılır mı?", "Genellikle yazılmaz; davetiyede gelin ve damadın adları ile davet eden aileler yer alır. Şahitlerinize davetiyenin yanında kişisel bir mesaj ya da telefonla özellikle teşekkür etmek daha anlamlı olur."),
       ("Sadece nikah yapacağız, düğün olmayacak; davetiyede bunu belirtmeli miyiz?", "Belirtmeniz misafirler için faydalıdır. “Nikah törenimizin ardından küçük bir kokteyl vereceğiz” ya da “Nikahımızı sade bir törenle kıyıyoruz” gibi bir cümle, misafirin ne bekleyeceğini bilmesini sağlar ve yanlış beklentileri önler."),
       ("Nikah davetiyesinde “teşrifinizi rica ederiz” mi yazılmalı, “bekleriz” mi?", "İkisi de doğrudur; fark tondadır. “Teşrifinizi rica ederiz” daha resmî ve ağırbaşlıdır, aile büyüklerine ve iş çevresine giden davetiyelerde yakışır. “Bekleriz” ya da “davetlisiniz” daha sıcak ve gündeliktir, arkadaşlara giden davetiyelerde daha doğal durur. Tek bir metin kullanacaksanız “katılımınızdan mutluluk duyarız” gibi ikisinin ortası bir ifade herkese uyar."),
       ("Nikaha çocukların gelmemesini istiyorsak davetiyede nasıl belirtiriz?", "Kısa ve kibar bir notla belirtebilirsiniz: “Nikah törenimizi yetişkin misafirlerimizle planladık, anlayışınız için teşekkür ederiz.” Davetiyeyi kişilerin adıyla göndermek de kimin davetli olduğunu netleştirir. Yakın akrabalara bu kararı ayrıca telefonla anlatmak kırgınlıkların önüne geçer."),
       ("Nikah davetiyesi dijital olarak gönderilebilir mi?", "Evet; bugün nikah davetlerinin çoğu WhatsApp üzerinden link olarak gönderiliyor. Dijital davetiyede nikah salonunun konumu tek dokunuşla açılır, saat değişirse bilgiyi güncellersiniz ve katılım yanıtları formdan size ulaşır. Teknolojiyle arası iyi olmayan aile büyükleri için davetiyenin yanında kısa bir telefon açmak inceliği tamamlar.")]),
 dict(slug="dugun-hazirlik-listesi", kisa="Düğün hazırlık listesi", tur="Düğün",
  guncel=("2026-12-04", "4 Aralık 2026"),
  ilgili=[("dugun-butcesi-hesaplama","Düğün bütçesi hesaplama"),("davetli-listesi","Davetli listesi aracı"),("masa-plani","Düğün masa planı"),("taki-listesi","Düğün takı listesi"),("ceyiz-listesi","Çeyiz listesi"),("2027-dugun-takvimi","2027 düğün takvimi"),("dugun-geri-sayim","Düğün geri sayım"),("tesekkur-mesaji-olusturucu","Teşekkür mesajı oluşturucu")],
  cta=("Listedeki “davetiye” maddesini bugün tamamlayın", "Tarih ve mekân netleştiyse davetiyeyi beklemeye gerek yok: LaVie dijital düğün davetiyesi dakikalar içinde hazır olur; zarfı açılan, müzikli, konumlu ve katılım formlu. Saat ya da salon değişirse panelden güncellersiniz, LCV yanıtları tek listede toplanır. 500 TL, tek seferlik."),
  title="Düğün Hazırlık Listesi: Aylara Göre Yapılacaklar | LaVie",
  desc="Düğün hazırlık listesi: 12 ay öncesinden düğün gününe kadar aylara göre yapılacaklar; mekân, nikah başvurusu, gelinlik, davetiye, LCV ve son hafta kontrolü.",
  h1=("Düğün Hazırlık", "Listesi"),
  giris="Düğün hazırlığı, aynı anda onlarca kararın verildiği uzun bir süreç. Mekân, nikah tarihi, gelinlik, fotoğrafçı, davetiye, takı, kına ve nişan derken bir şeyin unutulması çok kolay. İşin sırrı, her şeyi aynı anda düşünmek yerine işleri zamana yaymak. Bu rehberde düğününüzden yaklaşık bir yıl öncesinden başlayıp düğün sonrasına kadar uzanan, aylara göre bölünmüş bir hazırlık listesi bulacaksınız. Hazırlık süreniz daha kısaysa endişelenmeyin; ilk maddelerden başlayıp listeyi kendi takviminize sıkıştırabilirsiniz.",
  bolumler=[
   ("Listeyi kullanmadan önce: süreyi kendinize göre ayarlayın", ["Aşağıdaki zaman aralıkları bir yol haritasıdır, katı bir kural değil. Yaz aylarında, hafta sonlarında ya da bayram sonrası gibi yoğun dönemlerde düğün yapacaksanız mekân, fotoğrafçı ve kuaför gibi talebi yüksek hizmetleri daha erken ayırtmanız gerekebilir. Daha sakin bir dönemde ya da küçük bir davette ise aynı işler çok daha kısa sürede halledilebilir.",
     "Listeye başlamadan önce iki ailenin beklentilerini konuşmak, sonradan yaşanabilecek pek çok gerginliği önler. Kaç kişilik bir düğün düşündüğünüz, nişan ve kınanın yapılıp yapılmayacağı, masrafların nasıl paylaşılacağı ve hangi kararları kimin vereceği netleşirse liste çok daha kolay ilerler. Rakamları konuşurken ücretsiz [düğün bütçesi hesaplama](/dugun-butcesi-hesaplama) aracımızla kalemleri tek tabloda toplayabilirsiniz."],
    None, ["Ortak bir not dosyası ya da tablo açın; her maddeye sorumlu kişiyi ve son tarihi yazın", "Bütçenizi en baştan belirleyin ve büyük kalemleri önceliğe göre sıralayın", "Sözleşme, kapora ve ödeme bilgilerini tek bir yerde saklayın", "Haftada bir kısa bir “düğün toplantısı” yapıp listeyi birlikte güncelleyin"]),
   ("12–10 ay kala: temel kararlar", ["İlk dönem, diğer bütün kararları belirleyen büyük konuların zamanıdır. Tarih ve mekân netleşmeden davetiye, fotoğrafçı ya da gelinlik gibi işleri planlamak zorlaşır. Tarih seçerken [2027 düğün takvimi](/2027-dugun-takvimi) sayfamızdaki bayram ve tatil günlerine göz atmak, misafirlerin gelemeyeceği haftaları baştan elemenizi sağlar. Nişan da yapılacaksa ayrıntılar için [nişan hazırlıkları](/nisan-hazirliklari) rehberimize bakabilirsiniz."],
    None, ["Düğün için düşündüğünüz tarih aralığını belirleyin; bayramlara, Ramazan'a ve ailenin önemli günlerine denk gelip gelmediğini kontrol edin", "Toplam bütçeyi ve kabaca davetli sayısını belirleyin", "Düğün tarzına karar verin: salon, kır bahçesi, otel, restoran ya da sadece nikah ve yemek", "Birkaç mekânı gezin; kapasite, menü, saat sınırı, otopark ve ulaşım bilgilerini karşılaştırın", "Mekânı ayırtın ve sözleşmedeki iptal, erteleme ve ek ücret maddelerini dikkatle okuyun", "Nişan ve kına yapılacaksa bunların tarihlerini de kabaca belirleyin", "İlk taslak davetli listesini iki aileyle birlikte çıkarın"]),
   ("9–7 ay kala: ekibi kurun", ["Tarih ve mekân kesinleşince, düğün gününüzü birlikte yaratacak kişileri seçme zamanı gelir. Talebi yüksek hizmet verenlerin takvimi erken dolabildiği için bu dönemde rezervasyon yapmak rahatlatır."],
    None, ["Fotoğrafçı ve video çekimi için portfolyolara bakın, tam bir düğün çekimini baştan sona izlemeyi isteyin", "Müzik için DJ, orkestra ya da canlı müzik seçeneklerini değerlendirin", "Gelinlik araştırmasına başlayın; hazır alım, kiralama ya da diktirme seçeneklerinin süresini sorun", "Gelin kuaförü ve makyaj için deneme randevusu ayarlayın", "Düğün organizasyonu, süsleme ve çiçek işlerini kimin üstleneceğini belirleyin", "Şehir dışından gelecek misafirler varsa konaklama seçeneklerini not edin", "Tarih kesinleştiyse yakın çevrenize kısa bir “tarihi kaydedin” mesajı gönderin"]),
   ("6–4 ay kala: ayrıntılar ve resmî işler", ["Bu dönemde düğünün görünümü şekillenmeye başlar. Aynı zamanda nikahla ilgili resmî işlerin araştırılması için de doğru zamandır; son haftalara bırakılan evrak işleri gereksiz stres yaratır."],
    None, ["Nikahı kıyacağınız belediyenin evlendirme memurluğuna başvuru koşullarını, gerekli belgeleri ve randevu durumunu sorun; nikah tarih ve saatini ayırtın", "Nikah şahitlerinizi belirleyin ve kendilerine haber verin", "Gelinlik ve damatlığı seçin, prova takvimini öğrenin", "Gelin arabasını ve süslemesini ayarlayın", "Davetiye tasarımını seçin, davetiye sözünü yazın", "Takı, alyans ve düğün yüzüklerine karar verin", "Balayı planlıyorsanız tarih ve rezervasyonları netleştirin; pasaport ve vize gerekiyorsa sürelerini kontrol edin", "Çeyiz ve ev hazırlığı devam ediyorsa eksik listesini çıkarın"]),
   ("3–2 ay kala: davetiye ve program", ["Davetiyeler gönderilir, düğün gününün akışı kâğıda dökülür. Davetli listesinin kesinleşmesi bu dönemin en önemli işidir; mekânın menü ve masa planı bu sayıya göre yapılacaktır. Göndermenin doğru zamanı için [davetiye ne zaman gönderilir](/davetiye-ne-zaman-gonderilir), metin için [düğün davetiyesi sözleri](/dugun-davetiyesi-sozleri), katılım takibi için de [LCV nedir](/lcv-nedir) yazılarımız işinizi kolaylaştırır. Davetiyeyi link olarak paylaşacaksanız [WhatsApp'tan davetiye gönderme](/whatsapp-davetiye-gonderme) rehberinde adım adım anlattık."],
    None, ["Davetli listesini kesinleştirin; ad soyad ve telefon numaralarını eksiksiz toplayın", "Davetiyeleri gönderin; dijital davetiyede katılım (LCV) formunu ve son yanıt tarihini belirtin", "Aile büyüklerine davetiyeyi telefonla ya da elden iletmeyi planlayın", "Düğün gününün saat saat akışını yazın: hazırlık, gelin alma, nikah, fotoğraf çekimi, yemek, ilk dans, pasta", "İlk dans şarkısını seçin, isterseniz birkaç ders alın", "Menü tadımına gidin ve son menüyü onaylayın", "Nikah şekeri, hediyelik ve masa süslemelerini sipariş edin", "Kına gecesi yapılacaksa bindallı, kına tepsisi ve program hazırlığını başlatın"]),
   ("1 ay kala: kesinleştirme zamanı", ["Son ayda yeni kararlar vermek yerine, verilmiş kararları kontrol etmeye odaklanın. Her hizmet verenle bir kez daha konuşup saatleri ve beklentileri teyit etmek, düğün günü sürprizlerini büyük ölçüde önler. Kesin sayı belli olunca [masa planı](/masa-plani) aracıyla oturma düzenini birkaç dakikada çıkarabilirsiniz."],
    None, ["Yanıt vermeyen davetlilere nazik bir hatırlatma mesajı gönderin", "Kesin misafir sayısını mekâna bildirin ve masa planını hazırlayın", "Fotoğrafçı, kuaför, müzik, araç ve organizasyon ekibiyle saatleri teyit edin; her birine düğün günü akışını gönderin", "Gelinlik ve damatlığın son provasını yapın", "Gelin ayakkabısını evde giyip alıştırın", "Kalan ödemeleri ve kimin, ne zaman ödeyeceğini listeleyin", "Nikah için gerekli belgeleri tamamlayın ve tek bir dosyada toplayın"]),
   ("Son hafta ve düğünden bir gün önce", ["Son hafta, yorgunluğun en çok hissedildiği zamandır. İşleri mümkün olduğunca aile ve arkadaşlarınızla paylaşın, kendinize de dinlenme zamanı bırakın."],
    None, ["Düğün günü için bir sorumlu kişi belirleyin; hizmet verenler sorularını size değil ona sorsun", "Ödeme zarflarını ve bahşişleri hazırlayıp sorumlu kişiye teslim edin", "Acil durum çantası hazırlayın: yedek çorap, iğne iplik, çengelli iğne, yara bandı, şarj aleti, mendil, düzenli kullandığınız ilaçlar", "Misafirlere düğünden bir gün önce saat ve konumu hatırlatan kısa bir mesaj gönderin", "Alyansları, nikah belgelerini ve kimlikleri tek bir çantaya koyun", "Erken yatın ve bol su için"]),
   ("Düğün günü ve sonrası", ["Düğün günü listeye bakmak yerine anın tadını çıkarmaya çalışın; hazırlığı iyi yaptıysanız aksilikleri sorumlu kişiniz halleder. Düğünden sonraki birkaç hafta ise teşekkür ve kapanış işleriyle geçer."],
    None, ["Güne kahvaltıyla başlayın; yoğun bir günde aç kalmak en sık yapılan hatalardan biridir", "Telefonunuzu bir yakınınıza emanet edin", "Gelinlik, damatlık ve kiralık ürünlerin iade tarihlerini not edin", "Takılan takıları ve gelen hediyeleri kayda geçirin", "Misafirlere, aile büyüklerine ve emeği geçenlere teşekkür mesajı gönderin", "Fotoğraf ve videonun teslim tarihini takip edin", "Nikahtan sonra kimlik, banka ve diğer kayıtlarda soyadı değişikliği gerekiyorsa listesini çıkarın"]),
  ],
  sss=[("Düğün hazırlığına kaç ay önceden başlanmalı?", "Kalabalık bir düğün ve yoğun bir sezon için yaklaşık bir yıl önceden başlamak rahat bir hazırlık sağlar. Daha küçük bir davet ya da daha sakin bir dönem için birkaç ay da yetebilir. Önemli olan mekân ve nikah tarihi gibi diğer her şeyi belirleyen kararları ilk iş olarak vermektir."),
       ("Düğün hazırlığında ilk ne yapılır?", "Önce iki aileyle birlikte bütçe, yaklaşık davetli sayısı ve düğün tarzı konuşulur. Ardından tarih aralığı belirlenir ve mekân ayırtılır. Fotoğrafçı, müzik, gelinlik ve davetiye gibi diğer bütün işler bu kararlara göre planlanır."),
       ("Davetiyeler düğünden ne kadar önce gönderilmeli?", "Misafirlerin gününü planlayabilmesi için davetiyeyi düğünden birkaç hafta önce göndermek iyi olur; şehir dışından ya da yurt dışından gelecek misafirlere daha erken haber vermek gerekir. Tarih erken kesinleştiyse önce kısa bir “tarihi kaydedin” mesajı gönderebilirsiniz."),
       ("Hazırlık listesi aileler arasında nasıl paylaşılmalı?", "En pratik yol, herkesin görebildiği ortak bir liste tutmak ve her maddenin yanına sorumlu kişiyi ve son tarihi yazmaktır. Böylece kimin neyi üstlendiği netleşir, aynı iş iki kez yapılmaz ve unutulan madde kalmaz."),
       ("Düğüne 3 ay kaldı, hazırlığa yetişir miyiz?", "Çoğu durumda evet. Önce mekân ve nikah tarihini netleştirin, ardından fotoğrafçı, kuaför ve müzik gibi takvimi çabuk dolan hizmetleri ayırtın. Gelinlikte diktirme yerine hazır alım ya da kiralama daha kısa sürer. Davetiyeyi dijital hazırlamak baskı ve dağıtım süresini ortadan kaldırır; tarih kesinleştiği gün gönderebilirsiniz."),
       ("Düğün hazırlığında en sık unutulan işler nelerdir?", "Nikah için gerekli belgelerin ve randevunun zamanında alınması, nikah şahitlerine haber verilmesi, kiralık ürünlerin iade tarihleri, hizmet verenlere düğün günü akışının gönderilmesi ve yanıt vermeyen davetlilere hatırlatma yapılması en sık atlanan maddelerdir. Listeyi her hafta birlikte gözden geçirmek bunları yakalamanın en kolay yoludur."),
       ("Davetiye hazırlık listesinde hangi aşamaya denk gelir?", "Davetiye tasarımı ve metni genellikle düğünden birkaç ay önce, tarih ve mekân kesinleştikten sonra hazırlanır; gönderim ise davetli listesi netleşince yapılır. Dijital davetiyede bu iki adım arasındaki baskı ve dağıtım süresi olmadığı için hazırlığı tarih kesinleştiği anda tamamlayabilir, bilgiler değişirse sonradan güncelleyebilirsiniz.")]),
 dict(slug="kina-gecesi-nasil-yapilir", kisa="Kına gecesi nasıl yapılır?", tur="Kına",
  guncel=("2026-12-05", "5 Aralık 2026"),
  ilgili=[("davetli-listesi","Davetli listesi aracı"),("davetiye-sozu-olusturucu","Davetiye sözü oluşturucu"),("dugun-butcesi-hesaplama","Düğün bütçesi hesaplama"),("taki-listesi","Düğün takı listesi"),("tarihi-kaydet-mesaji","Tarihi kaydedin mesajı"),("tesekkur-mesaji-olusturucu","Teşekkür mesajı oluşturucu")],
  cta=("Kına gecenizin davetiyesi hazırlık listesinin en kolay maddesi olsun", "LaVie'de bindallı renklerine yakışan kına temalı tasarımı seçin, davet notunu, saati ve konumu ekleyin; “gece kadınlara özeldir” ya da kıyafet notu gibi ayrıntıları da yazın. Zarfı açılan, müzikli ve katılım formlu dijital kına davetiyeniz dakikalar içinde hazır, kesin misafir sayısı da tek ekranda. 500 TL, tek seferlik."),
  title="Kına Gecesi Nasıl Yapılır? Adım Adım Program ve Hazırlık | LaVie",
  desc="Kına gecesi nasıl yapılır? Tarih ve mekân, kına tepsisi, bindallı, adım adım program, bütçe, davetiye ve son gün kontrol listesiyle eksiksiz kına rehberi.",
  h1=("Kına Gecesi", "Nasıl Yapılır?"),
  giris="Kına gecesi, gelinin baba evinden ayrılmadan önce ailesi, akrabaları ve arkadaşlarıyla geçirdiği, hem hüzünlü hem neşeli bir veda akşamıdır. Yöreden yöreye, aileden aileye değişen pek çok ayrıntısı olsa da temel akış çoğu yerde benzerdir: misafirler toplanır, gelin bindallısıyla gelir, türküler eşliğinde avucuna kına yakılır, ardından eğlence başlar. Bu rehberde kına gecesini baştan sona nasıl planlayacağınızı; tarih ve mekân seçiminden kına tepsisine, programın sırasından davetiyeye kadar adım adım anlatıyoruz. Kendi ailenizin geleneklerini temel alın, buradaki önerileri ise ihtiyacınıza göre uyarlayın.",
  bolumler=[
   ("Tarih, mekân ve davetli sayısını belirleyin", ["Kına gecesi geleneksel olarak düğünden bir gün ya da birkaç gün önce yapılır. Düğünle arka arkaya iki yoğun akşam gelinin yorulmasına yol açabileceği için bazı aileler araya bir gün koymayı tercih eder. Şehir dışından gelecek misafirler varsa, kına ve düğünün yakın tarihlerde olması onların iki etkinliğe birden katılmasını kolaylaştırır.",
     "Mekân seçimi davetli sayısına göre değişir; sayıyı netleştirmek için ücretsiz [davetli listesi aracı](/davetli-listesi) ile iki ailenin listesini tek yerde toplayabilirsiniz. Küçük ve samimi bir kına için gelinin evi ya da bir bahçe yeterliyken, kalabalık kınalar için kına salonları, restoranlar veya düğün salonları tercih edilir. Kına geleneksel olarak kadınların toplandığı bir gece olsa da günümüzde pek çok ailede karma kutlanıyor; bunu iki aile önceden konuşup netleştirmelidir."],
    None, ["Düğün tarihine göre kına gününü belirleyin ve iki aileye birlikte danışın", "Davetli listesini çıkarın; yalnızca kadınlar mı, karma mı olacağına karar verin", "Mekânın kapasitesini, saat sınırını, ses sistemini ve otopark durumunu sorun", "Evde yapacaksanız komşuları önceden bilgilendirin ve geç saat ses düzeyini düşünün", "Kış aylarında açık alan seçtiyseniz ısıtma ya da kapalı alternatif ayarlayın"]),
   ("Kına tepsisi ve gerekli malzemeler", ["Kına gecesinin en önemli anı kına yakma olduğu için tepsi ve malzemeler önceden eksiksiz hazırlanmalıdır. Kına tozunun birkaç saat önceden ılık suyla, kimi yörelerde demlenmiş çay ya da limon suyuyla karıştırılıp dinlendirilmesi rengin daha iyi çıkmasını sağlar. Ciltte hassasiyet olabileceğinden, kınayı kullanacak kişilerin önceden küçük bir alanda denemesi iyi olur.",
     "Tepsi, geleneğe göre süslenir; mumlar, kurdeleler ve çiçeklerle hazırlanan bir kına tepsisi hem fotoğraflarda güzel görünür hem de gecenin simgesi olur. Mumlu tepsiyle dolaşılırken açık ateşe dikkat edin; bindallının ve tülün mumlara yaklaşmaması gerekir."],
    None, ["Kına tozu ve karıştırmak için kap, kaşık", "Süslü kına tepsisi, mumlar ve mumluklar", "Gelinin avucuna konacak altın ya da madeni para (yöreye göre)", "Kınayı sarmak için tül, gazlı bez veya kına eldiveni", "Gelinin başına örtülecek kırmızı tül ya da duvak", "Misafirlere dağıtılacak küçük kına keseleri ya da kına hediyelikleri", "Islak mendil, kâğıt havlu ve eldiven; kına lekesi giysilerden zor çıkar"]),
   ("Bindallı ve gelinin hazırlığı", ["Bindallı, kadife üzerine altın ya da gümüş renkli işlemelerle hazırlanan geleneksel kına kıyafetidir. Mor, bordo, kırmızı ve zümrüt yeşili en sık tercih edilen renklerdir. Bindallıyı satın alabilir, kiralayabilir ya da diktirebilirsiniz; hangisini seçerseniz seçin provasını kınadan birkaç gün önce yapın.",
     "Gece boyunca gelin hem dans edecek hem uzun süre oturacağı için rahatlık önemlidir. Bindallının altına giyilecek ayakkabının rahat olması, saç ve makyajın da hem tül altında hem eğlencede bozulmayacak şekilde yapılması akşamı kolaylaştırır. Bazı gelinler gecenin ilk bölümünde bindallı, eğlence bölümünde ise daha hafif bir abiye giymeyi tercih eder."],
    None, ["Bindallı ve tülün provasını önceden yapın", "Kıyafet değiştirecekseniz ikinci kıyafeti ve aksesuarları ayrı bir çantada hazırlayın", "Rahat bir ayakkabı ya da dans için yedek ayakkabı bulundurun", "Kuaför ve makyaj saatini kına başlangıcına göre planlayın"]),
   ("Kına gecesinin akışı: adım adım program", ["Her ailenin kına gecesi biraz farklı geçse de aşağıdaki sıra pek çok yerde uygulanan, misafirlerin de alışkın olduğu bir akıştır. Programı önceden kâğıda döküp müzisyen ya da DJ ile paylaşmak, gecenin aksamadan ilerlemesini sağlar."],
    None, ["Misafirlerin karşılanması ve ikramların sunulması", "Gelinin bindallı ve başında kırmızı tülle salona girişi; genellikle bir yakını ya da damadın annesi eşliğinde", "Gelinin ortaya hazırlanan sandalyeye oturtulması ve etrafında mumlu tepsilerle halka olunması", "Kına türküleri eşliğinde gelinin ağlatılması; bu bölüm gecenin en duygusal anıdır", "Kına yakma: genellikle mutlu evliliği olan bir kadın ya da damadın annesi tarafından yapılır", "Gelinin avucuna para veya altın konması, ellerin tülle sarılması", "Misafirlerin de isterse kına yakınması", "Eğlence bölümü: halaylar, oyunlar, dans ve yöresel müzikler", "Pasta veya tatlı ikramı ve gecenin kapanışı"]),
   ("Kına türküleri, müzik ve eğlence", ["Kına gecesinin havasını büyük ölçüde müzik belirler. Gelinin ağlatıldığı bölümde çalınan geleneksel kına türküleri, yöreye göre değişir; ailenin büyüklerine hangi türkülerin söylenmesini istediklerini sormak, geceye kişisel bir anlam katar. Eğlence bölümünde ise halay, çiftetelli ve güncel şarkılar bir arada çalınabilir.",
     "Müzik için davul zurna, canlı saz ekibi, DJ ya da hazırladığınız bir çalma listesi seçeneklerinden birini tercih edebilirsiniz. Hangisini seçerseniz seçin, gecenin akışını ve hangi bölümde hangi müziğin çalacağını önceden konuşun. Son yıllarda gelin ve arkadaşlarının hazırladığı küçük koreografiler, temalı köşeler ve fotoğraf alanları da kına gecelerinde sıkça görülüyor."],
    None, ["Ağlatma bölümü için türkü listesini aile büyükleriyle birlikte belirleyin", "Eğlence bölümünün başlama saatini müzik ekibine bildirin", "Kalabalık davetlerde mikrofon ve ses sistemini önceden test edin", "Fotoğraf ve video çekimi için gelinin giriş ve kına yakma anlarını çekecek birini görevlendirin"]),
   ("İkram ve masa düzeni", ["Kına gecesi ikramları ailenin tercihine ve davetin büyüklüğüne göre değişir. Akşam yemeği verilebileceği gibi, yalnızca kuru pasta, börek, tatlı ve içeceklerden oluşan bir ikram da yeterlidir. Önemli olan misafir sayısını önceden bilmek ve ikramı buna göre ayarlamaktır; bu da katılım yanıtlarını zamanında toplamakla mümkündür.",
     "Masa düzeninde gelinin oturacağı alan, halka olunacak boş alan ve dans alanı önceden planlanmalıdır. Yaşlı misafirlerin müzik hoparlörlerine çok yakın oturmaması ve gelinin görüldüğü bir yerde yer almaları da düşünceli bir ayrıntıdır."],
    None, None),
   ("Kına davetiyesi ve misafirlere haber verme", ["Kına gecesine genellikle düğüne göre daha dar bir çevre çağrılır; bu yüzden davetiyeyi ayrı hazırlamak ya da düğün davetiyesinde kına bilgisini ayrı satırda belirtmek karışıklığı önler. Davetiyede tarih, saat, açık adres ve varsa kıyafet notu (örneğin “Bindallı ve yöresel kıyafetlerinizle bekleriz”) yer almalıdır.",
     "Dijital davetiye kullanırsanız konumu harita bağlantısıyla ekleyebilir, katılım yanıtlarını tek yerde toplayabilir ve saat değişirse bilgileri sonradan güncelleyebilirsiniz. Hazır metinler için [kına davetiyesi sözleri](/kina-davetiyesi-sozleri) rehberimize, gönderim sırası ve eşlik mesajı örnekleri için de [WhatsApp'tan davetiye gönderme](/whatsapp-davetiye-gonderme) yazımıza göz atabilirsiniz. Tasarımları ve canlı örneği [dijital kına davetiyesi](/dijital-kina-davetiyesi) sayfamızda görebilirsiniz."],
    None, ["Davetiyeyi kınadan birkaç hafta önce gönderin", "Kınanın yalnızca kadınlara mı, karma mı olduğunu davetiyede açıkça belirtin", "Kına ve düğün farklı mekânlardaysa iki adresi karıştırmamaya dikkat edin", "Bir gün önce saat ve konumu hatırlatan kısa bir mesaj gönderin"]),
   ("Kına gecesi bütçesi ve takıların kaydı", ["Kına gecesinin maliyeti büyük ölçüde üç kaleme bağlıdır: mekân, ikram ve müzik. Evde ya da bahçede yapılan bir kınada mekân gideri neredeyse ortadan kalkarken, salonda yapılan bir kınada kişi başı ikram ücreti toplam bütçeyi belirler. Bu yüzden önce kesin davetli sayısını, ardından ikram türünü netleştirmek bütçeyi en çok sadeleştiren adımdır. Kına kalemlerini düğün masraflarıyla birlikte görmek isterseniz [düğün bütçesi hesaplama](/dugun-butcesi-hesaplama) aracına kına satırlarını ayrıca ekleyebilirsiniz.",
     "Birçok yörede kına gecesinde de geline takı takılır ya da avucuna altın konur. Gecenin telaşında kimin ne taktığı kolayca unutulduğu için, bir yakınınızı bu iş için görevlendirmek ve takıları anında kaydetmek sonradan yaşanabilecek karışıklığı önler. Bunun için ücretsiz [düğün takı listesi](/taki-listesi) aracını kına gecesinde de kullanabilirsiniz."],
    None, ["Mekân, ikram, müzik, süsleme, bindallı ve kına malzemelerini ayrı kalemler olarak yazın", "Masrafların iki aile arasında nasıl paylaşılacağını kalem kalem netleştirin", "Kişi başı ücretli ikramlarda kesin sayıyı mekâna ne zamana kadar bildirmeniz gerektiğini sorun", "Bindallıyı kiralayacaksanız teslim ve iade tarihlerini not edin", "Takıları kaydedecek kişiyi ve kullanacağı listeyi önceden belirleyin"]),
   ("Kınadan önceki gün kontrol listesi", ["Son gün yeni bir iş üstlenmek yerine her şeyin yerinde olduğunu kontrol etmeye odaklanın. Gece boyunca gelinin ve annesinin işlerle uğraşmaması için bir yakını “kına sorumlusu” olarak belirlemek çok rahatlatır."],
    None, ["Kına tozunu, tepsiyi, mumları ve tülü tek bir kutuda toplayın", "Bindallıyı ütületin, aksesuarlarını yanına koyun", "Müzik ekibi, mekân ve ikram ile saatleri teyit edin", "Kınayı yakacak kişiye görevini önceden hatırlatın", "Çakmak, yedek mum, ıslak mendil ve küçük bir acil durum çantası hazırlayın", "Gecenin sonunda misafirlere teşekkür mesajı göndermeyi not edin"]),
  ],
  sss=[("Kına gecesi düğünden kaç gün önce yapılır?", "Geleneksel olarak düğünden bir gün önce yapılır. Ancak arka arkaya iki yoğun akşam yorucu olabileceği için pek çok aile kınayı düğünden iki üç gün önce ya da düğünden önceki hafta sonu yapmayı tercih ediyor. Önemli olan iki ailenin ve özellikle şehir dışından gelecek misafirlerin durumunu birlikte değerlendirmektir."),
       ("Kına gecesinde kınayı kim yakar?", "Geleneğe göre kınayı genellikle damadın annesi ya da evliliği mutlu giden, sevilen bir yakın kadın yakar. Bazı yörelerde bu görev gelinin annesine ya da kayınvalideye verilir. Ailenizde bir gelenek varsa onu sürdürmek, yoksa gelin için anlamlı olan kişiye bu onuru vermek en güzelidir."),
       ("Kına gecesi masraflarını kim karşılar?", "Bu konu yöreden yöreye ve aileden aileye değişir. Bazı yerlerde kına gelin tarafının, bazı yerlerde damat tarafının sorumluluğundadır; giderek daha çok aile ise masrafları paylaşıyor. Tartışma çıkmaması için bu konuyu düğün planlamasının başında iki aileyle açıkça konuşmak gerekir."),
       ("Kına gecesine damat katılır mı?", "Geleneksel kına gecesi kadınlar arasında geçer ve damat yalnızca belirli bir anda, örneğin kına yakıldıktan sonra kısa bir süre için gelir. Günümüzde karma kutlanan kınalarda damat ve arkadaşları geceye baştan katılabiliyor. Hangi düzenin uygulanacağını iki aile önceden belirleyip davetiyede belirtmelidir."),
       ("Kına gecesi kaç saat sürer, saat kaçta başlar?", "Çoğu kına gecesi akşam yemeğinden sonra, genellikle akşam saatlerinde başlar ve birkaç saat sürer. Mekânda yapılan kınalarda bitiş saati çoğunlukla mekânın saat sınırına göre belirlenir; evde yapılan kınalarda ise komşuları düşünerek eğlence bölümünü makul bir saatte bitirmek iyi olur. Başlangıç saatini davetiyeye açıkça yazmak, gelinin girişini tüm misafirlerin görmesini sağlar."),
       ("Kına gecesinde misafirler ne giyer?", "Kına gecesi düğüne göre daha rahat bir davettir; misafirler genellikle şık ama abartısız kıyafetler tercih eder. Bazı aileler misafirlerden de bindallı, yöresel kıyafet ya da belirli bir renk ister; böyle bir isteğiniz varsa davetiyeye kısa bir not olarak eklemek en kolay yoldur. Kına lekesi giysilerden zor çıktığı için kına yakınmayı düşünen misafirlerin açık renkli kıyafetlerden kaçınması da pratik bir öneridir."),
       ("Kına davetiyesi kınadan ne kadar önce gönderilmeli?", "Genellikle kınadan iki ila dört hafta önce göndermek yeterlidir; şehir dışından gelecek misafirlere daha erken haber vermek iyi olur. Kına ve düğün davetiyesini aynı anda gönderiyorsanız iki tarihi ve adresi karıştırılmayacak şekilde ayrı ayrı belirtin. Ayrıntılı zamanlama için davetiye ne zaman gönderilir rehberimize bakabilirsiniz.")]),
 dict(slug="nisan-hazirliklari", kisa="Nişan hazırlıkları", tur="Nişan",
  guncel=("2026-12-02", "2 Aralık 2026"),
  ilgili=[("davetli-listesi","Davetli listesi aracı"),("davetiye-sozu-olusturucu","Davetiye sözü oluşturucu"),("taki-listesi","Düğün takı listesi"),("ceyiz-listesi","Çeyiz listesi"),("dugun-butcesi-hesaplama","Düğün bütçesi hesaplama"),("tarihi-kaydet-mesaji","Tarihi kaydedin mesajı"),("tesekkur-mesaji-olusturucu","Teşekkür mesajı oluşturucu")],
  cta=("Nişan davetiyenizi listeden hemen düşün", "LaVie'de nişan temalı tasarımı seçin, isimleri, saati ve konumu ekleyin; zarfı açılan, müzikli ve katılım formlu dijital nişan davetiyeniz dakikalar içinde hazır olur. 500 TL, tek seferlik."),
  title="Nişan Hazırlıkları: Adım Adım Nişan Kontrol Listesi ve Program Akışı | LaVie",
  desc="Nişan hazırlıkları: kız istemeden sonra tarih ve mekân seçimi, nişan yüzüğü ve takılar, nişan tepsisi, kıyafet, nişan bohçası, davetiye, ikram, tören akışı ve son hafta kontrol listesi.",
  h1=("Nişan", "Hazırlıkları"),
  giris="Kız isteme ve söz faslı tamamlandıktan sonra sıra, iki ailenin ve yakın çevrenin bir araya geldiği nişan törenine gelir. Nişan, düğün kadar kalabalık ve uzun olmasa da kendi içinde pek çok küçük ayrıntı barındırır: yüzükler, nişan tepsisi, takılar, kıyafetler, ikramlar ve tabii ki davetiye. Bu rehberde nişan hazırlıklarını, iki ailenin konuşması gereken ilk konulardan nişan gününün akışına kadar sırasıyla anlatıyoruz. Gelenekler yöreden yöreye ve aileden aileye değiştiği için buradaki listeyi bir başlangıç noktası olarak kullanın; kendi ailelerinizin alışkanlıklarını her zaman öncelikli tutun.",
  bolumler=[
   ("Önce iki aile konuşsun: nişanın çerçevesini belirleyin", ["Nişan hazırlıklarında yaşanan gerginliklerin çoğu, beklentilerin baştan konuşulmamasından kaynaklanır. Bu yüzden ilk adım, iki ailenin bir araya gelip nişanın nasıl bir tören olacağını netleştirmesidir. Bazı aileler evde, yalnızca yakın akrabalarla küçük bir nişan yapmayı tercih ederken bazıları salonda, müzikli ve kalabalık bir kutlama ister.",
     "Geleneksel olarak nişan birçok yörede kız tarafının ev sahipliğinde yapılır ve masrafların önemli bir kısmını kız tarafı üstlenir; yüzük, takılar ve nişan bohçası gibi kalemler ise çoğunlukla erkek tarafına düşer. Ancak bu dağılım her yerde aynı değildir ve giderek daha fazla aile masrafları paylaşmayı tercih ediyor. Hangi düzen uygulanacaksa açıkça konuşulup kararlaştırılmalıdır."],
    None, ["Nişanın evde mi, salonda mı, restoranda mı yapılacağına karar verin", "Yaklaşık davetli sayısını iki aile için ayrı ayrı belirleyin", "Masrafların nasıl paylaşılacağını baştan konuşun", "Söz ve nişanın ayrı ayrı mı yoksa tek törende mi yapılacağını netleştirin", "Nişan ile düğün arasında ne kadar süre olacağını kabaca planlayın"]),
   ("Tarih ve mekân seçimi", ["Tarih belirlerken iki ailenin yakın akrabalarının, özellikle şehir dışında yaşayanların durumunu göz önünde bulundurun. Hafta sonları en çok tercih edilen günlerdir; bu yüzden salon veya restoranda yapılacak nişanlarda mekânı birkaç ay önceden ayırtmak rahatlatır. Bayramlara, Ramazan ayına ve ailelerin önemli günlerine denk gelip gelmediğini de kontrol edin.",
     "Evde yapılacak bir nişanda oturma düzeni, ikram servisi ve misafirlerin rahat hareket edebileceği alan önceden planlanmalıdır. Mekânda yapılacak bir nişanda ise kapasite, saat sınırı, menü seçenekleri, dışarıdan pasta veya çikolata getirmenin mümkün olup olmadığı, ses sistemi ve otopark mutlaka sorulmalıdır."],
    None, ["Birkaç alternatif tarih belirleyip iki aileye birlikte danışın", "Mekânları gezin, fiyat ve hizmetleri yazılı olarak alın", "Sözleşmedeki kapora, iptal ve erteleme koşullarını okuyun", "Evde yapacaksanız sandalye, masa ve servis malzemesi ihtiyacını çıkarın"]),
   ("Nişan yüzüğü, alyanslar ve takılar", ["Nişan töreninin merkezinde yüzük takma anı vardır. Türkiye'de çoğu çift nişanda birbirine kurdeleyle bağlı iki alyans takar; bazı çiftler ise ayrıca tek taş bir nişan yüzüğü tercih eder. Alyansları seçerken parmak ölçüsünü kuyumcuda aldırmak, iç yüzeye isim ve tarih yazdırılacaksa bunun için gereken süreyi sormak gerekir.",
     "Nişanda takı takma geleneği yöreye ve aileye göre değişir. Bazı ailelerde erkek tarafı geline set ya da bilezik takar, misafirler de çeyrek altın veya küçük takılar hediye eder. Takıların kayda geçirilmesi için güvendiğiniz bir yakınınızı görevlendirmek, sonradan karışıklık yaşanmasını önler."],
    None, ["Alyans ve yüzük ölçülerini kuyumcuda aldırın", "İsim ve tarih yazdırılacaksa siparişi en az birkaç hafta önceden verin", "Alyansları bağlayacak kurdeleyi ve yüzük tepsisini hazırlayın", "Takı takma bölümü olacaksa takıları not edecek bir kişi belirleyin"]),
   ("Nişan tepsisi, çikolata ve süslemeler", ["Nişan tepsisi, yüzüklerin taşındığı ve törenin fotoğraflarında en çok görünen ayrıntıdır. Hazır alınabildiği gibi kişisel bir dokunuşla evde de hazırlanabilir. Tepsinin yanında misafirlere sunulacak süslü nişan çikolataları ya da şekerleri, birçok ailede törenin vazgeçilmez parçasıdır.",
     "Süslemede abartıya kaçmadan iki ailenin zevkini yansıtan bir renk seçmek iyi bir başlangıçtır. Evde yapılacak nişanlarda balon, çiçek ve masa örtüsü gibi birkaç basit dokunuş bile ortamı değiştirir. Salon nişanlarında ise süslemenin mekân tarafından mı yoksa ayrı bir firma tarafından mı yapılacağını önceden netleştirin."],
    None, ["Yüzük tepsisini ve kurdele kesmek için makası hazırlayın", "Nişan çikolatası veya şekerlerini misafir sayısına göre sipariş edin", "Varsa çikolata ya da şeker üzerine konacak isim ve tarih notunu hazırlayın", "Fotoğraf çekimi için sade bir arka plan ya da küçük bir köşe düşünün"]),
   ("Kıyafet ve hazırlık", ["Nişan kıyafeti genellikle gelinlik kadar iddialı olmasa da özel bir gün için seçilen şık bir elbise ya da abiyedir. Pastel tonlar, pudra, lila ve şampanya rengi sık tercih edilir; ancak renk seçimi tamamen gelin adayının zevkine kalmıştır. Damat adayı için takım elbise ya da daha rahat bir ceket–pantolon kombinasyonu, nişanın resmiyetine göre seçilebilir.",
     "Kuaför ve makyaj randevusunu nişan saatine göre planlayın; hazırlık için yeterli zaman bırakmak, son dakika telaşını önler. Kıyafet diktirilecek ya da tadilat görecekse provaları erkenden yapın. Nişan sırasında uzun süre ayakta kalınacağı için ayakkabının rahat olması da küçük ama önemli bir ayrıntıdır."],
    None, ["Kıyafetleri en geç birkaç hafta önce belirleyin, provalarını yapın", "Kuaför ve makyaj randevusunu nişan saatine göre ayarlayın", "İki ailenin kıyafet tonlarının birbirine uyumlu olmasını isterseniz önceden konuşun", "Yedek ayakkabı, çorap ve küçük bir acil durum çantası hazırlayın"]),
   ("Nişan bohçası ve hediyeler", ["Birçok yörede erkek tarafı, nişandan önce ya da nişan günü gelin adayına nişan bohçası hazırlar. Bohçada genellikle kıyafet, ayakkabı, çanta, şal, parfüm, kişisel bakım ürünleri ve süslü bir ayna gibi hediyeler bulunur; içeriği tamamen ailenin geleneğine ve bütçesine göre değişir. Bazı ailelerde kız tarafı da karşılık olarak damat adayı ve ailesi için küçük bir bohça hazırlar.",
     "Bohçanın gösterişli olmasından çok, düşünülerek hazırlanmış olması önemlidir. Gelin adayının beden ve zevk bilgilerini yakın bir arkadaşından ya da annesinden öğrenmek, hediyelerin gerçekten kullanılmasını sağlar."],
    None, None),
   ("Nişan davetiyesi ve misafirlere haber verme", ["Nişana genellikle düğüne göre daha dar bir çevre çağrılır: iki ailenin yakın akrabaları, komşular ve yakın arkadaşlar. Davetiyede iki adayın adları, davet eden aileler, tarih, saat ve açık adres mutlaka yer almalıdır. Evde yapılan bir nişanda bile kısa bir davetiye, misafirlerin saati ve adresi karıştırmamasını sağlar.",
     "Dijital davetiye kullanırsanız konumu harita bağlantısıyla ekleyebilir, katılım yanıtlarını tek yerde toplayabilir, bilgiler değişirse davetiyeyi sonradan güncelleyebilirsiniz. Bu da ikram ve oturma düzenini kesin misafir sayısına göre planlamanızı kolaylaştırır. Davetiye sözü için nişan davetiyesi sözleri rehberimize göz atabilirsiniz."],
    None, ["Davetiyeyi nişandan birkaç hafta önce gönderin", "Aile büyüklerine davetiyeyi ayrıca telefonla da iletin", "Katılım yanıtları için bir son tarih belirtin", "Nişandan bir gün önce saat ve konumu hatırlatan kısa bir mesaj gönderin"]),
   ("Nişan gününün akışı", ["Nişan töreni çoğunlukla bir buçuk iki saat içinde tamamlanır. Aşağıdaki sıra pek çok ailede uygulanan bir akıştır; kendi geleneklerinize göre sıralamayı değiştirebilir ya da bazı bölümleri çıkarabilirsiniz. Akışı önceden bir kâğıda yazıp ev sahibi aileyle ve varsa müzik sorumlusuyla paylaşmak, günün aksamadan ilerlemesini sağlar."],
    None, ["Misafirlerin karşılanması ve ikramın başlaması", "Adayların salona ya da odaya birlikte girişi", "Aile büyüklerinden birinin kısa bir konuşma yapması", "Yüzüklerin takılması ve kurdelenin bir aile büyüğü tarafından kesilmesi", "Varsa takı takma bölümü", "Nişan pastası ya da tatlı ikramı", "Müzikli nişanlarda ilk dans ve eğlence", "Toplu fotoğraf çekimi ve misafirlerin uğurlanması"]),
   ("İkram ve son hafta kontrol listesi", ["İkram, nişanın büyüklüğüne göre değişir: evde yapılan bir nişanda çay, kahve, kuru pasta, börek ve tatlı yeterli olurken salon nişanlarında yemek ya da kokteyl ikramı tercih edilebilir. Kesin misafir sayısını bilmek hem israfı hem de yetersiz kalma riskini azaltır.",
     "Son hafta yeni işler üstlenmek yerine her şeyin yerinde olduğunu kontrol etme zamanıdır. Nişan günü adayların ve annelerin servisle uğraşmaması için bir yakını ikram ve misafir karşılama sorumlusu olarak belirlemek günü çok daha keyifli hâle getirir."],
    None, ["Kesin misafir sayısını mekâna ya da ikramı hazırlayacak kişiye bildirin", "Yüzükleri, kurdeleyi, makası ve tepsiyi tek bir kutuda toplayın", "Kuaför, mekân, pasta ve süsleme ile saatleri teyit edin", "Fotoğraf çekecek kişiyi belirleyin ve önemli anları ona söyleyin", "Takıları not etmek için bir defter ve kalem hazırlayın", "Nişandan sonra misafirlere teşekkür mesajı göndermeyi not edin"]),
  ],
  sss=[("Nişan hazırlığına ne kadar önce başlanmalı?", "Salon ya da restoranda yapılacak bir nişan için mekânı birkaç ay önceden ayırtmak, özellikle yoğun dönemlerde rahatlatır. Evde, yakın çevreyle yapılacak küçük bir nişan ise birkaç haftalık hazırlıkla da düzenlenebilir. Önce tarih ve mekânı netleştirmek, ardından yüzük, kıyafet ve davetiye işlerine geçmek en düzenli yoldur."),
       ("Nişan masraflarını kim karşılar?", "Geleneksel olarak birçok yörede nişan kız tarafının ev sahipliğinde yapılır ve tören masraflarını kız tarafı üstlenir; yüzük, takılar ve nişan bohçası ise çoğunlukla erkek tarafına düşer. Ancak bu dağılım yöreden yöreye değişir ve pek çok aile artık masrafları paylaşıyor. En doğrusu, hazırlığın başında iki ailenin bu konuyu açıkça konuşmasıdır."),
       ("Nişanda yüzükleri kim takar, kurdeleyi kim keser?", "Yüzükler genellikle adaylar tarafından birbirine takılır ya da ailelerden bir büyük tarafından takılır. Kurdeleyi kesme onuru ise çoğunlukla ailenin saygı duyulan bir büyüğüne verilir. Ailenizde bu konuda bir gelenek varsa onu sürdürmek, yoksa adaylar için anlamlı olan kişiyi seçmek en güzelidir."),
       ("Söz ve nişan aynı gün yapılabilir mi?", "Evet, özellikle zaman ve masrafı azaltmak isteyen aileler söz ve nişanı tek bir törende birleştirebiliyor. Bu durumda kız isteme ve söz bölümü kısa tutulup ardından yüzük takma ile nişan kutlamasına geçilir. Davetiyede bunu “söz ve nişan törenimiz” gibi bir ifadeyle belirtmek misafirlerin ne bekleyeceğini netleştirir.")]),
]

YAZI_CSS = """
.makale{max-width:760px}
.makale h2{font-size:clamp(1.7rem,4vw,2.2rem);margin:46px 0 10px}
.makale p{color:#3d3a44;font-size:1.04rem;line-height:1.75;margin:0 0 14px}
.makale ul.liste{padding-left:20px;margin:6px 0 18px;color:#3d3a44;line-height:1.8}
.icindekiler{background:#fff;border:1px solid var(--line);border-radius:16px;padding:18px 20px;margin:26px 0 8px}
.icindekiler b{display:block;font-size:.74rem;letter-spacing:.16em;text-transform:uppercase;color:var(--muted);margin-bottom:8px;font-weight:500}
.icindekiler ol{margin:0;padding-left:20px;line-height:1.9}.icindekiler a{text-decoration:none;color:var(--accent)}
.cta-kutu{background:var(--soft);border:1px solid #dcd0e2;border-radius:20px;padding:24px;margin:40px 0;display:grid;gap:10px}
.cta-kutu b{font-family:var(--display);font-weight:400;font-size:1.7rem;line-height:1.1}
.cta-kutu p{margin:0}.cta-kutu .btn{justify-self:start}
.meta{font-size:.84rem;color:var(--muted);margin-top:-6px}
.makale .metinler{gap:10px}.makale .metin{padding:14px 16px;gap:8px 14px}.makale .metin p{font-size:1.1rem;margin:0}
@media(max-width:560px){.makale .metin button{padding:6px 12px}}
.tablo-kap{overflow-x:auto;margin:8px 0 20px;border:1px solid var(--line);border-radius:14px;background:#fff}
.kars{width:100%;border-collapse:collapse;font-size:.95rem;min-width:520px}
.kars th,.kars td{padding:11px 14px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line);color:#3d3a44;line-height:1.55}
.kars thead th{font-size:.74rem;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);font-weight:500}
.kars tbody th{font-weight:500;color:#2a2730}.kars tr:last-child th,.kars tr:last-child td{border-bottom:0}
@media(max-width:560px){.kars{min-width:0;font-size:.84rem}.kars th,.kars td{padding:9px 8px}.kars thead th{letter-spacing:.06em}}
"""

def linkle(metin):
    """Paragraf içindeki [metin](/slug) kalıplarını site içi bağlantıya çevirir; hedef public/ içinde olmalı."""
    def r(m):
        hedef = m.group(2)
        assert os.path.exists(os.path.join(KOK, hedef.strip("/").split("#")[0] + ".html")), hedef
        return f'<a href="{hedef}">{m.group(1)}</a>'
    return re.sub(r"\[([^\]]+)\]\((/[a-z0-9-]+)\)", r, e(metin))

def yazi(y):
    url = f"{U}/{y['slug']}"
    turq = y["tur"]
    olustur = f"/?tur={turq}#olustur"
    tur_sayfa = next((s for s in SAYFALAR if s["tur"] == turq), SAYFALAR[0])
    art = {"@context":"https://schema.org","@type":"Article","headline":y["title"].split(" | ")[0],"description":y["desc"],"datePublished":TARIH,"dateModified":y.get("guncel",(TARIH,))[0],
           "author":{"@type":"Organization","name":"LaVie Davetiye","url":U+"/"},"publisher":{"@type":"Organization","name":"LaVie Davetiye","logo":{"@type":"ImageObject","url":U+"/logo.svg"}},
           "mainEntityOfPage":url,"image":og_gorsel(y["slug"]),"inLanguage":"tr-TR"}
    bc = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Ana sayfa","item":U+"/"},{"@type":"ListItem","position":2,"name":"Rehber","item":U+"/rehber"},{"@type":"ListItem","position":3,"name":y["kisa"],"item":url}]}
    faq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in y["sss"]]}
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in (art,bc,faq))
    ic = "".join(f'<li><a href="#b{i}">{e(b[0])}</a></li>' for i,b in enumerate(y["bolumler"]))
    govde = ""
    for i,(baslik, paragraflar, ornekler, liste) in enumerate(y["bolumler"]):
        govde += f'<h2 id="b{i}">{e(baslik)}</h2>' + "".join(f"<p>{linkle(p)}</p>" for p in paragraflar)
        if y.get("tablo") and y["tablo"][0] == i:
            _, basliklar, satirlar = y["tablo"]
            govde += '<div class="tablo-kap"><table class="kars"><thead><tr>' + "".join(f"<th scope=\"col\">{e(h)}</th>" for h in basliklar) + "</tr></thead><tbody>" + "".join("<tr>" + f"<th scope=\"row\">{e(r[0])}</th>" + "".join(f"<td>{e(c)}</td>" for c in r[1:]) + "</tr>" for r in satirlar) + "</tbody></table></div>"
        if ornekler: govde += '<div class="metinler">' + "".join(f'<div class="metin"><p>“{e(m)}”</p><button type="button" data-m="{e(m)}">Kopyala</button></div>' for m in ornekler) + "</div>"
        if liste: govde += '<ul class="liste">' + "".join(f"<li>{e(x)}</li>" for x in liste) + "</ul>"
        if i == 1:
            cb, cp = y.get("cta") or ("Bu sözü davetiyenizde görün", f"Zarfı açılan, müzikli ve katılım formlu dijital {turq.lower()} davetiyenizi oluşturun; yazdığınız söz anında önizlemede belirir. 500 TL, tek seferlik.")
            govde += f'<div class="cta-kutu"><b>{e(cb)}</b><p>{e(cp)}</p><a class="btn pri" href="{olustur}">Davetiyemi oluştur</a></div>'
    sss = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q,a in y["sss"])
    diger = "".join(f'<a href="/{x["slug"]}">{e(x["kisa"])}</a>' for x in YAZILAR if x is not y)
    ilgili = ""
    if y.get("ilgili"):
        ilgili = '<h2 style="font-size:1.5rem">İlgili ücretsiz araçlar</h2><div class="diger">' + "".join(f'<a href="/{x}">{e(a)}</a>' for x,a in y["ilgili"]) + "</div>"
    ilk, son = y["h1"]
    return f"""<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-48.png" sizes="48x48" type="image/png"><link rel="apple-touch-icon" href="/favicon-180.png">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(y['title'])}</title>
<meta name="description" content="{e(y['desc'])}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#f6f3f1">
<meta property="og:type" content="article"><meta property="og:locale" content="tr_TR"><meta property="og:site_name" content="LaVie Davetiye">
<meta property="og:title" content="{e(y['title'].split(' | ')[0])}"><meta property="og:description" content="{e(y['desc'])}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{og_gorsel(y['slug'])}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Italiana&family=Pinyon+Script&family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Jost:wght@400;500&display=swap" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Italiana&family=Pinyon+Script&family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Jost:wght@400;500&display=swap"></noscript>
{ld}
<style>{CSS}{YAZI_CSS}</style>
</head>
<body>
<a class="ust-serit" href="https://instagram.com/la.viecreative" target="_blank" rel="noopener"><div class="in">{IG}<span>Instagram'da biz: <b>@la.viecreative</b></span></div></a>
<header class="nav"><div class="in"><a href="/" aria-label="LaVie Davetiye ana sayfa"><img src="/logo.svg" alt="La Vie Creative Studio" width="630" height="165"></a><a class="btn pri" href="{olustur}">Davetiyemi oluştur</a></div></header>
<main class="in makale" style="padding-bottom:60px">
<div class="yol"><a href="/">Ana sayfa</a> › <a href="/rehber">Blog</a> › {e(y['kisa'])}</div>
<div class="eyebrow" style="margin-top:26px">LaVie Rehber</div>
<h1>{e(ilk)} <em>{e(son)}</em></h1>
<p class="meta">Güncelleme: {y.get("guncel",(TARIH,"12 Ekim 2026"))[1]} · LaVie Davetiye</p>
<p class="lead" style="font-size:1.1rem">{e(y['giris'])}</p>
<nav class="icindekiler" aria-label="İçindekiler"><b>İçindekiler</b><ol>{ic}</ol></nav>
{govde}
<h2>Sıkça sorulanlar</h2>
<div class="sss">{sss}</div>
<div class="cta-kutu"><b>Dijital {e(turq.lower())} davetiyesi</b><p>Tasarımları, canlı örneği ve özellikleri görmek için tanıtım sayfamıza göz atın.</p><a class="btn sec" href="/{tur_sayfa['slug']}">{e(tur_sayfa['baslik'])}</a></div>
{ilgili}<h2 style="font-size:1.5rem">Diğer rehber yazıları</h2>
<div class="diger">{diger}<a href="/rehber">Tüm rehber</a></div>
</main>
<footer><div class="in"><a href="/" aria-label="LaVie Davetiye"><img src="/logo-acik.svg" alt="La Vie Creative Studio" width="630" height="165"></a><span>© <span id="yil">2026</span> LaVie Davetiye · <a href="https://instagram.com/la.viecreative" target="_blank" rel="noopener">@la.viecreative</a></span></div></footer>
<a class="destek" id="destek" target="_blank" rel="noopener" aria-label="WhatsApp destek hattı">{WA}</a>
<script src="/ayarlar.js"></script>
<script>
document.getElementById("yil").textContent = new Date().getFullYear();
document.getElementById("destek").href = "https://wa.me/" + window.LAVIE_AYAR.WHATSAPP + "?text=" + encodeURIComponent("Merhaba LaVie, dijital davetiye hakkında bilgi almak istiyorum.");
document.querySelectorAll("[data-m]").forEach(b => b.onclick = async () => {{
  try {{ await navigator.clipboard.writeText(b.dataset.m); b.textContent = "Kopyalandı"; }} catch (_) {{ b.textContent = "Kopyalanamadı"; }}
  setTimeout(() => b.textContent = "Kopyala", 1800);
}});
</script>
</body>
</html>
"""

def rehber_ana():
    kartlar = "".join(f'<a class="kart" href="/{y["slug"]}" style="text-decoration:none;display:block"><h3>{e(y["kisa"])}</h3><p>{e(y["desc"])}</p></a>' for y in YAZILAR)
    turler = "".join(f'<a href="/{s["slug"]}">{e(s["baslik"])}</a>' for s in SAYFALAR)
    from araclar import ARACLAR  # döngüsel içe aktarmayı önlemek için burada
    arac_kart = "".join(f'<a class="kart" href="/{a["slug"]}" style="text-decoration:none;display:block"><h3>{e(a["ad"])}</h3><p>{e(a["desc"])}</p></a>' for a in ARACLAR)
    url = U + "/rehber"
    return f"""<!doctype html>
<html lang="tr"><head><meta charset="utf-8"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-48.png" sizes="48x48" type="image/png"><link rel="apple-touch-icon" href="/favicon-180.png"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Blog: Davetiye Rehberi ve Ücretsiz Düğün Araçları | LaVie</title>
<meta name="description" content="Düğün, nişan ve kına davetiyesi sözleri, LCV'nin anlamı ve davetiyenin ne zaman gönderileceği üzerine pratik rehber yazıları.">
<link rel="canonical" href="{url}"><meta name="theme-color" content="#f6f3f1">
<meta property="og:type" content="website"><meta property="og:title" content="LaVie Blog"><meta property="og:url" content="{url}"><meta property="og:image" content="{og_gorsel('rehber')}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Italiana&family=Pinyon+Script&family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Jost:wght@400;500&display=swap" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Italiana&family=Pinyon+Script&family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Jost:wght@400;500&display=swap"></noscript>
{hub_ld("rehber", "Davetiye rehberi", "Düğün, nişan ve kına davetiyesi sözleri, LCV'nin anlamı ve davetiyenin ne zaman gönderileceği üzerine pratik rehber yazıları.", [(y["slug"], y["kisa"]) for y in YAZILAR])}
<style>{CSS}{YENI_CSS}</style></head><body>
<a class="ust-serit" href="https://instagram.com/la.viecreative" target="_blank" rel="noopener"><div class="in">{IG}<span>Instagram'da biz: <b>@la.viecreative</b></span></div></a>
<header class="nav"><div class="in"><a href="/" aria-label="LaVie Davetiye ana sayfa"><img src="/logo.svg" alt="La Vie Creative Studio" width="630" height="165"></a><a class="btn pri" href="/#olustur">Davetiyemi oluştur</a></div></header>
<main class="in" style="padding-bottom:60px"><div class="yol"><a href="/">Ana sayfa</a> › Blog</div>
<div class="eyebrow" style="margin-top:26px">LaVie Blog</div><h1>Blog ve <em>araçlar</em></h1>
<p class="lead">Davetiye sözlerinden LCV'ye, gönderim zamanından düğün bütçesine kadar rehber yazılar ve ücretsiz planlama araçları.</p>
<nav class="diger" style="margin:18px 0 6px"><a href="#yazilar">Yazılar</a><a href="#araclar">Ücretsiz araçlar</a><a href="#turler">Davetiye türleri</a></nav>
{yeni_eklenenler()}
<h2 id="yazilar" style="font-size:1.6rem;margin-top:36px">Yazılar</h2>
<div class="kartlar">{kartlar}</div>
<h2 id="araclar" style="font-size:1.6rem;margin-top:48px">Ücretsiz düğün araçları</h2>
<div class="kartlar">{arac_kart}</div>
<h2 id="turler" style="font-size:1.6rem;margin-top:48px">Davetiye türleri</h2><div class="diger">{turler}</div></main>
<footer><div class="in"><a href="/" aria-label="LaVie Davetiye"><img src="/logo-acik.svg" alt="La Vie Creative Studio" width="630" height="165"></a><span>© 2026 LaVie Davetiye</span></div></footer>
<script src="/ayarlar.js"></script></body></html>
"""

if __name__ == "__main__":
    for y in YAZILAR:
        open(os.path.join(KOK, y["slug"] + ".html"), "w", encoding="utf8").write(yazi(y))
    open(os.path.join(KOK, "rehber.html"), "w", encoding="utf8").write(rehber_ana())
    import araclar; araclar.yaz_hepsi()  # site haritası araçlarla birlikte yazılır
    print("ok", len(YAZILAR), "yazı")
