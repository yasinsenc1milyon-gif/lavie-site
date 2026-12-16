// Telefona anlık bildirim (ntfy.sh, ücretsiz). Yasin ntfy uygulamasında gizli kanala abone olur;
// yeni sipariş ve kartla ödeme geldiğinde site bu kanala bildirim gönderir.
// Kanal adı tahmin edilemez, rastgele üretilir ve yalnızca veritabanında (ayarlar) durur; koda yazılmaz.
const SUNUCU = "https://ntfy.sh";

export async function bildirimKanali(db, olustur = false) {
  const r = await db.prepare("SELECT deger FROM ayarlar WHERE anahtar = 'ntfy_konu'").first();
  if (r && r.deger) return r.deger;
  if (!olustur) return null;
  const konu = "lavie-" + crypto.randomUUID().replace(/-/g, "").slice(0, 24);
  await db.prepare("INSERT INTO ayarlar (anahtar, deger) VALUES ('ntfy_konu', ?) ON CONFLICT(anahtar) DO NOTHING").bind(konu).run();
  return (await db.prepare("SELECT deger FROM ayarlar WHERE anahtar = 'ntfy_konu'").first()).deger;
}

// Hata verse de siparişi/ödemeyi asla durdurmaz
export async function bildir(env, db, { baslik, mesaj, etiket = "bell", oncelik = 4, link } = {}) {
  try {
    const konu = await bildirimKanali(db);
    if (!konu) return false;
    const r = await fetch(SUNUCU + "/", {
      method: "POST", headers: { "content-type": "application/json" },
      body: JSON.stringify({ topic: konu, title: String(baslik || "LaVie").slice(0, 120), message: String(mesaj || "").slice(0, 1000), tags: [etiket], priority: oncelik, ...(link ? { click: link } : {}) }),
      signal: AbortSignal.timeout(5000)
    });
    return r.ok;
  } catch (e) { console.error("bildirim", e && e.message); return false; }
}

const fiyat = c => (c && c.paket === "pro" ? (c.cizim ? "Premium + İllüstrasyon · 2.400 TL" : "Premium · 2.000 TL") : "Basic · 500 TL");
const cizimNot = c => c && c.cizim ? "\nİllüstrasyon çizimi: fotoğraf iste, 3–5 iş gününde teslim et." : "";
const adlar = c => [c.gelin, c.damat].filter(Boolean).join(" & ");
const yonetim = env => (env.SITE_ADRESI || "https://laviedavetiye.com") + "/yonetim";

export const siparisBildir = (env, db, c) => bildir(env, db, {
  baslik: "Yeni sipariş: " + adlar(c), etiket: "shopping_cart", oncelik: 3, link: yonetim(env),
  mesaj: `${c.tur || "Düğün"} · ${fiyat(c)}\nTarih: ${c.tarih || "-"}\nTelefon: ${c.telefon || "-"}\nKod: ${c.slug}\nÖdeme bekleniyor.`
});

export const odemeBildir = (env, db, c, tutar) => bildir(env, db, {
  baslik: "Ödeme alındı: " + adlar(c), etiket: "moneybag", oncelik: 5, link: yonetim(env),
  mesaj: `${c.tur || "Düğün"} · ${fiyat(c)}${tutar ? " (Shopier: " + tutar + " TL)" : ""}\nDavetiye otomatik yayına alındı.${cizimNot(c)}\nKod: ${c.slug}`
});
