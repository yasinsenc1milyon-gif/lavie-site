// Shopier ile kartla ödeme: müşteri tek bir Shopier ürününden öder; site Shopier'deki
// siparişleri okuyup telefon numarasıyla eşleştirir ve davetiyeyi otomatik yayına alır.
import { shopier } from "./shopier.js";
import { odemeBildir } from "./bildirim.js";

// Her paket ayrı Shopier ürününden ödenir: Basic (SHOPIER_URUN_URL), Premium (SHOPIER_PRO_URL),
// Premium + İllüstrasyon çizimi (SHOPIER_CIZIM_URL, 2.400 TL)
const grupOf = c => !c || c.paket !== "pro" ? "site" : c.cizim ? "cizim" : "pro";
const GRUP_URL = { site: "SHOPIER_URUN_URL", pro: "SHOPIER_PRO_URL", cizim: "SHOPIER_CIZIM_URL" };
const GRUP_ORNEK = { site: { paket: "site" }, pro: { paket: "pro" }, cizim: { paket: "pro", cizim: true } };
export const urunUrl = (env, c) => String(env[GRUP_URL[grupOf(c)]] || "");
export const urunId = (env, c) => (urunUrl(env, c).match(/(\d{4,})\/?(?:[?#].*)?$/) || [])[1] || null;
export const odemeAcik = (env, c) => !!(env.SHOPIER_PAT && urunUrl(env, c));
const tel10 = s => String(s || "").replace(/\D/g, "").slice(-10);
const listele = v => Array.isArray(v) ? v : (v && (v.data || v.items || v.orders)) || [];

function siparisTelefonlari(o) {
  return [o.billingInfo, o.shippingInfo, o.customer, o.buyer].filter(Boolean)
    .map(x => tel10(x.phone || x.phoneNumber || x.gsm)).filter(t => t.length === 10);
}
function bizimUrun(o, id) {
  const kalemler = o.lineItems || [];
  if (!id) return true;
  return kalemler.some(k => String(k.productId) === String(id));
}
const odendi = o => !o.paymentStatus || o.paymentStatus === "paid";

// Son siparişleri getirir (Shopier tarih filtresi olmadan boş liste döndürür)
async function sonSiparisler(env, baslangic, c) {
  const id = urunId(env, c);
  const dateStart = new Date(baslangic).toISOString().replace(/\.\d+Z$/, "Z");
  let r = await shopier(env, "/orders", { query: { dateStart, limit: 50, ...(id ? { productId: id } : {}) } });
  if (r.status >= 400 && id) r = await shopier(env, "/orders", { query: { dateStart, limit: 50 } });
  if (r.status !== 200) throw new Error("shopier_" + r.status);
  return listele(r.veri).filter(o => odendi(o) && bizimUrun(o, id));
}

async function kullanilmis(db, ids) {
  if (!ids.length) return new Set();
  const r = await db.prepare(`SELECT siparis_id FROM odemeler WHERE siparis_id IN (${ids.map(() => "?").join(",")})`).bind(...ids).all();
  return new Set((r.results || []).map(x => x.siparis_id));
}

// Ödeme kaydı ve yayına alma tek işlemde: biri olmazsa ikisi de olmaz (ödeme "kullanılmış" sayılıp davetiye beklemede kalmaz)
async function etkinlestir(env, db, c, o) {
  const id = String(o.id), simdi = new Date().toISOString();
  const yeni = { ...c, durum: "aktif", odeme: { yontem: "shopier", siparis: id, tutar: (o.totals && o.totals.total) || null, zaman: simdi } };
  const [ekle] = await db.batch([
    db.prepare("INSERT OR IGNORE INTO odemeler (siparis_id, slug, tutar, zaman) VALUES (?, ?, ?, ?)").bind(id, c.slug, String((o.totals && o.totals.total) || ""), simdi),
    db.prepare("UPDATE ciftler SET durum = 'aktif', veri = ? WHERE slug = ? AND durum = 'bekliyor' AND (SELECT slug FROM odemeler WHERE siparis_id = ?) = ?")
      .bind(JSON.stringify(yeni), c.slug, id, c.slug)
  ]);
  const oldu = !!(ekle && ekle.meta && ekle.meta.changes === 1);
  if (oldu) await odemeBildir(env, db, yeni, (o.totals && o.totals.total) || null);
  return oldu;
}

const GUN = 864e5, PAY = 15 * 60e3;
const zaman = v => { const t = Date.parse(v || ""); return isNaN(t) ? 0 : t; };
const sipZaman = o => o.dateCreated ? zaman(o.dateCreated) : Date.now();
const kartZ = c => zaman(c.kartZaman);
// Bir sipariş, davetiye oluşturulmadan önce verilmiş olamaz
const uygun = (c, o) => sipZaman(o) >= zaman(c.olusturma) - PAY;

// Bekleyen siparişler ile Shopier ödemelerini tek seferde eşleştirir (bir paket türü için).
// Kural sırası: 1) not alanında birebir sipariş kodu  2) aynı telefon (aynı telefonla birden çok bekleyen
// varsa en son "Öde"ye basılan)  3) telefon farklı yazılmışsa: tek boş ödeme + "Öde"ye basmış tek bekleyen.
async function eslestir(env, db, grup) {
  const simdi = Date.now();
  const r = await db.prepare("SELECT veri, durum FROM ciftler WHERE durum = 'bekliyor' AND olusturma >= ?").bind(new Date(simdi - 7 * GUN).toISOString()).all();
  const tumu = (r.results || []).map(x => { try { return { ...JSON.parse(x.veri), durum: x.durum }; } catch { return null; } }).filter(c => c && c.slug);
  // Bekleyen tüm siparişlerin telefonları (Basic + Premium): tahmini eşleştirmede başkasının ödemesini almamak için
  const tumTel = new Set(tumu.map(c => tel10(c.telefon)).filter(t => t.length === 10));
  let bekleyen = tumu.filter(c => grupOf(c) === grup && odemeAcik(env, c));
  if (!bekleyen.length) return [];
  const enEski = Math.min(...bekleyen.map(c => zaman(c.olusturma) || simdi));
  const siparisler = (await sonSiparisler(env, Math.max(enEski - PAY, simdi - 7 * GUN), bekleyen[0]))
    .sort((a, b) => sipZaman(a) - sipZaman(b));
  const kul = await kullanilmis(db, siparisler.map(o => String(o.id)));
  const bos = siparisler.filter(o => !kul.has(String(o.id)));
  const acilan = [], kalan = [];
  for (const o of bos) {
    const adaylar = bekleyen.filter(c => uygun(c, o));
    const kelimeler = String(o.note || "").toLowerCase().match(/[a-z0-9-]+/g) || [];
    const rakam = String(o.note || "").replace(/\D/g, "");
    const tel = siparisTelefonlari(o);
    let hedef = adaylar.find(c => kelimeler.includes(String(c.slug).toLowerCase()));
    if (!hedef) {
      const ayniTel = adaylar.filter(c => { const t = tel10(c.telefon); return t.length === 10 && (tel.includes(t) || rakam.includes(t)); });
      hedef = ayniTel.sort((a, b) => (kartZ(b) || zaman(b.olusturma)) - (kartZ(a) || zaman(a.olusturma)))[0];
    }
    if (!hedef) { kalan.push(o); continue; }
    if (await etkinlestir(env, db, hedef, o)) acilan.push(hedef.slug);
    bekleyen = bekleyen.filter(c => c !== hedef);
  }
  // Telefon farklı yazılmışsa: son 3 günde tek boş ödeme ve "Öde"ye basmış tek bekleyen varsa eşleştir
  if (kalan.length === 1 && !siparisTelefonlari(kalan[0]).some(t => tumTel.has(t))) {
    const o = kalan[0];
    const kartli = bekleyen.filter(c => kartZ(c) >= simdi - 3 * GUN && uygun(c, o) && sipZaman(o) >= kartZ(c) - PAY);
    if (kartli.length === 1 && bekleyen.filter(c => kartZ(c) >= simdi - 3 * GUN).length === 1 && await etkinlestir(env, db, kartli[0], o)) acilan.push(kartli[0].slug);
  }
  return acilan;
}

// Tek bir davetiye için (müşteri ekranı, yönetim): eşleştirmeyi çalıştırır, davetiyenin güncel hâlini c'ye yazar
export async function odemeAra(env, db, c) {
  if (!c || c.durum === "aktif") return !!c && c.durum === "aktif";
  if (!odemeAcik(env, c)) return false;
  await eslestir(env, db, grupOf(c));
  const g = await db.prepare("SELECT veri, durum FROM ciftler WHERE slug = ?").bind(c.slug).first();
  if (g) Object.assign(c, JSON.parse(g.veri), { durum: g.durum });
  return c.durum === "aktif";
}

// Shopier bildirimi ve 10 dakikalık kontrol: tüm bekleyen siparişleri (Basic ve Premium) eşleştirir
export async function bekleyenleriKontrolEt(env, db) {
  let n = 0;
  for (const grup of ["site", "pro", "cizim"]) {
    if (!odemeAcik(env, GRUP_ORNEK[grup])) continue;
    try { n += (await eslestir(env, db, grup)).length; } catch (e) { console.error("eslestir", e.message); }
  }
  return n;
}

// Bildirim imzası: gövdenin HMAC-SHA256'sı (hex ya da base64)
export async function imzaDogru(govdeMetni, imza, token) {
  if (!imza || !token) return false;
  const k = await crypto.subtle.importKey("raw", new TextEncoder().encode(token), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sum = new Uint8Array(await crypto.subtle.sign("HMAC", k, new TextEncoder().encode(govdeMetni)));
  const hex = [...sum].map(b => b.toString(16).padStart(2, "0")).join("");
  const b64 = btoa(String.fromCharCode(...sum));
  const esit = (a, b) => { if (a.length !== b.length) return false; let x = 0; for (let i = 0; i < a.length; i++) x |= a.charCodeAt(i) ^ b.charCodeAt(i); return x === 0; };
  return esit(imza.trim().toLowerCase(), hex) || esit(imza.trim(), b64);
}

// Yönetimden tek seferlik: order.created bildirimini bu siteye bağlar, imza anahtarını saklar
export async function bildirimBagla(env, db, origin) {
  const url = origin + "/api/odeme/bildirim";
  const liste = await shopier(env, "/webhooks");
  // Shopier her olay için tek abonelik kabul eder: eski adresteki (workers.dev) ya da aynı adresteki aboneliği silip yeniden kur
  const bizim = w => { try { const u = new URL(w.url); return u.pathname === "/api/odeme/bildirim" && /laviedavetiye/.test(u.hostname); } catch { return false; } };
  for (const w of listele(liste.veri)) if (w.id && (w.url === url || bizim(w))) await shopier(env, "/webhooks/" + encodeURIComponent(w.id), { method: "DELETE" });
  const r = await shopier(env, "/webhooks", { method: "POST", body: { event: "order.created", url } });
  const token = r.veri && (r.veri.token || r.veri.secret);
  if (r.status >= 300 || !token) return { ok: false, durum: r.status, hata: (r.veri && (r.veri.message || r.veri.error)) || r.metin || "token_yok", mevcut: listele(liste.veri).map(w => (w.event || "?") + " → " + (w.url || "?")) };
  await db.prepare("INSERT INTO ayarlar (anahtar, deger) VALUES ('webhook_token', ?) ON CONFLICT(anahtar) DO UPDATE SET deger = excluded.deger").bind(token).run();
  return { ok: true, url };
}
