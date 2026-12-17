// Lavie API ortak yardımcıları (Cloudflare Pages Functions + D1)

export const TASARIMLAR = ["zeytin", "pamuk", "papatya", "gece", "seftali", "lavanta", "gul", "nane", "ege", "mono", "altin", "kina", "foto", "mektup", "kemer", "mocha", "ay", "fiyonk", "limon", "sade", "kadeh", "dans", "mavi", "sofra", "araba", "kurdele", "kalp", "nisan", "elele", "sehzade", "minik", "balon", "pasta", "bulut", "nur", "bordo", "galeri", "dantel", "avize", "kugu", "bahce", "yildiz", "ortanca", "kabin", "mavimuhur", "kinaperde", "kabuk", "gulmuhur"];
export const OZEL_TURLER = ["Sünnet", "Doğum Günü", "Baby Shower", "Mevlit"];
export const TURLER = ["Düğün", "Nişan", "Kına", "Söz", ...OZEL_TURLER];
// Özel günlerde (sünnet, doğum günü...) tek isim yeterli; ikinci alan isteğe bağlı alt satırdır
export const isimTamam = c => !!(c && c.gelin && (c.damat || OZEL_TURLER.includes(c.tur)));
export const DURUMLAR = ["bekliyor", "aktif", "kapali"];
// Standart: ilk iki parça; Premium: tüm parçalar (PRO_MUZIKLER yalnızca Premium davetiyelerde seçilebilir)
export const PRO_MUZIKLER = ["vals", "toren", "klasik", "romantik", "davet", "melodi", "aksam", "yildonumu", "yildizli", "kanon", "kanun", "kabuk", "gulmuhur"];
export const MUZIKLER = ["piyano", "kirlar", ...PRO_MUZIKLER, "yok"];
export const YAZILAR = ["", "el", "zarif", "klasik", "modern", "bodoni", "sade"];
// Profesyonel Tasarım (2.000 TL) koleksiyonu: yalnızca "pro" paketli davetiyeler kullanabilir
export const PRO_TASARIMLAR = ["bordo", "galeri", "dantel", "avize", "kugu", "bahce", "yildiz", "ortanca", "kabin", "mavimuhur", "kinaperde", "kabuk", "gulmuhur"];
// Premium + İllüstrasyon çizimi (2.400 TL): siparişte seçilebilen tasarımlar
export const CIZIM_TASARIMLAR = ["ortanca"];
export const proMu = c => !!c && (c.paket === "pro" || PRO_TASARIMLAR.includes(c.tasarim));
export const ALANLAR = ["tasarim", "tur", "gelin", "damat", "tarih", "saat", "mekan", "adres", "konum", "aile", "not", "program", "telefon", "paket", "muzik", "yazi", "katilimNotu", "foto", "defter", "ibanAd", "iban", "hediyeNotu", "fotolar", "fotoLink", "dil", "kiyafet", "renkler"];
export const CIFT_DUZENLER = ALANLAR.filter(k => k !== "telefon" && k !== "paket");

export const json = (o, status = 200) =>
  new Response(JSON.stringify(o), { status, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" } });

export async function govde(req) {
  try { const d = await req.json(); return d && typeof d === "object" ? d : null; } catch { return null; }
}

// Her uç noktayı sarar: veritabanını hazırlar, beklenmeyen hatada JSON döner
export function uc(fn) {
  return async (ctx) => {
    try {
      const db = await veritabani(ctx.env);
      // Cloudflare bağlam nesnesinin alanları yayılarak (...) kopyalanamıyor; tek tek aktarılır
      return await fn({ request: ctx.request, env: ctx.env, params: ctx.params, next: ctx.next, waitUntil: ctx.waitUntil, db });
    } catch (e) {
      console.error("lavie", e && (e.stack || e.message || e));
      return json({ ok: false, hata: e && e.message === "db_yok" ? "veritabani_bagli_degil" : "sunucu" }, 500);
    }
  };
}

// --- Veritabanı (D1) ---
const SEMA = [
  `CREATE TABLE IF NOT EXISTS ciftler (slug TEXT PRIMARY KEY, durum TEXT NOT NULL, veri TEXT NOT NULL, olusturma TEXT NOT NULL)`,
  `CREATE TABLE IF NOT EXISTS yanitlar (id INTEGER PRIMARY KEY AUTOINCREMENT, slug TEXT NOT NULL, isim TEXT NOT NULL, kisi INTEGER NOT NULL, durum TEXT NOT NULL, zaman TEXT NOT NULL)`,
  `CREATE INDEX IF NOT EXISTS yanitlar_slug ON yanitlar(slug)`,
  `CREATE TABLE IF NOT EXISTS mesajlar (id INTEGER PRIMARY KEY AUTOINCREMENT, slug TEXT NOT NULL, isim TEXT NOT NULL, mesaj TEXT NOT NULL, zaman TEXT NOT NULL)`,
  `CREATE INDEX IF NOT EXISTS mesajlar_slug ON mesajlar(slug)`,
  `CREATE TABLE IF NOT EXISTS yorumlar (slug TEXT PRIMARY KEY, ad TEXT NOT NULL, tur TEXT NOT NULL, puan INTEGER NOT NULL, yorum TEXT NOT NULL, onay INTEGER NOT NULL DEFAULT 0, zaman TEXT NOT NULL)`,
  `CREATE TABLE IF NOT EXISTS odemeler (siparis_id TEXT PRIMARY KEY, slug TEXT NOT NULL, tutar TEXT, zaman TEXT NOT NULL)`,
  `CREATE TABLE IF NOT EXISTS ayarlar (anahtar TEXT PRIMARY KEY, deger TEXT NOT NULL)`,
  `CREATE TABLE IF NOT EXISTS cekilis (telefon TEXT PRIMARY KEY, ad TEXT NOT NULL, instagram TEXT NOT NULL, tur TEXT NOT NULL, tarih TEXT NOT NULL, izin INTEGER NOT NULL, zaman TEXT NOT NULL)`,
  `CREATE TABLE IF NOT EXISTS acilmalar (slug TEXT PRIMARY KEY, adet INTEGER NOT NULL)`,
  `CREATE TABLE IF NOT EXISTS ziyaretler (gun TEXT NOT NULL, yol TEXT NOT NULL, kaynak TEXT NOT NULL, olay TEXT NOT NULL, yeni INTEGER NOT NULL, mobil INTEGER NOT NULL, adet INTEGER NOT NULL, PRIMARY KEY (gun, yol, kaynak, olay, yeni, mobil))`
];
let hazir = null;
export async function veritabani(env) {
  const db = env && env.DB;
  if (!db) throw new Error("db_yok");
  if (!hazir) hazir = db.batch(SEMA.map(s => db.prepare(s)))
    // Eski tablolara sonradan eklenen sütunlar (varsa hata verir, yok sayılır)
    .then(() => db.prepare("ALTER TABLE mesajlar ADD COLUMN onay INTEGER NOT NULL DEFAULT 1").run().catch(() => {}))
    .catch(e => { hazir = null; throw e; });
  await hazir;
  return db;
}

export function temizle(d) {
  const o = {};
  for (const k of ALANLAR) {
    if (k === "foto" || k === "defter" || k === "fotolar") continue;
    const sinir = k === "not" || k === "program" ? 600 : k === "katilimNotu" || k === "hediyeNotu" ? 240 : k === "ibanAd" ? 80 : 200;
    o[k] = String(d?.[k] ?? "").trim().slice(0, sinir);
  }
  if (!TASARIMLAR.includes(o.tasarim)) o.tasarim = "mektup";
  if (!TURLER.includes(o.tur)) o.tur = "Düğün";
  if (o.muzik === "kutu" || !MUZIKLER.includes(o.muzik)) o.muzik = "piyano";
  if (!YAZILAR.includes(o.yazi)) o.yazi = "";
  // IBAN (isteğe bağlı, panelden): yalnızca geçerli TR IBAN saklanır
  o.iban = o.iban.replace(/\s+/g, "").toUpperCase();
  if (!ibanGecerli(o.iban)) o.iban = "";
  // Misafirlerin fotoğraf yükleyeceği paylaşımlı albüm linki (Google Drive/Fotoğraflar vb.): yalnızca https
  if (!/^https:\/\/[^\s"'<>]+$/i.test(o.fotoLink)) o.fotoLink = "";
  // Hatıra defteri: onayli (çift onaylar), acik (hemen görünür), kapali (defter gizli)
  o.defter = ["onayli", "acik", "kapali"].includes(d?.defter) ? d.defter : "onayli";
  // Anı Karesi fotoğrafı: tarayıcıda küçültülmüş JPEG/WebP (en çok ~600 KB)
  const f = String(d?.foto ?? "");
  o.foto = /^data:image\/(jpeg|webp);base64,[A-Za-z0-9+/=]+$/.test(f) && f.length <= 800000 ? f : "";
  // Fotoğraflı tasarımların galerisi (Bordo Vintage): en çok 4 küçültülmüş fotoğraf
  // Altın Kabin gibi sıralı alanlı tasarımlarda (şerit, madalyon) boş alan "" olarak yerinde kalır; en çok 6 fotoğraf
  o.fotolar = (Array.isArray(d?.fotolar) ? d.fotolar : []).map(String)
    .map(x => /^data:image\/(jpeg|webp);base64,[A-Za-z0-9+/=]+$/.test(x) && x.length <= 300000 ? x : "").slice(0, 6);
  while (o.fotolar.length && !o.fotolar[o.fotolar.length - 1]) o.fotolar.pop();
  // Premium özellikleri: İngilizce dil, misafir fotoğraf albümü linki, geniş müzik arşivi
  o.dil = ["en", "de", "ru", "fr", "es"].includes(o.dil) ? o.dil : "tr";
  if (!proMu(o)) { o.dil = "tr"; o.fotoLink = ""; if (PRO_MUZIKLER.includes(o.muzik)) o.muzik = "piyano"; }
  return o;
}

export function ibanGecerli(i) {
  if (!/^TR\d{24}$/.test(i)) return false;
  const n = (i.slice(4) + i.slice(0, 4)).replace(/[A-Z]/g, c => String(c.charCodeAt(0) - 55));
  let k = 0; for (const ch of n) k = (k * 10 + Number(ch)) % 97;
  return k === 1;
}

// "Ayşe & Çağrı" -> "ayse-cagri"
export function slugYap(s) {
  const harf = { "Ç": "c", "ç": "c", "Ğ": "g", "ğ": "g", "I": "i", "ı": "i", "İ": "i", "Ö": "o", "ö": "o", "Ş": "s", "ş": "s", "Ü": "u", "ü": "u", "Â": "a", "â": "a", "Î": "i", "î": "i", "Û": "u", "û": "u" };
  return String(s || "").replace(/[ÇçĞğIıİÖöŞşÜüÂâÎîÛû]/g, c => harf[c]).toLowerCase()
    .replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 40);
}

export const anahtarYap = () => crypto.randomUUID().replace(/-/g, "").slice(0, 12);

// Vitrinde ve tanıtımda gösterilen örnek davetiye (veritabanında tutulmaz)
export const ORNEK = {
  slug: "ornek", anahtar: "ornek", durum: "aktif", tasarim: "kadeh", tur: "Nişan",
  gelin: "Elif", damat: "Burak", tarih: "2027-06-12", saat: "19:30",
  mekan: "Dragos Kır Bahçesi", adres: "Orhantepe Mah., Kartal / İstanbul", konum: "",
  aile: "Yılmaz ve Demir aileleri",
  not: "Hayatımızın en güzel gününde sizleri de aramızda görmekten mutluluk duyarız.",
  program: "19:30 Karşılama\n20:00 Nişan töreni\n20:30 Akşam yemeği\n22:00 Eğlence",
  telefon: "", paket: "site-gorsel", muzik: "piyano", yazi: "", katilimNotu: ""
};
export const ornekMi = slug => slug === "ornek";
export const slugOku = v => String(v || "").toLowerCase().trim().slice(0, 60);

export async function ciftGetir(db, slug) {
  slug = slugOku(slug);
  if (!slug) return null;
  if (slug === "ornek" || slug === "elif-burak") return { ...ORNEK };
  const r = await db.prepare("SELECT veri, durum FROM ciftler WHERE slug = ?").bind(slug).first();
  if (!r) return null;
  const c = JSON.parse(r.veri);
  c.durum = r.durum;
  if (!c.muzik || c.muzik === "kutu") c.muzik = "piyano";
  return c;
}

export async function ciftKaydet(db, c) {
  await db.prepare("INSERT INTO ciftler (slug, durum, veri, olusturma) VALUES (?, ?, ?, ?) ON CONFLICT(slug) DO UPDATE SET durum = excluded.durum, veri = excluded.veri")
    .bind(c.slug, c.durum, JSON.stringify(c), c.olusturma || new Date().toISOString()).run();
}

export async function yanitlariGetir(db, slug) {
  const { results } = await db.prepare("SELECT id, isim, kisi, durum, zaman FROM yanitlar WHERE slug = ? ORDER BY zaman DESC, id DESC").bind(slug).all();
  return results || [];
}
export async function mesajlariGetir(db, slug) {
  const { results } = await db.prepare("SELECT id, isim, mesaj, zaman, onay FROM mesajlar WHERE slug = ? ORDER BY zaman DESC, id DESC").bind(slug).all();
  return (results || []).map(m => ({ ...m, id: String(m.id), onay: m.onay !== 0 }));
}

export async function ciftVerisiniSil(db, slug) {
  await db.batch([
    db.prepare("DELETE FROM ciftler WHERE slug = ?").bind(slug),
    db.prepare("DELETE FROM yanitlar WHERE slug = ?").bind(slug),
    db.prepare("DELETE FROM mesajlar WHERE slug = ?").bind(slug),
    db.prepare("DELETE FROM yorumlar WHERE slug = ?").bind(slug)
  ]);
}

export function linkler(req, c) {
  const kok = new URL(req.url).origin;
  return { davetiye: `${kok}/d?c=${c.slug}`, panel: `${kok}/panel?c=${c.slug}&k=${c.anahtar}` };
}

export const yorumSatiri = y => y && ({ ...y, onay: !!y.onay });
