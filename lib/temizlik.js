// Gizlilik için otomatik süre yönetimi (her gün çalışır):
//  · Etkinlikten 30 gün sonra davetiye misafirlere kapanır (çiftin paneli açık kalır)
//  · Etkinlikten 45 gün sonra davetiye ve tüm misafir verileri kalıcı olarak silinir
//  · Ödenmemiş (bekleyen) siparişler etkinlik geçince ya da 60 gün sonra silinir
// Ödeme kayıtları (odemeler tablosu: sipariş no, tutar, tarih) muhasebe için saklanır; kişisel veri içermez.
import { ciftKaydet } from "./ortak.js";

export const KAPANIS_GUN = 30, SILME_GUN = 45, BEKLEYEN_GUN = 60;
const GUN = 864e5;

// Etkinlik gününün sonu (İstanbul saatiyle 23:59)
export function etkinlikBitis(c) {
  const t = Date.parse(String(c && c.tarih || "") + "T23:59:00+03:00");
  return isNaN(t) ? null : t;
}

async function sil(db, slug) {
  await db.batch([
    db.prepare("DELETE FROM ciftler WHERE slug = ?").bind(slug),
    db.prepare("DELETE FROM yanitlar WHERE slug = ?").bind(slug),
    db.prepare("DELETE FROM mesajlar WHERE slug = ?").bind(slug),
    db.prepare("DELETE FROM acilmalar WHERE slug = ?").bind(slug)
  ]);
}

export async function sureTemizligi(db, simdi = Date.now()) {
  // Yılbaşı çekilişi katılımcıları: mesaj izni olmayanlar 31 Mart 2027'den sonra, izin verenler etkinlik tarihlerinden 45 gün sonra silinir
  try {
    if (simdi > Date.parse("2027-03-31T23:59:59+03:00")) await db.prepare("DELETE FROM cekilis WHERE izin = 0").run();
    await db.prepare("DELETE FROM cekilis WHERE izin = 1 AND tarih < ?").bind(new Date(simdi - SILME_GUN * GUN).toISOString().slice(0, 10)).run();
  } catch (_) {}
  const { results } = await db.prepare("SELECT slug, durum, veri, olusturma FROM ciftler").all();
  let kapanan = 0, silinen = 0;
  for (const r of results || []) {
    if (r.slug === "ornek" || r.slug === "elif-burak") continue;
    let c; try { c = JSON.parse(r.veri); } catch { continue; }
    const t = etkinlikBitis(c);
    if (r.durum === "bekliyor") {
      if ((t && simdi > t + SILME_GUN * GUN) || simdi - Date.parse(r.olusturma) > BEKLEYEN_GUN * GUN) { await sil(db, r.slug); silinen++; }
      continue;
    }
    if (!t) continue;
    if (simdi > t + SILME_GUN * GUN) { await sil(db, r.slug); silinen++; }
    else if (r.durum === "aktif" && !c.elleAcik && simdi > t + KAPANIS_GUN * GUN) {
      c.durum = "kapali"; c.otomatikKapanis = new Date(simdi).toISOString(); await ciftKaydet(db, c); kapanan++;
    }
  }
  return { kapanan, silinen };
}
