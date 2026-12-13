# LaVie Davetiye — çalışma notları (yeni oturum için)

Kullanıcı: Yasin. Her zaman Türkçe yaz. Site: https://laviedavetiye.com (dijital davetiye; Basic Plan 500 TL, Premium Plan 2.000 TL).

## Teknik
- Cloudflare Worker + D1 (`worker.js`, `functions/api/*.js`, `lib/*.js`, statik dosyalar `public/`). `main`'e push = otomatik yayın.
- Yayın kontrolü: `gh api repos/yasinsenc1milyon-gif/lavie-site/commits/<sha>/check-runs --jq '.check_runs[]|select(.name|test("www"))|.status+" "+(.conclusion//"")'`
- Commit: `git -c user.name=Claude -c user.email=noreply@anthropic.com commit` (oturumun verdiği imza satırlarıyla).
- index veya üreteç değişince: `python3 araclar/ozel_gun.py; python3 araclar/rehber.py; python3 araclar/tur_sayfalari.py; git checkout -q -- araclar/__pycache__`
- Yerel test: `python3 notlar/medya/sunucu2.py public` (127.0.0.1:8790) + Playwright. Bu ortamdan laviedavetiye.com'a curl ile erişilemez; WebFetch kullan.
- Çeviri katmanı `public/davetiye.js` (en, de, ru, fr, es); Premium tasarımlar: bordo, galeri (Yağlı Boya), dantel.
- Ödeme: `lib/odeme.js` (Shopier eşleştirme; bildirim + 10 dk cron). Telefon bildirimi: `lib/bildirim.js` (ntfy.sh, kanal adı D1 `ayarlar.ntfy_konu`, Yönetim → Ayarlar).
- Yönetim: `/yonetim` (ADMIN_SIFRE). Sırları asla commit etme. @/www DNS kayıtlarına dokunma.

## Kurallar
- Sahte yorum/istatistik yok. Müşteri verisini paylaşma. Şifre/kart bilgisi girme.
- vidIQ kredisi ve paylaşımlar için kullanıcı onayı al.

## Devam eden işler (Aralık 2026)
- **Yılbaşı çekilişi**: `/cekilis` (form → `cekilis` tablosu, `functions/api/cekilis.js`). Son katılım 31.12.2026 23:59, sonuç 2 Ocak'ta Instagram'da paylaşılacak ("canlı" deme). 1. kişi Premium davetiye, 2-5. kişiler %20 indirim (elle uygulanır). Yönetimde liste, Excel, sil, "Kura çek" (5 asil + 2 yedek). Post/hikaye üreteçleri `notlar/medya/cekilis_post2.py`, `hikaye.py`.
- **Premium video serisi**: DURDURULDU (9 Ara). Yayınlanmamış 11 video TikTok ve YouTube'da taslak olarak bekliyor (id'ler `notlar/medya/taslaklar.txt`; yeniden başlatılırsa önce `vidiq_social_post_draft_get` ile güncel publicationId/revision al). Kadın sunuculu reklam videosu TikTok'ta yayınlandı, YouTube taslağı postId 9e00516c-517e-4e72-94d9-4fe3b17ad3bf.
- **Zamanlanmış görevler**: rehber yazısı 2 günde bir (09:47), akşam site kontrolü her gün (19:41). Öğlen güçlendirme ve ücretsiz araç görevleri kapalı.
- **Google Ads**: ertelendi (bütçe). Plan "LaVie Google Ads Kampanya Planı" belgesinde; dönüşüm kodu `public/ayarlar.js` GOOGLE_ADS (boşken pasif). Hesap 812-901-6831 yarım kaldı (ödeme ekranı).
- Geçici GitHub dalı `medya-gecici` (video yüklemek için) silinmedi; kullanıcı silebilir.
