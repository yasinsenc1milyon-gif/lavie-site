// Vitrinden gelen sipariş: çiftin davetiyesini "bekliyor" durumunda oluşturur
import { CIZIM_TASARIMLAR, PRO_TASARIMLAR, anahtarYap, ciftGetir, ciftKaydet, govde, isimTamam, json, slugYap, temizle, uc } from "../../lib/ortak.js";

import { odemeAcik, urunUrl } from "../../lib/odeme.js";
import { siparisBildir } from "../../lib/bildirim.js";

export const onRequestPost = uc(async ({ request, env, db, waitUntil }) => {
  const d = await govde(request);
  if (!d) return json({ ok: false, hata: "veri" }, 400);
  const a = temizle(d);
  const ref = /^[a-z0-9_-]{2,40}$/i.test(String(d.ref || "")) ? String(d.ref).toLowerCase() : "";
  if (!isimTamam(a) || !a.tarih) return json({ ok: false, hata: "eksik" }, 400);

  // Siparişte IBAN alınmaz; panelden eklenir
  a.iban = ""; a.ibanAd = ""; a.hediyeNotu = "";
  // Paket tasarımdan belirlenir: koleksiyon tasarımı seçildiyse Profesyonel (2.000 TL), değilse standart
  a.paket = PRO_TASARIMLAR.includes(a.tasarim) ? "pro" : "site";
  if (a.paket !== "pro") a.fotolar = [];
  // İllüstrasyon çizimi eklendiyse sipariş 2.400 TL'lik "Premium + İllüstrasyon" ürününden ödenir
  a.cizim = d.cizim === true && a.paket === "pro" && CIZIM_TASARIMLAR.includes(a.tasarim);
  const kok = slugYap(a.damat ? `${a.gelin}-${a.damat}` : a.gelin) || "davetiye";

  // Aynı tarayıcıdan tekrar "Devam et"e basıldıysa (ödeme ekranı kapatılıp bilgi düzeltildi) yeni sipariş açma:
  // ödenmemiş eski siparişi güncelle. Böylece ödeme ikinci bir koda düşüp müşteri ekranı beklemede kalmaz.
  const on = d.onceki && typeof d.onceki === "object" ? d.onceki : null;
  const eski = on && on.c && on.k ? await ciftGetir(db, on.c) : null;
  if (eski && eski.durum === "bekliyor" && eski.anahtar === String(on.k) && eski.slug !== "ornek") {
    const tasi = { anahtar: eski.anahtar, olusturma: eski.olusturma, durum: "bekliyor", ...(eski.kartZaman ? { kartZaman: eski.kartZaman } : {}), ...((ref || eski.ref) ? { ref: ref || eski.ref } : {}) };
    const ayniAd = eski.slug === kok || new RegExp("^" + kok.replace(/[^a-z0-9-]/g, "") + "-\\d+$").test(eski.slug);
    if (ayniAd) {
      const c = { ...a, slug: eski.slug, ...tasi };
      await ciftKaydet(db, c);
      return json({ ok: true, slug: c.slug, k: c.anahtar, kart: odemeAcik(env, c) ? urunUrl(env, c) : null, paket: c.paket });
    }
    // İsim değiştiyse yeni adla kaydet, eski ödenmemiş kaydı kaldır (anahtar ve zamanlar aynı kalır)
    for (let n = 1; n <= 200; n++) {
      const slug = n === 1 ? kok : `${kok}-${n}`;
      if (slug === "ornek" || slug === "elif-burak") continue;
      const c = { ...a, slug, ...tasi };
      const r = await db.prepare("INSERT OR IGNORE INTO ciftler (slug, durum, veri, olusturma) VALUES (?, ?, ?, ?)").bind(slug, c.durum, JSON.stringify(c), c.olusturma).run();
      if (r.meta && r.meta.changes === 1) {
        await db.prepare("DELETE FROM ciftler WHERE slug = ? AND durum = 'bekliyor'").bind(eski.slug).run();
        return json({ ok: true, slug, k: c.anahtar, kart: odemeAcik(env, c) ? urunUrl(env, c) : null, paket: c.paket });
      }
    }
    return json({ ok: false, hata: "dolu" }, 500);
  }

  for (let n = 1; n <= 200; n++) {
    const slug = n === 1 ? kok : `${kok}-${n}`;
    if (slug === "ornek" || slug === "elif-burak") continue;
    const c = { ...a, slug, anahtar: anahtarYap(), durum: "bekliyor", olusturma: new Date().toISOString(), ...(ref ? { ref } : {}) };
    const r = await db.prepare("INSERT OR IGNORE INTO ciftler (slug, durum, veri, olusturma) VALUES (?, ?, ?, ?)")
      .bind(slug, c.durum, JSON.stringify(c), c.olusturma).run();
    if (r.meta && r.meta.changes === 1) {
      // Yalnızca gerçekten yeni siparişte bildirim (aynı siparişin düzeltilmesinde değil)
      const b = siparisBildir(env, db, c); if (waitUntil) waitUntil(b); else await b;
      return json({ ok: true, slug, k: c.anahtar, kart: odemeAcik(env, c) ? urunUrl(env, c) : null, paket: c.paket });
    }
  }
  return json({ ok: false, hata: "dolu" }, 500);
});
