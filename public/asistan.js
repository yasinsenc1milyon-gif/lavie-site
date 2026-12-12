/* LaVie Asistan: kalp balonundan açılan sohbet yardımcısı. Cevaplar sitedeki SSS bilgilerinden gelir;
   bilinmeyen soruları WhatsApp'a yönlendirir. */
(function () {
  if (window.__lavieAsistan) return; window.__lavieAsistan = 1;
  const A = window.LAVIE_AYAR || {};
  const WA_NO = A.WHATSAPP || "905051782155";
  const wa = m => "https://wa.me/" + WA_NO + "?text=" + encodeURIComponent(m || "Merhaba LaVie, dijital davetiye hakkında bilgi almak istiyorum.");
  const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const anaSayfa = location.pathname === "/" || /index\.html$/.test(location.pathname);
  const bag = h => anaSayfa ? h : "/" + h;

  // Cevaplar: k = anahtar kelimeler (sadeleştirilmiş), b = gösterilecek butonlar
  const SSS = [
    { id: "fiyat", s: "Fiyatlar ne kadar?", k: ["fiyat", "ucret", "kac para", "kac tl", "ne kadar tut", "para", "tl", "pahali"],
      c: "İki paketimiz var: <b>Basic Plan 500 TL</b>, <b>Premium Plan 2.000 TL</b>. Ödeme tek seferliktir, abonelik yoktur.",
      b: [["Premium tasarımlar", bag("#premium")], ["Basic tasarımlar", bag("#tasarimlar")]] },
    { id: "fark", s: "Basic ile Premium farkı ne?", k: ["fark", "basic", "premium", "paket", "hangisi", "karsilastir"],
      c: "İki planda da zarf açılışı, geri sayım, program ve konum, katılım formu, hatıra defteri ve size özel takip paneli var. Premium'da bunlara ek olarak <b>fotoğraflı tasarımlar ve galeri, tasarıma özel açılış, 10 müzik, yabancı dil desteği, misafir fotoğraf albümü</b> ve öncelikli WhatsApp desteği bulunur.",
      b: [["Premium'u incele", bag("#premium")]] },
    { id: "siparis", s: "Nasıl sipariş veririm?", k: ["siparis", "nasil al", "satin al", "nasil yap", "olustur", "baslamak", "nereden"],
      c: "Çok kolay: 1) Beğendiğiniz tasarımı seçin, 2) isimleri, tarihi ve telefonunuzu yazın, 3) canlı önizlemede kontrol edin, 4) ödemeyi yapın. Davetiyenizi beğenmeden ödeme yapmazsınız.",
      b: [["Davetiyemi oluştur", bag("#olustur")]] },
    { id: "odeme", s: "Ödemeyi nasıl yaparım?", k: ["odeme", "kart", "kredi", "havale", "eft", "iban", "shopier"],
      c: "Kartla (Shopier güvencesiyle) ödeyebilir ya da havale/EFT yapabilirsiniz. Kartla ödemede davetiyeniz otomatik açılır. Ödeme tek seferliktir." },
    { id: "onizle", s: "Ödemeden önce görebilir miyim?", k: ["onizle", "gorebilir", "once gor", "deneme", "ornek", "demo"],
      c: "Evet. Bilgilerinizi girdiğiniz anda davetiyeniz canlı önizlemede oluşur; telefonda nasıl görüneceğini görürsünüz. Beğenmeden ödeme yapmazsınız.",
      b: [["Hemen dene", bag("#olustur")]] },
    { id: "sure", s: "Ne kadar sürede hazır olur?", k: ["sure", "ne zaman hazir", "hazir olur", "kac gun", "kac saat", "teslim", "hemen"],
      c: "Ödemeniz onaylandığında davetiye linkiniz ve size özel panel linkiniz gelir; davetiyeniz çoğunlukla aynı gün yayında olur." },
    { id: "paylas", s: "Nasıl paylaşırım, kaç kişiye?", k: ["paylas", "gonder", "kac kisi", "misafir sayisi", "sinir", "link", "whatsapptan gonder", "sms"],
      c: "Davetiyeniz tek bir linktir. WhatsApp, SMS ya da sosyal medyadan dilediğiniz kadar kişiye gönderebilirsiniz; misafir sınırı yoktur. Misafirlerin uygulama indirmesi gerekmez." },
    { id: "katilim", s: "Katılımları nasıl takip ederim?", k: ["katilim", "lcv", "rsvp", "kim geliyor", "takip", "panel", "liste", "excel"],
      c: "Size özel panelinizde gelecek ve gelemeyecek kişileri, toplam kişi sayısını ve hatıra defteri mesajlarını görürsünüz. Listeyi Excel'e indirebilirsiniz." },
    { id: "degis", s: "Sonradan değişiklik yapabilir miyim?", k: ["degis", "duzenle", "guncelle", "yanlis", "hata", "saat degis", "mekan degis"],
      c: "Evet. Saat, mekân, program, davet notu, müzik ve fotoğraflarınızı panelinizden istediğiniz zaman değiştirebilirsiniz; link değişmez. Seçtiğiniz tasarım ise sabittir." },
    { id: "dil", s: "Yabancı dilde olur mu?", k: ["dil", "ingilizce", "almanca", "rusca", "fransizca", "ispanyolca", "yabanci", "english"],
      c: "Premium Plan'da davetiye dilini panelden seçersiniz: İngilizce, Almanca, Rusça, Fransızca ve İspanyolca. Açılış, başlıklar, tarih ve katılım formu o dilde görünür." },
    { id: "foto", s: "Misafir fotoğraflarını nasıl toplarım?", k: ["fotograf", "foto", "album", "drive", "resim"],
      c: "Premium Plan'da panelinize Google Drive klasörünüzün linkini eklersiniz; davetiyede \"Fotoğraf yükle\" düğmesi çıkar ve misafirler fotoğrafları doğrudan sizin klasörünüze yükler. Fotoğraflı tasarımlarda kendi fotoğraflarınızı da ekleyebilirsiniz." },
    { id: "turler", s: "Nişan, kına, söz için de var mı?", k: ["nisan", "kina", "soz", "nikah"],
      c: "Evet. Düğün, nişan, söz ve kına davetiyeleri hazırlıyoruz; her tasarımı bu dört davet türü için kullanabilirsiniz.",
      b: [["Tasarımlara bak", bag("#premium")]] },
    { id: "yayin", s: "Davetiye ne kadar yayında kalır?", k: ["yayinda kal", "ne kadar sure", "silin", "kapanir", "gizlilik", "kvkk"],
      c: "Davetiyeniz etkinlikten 30 gün sonrasına kadar yayında kalır. Gizliliğiniz için bilgileriniz etkinlikten 45 gün sonra kalıcı olarak silinir; listenizi öncesinde Excel'e indirebilirsiniz." },
    { id: "ozel", s: "Bana özel tasarım yapılır mı?", k: ["ozel tasarim", "kisiye ozel", "konsept", "kendi tasarim", "sifirdan", "logo"],
      c: "Evet. Düğününüzün konseptine göre sıfırdan tasarım hazırlıyoruz. Detayları konuşup size özel teklif verelim.",
      w: "Merhaba LaVie, düğünümün konseptine özel tasarım için teklif almak istiyorum." },
    { id: "panel", s: "Panel linkimi bulamıyorum", k: ["panel link", "linkimi", "kaybettim", "bulamiyorum", "giris", "sifre"],
      c: "Panel linkiniz siparişinizden sonra size iletildi. Bulamıyorsanız WhatsApp'tan yazın, hemen tekrar gönderelim.",
      w: "Merhaba LaVie, davetiye panelimin linkini tekrar alabilir miyim?" },
    { id: "planner", s: "Düğün planlamada yardımcı olur musunuz?", k: ["planner", "planla", "yapilacak", "butce", "hazirlik"],
      c: "Ücretsiz LaVie Planner ile geri sayım, aylara göre yapılacaklar, bütçe, misafir listesi ve tedarikçileri tek sayfada takip edebilirsiniz.",
      b: [["Planner'ı aç", "/planner"]] }
  ];
  SSS.push(
    { id: "selam", s: "Merhaba", k: ["merhaba", "selam", "slm", "selamlar", "iyi aksamlar", "iyi gunler", "gunaydin", "hey", "sa", "selamun aleykum", "hello", "hi"],
      c: ["Merhaba, hoş geldin! Ben Vie. Davetiyenle ilgili ne merak ediyorsan sorabilirsin; fiyatlardan tasarımlara kadar yardımcı olayım.",
          "Selam! Seni gördüğüme sevindim. Davetiye hazırlığında sana nasıl yardımcı olabilirim?"] },
    { id: "naber", s: "Naber?", k: ["naber", "nbr", "nasilsin", "nasil gidiyor", "ne haber", "napiyorsun", "ne yapiyorsun", "iyi misin", "keyifler"],
      c: ["İyiyim, teşekkür ederim! Bugün birkaç çiftin davetiyesine eşlik ettim, kalbim pır pır. Senin için ne yapabilirim? Düğün mü, nişan mı yaklaşıyor?",
          "Harikayım, sorduğun için çok tatlısın! Burada zarflar açılıyor, müzikler çalıyor. Senin davetiye hazırlığın nasıl gidiyor?",
          "Çok iyiyim! Balonum dolu, keyfim yerinde. Sen nasılsın? Davetiyenle ilgili yardımcı olabileceğim bir şey var mı?"] },
    { id: "iyiyim", s: "İyiyim", k: ["iyiyim", "ben de iyiyim", "fena degil", "idare eder", "super", "harika"],
      c: ["Buna çok sevindim! Davetiyen için bir şey sormak istersen buradayım.", "Ne güzel! Hazır keyfin yerindeyken davetiyene bir göz atalım mı? Aşağıdan bir konu seçebilirsin."] },
    { id: "kim", s: "Sen kimsin?", k: ["kimsin", "sen kim", "adin ne", "ismin ne", "vie kim", "nesin"],
      c: "Ben Vie, LaVie'nin kalp balonu asistanıyım. Davetiye hazırlarken aklına takılanlara yardımcı oluyorum; bilemediğim konularda seni tasarımcılarımıza yönlendiriyorum." },
    { id: "bot", s: "Bot musun?", k: ["bot musun", "robot", "yapay zeka", "insan misin", "gercek misin", "canli destek", "gercek kisi", "temsilci", "yetkili"],
      c: "Ben bir asistanım, insan değilim; ama tasarımcılarımız gerçek ve çok tatlılar! Onlarla doğrudan konuşmak istersen WhatsApp'tan hemen yazabilirsin.",
      w: "Merhaba LaVie, bir tasarımcıyla görüşmek istiyorum." },
    { id: "tesekkur", s: "Teşekkürler", k: ["tesekkur", "tesekkurler", "sagol", "sag ol", "sagolun", "eyvallah", "cok iyi", "tsk", "tsm"],
      c: ["Rica ederim, ne demek! Aklına başka bir şey takılırsa buradayım. Şimdiden mutluluklar!", "Asıl ben teşekkür ederim! Davetiyenin çok güzel olacağına eminim."] },
    { id: "evlen", s: "Evleniyoruz!", k: ["evleniyoruz", "evleniyorum", "nisanlandik", "nisanlaniyoruz", "nisanlaniyorum", "soz kesildi", "evet dedim", "teklif ettim", "teklif etti"],
      c: "Ayy, çok mutlu oldum! Tebrikler, ömür boyu mutluluklar dilerim. Bu güzel haberi en zarif şekilde duyurmak için buradayım; istersen tasarımlara birlikte bakalım.",
      b: [["Tasarımlara bak", bag("#premium")]] },
    { id: "sevgi", s: "Seni seviyorum", k: ["seni seviyorum", "seviyorum", "cok tatlisin", "tatlisin", "cok sevimli", "sevimlisin", "canimsin"],
      c: ["Ayy, kalbim daha da kırmızı oldu! Ben de seni! Davetiyenle ilgili yardımcı olabileceğim bir şey varsa söyle.", "Çok naziksin, balonum havalandı! Sana nasıl yardımcı olabilirim?"] },
    { id: "gule", s: "Görüşürüz", k: ["gorusuruz", "hosca kal", "bay bay", "bye", "iyi geceler", "kendine iyi bak", "sonra yazarim"],
      c: "Görüşmek üzere! Ne zaman istersen buradayım. Şimdiden mutluluklar." },
    { id: "gul", s: "Haha", k: ["haha", "hahaha", "sdfsdf", "lol", "komik"],
      c: "Hihi, ben de güldüm! Davetiyenle ilgili sormak istediğin bir şey olursa buradayım." },
    { id: "tamam", s: "Tamam", k: ["tamam", "tamamdir", "ok", "okey", "anladim", "peki", "olur"],
      c: "Harika! Başka bir sorun olursa çekinme, buradayım." }
  );
  const ONERI = ["fiyat", "fark", "siparis", "onizle", "sure", "ozel"];
  const sade = s => String(s || "").toLocaleLowerCase("tr").replace(/[çğıöşüâîû]/g, c => ({ ç: "c", ğ: "g", ı: "i", ö: "o", ş: "s", ü: "u", â: "a", î: "i", û: "u" }[c])).replace(/[^a-z0-9 ]+/g, " ").replace(/\s+/g, " ").trim();
  const bul = soru => {
    const q = " " + sade(soru) + " ";
    let en = null, puan = 0;
    for (const x of SSS) {
      let p = 0;
      for (const k of x.k) if (q.includes(k.length <= 3 ? " " + k + " " : k)) p += k.length > 6 ? 2 : 1;
      if (p > puan) { puan = p; en = x; }
    }
    return puan ? en : null;
  };

  // Görünüm
  const css = `
.lv-balon{position:fixed;right:6px;bottom:0;z-index:26;width:72px;height:104px;border:0;background:none;padding:0;cursor:pointer;-webkit-tap-highlight-color:transparent;transition:bottom .3s ease}
.lv-balon img{width:72px;height:auto;display:block;transform-origin:50% 100%;animation:lvSal 4.5s ease-in-out infinite;filter:drop-shadow(0 8px 10px rgba(42,8,14,.16))}
.lv-baloncuk{position:fixed;right:80px;bottom:62px;z-index:27;width:min(230px,calc(100vw - 110px));background:#fff;border:1px solid #eadbd5;border-radius:16px 16px 4px 16px;box-shadow:0 18px 36px -18px rgba(42,8,14,.45);padding:12px 30px 12px 14px;font:400 13px/1.45 "Jost",system-ui,sans-serif;color:#3a2a2e;cursor:pointer;opacity:0;transform:translateY(8px) scale(.97);transform-origin:100% 100%;visibility:hidden;transition:opacity .3s,transform .3s,visibility .3s,bottom .3s}
.lv-baloncuk.gor{opacity:1;transform:none;visibility:visible}
.lv-baloncuk b{color:#5a1a26;font-weight:600}
.lv-baloncuk button{position:absolute;top:6px;right:6px;width:22px;height:22px;border:0;border-radius:50%;background:#f6eeea;color:#7a6d6f;font-size:14px;line-height:1;cursor:pointer;display:grid;place-items:center}
body.bar-acik .lv-baloncuk{bottom:calc(128px + env(safe-area-inset-bottom,0px))}
@media (max-width:520px){body.bar-acik .lv-baloncuk{bottom:calc(166px + env(safe-area-inset-bottom,0px))}}
body.cta-acik:not(.bar-acik) .lv-baloncuk{bottom:98px}
body.lv-acik .lv-baloncuk{display:none}
.lv-balon:focus-visible{outline:2px solid #c6a15b;outline-offset:2px;border-radius:12px}
body.bar-acik .lv-balon{bottom:calc(70px + env(safe-area-inset-bottom,0px))}
@media (max-width:520px){body.bar-acik .lv-balon{bottom:calc(108px + env(safe-area-inset-bottom,0px))}}
body.lv-acik .lv-balon{opacity:0;pointer-events:none}
@keyframes lvSal{0%,100%{transform:rotate(-4deg) translateY(0)}50%{transform:rotate(4deg) translateY(-5px)}}
.lv-pano{position:fixed;right:16px;bottom:16px;z-index:60;width:min(390px,calc(100vw - 24px));height:min(620px,calc(100dvh - 32px));display:flex;flex-direction:column;background:#faf6f1;border:1px solid #ece2da;border-radius:24px;box-shadow:0 30px 70px -30px rgba(42,8,14,.6);overflow:hidden;font-family:"Jost",system-ui,sans-serif;color:#231d20;transform:translateY(16px) scale(.98);opacity:0;visibility:hidden;transition:transform .25s,opacity .25s,visibility .25s}
.lv-pano.acik{transform:none;opacity:1;visibility:visible}
@media (max-width:520px){.lv-pano{right:0;left:0;bottom:0;width:100%;height:min(86dvh,680px);border-radius:24px 24px 0 0}}
.lv-ust{display:flex;align-items:center;gap:12px;padding:14px 14px 12px 16px;background:#fff;border-bottom:1px solid #ece2da}
.lv-ust img{width:34px;height:auto}
.lv-ust div{flex:1;min-width:0}
.lv-ust b{display:block;font-family:"Playfair Display",Georgia,serif;font-style:italic;font-weight:400;font-size:1.25rem;line-height:1.1;color:#231d20}
.lv-ust small{font-size:.76rem;color:#7a6d6f}
.lv-ust small i{display:inline-block;width:7px;height:7px;border-radius:50%;background:#3fa66a;margin-right:5px;vertical-align:1px}
.lv-ust button{width:40px;height:40px;border-radius:50%;border:1px solid #ece2da;background:#fff;color:#5a1a26;font-size:1.4rem;line-height:1;cursor:pointer}
.lv-akis{flex:1;overflow-y:auto;padding:16px 14px 8px;display:flex;flex-direction:column;gap:10px;overscroll-behavior:contain}
.lv-m{max-width:86%;padding:11px 14px;border-radius:18px;font-size:.93rem;line-height:1.5}
.lv-m.lv-biz{background:#fff;border:1px solid #ece2da;border-bottom-left-radius:6px;align-self:flex-start}
.lv-m.lv-sen{background:#5a1a26;color:#fff;border-bottom-right-radius:6px;align-self:flex-end}
.lv-m b{font-weight:600}
.lv-m .lv-bt{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}
.lv-m .lv-bt a{font-size:.78rem;font-weight:500;text-decoration:none;color:#5a1a26;border:1px solid #e3d3cc;border-radius:999px;padding:6px 12px;background:#faf6f1}
.lv-m .lv-bt a.wa{background:#1f8f4e;border-color:#1f8f4e;color:#fff}
.lv-yaz{display:inline-flex;gap:4px;padding:14px 16px}
.lv-yaz i{width:6px;height:6px;border-radius:50%;background:#b8a9a5;animation:lvNok 1s infinite}
.lv-yaz i:nth-child(2){animation-delay:.15s}.lv-yaz i:nth-child(3){animation-delay:.3s}
@keyframes lvNok{0%,60%,100%{opacity:.3;transform:none}30%{opacity:1;transform:translateY(-3px)}}
.lv-cip{display:flex;flex-wrap:nowrap;gap:6px;padding:6px 14px 10px;overflow-x:auto;scrollbar-width:none;flex:none}.lv-cip::-webkit-scrollbar{display:none}
.lv-cip button{flex:none;white-space:nowrap}
.lv-cip button{font:inherit;font-size:.8rem;color:#231d20;background:#fff;border:1px solid #e3d3cc;border-radius:999px;padding:8px 12px;cursor:pointer;min-height:36px}
.lv-cip button:hover{border-color:#5a1a26;color:#5a1a26}
.lv-alt{border-top:1px solid #ece2da;background:#fff;padding:10px 12px calc(10px + env(safe-area-inset-bottom,0px))}
.lv-form{display:flex;gap:8px}
.lv-form input{flex:1;min-width:0;font:inherit;font-size:16px;border:1px solid #ece2da;border-radius:999px;padding:11px 16px;background:#faf6f1;color:#231d20}
.lv-form input:focus{outline:none;border-color:#5a1a26}
.lv-form button{width:46px;height:46px;flex:none;border:0;border-radius:50%;background:#5a1a26;color:#fff;cursor:pointer;display:grid;place-items:center}
.lv-form button svg{width:18px;height:18px}
.lv-waalt{display:flex;align-items:center;justify-content:center;gap:8px;margin-top:9px;font-size:.8rem;color:#1f8f4e;text-decoration:none;font-weight:500}
.lv-waalt svg{width:16px;height:16px}
.lv-not{text-align:center;font-size:.7rem;color:#9a8d8a;margin-top:6px}
@media (prefers-reduced-motion:reduce){.lv-balon img,.lv-yaz i{animation:none}.lv-pano{transition:none}}
`;
  const st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);
  const WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 00-8.6 15.1L2 22l5-1.3A10 10 0 1012 2zm0 18.2a8.2 8.2 0 01-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1112 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 01-3.3-2.9c-.3-.4.3-.4.7-1.3a.5.5 0 000-.5l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 00-.7.3 3 3 0 00-.9 2.2 5.2 5.2 0 001.1 2.8 11.9 11.9 0 004.6 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 001.8-1.3 2.3 2.3 0 00.2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>';

  const balon = document.createElement("button");
  balon.type = "button"; balon.className = "lv-balon"; balon.setAttribute("aria-label", "Vie ile konuşun, sorularınızı yanıtlasın");
  balon.innerHTML = '<img src="/balon.svg" alt="" width="72" height="102">';
  const pano = document.createElement("div");
  pano.className = "lv-pano"; pano.setAttribute("role", "dialog"); pano.setAttribute("aria-label", "Vie, LaVie asistanı"); pano.setAttribute("aria-hidden", "true");
  pano.innerHTML = `
    <div class="lv-ust"><img src="/balon.svg" alt=""><div><b>Vie</b><small><i></i>LaVie asistanı · Çevrimiçi</small></div><button type="button" class="lv-kapat" aria-label="Kapat">&times;</button></div>
    <div class="lv-akis" aria-live="polite"></div>
    <div class="lv-cip"></div>
    <div class="lv-alt">
      <form class="lv-form" autocomplete="off"><input maxlength="200" placeholder="Bir şey sorun…" aria-label="Sorunuz"><button type="submit" aria-label="Gönder"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></button></form>
      <a class="lv-waalt" href="${wa()}" target="_blank" rel="noopener">${WA_SVG}Bir tasarımcıyla WhatsApp'tan konuşun</a>
      <div class="lv-not">Kart ya da kimlik bilgilerinizi buraya yazmayın</div>
    </div>`;
  const baloncuk = document.createElement("div");
  baloncuk.className = "lv-baloncuk"; baloncuk.setAttribute("role", "button"); baloncuk.tabIndex = 0;
  baloncuk.innerHTML = 'Merhaba, ben <b>Vie</b>! Davetiyeni hazırlarken takıldığın bir yer olursa yardımcı olurum.<button type="button" aria-label="Kapat">&times;</button>';
  document.body.appendChild(balon); document.body.appendChild(baloncuk); document.body.appendChild(pano);
  const akis = pano.querySelector(".lv-akis"), cip = pano.querySelector(".lv-cip"), inp = pano.querySelector("input");

  const butonlar = (b, w) => {
    const l = (b || []).map(([t, h]) => `<a href="${esc(h)}">${esc(t)}</a>`);
    if (w) l.push(`<a class="wa" href="${wa(w)}" target="_blank" rel="noopener">WhatsApp'tan yaz</a>`);
    return l.length ? `<div class="lv-bt">${l.join("")}</div>` : "";
  };
  const ekle = (html, kim) => { const d = document.createElement("div"); d.className = "lv-m " + kim; d.innerHTML = html; akis.appendChild(d); akis.scrollTop = akis.scrollHeight; return d; };
  const cipCiz = (haric) => { cip.innerHTML = ONERI.concat(["turler", "katilim", "degis"]).filter(id => id !== haric).slice(0, 4).map(id => { const x = SSS.find(y => y.id === id); return `<button type="button" data-id="${id}">${esc(x.s)}</button>`; }).join(""); };
  let mesgul = false;
  // Cevap uzunsa başından göster, kısaysa en alta kaydır
  const goster = d => requestAnimationFrame(() => { const ust = d.offsetTop - akis.offsetTop - 10; akis.scrollTop = d.offsetHeight > akis.clientHeight - 20 ? ust : akis.scrollHeight; });
  const yazarakEkle = (html, son) => {
    const d = ekle("", "lv-biz"), tmp = document.createElement("div"); tmp.innerHTML = html;
    const metin = tmp.textContent; let i = 0;
    const adim = () => {
      i = Math.min(metin.length, i + 2 + Math.floor(Math.random() * 3));
      d.textContent = metin.slice(0, i); akis.scrollTop = d.offsetHeight > akis.clientHeight - 20 ? d.offsetTop - akis.offsetTop - 10 : akis.scrollHeight;
      if (i < metin.length) setTimeout(adim, 14 + Math.random() * 18);
      else { d.innerHTML = html; son && son(); goster(d); }
    };
    if (matchMedia("(prefers-reduced-motion:reduce)").matches) { d.innerHTML = html; son && son(); goster(d); } else adim();
  };
  const cevapla = (soru, x) => {
    if (mesgul) return; mesgul = true;
    ekle(esc(soru), "lv-sen"); cip.innerHTML = "";
    const yaz = ekle('<span class="lv-yaz"><i></i><i></i><i></i></span>', "lv-biz"); yaz.style.padding = "0";
    const sec = c => Array.isArray(c) ? c[Math.floor(Math.random() * c.length)] : c;
    const kisa = sade(soru).split(" ").filter(Boolean).length <= 2;
    const html = x ? sec(x.c) + butonlar(x.b, x.w)
      : kisa ? "Hmm, bunu tam anlayamadım ama yardım etmeyi çok isterim! Fiyatlar, tasarımlar ya da sipariş hakkında sorabilir ya da aşağıdan bir konu seçebilirsin."
      : "Bu konuda sana en doğru bilgiyi tasarımcılarımız verebilir. Sorunu WhatsApp mesajına ekledim; tek dokunuşla gönder, hemen dönsünler." + butonlar([], "Merhaba LaVie, bir sorum var: " + soru);
    setTimeout(() => { yaz.remove(); yazarakEkle(html, () => { mesgul = false; cipCiz(x && x.id); }); }, 700 + Math.random() * 600);
  };
  let basladi = false;
  const ac = () => {
    pano.classList.add("acik"); pano.setAttribute("aria-hidden", "false"); document.body.classList.add("lv-acik"); balon.classList.remove("ipucu");
    if (!basladi) { basladi = true; mesgul = true; setTimeout(() => yazarakEkle("Merhaba, ben Vie. Davetiyenizle ilgili aklınıza takılan her şeyi sorabilirsiniz: fiyatlar, tasarımlar, sipariş ya da paylaşım.", () => { mesgul = false; cipCiz(); }), 300); }
    setTimeout(() => { if (matchMedia("(min-width:521px)").matches) inp.focus(); }, 250);
  };
  const kapat = () => { pano.classList.remove("acik"); pano.setAttribute("aria-hidden", "true"); document.body.classList.remove("lv-acik"); balon.focus({ preventScroll: true }); };
  balon.addEventListener("click", ac);
  pano.querySelector(".lv-kapat").addEventListener("click", kapat);
  addEventListener("keydown", e => { if (e.key === "Escape" && pano.classList.contains("acik")) kapat(); });
  cip.addEventListener("click", e => { const b = e.target.closest("button[data-id]"); if (!b) return; const x = SSS.find(y => y.id === b.dataset.id); cevapla(x.s, x); });
  pano.querySelector(".lv-form").addEventListener("submit", e => { e.preventDefault(); const q = inp.value.trim(); if (!q || mesgul) return; inp.value = ""; cevapla(q, bul(q)); });
  akis.addEventListener("click", e => { const a = e.target.closest("a[href^='#']"); if (a) kapat(); });

  // Karşılama baloncuğu: kapatılana ya da sohbet açılana kadar balonun yanında durur (oturum başına bir kez)
  const baloncukKapat = () => { baloncuk.classList.remove("gor"); try { sessionStorage.setItem("lv_baloncuk", "1"); } catch (_) {} };
  baloncuk.addEventListener("click", e => { if (e.target.closest("button")) { e.stopPropagation(); baloncukKapat(); return; } baloncukKapat(); ac(); });
  baloncuk.addEventListener("keydown", e => { if (e.key === "Enter") { baloncukKapat(); ac(); } });
  balon.addEventListener("click", baloncukKapat);
  let goruldu = false; try { goruldu = !!sessionStorage.getItem("lv_baloncuk"); } catch (_) {}
  if (!goruldu) setTimeout(() => { if (!pano.classList.contains("acik")) baloncuk.classList.add("gor"); }, 3000);
})();
