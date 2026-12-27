# Davet türü sayfalarını üretir: python3 araclar/tur_sayfalari.py  (public/ içine yazar)
import json, html, os
U = "https://laviedavetiye.com"
KOK = os.path.join(os.path.dirname(__file__), "..", "public")
def og_gorsel(slug):
    """Sayfaya özel paylaşım görseli varsa onu, yoksa genel LaVie görselini döndürür."""
    return f"{U}/og/{slug}.jpg" if os.path.exists(os.path.join(KOK, "og", slug + ".jpg")) else f"{U}/og/lavie.jpg"

TASARIM_AD = {"gulmuhur": "Gül Mühür", "kabuk": "Deniz Kabuğu", "kinaperde": "Kadife Perde", "mavimuhur": "Mavi Mühür", "kabin": "Altın Kabin", "ortanca": "Ortanca Arma", "sehzade": "Şehzade", "minik": "Minik Şehzade", "balon": "Balon Partisi", "pasta": "Pasta ve Mum", "bulut": "Bulutların Üstü", "nur": "Nur", "bordo": "Bordo Vintage", "galeri": "Yağlı Boya", "dantel": "Dantel Mektup", "bahce": "Sütunlu Bahçe", "yildiz": "Yıldızlı Ayna", "elele": "El Ele", "kalp": "Kalp Balon", "nisan": "Mavi Pırlanta", "sofra": "Akşam Sofrası", "araba": "Gelin Arabası", "kurdele": "Kırmızı Kurdele", "kadeh": "Kadeh Kadehe", "dans": "İlk Dans", "mavi": "Mavi Mürekkep", "mektup": "Mühürlü Mektup", "kemer": "Bahar Kemeri", "mocha": "Mocha Editoryal", "ay": "Ay Işığı", "fiyonk": "Saten Fiyonk", "limon": "Limon Bahçesi", "sade": "Sessiz Lüks", "zeytin": "Zeytin Gölgesi", "pamuk": "Pamuk Şeker", "papatya": "Papatya Sabahı", "gece": "Yıldızlı Gece", "seftali": "Şeftali Çiçeği", "lavanta": "Lavanta Rüzgârı", "gul": "Pudra Gülü", "nane": "Nane Şekeri", "ege": "Ege Çinisi", "mono": "Siyah İnci", "altin": "Altın Varak", "kina": "Lale Kına", "foto": "Anı Karesi"}

SAYFALAR = [
 dict(slug="dijital-dugun-davetiyesi", tur="Düğün", kisa="düğün", baslik="Dijital Düğün Davetiyesi",
  title="Dijital Düğün Davetiyesi: Online Hazırla, LCV Takip Et | LaVie",
  desc="Online dijital düğün davetiyesi: zarflı, müzikli davetiye sitesi; LCV takibi, konum, program ve IBAN bölümü. WhatsApp'tan tek link, 500 TL tek seferlik.",
  cta_baslik="Düğün davetiyenizi bugün hazırlayın",
  cta_metin="Tasarımınızı seçin; nikâh saatini, düğün salonunu ve program akışını girin, canlı önizlemede görün. Beğenirseniz 500 TL tek seferlik ödemeyle linkiniz genellikle aynı gün açılır; katılım listeniz panelinizde birikmeye başlar.",
  cta_dugme="Düğün davetiyemi oluştur",
  rehber_baslik="Düğün hazırlığınız için ücretsiz rehber ve araçlar",
  rehberler=[("dugun-davetiyesi-sozleri","Düğün davetiyesi sözleri","Resmi, samimi, kısa ve dini örneklerle kopyalayıp kullanabileceğiniz davet metinleri."),
             ("dugun-davetiyesi-ne-yazilir","Düğün davetiyesine ne yazılır?","İsimler, aile adları, tarih, saat, mekân, program ve LCV: davetiyede olması gereken bilgiler, örnek metin ve kontrol listesi."),
             ("davetiye-tesekkur-mesajlari","Davetiye ve düğün teşekkür mesajları","Düğün sonrası misafirlere, aile büyüklerine, hediye gönderenlere ve gelemeyenlere kopyalanabilir teşekkür mesajları."),
             ("kisa-davetiye-sozleri","Kısa davetiye sözleri","Düğün, nişan, kına ve söz için tek satırlık, sade 40 örnek; kopyalayıp davetiyenize ekleyin."),
             ("komik-davetiye-sozleri","Komik davetiye sözleri","Esprili ama saygılı 33 örnek ve eğlenceli LCV notları; samimi bir düğün davetiyesi için."),
             ("dini-davetiye-sozleri","Dini davetiye sözleri","Ayet ve hadis mealli, dualı 26 örnek; sure ve ayet numaralarıyla, kopyalayıp davetiyenize ekleyin."),
             ("ingilizce-davetiye-sozleri","İngilizce davetiye sözleri","Yabancı misafirler için Türkçe anlamlarıyla resmî, samimi ve kısa İngilizce davet metinleri, iki dilli davetiye ve RSVP notları."),
             ("nikah-davetiyesi-sozleri","Nikah davetiyesi sözleri","Yalnızca nikah, nikah + kokteyl ya da nikah + yemek için klasik, modern ve romantik davet metinleri."),
             ("davetiye-sozu-olusturucu","Davetiye sözü oluşturucu","İsimlerinizi ve tarihinizi yazın, size özel düğün davetiyesi sözü hazırlansın."),
             ("dijital-davetiye-nasil-yapilir","Dijital davetiye nasıl yapılır?","Bilgileri hazırlamaktan WhatsApp'ta paylaşıma ve LCV takibine kadar adım adım anlatım."),
             ("davetiye-ne-zaman-gonderilir","Davetiye ne zaman gönderilir?","Düğün davetiyesini kaç hafta önce göndermeniz gerektiğini ve hatırlatma zamanlamasını öğrenin."),
             ("davetiye-zarfina-isim-nasil-yazilir","Davetiye zarfına isim nasıl yazılır?","“Sayın” mı, “ve Ailesi” mi? Evli çift, çocuklu aile ve unvanlı misafirler için kopyalanabilir zarf örnekleri."),
             ("lcv-nedir","LCV nedir?","Davetiyedeki LCV ifadesinin anlamı ve katılım yanıtlarını toplamanın kolay yolu."),
             ("davetli-listesi","Davetli listesi aracı","Misafirlerinizi gruplara ayırın, kişi sayısını hesaplayın, listeyi Excel'e aktarın."),
             ("masa-plani","Düğün masa planı","Katılımı kesinleşen misafirleri tarafa ve gruba göre masalara yerleştirin, planı Excel'e aktarın."),
             ("taki-listesi","Düğün takı listesi","Takı töreninde kim ne taktı kaydedin; altın, para ve döviz toplamlarını görün, Excel'e aktarın."),
             ("ceyiz-listesi","Çeyiz listesi","Oda oda hazır çeyiz listesi: alınanları işaretleyin, kimin alacağını yazın, listeyi Excel'e aktarın."),
             ("dugun-butcesi-hesaplama","Düğün bütçesi hesaplama","Salon, yemek, kıyafet ve diğer kalemleri tek ekranda planlayın."),
             ("dugun-programi-olusturucu","Düğün programı oluşturucu","Nikah, yemek, ilk dans ve pasta kesimini saat saat planlayın; akışı kopyalayıp davetiyenizin program bölümüne ekleyin."),
             ("dugunde-taki-yerine-iban","Düğünde takı yerine IBAN","Davetiyeye IBAN yazmak ayıp mı? Kibar örnek cümleler ve hesap bilgisini davetiyeye zarifçe ekleme."),
             ("dugun-hazirlik-listesi","Düğün hazırlık listesi","12 ay öncesinden düğün gününe kadar aylara göre yapılacaklar: mekân, nikah başvurusu, davetiye, LCV ve son hafta."),
             ("dijital-davetiye-fiyatlari","Dijital davetiye fiyatları","Dijital davetiyenin fiyatını neyin belirlediği, görsel davetiye ile davetiye sitesi farkı ve gizli maliyetler."),
             ("dijital-davetiye-mi-kagit-davetiye-mi","Dijital davetiye mi, kâğıt davetiye mi?","Hazırlık süresi, sonradan değiştirme, LCV ve maliyet açısından iki seçeneğin karşılaştırması; ikisini birlikte kullanma önerileri."),
             ("whatsapp-davetiye-gonderme","WhatsApp'tan davetiye gönderme","Aile büyüklerine, arkadaşlara ve iş arkadaşlarına örnek davet mesajları; grup mu bire bir mi, hatırlatma mesajları."),
             ("2027-dugun-takvimi","2027 düğün takvimi","Bayramlar, Ramazan ve uzun hafta sonlarıyla düğün tarihi seçerken nelere dikkat etmeli."),
             ("dugun-hashtag-olusturucu","Düğün hashtag oluşturucu","Misafirlerinizin fotoğraf paylaşırken kullanacağı size özel Instagram etiketi."),
             ("dugun-geri-sayim","Düğün geri sayım","Düğününüze kaç gün kaldığını canlı görün, paylaşılabilir geri sayım linkinizi oluşturun."),
             ("tarihi-kaydet-mesaji","Tarihi kaydedin mesajı","Tarihiniz belli olunca misafirlerinize WhatsApp'tan gönderebileceğiniz hazır 'tarihi kaydedin' mesajları."),
             ("nikah-sekeri-notu-olusturucu","Nikah şekeri notu oluşturucu","İsim ve tarihli kısa teşekkür notlarını yuvarlak ya da dikdörtgen etiket olarak A4'e dizip evde yazdırın."),
             ("tesekkur-mesaji-olusturucu","Teşekkür mesajı oluşturucu","Düğünden sonra misafirlere, aile büyüklerine ve hediye gönderenlere WhatsApp'tan gönderebileceğiniz hazır teşekkür mesajları.")],
  tasarim="kadeh", oneri=["mektup","kemer","mocha","ay"],
  lead="Düğününüz için size özel bir davetiye sitesi: misafirleriniz zarfı açar, müziğinizi dinler, nikâh saatini ve yol tarifini tek dokunuşla bulur. Kimin geleceğini de siz panelinizden canlı takip edersiniz.",
  neden=[("Masa düzenini kolaylaştırır","Kaç kişinin geleceği panelinizde anlık görünür; salona ve catering firmasına net sayı verirsiniz."),
         ("Baskı ve dağıtım derdi yok","Yüzlerce kişiye adres adres davetiye götürmek yerine tek bir linki WhatsApp'tan gönderirsiniz."),
         ("Son dakika değişikliği sorun değil","Saat ya da salon değişirse panelden düzeltirsiniz; herkesin elindeki link aynı kalır, bilgi anında güncellenir."),
         ("Uzaktaki misafirlere de ulaşır","Yurt dışındaki ya da başka şehirdeki yakınlarınız davetiyenizi aynı gün alır.")],
  metinler=["Hayatımızın en güzel gününde, mutluluğumuzu sizlerle paylaşmak istiyoruz. Düğünümüzde sizleri de aramızda görmekten onur duyarız.",
            "Bir ömür boyu sürecek yolculuğumuzun ilk adımına tanıklık etmeniz dileğiyle, düğün törenimize davetlisiniz.",
            "İki ayrı hayat bu akşam tek bir hikâyede buluşuyor. Bu mutlu günümüzde sizleri de yanımızda görmek istiyoruz.",
            "Ailelerimizin hayır duaları ve sizlerin katılımıyla evleniyoruz. Mutluluğumuza ortak olmanızı dileriz.",
            "Sevgimizi bir ömre taşıyacağımız bu özel günde, varlığınız bizim için en güzel hediye olacak.",
            "Yıllardır paylaştığımız her güzel anda yanımızdaydınız. Şimdi en önemlisinde, düğünümüzde de sizi aramızda görmek istiyoruz.",
            "Aynı sofrada büyüyen iki aile bu akşam akraba oluyor. Düğünümüzü birlikte kutlamak için sizleri bekliyoruz.",
            "Nikâh şahidimiz sevgimiz, en güzel süsümüz sizlerin varlığı. Düğün gecemizde buluşmak dileğiyle."],
  sss=[("Dijital düğün davetiyesi kâğıt davetiyenin yerini tutar mı?","Evet. Tasarım, aile isimleri, tarih, saat ve mekân gibi kâğıt davetiyedeki her bilgi dijital davetiyede de yer alır. Üstüne konum, program akışı, müzik ve katılım formu eklenir. İsterseniz yaşlı büyükleriniz için birkaç kâğıt davetiye bastırıp diğer herkese linki gönderebilirsiniz."),
       ("Nikâh ve düğün aynı gün değilse ne yapmalıyım?","Program bölümüne her etkinliği saatiyle ayrı satır olarak yazabilirsiniz. Nikâh başka bir gün ya da yerdeyse bunu davet notunda belirtebilir ya da her biri için ayrı bir davetiye sipariş edebilirsiniz."),
       ("Kaç kişinin geleceğini nasıl görürüm?","Misafirleriniz davetiyedeki katılım formundan geleceğini ve kaç kişi olacağını bildirir. Size özel panelde gelecek ve gelemeyecek kişi sayıları ile isim listesi anlık görünür; listeyi Excel'e aktarabilirsiniz."),
       ("Düğün davetiyesi ne zaman gönderilmeli?","Genellikle düğünden 4-6 hafta önce gönderilir. Dijital davetiye anında ulaştığı için daha geç de gönderebilirsiniz; ancak katılım sayısını erken öğrenmek için erken göndermek işinizi kolaylaştırır."),
       ("Dijital düğün davetiyesini kaç kişiye gönderebilirim?","Sınır yok. Aynı linki aile ve arkadaş WhatsApp gruplarına, SMS ile ya da sosyal medyadan dilediğiniz kadar kişiye gönderebilirsiniz. Davetli sayınız artsa da ücret değişmez."),
       ("Ödemeyi ne zaman yapıyorum, davetiyem ne zaman hazır olur?","Önce davetiyenizi sitemizde canlı önizlemede görürsünüz. Beğenirseniz siparişinizi oluşturup 500 TL'yi tek seferde kartla (Shopier güvencesiyle) ya da havale/EFT ile ödersiniz. Kartla ödemede davetiyeniz otomatik açılır; linkiniz genellikle aynı gün hazır olur. Abonelik yoktur."),
       ("Misafirlerin davetiyeyi açmak için uygulama indirmesi gerekir mi?","Hayır. Davetiyeniz bir web sayfasıdır; misafirleriniz WhatsApp'taki linke dokunduğunda telefonlarının tarayıcısında açılır. Üyelik, uygulama ya da şifre gerekmez; katılım formunu da aynı sayfadan doldururlar."),
       ("Düğün davetiyesine IBAN eklemek şart mı?","Hayır, tamamen isteğe bağlıdır. Panelinizde hesap sahibinin adını ve IBAN'ı yazarsanız davetiyenin sonunda “IBAN'ı kopyala” düğmeli sade bir hediye bölümü görünür; alanı boş bırakırsanız davetiyede hiçbir hediye bilgisi yer almaz. Bu bölüm 500 TL'lik davetiyeye dahildir."),
       ("Nikâh, yemek ve eğlence saatlerini davetiyede nasıl gösteririm?","Davetiyedeki program bölümüne her aşamayı saatiyle ayrı satır olarak yazarsınız; örneğin nikâh, yemek, ilk dans ve pasta kesimi. Akışı önceden planlamak isterseniz ücretsiz düğün programı oluşturucumuzla saat saat hazırlayıp kopyalayabilirsiniz."),
       ("Düğünümüze özel bir tasarım yaptırabilir miyim?","Evet. Premium Plan'da (2.000 TL) atölyemizde el çizimiyle hazırlanan, fotoğraflı ve özel açılışlı tasarımlardan birini seçebilirsiniz. Konseptinize göre sıfırdan bir tasarım isterseniz WhatsApp'tan kişiye özel teklif alabilirsiniz.")]),
 dict(slug="dijital-nisan-davetiyesi", tur="Nişan", kisa="nişan", baslik="Dijital Nişan Davetiyesi",
  title="Dijital Nişan Davetiyesi Hazırla · Online, LCV Takipli | LaVie",
  desc="Dijital nişan davetiyesi: zarfı açılan, müzikli, geri sayımlı davetiye sitesi. Konum, program ve katılım takibi dahil; WhatsApp'tan tek link. 500 TL tek sefer.",
  cta_baslik="Nişan davetiyenizi bugün hazırlayın",
  cta_metin="Tasarımınızı seçin, nişan tarihini, saatini ve adresi girin, canlı önizlemede görün. Beğenirseniz 500 TL tek seferlik ödemeyle linkiniz genellikle aynı gün açılır; ev nişanında da salonda da kaç kişinin geleceğini panelinizden izlersiniz.",
  cta_dugme="Nişan davetiyemi oluştur",
  rehber_baslik="Nişan hazırlığınız için ücretsiz rehber ve araçlar",
  rehberler=[("nisan-davetiyesi-sozleri","Nişan davetiyesi sözleri","Resmi, samimi, kısa ve aile ağzından kopyalayıp kullanabileceğiniz nişan davet metinleri."),
             ("nisan-davetiyesi-ornekleri","Nişan davetiyesi örnekleri","Evde, salonda ve yemekli nişanlar için baştan sona tam metin davetiye örnekleri ve canlı açabileceğiniz tasarımlar."),
             ("nisan-hazirliklari","Nişan hazırlıkları","Tarih ve mekândan nişan tepsisine, yüzük takma anından son hafta kontrol listesine adım adım nişan planı."),
             ("soz-ile-nisan-arasindaki-fark","Söz ile nişan arasındaki fark","Kız isteme, söz ve nişanın sırası, kimlerin katıldığı, yüzük ve takı gelenekleri; karşılaştırma tablosuyla."),
             ("davetiye-sozu-olusturucu","Davetiye sözü oluşturucu","Nişan türünü seçip isimlerinizi yazın, size özel davet cümleleri hazırlansın."),
             ("dijital-davetiye-nasil-yapilir","Dijital davetiye nasıl yapılır?","Tasarım seçiminden WhatsApp'ta paylaşıma kadar adım adım dijital davetiye hazırlama."),
             ("davetiye-ne-zaman-gonderilir","Davetiye ne zaman gönderilir?","Söz, nişan ve düğün davetiyelerini kaç hafta önce göndermeniz gerektiği."),
             ("lcv-nedir","LCV nedir?","Davetiyedeki LCV ifadesinin anlamı ve nişana kimlerin geleceğini önceden öğrenmenin yolu."),
             ("davetli-listesi","Davetli listesi aracı","Nişan misafirlerinizi aile ve arkadaş gruplarına ayırın, kişi sayısını hesaplayın."),
             ("dugun-hashtag-olusturucu","Hashtag oluşturucu","Nişan fotoğraflarınız için isimlerinize özel Instagram etiketi önerileri."),
             ("tesekkur-mesaji-olusturucu","Teşekkür mesajı oluşturucu","Nişandan sonra gelen misafirlere ve hediye gönderenlere kopyalayıp gönderebileceğiniz kısa teşekkür mesajları.")],
  tasarim="kadeh", oneri=["elele","kalp","fiyonk","sade"],
  lead="Nişanınızı sevdiklerinize zarif bir dijital davetiyeyle duyurun. Zarfı açılan, müzikli davetiyeniz WhatsApp'tan tek mesajla herkese ulaşır; kimlerin geleceğini panelinizden takip edersiniz.",
  neden=[("Kısa sürede hazırlanır","Nişan çoğu zaman düğünden daha kısa sürede planlanır. Dijital davetiyeniz siparişle aynı gün hazır olur, baskı beklemezsiniz."),
         ("Aile davetine yakışan şıklık","Aile isimleri, davet notu ve zarif tipografisiyle resmi ama sıcak bir davetiye."),
         ("Ev ya da salon, fark etmez","Nişan evde, bahçede ya da salonda olsun; adresi ve yol tarifini tek dokunuşla paylaşırsınız."),
         ("Katılımı önceden bilin","Ev nişanlarında kaç kişinin geleceğini bilmek ikram hazırlığını kolaylaştırır.")],
  metinler=["Ailelerimizin uygun görmesiyle hayatımızı birleştirmeye ilk adımı atıyoruz. Nişan törenimizde sizleri de aramızda görmekten mutluluk duyarız.",
            "Sevgimizi yüzüklerle taçlandıracağımız bu güzel günde yanımızda olmanızı dileriz.",
            "Bir ömre uzanan yolun başındayız. Bu mutlu anımızı sizlerle paylaşmak istiyoruz; nişanımıza davetlisiniz.",
            "Yüzüklerimizi takacağımız bu özel günde dualarınız ve varlığınızla bize eşlik etmenizi rica ederiz.",
            "Mutluluğumuzu sevdiklerimizle paylaşmak istiyoruz. Nişan törenimize sizleri de bekleriz."],
  sss=[("Nişan davetiyesinde hangi bilgiler olmalı?","Çiftin ve ailelerin isimleri, tarih, saat, mekân ve kısa bir davet notu yeterlidir. Dijital davetiyede bunlara konum linki, program akışı ve katılım formu da eklenir."),
       ("Nişan davetiyesi ne zaman gönderilir?","Genellikle nişandan 2-4 hafta önce gönderilir. Dijital davetiye anında ulaştığı için kısa sürede planlanan nişanlarda da rahatça kullanılır."),
       ("Aynı tasarımı düğünde de kullanabilir miyim?","Evet. Nişanda kullandığınız tasarımı düğün davetiyenizde de seçebilirsiniz; böylece iki davetiye birbirini tamamlar."),
       ("Misafirler davetiyeyi nasıl açar?","Gönderdiğiniz linke dokunmaları yeterli. Davetiye telefonun tarayıcısında açılır, uygulama indirmek gerekmez."),
       ("Nişan davetiyesini kim gönderir, kimin ağzından yazılır?","Geleneksel olarak nişanı kız tarafı düzenlediği için davetiye çoğu zaman kızın ailesi adına yazılır; günümüzde iki ailenin isimlerinin birlikte yer alması ya da çiftin kendi ağzından yazılması da yaygındır. Dijital davetiyede aile isimlerini ve davet notunu dilediğiniz gibi yazabilirsiniz."),
       ("Ev nişanı için dijital davetiye uygun mu?","Evet. Ev nişanlarında misafir sayısı sınırlı olduğu için kimin geleceğini önceden bilmek ikram ve oturma düzeni için önemlidir. Konum linki sayesinde misafirleriniz evin adresini de kolayca bulur."),
       ("Nişan davetiyesi yazdırılabilir mi?","Dijital davetiye telefonda açılmak üzere tasarlanmıştır. Yaşlı büyükleriniz için davetiyenin ekran görüntüsünü alıp yazdırabilir ya da linki onlar adına bir yakınınıza gönderebilirsiniz.")]),
 dict(slug="dijital-kina-davetiyesi", tur="Kına", kisa="kına", baslik="Dijital Kına Davetiyesi",
  title="Dijital Kına Davetiyesi Hazırla · Kına Gecesi Davetiyesi | LaVie",
  desc="Dijital kına gecesi davetiyesi: zarfı açılan, müzikli davetiye sitesi. Program, kıyafet notu, konum ve LCV takibi dahil; WhatsApp'tan tek link. 500 TL.",
  cta_baslik="Kına gecenizin davetiyesini bugün hazırlayın",
  cta_metin="Tasarımınızı seçin, kına gecesinin tarihini, saatini, adresini ve kıyafet notunuzu girin, canlı önizlemede görün. Beğenirseniz 500 TL tek seferlik ödemeyle linkiniz genellikle aynı gün açılır; kalabalık aile davetinde bile kaç kişinin geleceğini panelinizden izlersiniz.",
  cta_dugme="Kına davetiyemi oluştur",
  rehber_baslik="Kına gecesi hazırlığınız için ücretsiz rehber ve araçlar",
  rehberler=[("kina-gecesi-nasil-yapilir","Kına gecesi nasıl yapılır?","Tarih, mekân, bindallı, kına tepsisi ve gecenin akışı: kına gecenizi adım adım planlayın."),
             ("kina-gecesi-hazirlik-listesi","Kına gecesi hazırlık listesi","Haftalara göre kontrol listesi: davetiye, bindallı, kına tepsisi, ikram ve gece akışını adım adım işaretleyin."),
             ("kina-davetiyesi-sozleri","Kına davetiyesi sözleri","Duygusal, geleneksel, kısa ve eğlenceli kına gecesi davet sözleri; davetiye notu örnekleri."),
             ("kina-davetiyesi-ornekleri","Kına davetiyesi örnekleri","Evde, salonda, kadınlara özel ve ortak kına için baştan sona tam metin davetiye örnekleri ve canlı açabileceğiniz tasarımlar."),
             ("davetiye-sozu-olusturucu","Davetiye sözü oluşturucu","Kına türünü seçip gelinin adını ve tarihi yazın, size özel davet cümleleri hazırlansın."),
             ("davetiye-ne-zaman-gonderilir","Davetiye ne zaman gönderilir?","Kına ve düğün davetiyelerini kaç hafta önce göndermeniz, LCV son tarihini ne zaman koymanız gerektiği."),
             ("davetli-listesi","Davetli listesi aracı","Kına misafirlerinizi aile, komşu ve arkadaş gruplarına ayırın, kişi sayısını hesaplayın."),
             ("lcv-nedir","LCV nedir?","Davetiyedeki LCV ifadesinin anlamı ve kına gecesine kimlerin geleceğini önceden öğrenmenin yolu."),
             ("dugun-hashtag-olusturucu","Hashtag oluşturucu","Kına gecesi fotoğraflarınız için gelin ve damadın adına özel Instagram etiketi önerileri."),
             ("dugun-geri-sayim","Düğün geri sayım","Kına gecenize ve düğününüze kaç gün kaldığını görün, hazırlık takviminizi planlayın.")],
  tasarim="kadeh", oneri=["mektup","altin","fiyonk","ay"],
  lead="Kına geceniz için zarfı açılan, müzikli bir davetiye. Misafirleriniz programı, adresi ve yol tarifini tek linkte bulur; siz de kimlerin geleceğini panelinizden anında görürsünüz.",
  neden=[("Kalabalık aileye tek linkle ulaşın","Kına gecesi davetlileri genellikle geniş aile ve komşulardan oluşur. Tek bir linki aile gruplarına göndermeniz yeterli."),
         ("Program akışı hazır","Karşılama, kına yakılması, eğlence saatleri; misafirleriniz akşamın planını önceden bilir."),
         ("Kıyafet ve hatırlatma notları","Bindallı, kıyafet önerisi ya da \"çocuklarımıza iyi uykular\" gibi notları katılım formunun üstüne ekleyebilirsiniz."),
         ("Düğünle aynı tasarım","Kına ve düğün davetiyelerinizi aynı tasarımla hazırlayıp iki geceyi birbirine bağlayabilirsiniz.")],
  metinler=["Kınamız yakılırken sevdiklerimizi yanımızda görmek istiyoruz. Kına gecemizde sizleri de aramızda görmekten mutluluk duyarız.",
            "Ellerimize kına, gönlümüze sevinç yakacağımız bu gecede bize eşlik etmenizi dileriz.",
            "Gelinimizin baba evinden uğurlanışına tanıklık etmeniz dileğiyle, kına gecemize davetlisiniz.",
            "Türküler, kahkahalar ve kınayla dolu bir gece için sizleri de bekliyoruz.",
            "Mutluluğumuzu kınayla taçlandıracağımız bu özel gecede varlığınız bizi çok mutlu edecek.",
            "Kızımızı gelin edeceğimiz günlerin en duygulu gecesinde, kına sinimize sizleri de bekliyoruz.",
            "Baba ocağındaki son gecemde en sevdiklerimle bir arada olmak istiyorum. Kına geceme davetlisiniz."],
  sss=[("Kına gecesi davetiyesi ayrıca mı hazırlanmalı?","Kına ve düğün farklı gün ya da yerdeyse ayrı davetiye hazırlamak misafirlerin karıştırmasını önler. Aynı tasarımı seçerek iki davetiyeyi birbirine uyumlu yapabilirsiniz."),
       ("Kına davetiyesine hangi notlar eklenebilir?","Kıyafet önerisi, çocuklarla ilgili rica ya da katılım bildirme tarihi gibi notları katılım formunun üstündeki alana yazabilirsiniz. Hazır cümlelerden birini de seçebilirsiniz."),
       ("Kına gecesi davetiyesi ne zaman gönderilir?","Kına gecesinden 2-4 hafta önce göndermek yaygındır. Düğün davetiyesiyle birlikte de gönderebilirsiniz."),
       ("Davetiyede müzik çalar mı?","Evet. Zarf açıldığında seçtiğiniz müzik çalmaya başlar; misafirleriniz isterse sağ alttaki düğmeyle kapatabilir."),
       ("Kına davetiyesi kimin adına yazılır?","Kına gecesini geleneksel olarak gelinin ailesi düzenlediği için davetiye çoğu zaman kızın ailesi adına yazılır. Gelin kendi ağzından ya da iki aile birlikte de davet edebilir; dijital davetiyede aile isimlerini ve davet notunu dilediğiniz gibi yazarsınız."),
       ("Kına gecesinin programını davetiyeye nasıl yazarım?","Program bölümüne her etkinliği saatiyle ayrı satır olarak eklersiniz; örneğin karşılama, gelinin girişi, kına yakılması ve eğlence. Misafirleriniz gecenin akışını önceden görür, geç kalacak olanlar kına yakılma saatini kaçırmaz."),
       ("Kına gecesi davetiyesini düğün davetiyesiyle aynı anda gönderebilir miyim?","Evet. İki ayrı davetiye hazırlayıp linkleri aynı mesajda gönderebilirsiniz. Kınaya yalnızca yakın çevreyi çağırıyorsanız kına linkini sadece o kişilere göndermeniz yeterlidir; böylece herkes kendi davetini görür."),
       ("Kınada sadece kadınlar mı olacak, bunu nasıl belirtirim?","Davet notuna ya da katılım formunun üstündeki not alanına \"Gecemiz kadınlara özeldir\" gibi kısa bir cümle eklemeniz yeterli. Kıyafet önerisi ve çocuklarla ilgili ricalar da aynı alana yazılabilir.")]),
 dict(slug="dijital-soz-davetiyesi", tur="Söz", kisa="söz", baslik="Dijital Söz Davetiyesi",
  title="Dijital Söz Davetiyesi Hazırla · Söz Töreni Davetiyesi | LaVie",
  desc="Dijital söz davetiyesi: zarfı açılan, müzikli söz töreni davetiyesi. Ev adresi konumu, geri sayım ve LCV takibi dahil; WhatsApp'tan tek link. 500 TL.",
  cta_baslik="Söz töreninizin davetiyesini bugün hazırlayın",
  cta_metin="Tasarımınızı seçin, söz töreninin tarihini, saatini ve evin adresini girin, canlı önizlemede görün. Beğenirseniz 500 TL tek seferlik ödemeyle linkiniz genellikle aynı gün açılır; aile büyüklerinizden kimlerin geleceğini panelinizden izler, ikramı ona göre hazırlarsınız.",
  cta_dugme="Söz davetiyemi oluştur",
  rehber_baslik="Söz töreni hazırlığınız için ücretsiz rehber ve araçlar",
  rehberler=[("soz-davetiyesi-sozleri","Söz davetiyesi sözleri","Kısa, geleneksel, romantik ve aile ağzından 36 söz davetiyesi sözü; söz ile nişan arasındaki fark."),
             ("soz-ile-nisan-arasindaki-fark","Söz ile nişan arasındaki fark ve kız isteme sırası","Kız isteme, söz ve nişan nedir, hangi sırayla yapılır, birleştirilebilir mi; davetiyede nelere dikkat etmeli."),
             ("davetiye-sozu-olusturucu","Davetiye sözü oluşturucu","Söz türünü seçip isimlerinizi yazın, size özel davet cümleleri hazırlansın."),
             ("davetiye-ne-zaman-gonderilir","Davetiye ne zaman gönderilir?","Söz, nişan ve düğün davetiyelerini kaç hafta önce göndermeniz gerektiği."),
             ("dijital-davetiye-nasil-yapilir","Dijital davetiye nasıl yapılır?","Bilgileri hazırlamaktan WhatsApp'ta paylaşıma kadar adım adım dijital davetiye hazırlama."),
             ("lcv-nedir","LCV nedir?","Davetiyedeki LCV ifadesinin anlamı ve söz törenine kimlerin geleceğini önceden öğrenmenin yolu."),
             ("davetli-listesi","Davetli listesi aracı","Söz törenine çağıracağınız aile büyüklerini ve yakınlarınızı listeleyin, kişi sayısını hesaplayın."),
             ("dijital-davetiye-fiyatlari","Dijital davetiye fiyatları","Dijital davetiyenin fiyatını neyin belirlediği ve tek seferlik ödemede nelerin dahil olduğu."),
             ("dugun-hashtag-olusturucu","Hashtag oluşturucu","Söz töreni fotoğraflarınız için isimlerinize özel Instagram etiketi önerileri.")],
  tasarim="kadeh", oneri=["kemer","sade","fiyonk","mocha"],
  lead="Söz töreniniz için sade ve zarif bir dijital davetiye. Aile büyüklerinize ve yakınlarınıza tek linkle ulaşır, kimlerin geleceğini panelinizden takip edersiniz.",
  neden=[("Samimi davetlere uygun","Söz genellikle yakın aile arasında yapılır. Kısa bir davet notu ve sade bir tasarımla içten bir davetiye hazırlarsınız."),
         ("Hızlı ve zahmetsiz","Söz kısa sürede planlanabilir; davetiyeniz aynı gün hazır olur, baskı beklemezsiniz."),
         ("Evin adresi tek dokunuşta","Tören evde yapılıyorsa konum linki sayesinde misafirleriniz kapıyı kolayca bulur."),
         ("Sonraki davetlere hazırlık","Aynı tasarımı nişan ve düğün davetiyelerinizde de kullanabilirsiniz.")],
  metinler=["Ailelerimizin rızası ve hayır dualarıyla söz kesiyoruz. Bu güzel günümüzde sizleri de aramızda görmek isteriz.",
            "Birbirimize verdiğimiz sözü sevdiklerimizin huzurunda taçlandırmak istiyoruz. Söz törenimize davetlisiniz.",
            "Hayırlı bir başlangıcın ilk adımında dualarınızla yanımızda olmanızı dileriz.",
            "Mutluluğumuzu paylaşacağımız bu küçük ama anlamlı günde varlığınız bizi onurlandıracak.",
            "İki ailenin bir araya geldiği bu güzel günde sizleri de bekliyoruz.",
            "Yüzüklerimiz kırmızı kurdeleyle bağlanırken sevdiklerimizin yanımızda olmasını istiyoruz. Söz törenimize davetlisiniz."],
  sss=[("Söz töreni için davetiye gerekli mi?","Söz genellikle yakın çevreyle yapıldığı için davetiye şart değildir. Ancak dijital davetiye tarih, saat ve adresi herkese aynı anda ve eksiksiz iletmenin en kolay yoludur."),
       ("Söz davetiyesinde neler yazılır?","Çiftin ve ailelerin isimleri, tarih, saat, adres ve kısa bir davet notu yeterlidir."),
       ("Söz, nişan ve düğün için aynı tasarımı kullanabilir miyim?","Evet. On tasarımdan birini seçip tüm davetlerinizde kullanabilirsiniz; her davet türü için başlık otomatik değişir."),
       ("Davetiyeyi sonradan değiştirebilir miyim?","Evet. Size özel panelden saat, adres ve davet notu dahil tüm bilgileri dilediğiniz zaman güncelleyebilirsiniz."),
       ("Söz ile nişan arasındaki fark nedir?","Söz, iki ailenin evliliğe onay verdiği ilk ve daha sade buluşmadır; çoğu zaman kız evinde, yakın aile arasında yapılır ve yüzükler kırmızı kurdeleyle bağlanıp kesilir. Nişan ise daha geniş katılımlı, çoğu zaman salonda ya da bahçede yapılan resmi kutlamadır. Nişan da planlıyorsanız dijital nişan davetiyesini aynı tasarımla hazırlayabilirsiniz."),
       ("Söz davetiyesi kimin adına yazılır?","Söz töreni geleneksel olarak kız evinde yapıldığı için davetiye çoğu zaman kızın ailesi adına yazılır. İki ailenin isimlerinin birlikte yer alması ya da çiftin kendi ağzından davet etmesi de yaygındır; dijital davetiyede aile isimlerini ve davet notunu dilediğiniz gibi yazarsınız."),
       ("Söz davetiyesi ne zaman gönderilir?","Söz genellikle kısa sürede planlandığı için 1-3 hafta önce göndermek yeterlidir. Dijital davetiye anında ulaştığı için birkaç gün kala bile gönderebilirsiniz; katılım formuna son yanıt tarihini yazmanız ikram hazırlığını kolaylaştırır."),
       ("Söz töreni evde yapılıyorsa misafirler adresi nasıl bulur?","Davetiyeye evin adresini ve konumunu eklediğinizde misafirleriniz tek dokunuşla haritada yol tarifi alır. Apartman, kat ya da daire numarası gibi ayrıntıları davet notuna yazabilirsiniz.")]),
]

# ---- Özel gün türleri (ayrı tasarımlar, /ozel-gun-davetiyesi oluşturucusu) ----
OZEL_SAYFALAR = [
 dict(slug="sunnet-davetiyesi", tur="Sünnet", kisa="sünnet", baslik="Dijital Sünnet Davetiyesi", ozel=True,
  title="Sünnet Davetiyesi · Dijital, Müzikli, LCV Takipli | LaVie",
  desc="Dijital sünnet davetiyesi: taçlı şehzade tasarımları, zarf açılışı, müzik, geri sayım, konum ve katılım takibi. WhatsApp'tan tek link, 500 TL tek seferlik.",
  cta_baslik="Sünnet davetiyenizi bugün hazırlayın", cta_dugme="Sünnet davetiyemi oluştur",
  cta_metin="Tasarımı seçin, şehzadenizin adını ve tarihi yazın, canlı önizlemede görün. Beğenirseniz 500 TL tek seferlik ödemeyle linkiniz genellikle aynı gün açılır.",
  rehber_baslik="Hazırlık için ücretsiz rehber ve araçlar",
  rehberler=[("whatsapp-davetiye-gonderme","WhatsApp'tan davetiye gönderme","Aile büyüklerine ve arkadaşlara gönderebileceğiniz hazır davet mesajları."),
             ("davetli-listesi","Davetli listesi aracı","Misafirlerinizi gruplara ayırın, kişi sayısını hesaplayın, Excel'e aktarın."),
             ("lcv-nedir","LCV nedir?","Katılım yanıtlarını toplamanın kolay yolu."),
             ("taki-listesi","Takı listesi","Sünnet düğününde takılan altın ve hediyeleri kaydedin, toplamları görün.")],
  tasarim="sehzade", oneri=["sehzade","minik"],
  lead="Şehzadeniz için taçlı, zarfı açılan, müzikli bir dijital sünnet davetiyesi. Misafirleriniz linke dokunur, davetiyeyi açar, yol tarifini ve programı görür; geleceğini tek dokunuşla bildirir. Siz de kimin geleceğini panelinizden takip edersiniz.",
  neden=[("Salon ve yemek için net sayı","Kaç kişinin geleceği panelinizde anlık görünür; salona ve yemek firmasına doğru sayı verirsiniz."),
         ("Herkese aynı gün ulaşır","Uzaktaki akrabalara tek tek davetiye götürmek yerine linki WhatsApp'tan gönderirsiniz."),
         ("Değişiklik sorun değil","Saat ya da salon değişirse panelden düzeltirsiniz; herkesteki link aynı kalır."),
         ("Takvime ve yol tarifine tek dokunuş","Misafirleriniz tarihi takvimine ekler, mekâna haritadan yol tarifi alır.")],
  metinler=["Oğlumuz Emir'in sünnet düğününde sizleri de aramızda görmekten mutluluk duyarız.",
            "Şehzademizin bu mutlu gününde sevincimizi sizlerle paylaşmak istiyoruz. Sünnet düğünümüze davetlisiniz.",
            "Küçük şehzademiz erkekliğe ilk adımını atıyor. Bu güzel günde yanımızda olmanızı dileriz.",
            "Oğlumuzun sünnet törenini ve ardından vereceğimiz yemeği şereflendirmenizi rica ederiz.",
            "Allah'ın izniyle oğlumuzu sünnet ettiriyoruz. Dualarınız ve katılımınızla mutluluğumuza ortak olun."],
  sss=[("Dijital sünnet davetiyesi nasıl gönderilir?","Davetiyeniz hazır olduğunda size özel bir link verilir. Bu linki WhatsApp gruplarına, SMS ile ya da sosyal medyadan dilediğiniz kadar kişiye gönderebilirsiniz; misafirlerin uygulama indirmesi gerekmez."),
       ("Sünnet davetiyesine neler yazılır?","Çocuğun adı, sünnet düğününün tarihi ve saati, mekân ve adres, aile adı ve kısa bir davet notu yeterlidir. Dijital davetiyede bunlara program akışı, konum ve katılım formu da eklenir."),
       ("Sünnet davetiyesi ne zaman gönderilmeli?","Genellikle sünnet düğününden 3-4 hafta önce gönderilir. Dijital davetiye anında ulaştığı için daha geç de gönderebilirsiniz; ancak erken göndermek katılım sayısını öğrenmenizi kolaylaştırır."),
       ("Kaç kişinin geleceğini görebilir miyim?","Evet. Misafirleriniz davetiyedeki formdan gelip gelmeyeceğini ve kaç kişi olacağını bildirir; listeyi panelinizden anlık takip eder, Excel'e aktarabilirsiniz."),
       ("Davetiyeye IBAN ekleyebilir miyim?","Evet, isteğe bağlı olarak panelinizden hesap sahibi adını ve IBAN'ı ekleyebilirsiniz; davetiyede “IBAN'ı kopyala” düğmeli bir hediye bölümü görünür."),
       ("Fiyatı ne kadar?","Dijital sünnet davetiyesi 500 TL, tek seferlik ödemedir; abonelik yoktur. Önce davetiyenizi canlı önizlemede görür, beğenirseniz ödersiniz.")]),
 dict(slug="dogum-gunu-davetiyesi", tur="Doğum Günü", kisa="doğum günü", baslik="Dijital Doğum Günü Davetiyesi", ozel=True,
  title="Doğum Günü Davetiyesi · Dijital, Balonlu, LCV Takipli | LaVie",
  desc="Dijital doğum günü davetiyesi: balonlu ve pastalı tasarımlar, zarf açılışı, müzik, geri sayım ve katılım takibi. WhatsApp'tan tek link, 500 TL tek seferlik.",
  cta_baslik="Doğum günü davetiyenizi bugün hazırlayın", cta_dugme="Doğum günü davetiyemi oluştur",
  cta_metin="Tasarımı seçin, ismi ve yaşı yazın, canlı önizlemede görün. Beğenirseniz 500 TL tek seferlik ödemeyle linkiniz genellikle aynı gün açılır.",
  rehber_baslik="Parti hazırlığı için ücretsiz araçlar",
  rehberler=[("whatsapp-davetiye-gonderme","WhatsApp'tan davetiye gönderme","Davet ve hatırlatma için hazır mesaj örnekleri."),
             ("davetli-listesi","Davetli listesi aracı","Misafirlerinizi gruplara ayırın, kişi sayısını hesaplayın."),
             ("lcv-nedir","LCV nedir?","Katılım yanıtlarını toplamanın kolay yolu.")],
  tasarim="balon", oneri=["balon","pasta"],
  lead="Çocuğunuzun ya da sevdiğinizin doğum günü için balonları uçuşan, pastası mum yanan dijital bir davetiye. Misafirleriniz zarfı açar, programı ve konumu görür, geleceğini tek dokunuşla bildirir; siz de kaç kişilik hazırlık yapacağınızı panelden görürsünüz.",
  neden=[("Kaç kişilik hazırlık yapacağınızı bilin","Pasta, ikram ve hediye paketleri için katılım sayısı panelinizde anlık görünür."),
         ("Okul ve veli grubuna tek link","Sınıf ya da veli WhatsApp grubuna tek link gönderirsiniz; herkes aynı bilgiye ulaşır."),
         ("Eğlenceli ve hareketli","Uçuşan balonlar, yanan mumlar ve müzikle davetiye daha açılırken partiyi başlatır."),
         ("Değişiklik anında güncellenir","Saat ya da mekân değişirse panelden düzeltirsiniz; link aynı kalır.")],
  metinler=["Defne 3 yaşında! Doğum günü partimizde sizi de aramızda görmek isteriz. Bol oyun, bol pasta!",
            "Bir yaş daha büyüyoruz ve bunu sizinle kutlamak istiyoruz. Doğum günü partimize davetlisiniz!",
            "Balonlar hazır, pasta hazır, bir tek siz eksiksiniz. Doğum günü partimize bekliyoruz.",
            "Mumlarımızı birlikte üflemek için sizi de aramızda görmek isteriz.",
            "Bu yıl doğum günümü sevdiklerimle kutlamak istiyorum. Gelirseniz çok mutlu olurum."],
  sss=[("Dijital doğum günü davetiyesi nasıl hazırlanır?","Tasarımı seçip ismi, yaşı, tarihi, saati ve mekânı yazarsınız; davetiyeniz canlı önizlemede anında belirir. Beğenirseniz ödeme yaparsınız ve size özel linkiniz açılır."),
       ("Çocuk doğum günü için uygun mu?","Evet. Balon Partisi tasarımımız çocuk doğum günleri için hazırlandı. Pasta ve Mum tasarımı ise yetişkin doğum günlerinde de şık durur."),
       ("Veli grubuna nasıl gönderirim?","Size verilen linki sınıfın ya da velilerin WhatsApp grubuna paylaşmanız yeterli. Her veli formdan katılımını ve kaç kişi geleceğini bildirir."),
       ("Kaç kişinin geleceğini görebilir miyim?","Evet. Gelecek ve gelemeyecek misafirler isimleriyle panelinizde listelenir; listeyi Excel'e aktarabilirsiniz."),
       ("Davetiyeye müzik ekleyebilir miyim?","Evet. Davetiye açıldığında çalan bir müzik seçebilir ya da müziği kapalı bırakabilirsiniz."),
       ("Fiyatı ne kadar?","Dijital doğum günü davetiyesi 500 TL, tek seferlik ödemedir; abonelik yoktur.")]),
 dict(slug="baby-shower-davetiyesi", tur="Baby Shower", kisa="baby shower", baslik="Dijital Baby Shower Davetiyesi", ozel=True,
  title="Baby Shower Davetiyesi · Dijital, Bulutlu, LCV Takipli | LaVie",
  desc="Dijital baby shower davetiyesi: bulutlu, yıldızlı pastel tasarım, zarf açılışı, müzik, konum ve katılım takibi. WhatsApp'tan tek link, 500 TL tek seferlik.",
  cta_baslik="Baby shower davetiyenizi bugün hazırlayın", cta_dugme="Baby shower davetiyemi oluştur",
  cta_metin="Tasarımı seçin, bebeğin adını ve tarihi yazın, canlı önizlemede görün. Beğenirseniz 500 TL tek seferlik ödemeyle linkiniz genellikle aynı gün açılır.",
  rehber_baslik="Hazırlık için ücretsiz araçlar",
  rehberler=[("whatsapp-davetiye-gonderme","WhatsApp'tan davetiye gönderme","Davet ve hatırlatma için hazır mesaj örnekleri."),
             ("davetli-listesi","Davetli listesi aracı","Misafirlerinizi gruplara ayırın, kişi sayısını hesaplayın."),
             ("dugunde-taki-yerine-iban","Davetiyeye IBAN eklemek","Hediye göndermek isteyenler için hesap bilgisini kibarca paylaşmanın yolları.")],
  tasarim="bulut", oneri=["bulut","balon"],
  lead="Minik bebeğinizi beklerken bu mutluluğu sevdiklerinizle paylaşın: bulutların üstünde, yıldızları sallanan pastel bir dijital baby shower davetiyesi. Misafirleriniz geleceğini tek dokunuşla bildirir, siz de listeyi panelinizden takip edersiniz.",
  neden=[("Yorulmadan davet edin","Hamilelik döneminde tek tek davetiye dağıtmak yerine tek linki WhatsApp'tan gönderirsiniz."),
         ("Kaç kişi geleceğini bilin","İkram ve oyunlar için katılım sayısı panelinizde anlık görünür."),
         ("Cinsiyet sürprizi için de uygun","Pastel ve nötr renkli tasarım, cinsiyet partisi (gender reveal) davetleri için de uyar."),
         ("Hediye listesi ve IBAN","İsterseniz davetiyeye hediye notu ve IBAN ekleyebilirsiniz.")],
  metinler=["Minik kızımız Ada'yı beklerken bu mutluluğu sizinle paylaşmak istiyoruz. Baby shower'ımıza davetlisiniz.",
            "Ailemize yeni bir üye katılıyor! Bu heyecanı birlikte kutlamak için sizi de aramızda görmek isteriz.",
            "Minik ayaklar yolda. Baby shower'ımızda bizimle olun, bu güzel bekleyişi birlikte kutlayalım.",
            "Bebeğimizi beklerken küçük bir kutlama yapıyoruz. Varlığınız bizi çok mutlu eder.",
            "Kız mı erkek mi? Cevabı birlikte öğrenmek için cinsiyet partimize davetlisiniz!"],
  sss=[("Baby shower davetiyesi ne zaman gönderilir?","Genellikle kutlamadan 3-4 hafta önce gönderilir. Dijital davetiye anında ulaştığı için son haftalarda da gönderebilirsiniz."),
       ("Baby shower davetiyesine neler yazılır?","Bebeğin (ya da annenin) adı, tarih ve saat, mekân, kısa bir davet notu ve varsa hediye listesi bilgisi yazılır."),
       ("Cinsiyet partisi için kullanabilir miyim?","Evet. Davet notunu ve başlığı değiştirerek aynı tasarımı cinsiyet partisi (gender reveal) davetiyesi olarak kullanabilirsiniz."),
       ("Kaç kişinin geleceğini görebilir miyim?","Evet. Misafirleriniz formdan katılımını bildirir; listeyi panelinizden takip eder, Excel'e aktarabilirsiniz."),
       ("Hediye için IBAN ekleyebilir miyim?","Evet, isteğe bağlı olarak panelinizden IBAN ekleyebilirsiniz; davetiyede kopyalanabilir bir hediye bölümü görünür."),
       ("Fiyatı ne kadar?","Dijital baby shower davetiyesi 500 TL, tek seferlik ödemedir; abonelik yoktur.")]),
 dict(slug="mevlit-davetiyesi", tur="Mevlit", kisa="mevlit", baslik="Dijital Mevlit Davetiyesi", ozel=True,
  title="Mevlit Davetiyesi · Dijital Mevlid-i Şerif Davetiyesi | LaVie",
  desc="Dijital mevlit davetiyesi: cami ve kandil motifli zarif tasarım, zarf açılışı, program, konum ve katılım takibi. WhatsApp'tan tek link, 500 TL tek seferlik.",
  cta_baslik="Mevlit davetiyenizi bugün hazırlayın", cta_dugme="Mevlit davetiyemi oluştur",
  cta_metin="Tasarımı seçin, mevlidin okunacağı kişinin adını, tarihi ve camiyi yazın, canlı önizlemede görün. Beğenirseniz 500 TL tek seferlik ödemeyle linkiniz genellikle aynı gün açılır.",
  rehber_baslik="Hazırlık için ücretsiz araçlar",
  rehberler=[("whatsapp-davetiye-gonderme","WhatsApp'tan davetiye gönderme","Aile büyüklerine ve tanıdıklara gönderebileceğiniz hazır davet mesajları."),
             ("davetli-listesi","Davetli listesi aracı","Misafirlerinizi gruplara ayırın, kişi sayısını hesaplayın."),
             ("lcv-nedir","LCV nedir?","Katılım yanıtlarını toplamanın kolay yolu.")],
  tasarim="nur", oneri=["nur"],
  lead="Merhum bir yakınınızın ruhuna, yeni doğan bebeğiniz ya da yeni eviniz için okutacağınız mevlide; cami ve kandil motifli, zarif bir dijital davetiye. Misafirleriniz programı ve yol tarifini görür, katılımını bildirir.",
  neden=[("Herkese aynı gün ulaşır","Akrabalara ve komşulara tek tek haber vermek yerine linki WhatsApp'tan gönderirsiniz."),
         ("Yol tarifi tek dokunuşla","Caminin ya da evin konumu haritada açılır; misafirleriniz kolayca bulur."),
         ("İkram için net sayı","Kaç kişinin geleceği panelinizde görünür; ikramı buna göre hazırlarsınız."),
         ("Sade ve saygılı tasarım","Koyu yeşil ve altın tonlarında, cami ve kandil motifli ölçülü bir tasarım.")],
  metinler=["Merhum babamız Ahmet Yılmaz'ın ruhuna okunacak Mevlid-i Şerif'e teşriflerinizi rica ederiz.",
            "Oğlumuzun dünyaya gelişinin şükrü olarak okutacağımız Mevlid-i Şerif'e davetlisiniz.",
            "Yeni evimizin hayırlı olması dileğiyle okutacağımız mevlide katılımınızı rica ederiz.",
            "Rahmetli annemizin vefatının yıl dönümünde okunacak mevlide dualarınızla katılmanızı dileriz.",
            "Hayırlı bir başlangıç için okutacağımız Mevlid-i Şerif'te sizleri de aramızda görmekten memnuniyet duyarız."],
  sss=[("Mevlit davetiyesine neler yazılır?","Mevlidin kimin için ya da hangi vesileyle okunacağı, tarih ve saat, cami ya da ev adresi, aile adı ve varsa ikram bilgisi yazılır."),
       ("Mevlit davetiyesi ne zaman gönderilir?","Genellikle mevlitten 1-2 hafta önce gönderilir. Dijital davetiye anında ulaştığı için birkaç gün önce de gönderilebilir."),
       ("Davetiyede müzik çalar mı?","Müzik isteğe bağlıdır; mevlit davetiyelerinde müziği kapalı bırakabilirsiniz."),
       ("Kaç kişinin geleceğini görebilir miyim?","Evet. Misafirleriniz formdan katılımını bildirir; listeyi panelinizden takip edersiniz."),
       ("Hayır için hesap bilgisi ekleyebilir miyim?","Evet, isteğe bağlı olarak panelinizden IBAN ekleyebilirsiniz; mevlit davetiyelerinde bu bölüm “Hayır ve bağış” başlığıyla görünür."),
       ("Fiyatı ne kadar?","Dijital mevlit davetiyesi 500 TL, tek seferlik ödemedir; abonelik yoktur.")]),
]
SAYFALAR += OZEL_SAYFALAR

ORTAK_OZ = ["Zarf açılışı ve müzik","Canlı geri sayım ve takvime ekle","Program akışı ve yol tarifi","Katılım formu (LCV)","Size özel panel ve Excel listesi","Hatıra defteri","İsteğe bağlı IBAN / hediye bölümü","Panelden sınırsız düzenleme"]
IG='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>'
TIK='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 12l5 5L20 7"/></svg>'
WA='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 00-8.6 15.1L2 22l5-1.3A10 10 0 1012 2zm0 18.2a8.2 8.2 0 01-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1112 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 01-3.3-2.9c-.3-.4.3-.4.7-1.3a.5.5 0 000-.5l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 00-.7.3 3 3 0 00-.9 2.2 5.2 5.2 0 001.1 2.8 11.9 11.9 0 004.6 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 001.8-1.3 2.3 2.3 0 00.2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>'
e=html.escape

CSS = """
:root{--paper:#f7f4f2;--paper2:#efe9e5;--ink:#211f27;--muted:#6a6570;--line:#e3dad4;--accent:#5b4a6b;--accent-2:#4b3c5a;--soft:#efe7f1;--gold:#a9824a;--gold-2:#c9a46a;--deep:#1f1b26;--deep-ink:#efe8f2;--deep-mut:#b6aec0;
--display:"Italiana","Cormorant Garamond",Georgia,serif;--serif:"Cormorant Garamond",Georgia,serif;--body:"Jost",system-ui,sans-serif;color-scheme:light}
*{box-sizing:border-box}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}html,body{margin:0}
body{background:var(--paper);color:var(--ink);font-family:var(--body);font-size:16px;line-height:1.65;overflow-x:hidden}
a{color:inherit}img,svg{display:block}:focus-visible{outline:2px solid var(--gold);outline-offset:3px}
.in{max-width:1080px;margin:0 auto;padding-inline:20px}
section.blk{padding-block:72px}@media(max-width:640px){section.blk{padding-block:52px}}
.eyebrow:not(.inv .eyebrow){display:inline-flex;align-items:center;gap:10px;font-size:.72rem;letter-spacing:.26em;text-transform:uppercase;color:var(--gold);font-weight:500}.eyebrow:not(.inv .eyebrow)::before{content:"";width:22px;height:1px;background:currentColor}
h1,h2{font-family:var(--display);font-weight:400;line-height:1.06;text-wrap:balance}
h1{font-size:clamp(2.6rem,7vw,4.4rem);margin:14px 0 18px}h1 em,h2 em{font-family:"Pinyon Script",cursive;font-style:normal;color:var(--accent);font-size:1.08em;line-height:.8}
h2{font-size:clamp(2rem,4.6vw,2.8rem);margin:10px 0 14px}
.lead{color:var(--muted);font-size:1.06rem;max-width:58ch;margin:0}
.btn{font:inherit;font-weight:500;font-size:.95rem;border:1px solid transparent;border-radius:999px;padding:14px 24px;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center;justify-content:center;gap:8px;white-space:nowrap}
.btn.pri{background:var(--accent);color:#fff;box-shadow:0 10px 24px -14px rgba(91,74,107,.9)}.btn.pri:hover{background:var(--accent-2)}
.btn.sec{border-color:rgba(33,31,39,.3);background:rgba(255,255,255,.6)}.btn.sec:hover{border-color:var(--ink);background:#fff}
.ust-serit{display:block;background:var(--deep);color:var(--deep-ink);text-decoration:none;font-size:.8rem}.ust-serit .in{display:flex;align-items:center;justify-content:center;gap:8px;min-height:38px}.ust-serit svg{width:16px;height:16px;color:var(--gold-2)}.ust-serit b{font-weight:500;color:#fff}
.nav{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--paper) 88%,transparent);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}
.nav .in{display:flex;align-items:center;justify-content:space-between;height:64px;gap:14px}.nav img{height:44px;width:auto}@media(max-width:400px){.nav img{height:38px}}.nav .btn{padding:10px 16px;font-size:.85rem}
.yol{font-size:.82rem;color:var(--muted);padding-top:18px}.yol a{text-decoration:none}.yol a:hover{text-decoration:underline}
.hero{padding-block:24px 64px}.hero .in{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:48px;align-items:center}
@media(max-width:860px){.hero .in{grid-template-columns:minmax(0,1fr);gap:36px}}
.cta{display:flex;gap:10px;flex-wrap:wrap;margin-top:26px}@media(max-width:440px){.cta .btn{flex:1 1 100%}}
.pill{display:inline-flex;align-items:center;gap:10px;margin-top:20px;padding:7px 14px 7px 8px;border-radius:999px;background:#fff;border:1px solid var(--line);font-size:.88rem;color:var(--muted)}.pill b{white-space:nowrap;background:var(--soft);color:var(--accent);font-weight:500;padding:3px 10px;border-radius:999px}
.tel{justify-self:center;width:100%;max-width:300px;margin:0}.tel .ek{aspect-ratio:9/18.5;border-radius:42px;border:10px solid #18161c;background:#18161c;overflow:hidden;box-shadow:0 40px 80px -36px rgba(33,31,39,.7)}
.tel iframe{width:100%;height:100%;border:0;border-radius:32px;display:block}.tel figcaption{text-align:center;font-size:.8rem;color:var(--muted);margin-top:12px}
.kartlar{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:34px}@media(max-width:700px){.kartlar{grid-template-columns:1fr}}
.kart{background:#fff;border:1px solid var(--line);border-radius:18px;padding:24px}.kart h3{margin:0 0 6px;font-weight:500;font-size:1.05rem}.kart p{margin:0;color:var(--muted);font-size:.94rem}
.oz{list-style:none;padding:0;margin:28px 0 0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px 24px}@media(max-width:560px){.oz{grid-template-columns:1fr}}
.oz li{display:flex;gap:10px;align-items:flex-start}.oz svg{flex:0 0 18px;width:18px;height:18px;color:var(--accent);margin-top:4px}
.gri{background:var(--paper2);border-block:1px solid var(--line)}
.metinler{display:grid;gap:14px;margin-top:30px}
.metin{background:#fff;border:1px solid var(--line);border-radius:16px;padding:20px 22px;display:grid;grid-template-columns:1fr auto;gap:14px;align-items:center}
.metin p{margin:0;font-family:var(--serif);font-style:italic;font-size:1.18rem;line-height:1.5}
.metin button{font:inherit;font-size:.8rem;font-weight:500;border:1px solid var(--line);background:var(--paper);border-radius:999px;padding:8px 14px;cursor:pointer;white-space:nowrap}
@media(max-width:560px){.metin{grid-template-columns:1fr}.metin button{justify-self:start}}
.tas{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:30px}@media(max-width:700px){.tas{grid-template-columns:1fr}}
.tas a{display:flex;justify-content:space-between;align-items:center;gap:10px;background:#fff;border:1px solid var(--line);border-radius:16px;padding:18px 20px;text-decoration:none}
.tas b{font-family:var(--display);font-weight:400;font-size:1.4rem}.tas span{font-size:.82rem;color:var(--accent);font-weight:500}
.fiyat{background:var(--deep);color:var(--deep-ink);border-radius:26px;padding:40px 28px;display:grid;grid-template-columns:1fr auto;gap:24px;align-items:center}
@media(max-width:700px){.fiyat{grid-template-columns:1fr;padding:32px 22px}}
.fiyat h2{margin:0 0 6px;color:#fff}.fiyat p{margin:0;color:var(--deep-mut)}.fiyat .tl{font-family:var(--display);font-size:3.4rem;line-height:1;color:var(--gold-2)}.fiyat .tl small{font-family:var(--body);font-size:.85rem;color:var(--deep-mut);margin-left:6px}
.fiyat .btn.pri{background:#fff;color:var(--accent);margin-top:14px}
.sss{border-top:1px solid var(--line);margin-top:26px;max-width:780px}.sss details{border-bottom:1px solid var(--line)}
.sss summary{cursor:pointer;list-style:none;padding:18px 34px 18px 0;font-weight:500;position:relative}.sss summary::-webkit-details-marker{display:none}
.sss summary::after{content:"+";position:absolute;right:4px;top:50%;transform:translateY(-50%);font-size:1.5rem;font-weight:300;color:var(--accent)}.sss details[open] summary::after{content:"–"}
.sss p{margin:0 0 18px;color:var(--muted)}
.diger{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}.diger a{border:1px solid var(--line);background:#fff;border-radius:999px;padding:10px 18px;text-decoration:none;font-size:.92rem}.diger a:hover{border-color:var(--accent);color:var(--accent)}
footer{background:var(--deep);color:var(--deep-mut);padding-block:40px 110px;font-size:.88rem}footer .in{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;align-items:center}footer img{height:50px;width:auto}footer a{color:#fff;text-decoration:none}
.destek{position:fixed;right:16px;bottom:calc(18px + env(safe-area-inset-bottom,0px));z-index:24;display:flex;align-items:center;gap:8px;background:#25d366;color:#0b2b17;text-decoration:none;font-weight:500;font-size:.9rem;padding:12px;border-radius:999px;box-shadow:0 8px 22px -8px rgba(0,0,0,.45)}.destek svg{width:22px;height:22px}
"""

# "Yeni eklenenler" bölümü (/rehber ve /araclar en üstünde). İlk sıradaki sezona uygun içeriktir.
YENILER = [
 dict(slug="cekilis", ad="Yılbaşı çekilişi", tip="Kampanya", tarih="9 Aralık 2026", sezon="Yılbaşı",
      ozet="2027'de düğünü, nişanı ya da sözü olanlar katılabilir: 1 kişiye Premium dijital davetiye hediye, 4 kişiye %20 indirim. Son katılım 31 Aralık."),
 dict(slug="ingilizce-davetiye-sozleri", ad="İngilizce davetiye sözleri", tip="Rehber", tarih="27 Aralık 2026",
      ozet="Yurt dışından gelecek misafirleri olan çiftler için: Türkçe anlamlarıyla resmî, samimi ve kısa İngilizce davetiye metinleri ve RSVP notları."),
 dict(slug="kina-davetiyesi-ornekleri", ad="Kına davetiyesi örnekleri", tip="Rehber", tarih="25 Aralık 2026",
      ozet="2027 düğün sezonuna hazırlananlar için: evde, salonda, kadınlara özel ve ortak kınaya tam metin davetiye örnekleri ve canlı tasarımlar."),
 dict(slug="nisan-davetiyesi-ornekleri", ad="Nişan davetiyesi örnekleri", tip="Rehber", tarih="23 Aralık 2026",
      ozet="Yılbaşında nişanlanan çiftler için: evde, salonda ve yemekli nişanlara tam metin davetiye örnekleri ve canlı açabileceğiniz tasarımlar."),
]
YENI_CSS = """
.yeni{margin-top:26px}.yeni h2{font-size:1.5rem;margin:0 0 4px}
.yeni .kartlar{grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px;margin-top:14px}
.yeni .kart{padding:18px}.yeni .kart p{margin:0;font-size:.9rem;color:var(--muted)}
.yeni small{display:block;font-size:.7rem;letter-spacing:.14em;text-transform:uppercase;color:var(--gold);font-weight:500;margin-bottom:6px}
.yeni .kart.sezon{border-color:#dcd0e2;background:var(--soft)}
"""
def yeni_eklenenler():
    for y in YENILER:
        assert os.path.exists(os.path.join(KOK, y["slug"] + ".html")), y["slug"]
    k = "".join(f'<a class="kart{" sezon" if y.get("sezon") else ""}" href="/{y["slug"]}" style="text-decoration:none;display:block"><small>{e(y.get("sezon") or y["tip"])} · {e(y["tarih"])}</small><h3>{e(y["ad"])}</h3><p>{e(y["ozet"])}</p></a>' for y in YENILER)
    return f'<section class="yeni" aria-labelledby="yeni-b"><h2 id="yeni-b">Yeni eklenenler</h2><div class="kartlar">{k}</div></section>'

def hub_ld(slug, ad, aciklama, ogeler):
    """Rehber/araçlar ana sayfaları için CollectionPage + BreadcrumbList JSON-LD. ogeler: [(slug, ad), ...]"""
    url = f"{U}/{slug}"
    col = {"@context":"https://schema.org","@type":"CollectionPage","name":ad,"description":aciklama,"url":url,"inLanguage":"tr-TR",
           "publisher":{"@type":"Organization","name":"LaVie Davetiye","url":U+"/"},
           "mainEntity":{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"url":f"{U}/{x}"} for i,(x,n) in enumerate(ogeler)]}}
    bc = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Ana sayfa","item":U+"/"},{"@type":"ListItem","position":2,"name":ad,"item":url}]}
    return "\n".join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in (col,bc))

def sayfa(s):
    turq = s["tur"]
    olustur = (f"/ozel-gun-davetiyesi?tur={turq}&t={s['tasarim']}#olustur" if s.get("ozel") else f"/?tur={turq}&t={s['tasarim']}#olustur")
    demo = f"/d?c=ornek&tur={turq}&t={s['tasarim']}"
    url = f"{U}/{s['slug']}"
    faq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in s["sss"]]}
    bc = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Ana sayfa","item":U+"/"},{"@type":"ListItem","position":2,"name":s["baslik"],"item":url}]}
    srv = {"@context":"https://schema.org","@type":"Service","name":s["baslik"],"serviceType":s["baslik"],"provider":{"@type":"Organization","name":"LaVie Davetiye","url":U+"/"},"areaServed":{"@type":"Country","name":"Türkiye"},"offers":{"@type":"Offer","price":"500","priceCurrency":"TRY","url":url}}
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in (bc,srv,faq))
    ilk, son = s["baslik"].rsplit(" ",1)
    neden = "".join(f'<div class="kart"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a,b in s["neden"])
    oz = "".join(f"<li>{TIK}<span>{e(x)}</span></li>" for x in ORTAK_OZ)
    metin = "".join(f'<div class="metin"><p>“{e(m)}”</p><button type="button" data-m="{e(m)}">Kopyala</button></div>' for m in s["metinler"])
    tas = "".join(f'<a href="/d?c=ornek&amp;tur={turq}&amp;t={t}" target="_blank" rel="noopener"><b>{TASARIM_AD[t]}</b><span>Canlı önizle →</span></a>' for t in s["oneri"])
    sss = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q,a in s["sss"])
    diger = "".join(f'<a href="/{x["slug"]}">{x["baslik"]}</a>' for x in SAYFALAR if x is not s)
    rehber = ""
    if s.get("rehberler"):
        for x,_,_ in s["rehberler"]:
            assert os.path.exists(os.path.join(KOK, x + ".html")), x
        kart = "".join(f'<a class="kart" href="/{x}" style="text-decoration:none;display:block"><h3>{e(a)}</h3><p>{e(b)}</p></a>' for x,a,b in s["rehberler"])
        rehber = f'''<section class="blk gri"><div class="in">
  <div class="eyebrow">Ücretsiz kaynaklar</div>
  <h2>{e(s["rehber_baslik"])}</h2>
  <div class="kartlar">{kart}</div>
</div></section>
'''
    cta_b = s.get("cta_baslik", "Tüm özellikler tek pakette")
    cta_m = s.get("cta_metin", "Davetiye siteniz, katılım takibi ve size özel paneliniz. Abonelik yok, ödemeyi davetiyenizi beğendikten sonra yaparsınız.")
    cta_d = s.get("cta_dugme", "Hemen oluştur")
    return f"""<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-48.png" sizes="48x48" type="image/png"><link rel="apple-touch-icon" href="/favicon-180.png">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(s['title'])}</title>
<meta name="description" content="{e(s['desc'])}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#f6f3f1">
<meta property="og:type" content="website"><meta property="og:locale" content="tr_TR"><meta property="og:site_name" content="LaVie Davetiye">
<meta property="og:title" content="{e(s['baslik'])} · LaVie"><meta property="og:description" content="{e(s['desc'])}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{U}/og/{s['tasarim']}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Italiana&family=Pinyon+Script&family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Jost:wght@400;500&display=swap" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Italiana&family=Pinyon+Script&family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Jost:wght@400;500&display=swap"></noscript>
{ld}
<style>{CSS}</style>
</head>
<body>
<a class="ust-serit" href="https://instagram.com/la.viecreative" target="_blank" rel="noopener"><div class="in">{IG}<span>Instagram'da biz: <b>@la.viecreative</b></span></div></a>
<header class="nav"><div class="in"><a href="/" aria-label="LaVie Davetiye ana sayfa"><img src="/logo.svg" alt="La Vie Creative Studio" width="630" height="165"></a><a class="btn pri" href="{olustur}">Davetiyemi oluştur</a></div></header>
<main>
<div class="in yol"><a href="/">Ana sayfa</a> › {e(s['baslik'])}</div>
<section class="hero"><div class="in">
  <div>
    <div class="eyebrow">LaVie Davetiye</div>
    <h1>{e(ilk)} <em>{e(son)}</em></h1>
    <p class="lead">{e(s['lead'])}</p>
    <div class="cta"><a class="btn pri" href="{olustur}">{e(turq)} davetiyemi oluştur</a><a class="btn sec" href="{demo}" target="_blank" rel="noopener">Canlı örneği aç</a></div>
    <div class="pill"><b>500 TL</b> tek seferlik ödeme · önce görün, sonra ödeyin</div>
  </div>
  <figure class="tel"><div class="ek"><iframe src="{demo}" title="Örnek {e(s['kisa'])} davetiyesi" loading="lazy"></iframe></div><figcaption>Canlı örnek · zarfa dokunun</figcaption></figure>
</div></section>

<section class="blk" style="padding-top:0"><div class="in">
  <div class="eyebrow">Neden dijital</div>
  <h2>Neden dijital {e(s['kisa'])} davetiyesi?</h2>
  <div class="kartlar">{neden}</div>
  <ul class="oz">{oz}</ul>
</div></section>

<section class="blk gri"><div class="in">
  <div class="eyebrow">Metin örnekleri</div>
  <h2>{e(turq)} davetiyesi <em>metinleri</em></h2>
  <p class="lead">Beğendiğiniz metni kopyalayıp davetiyenizin "Davet notu" alanına yapıştırabilir ya da kendinize göre değiştirebilirsiniz.</p>
  <div class="metinler">{metin}</div>
</div></section>

<section class="blk"><div class="in">
  <div class="eyebrow">Tasarımlar</div>
  <h2>{e(turq)} için önerdiğimiz tasarımlar</h2>
  <p class="lead">{"Özel gün tasarımlarımız düğün tasarımlarından ayrıdır; başlık davet türünüze göre kendiliğinden değişir." if s.get("ozel") else "Tasarımların hepsi nişan, düğün, kına ve söz için uyar; başlık davet türünüze göre kendiliğinden değişir."}</p>
  <div class="tas">{tas}</div>
</div></section>

<section class="blk" style="padding-top:0"><div class="in">
  <div class="fiyat">
    <div><h2>{e(cta_b)}</h2><p>{e(cta_m)}</p></div>
    <div><div class="tl">500<small>TL</small></div><a class="btn pri" href="{olustur}">{e(cta_d)}</a></div>
  </div>
</div></section>
{rehber}
<section class="blk"{"" if rehber else ' style="padding-top:0"'}><div class="in">
  <div class="eyebrow">Sıkça sorulanlar</div>
  <h2>{e(turq)} davetiyesi hakkında</h2>
  <div class="sss">{sss}</div>
  <h2 style="font-size:1.6rem;margin-top:48px">Diğer davetiye türleri</h2>
  <div class="diger">{diger}<a href="/dijital-davetiye-ornekleri">Tüm tasarım örnekleri</a></div>
</div></section>
</main>
<footer><div class="in"><a href="/" aria-label="LaVie Davetiye"><img src="/logo-acik.svg" alt="La Vie Creative Studio" width="630" height="165"></a><span>© <span id="yil">2026</span> LaVie Davetiye · <a href="https://instagram.com/la.viecreative" target="_blank" rel="noopener">@la.viecreative</a></span></div></footer>
<a class="destek" id="destek" target="_blank" rel="noopener" aria-label="WhatsApp destek hattı">{WA}</a>
<script src="/ayarlar.js"></script>
<script>
document.getElementById("yil").textContent = new Date().getFullYear();
document.getElementById("destek").href = "https://wa.me/" + window.LAVIE_AYAR.WHATSAPP + "?text=" + encodeURIComponent("Merhaba LaVie, {s['kisa']} davetiyesi hakkında bilgi almak istiyorum.");
document.querySelectorAll("[data-m]").forEach(b => b.onclick = async () => {{
  try {{ await navigator.clipboard.writeText(b.dataset.m); b.textContent = "Kopyalandı"; }} catch (_) {{ b.textContent = "Kopyalanamadı"; }}
  setTimeout(() => b.textContent = "Kopyala", 1800);
}});
</script>
</body>
</html>
"""

def son_degisim(dosya):
    """Site haritası lastmod: dosyanın son git kaydı; kaydedilmemiş değişiklik varsa bugün."""
    import subprocess, datetime
    yol = os.path.join(KOK, dosya)
    try:
        degisik = subprocess.run(["git", "status", "--porcelain", "--", yol], capture_output=True, text=True, cwd=KOK).stdout.strip()
        if not degisik:
            t = subprocess.run(["git", "log", "-1", "--format=%cs", "--", yol], capture_output=True, text=True, cwd=KOK).stdout.strip()
            if t: return t
    except Exception:
        pass
    return datetime.date.today().isoformat()

def site_haritasi(ekler=()):
    sm = ['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
          f'  <url><loc>{U}/</loc><lastmod>{son_degisim("index.html")}</lastmod><changefreq>weekly</changefreq><priority>1.0</priority></url>']
    sm += [f'  <url><loc>{U}/{s["slug"]}</loc><lastmod>{son_degisim(s["slug"] + ".html")}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>' for s in SAYFALAR]
    sm += [f'  <url><loc>{U}/{x}</loc><lastmod>{son_degisim(x + ".html")}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>' for x in ekler]
    sm.append("</urlset>")
    open(os.path.join(KOK, "sitemap.xml"), "w").write("\n".join(sm) + "\n")

if __name__ == "__main__":
    for s in SAYFALAR:
        open(os.path.join(KOK, s["slug"] + ".html"), "w", encoding="utf8").write(sayfa(s))
    print("ok", [s["slug"] for s in SAYFALAR])
