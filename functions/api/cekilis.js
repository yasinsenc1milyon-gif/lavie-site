// Yılbaşı çekilişi katılım formu: 2027'de düğünü, nişanı ya da sözü olanlar katılır (telefon başına bir katılım)
import { govde, json, uc } from "../../lib/ortak.js";

export const CEKILIS_BITIS = Date.parse("2026-12-31T23:59:59+03:00");
const CEKILIS_TURLER = ["Düğün", "Nişan", "Söz"];

export const telefonYap = v => {
  let t = String(v || "").replace(/\D/g, "");
  if (t.startsWith("90")) t = t.slice(2);
  if (t.startsWith("0")) t = t.slice(1);
  return /^5\d{9}$/.test(t) ? t : "";
};

export const onRequestGet = () => json({ ok: true, acik: Date.now() <= CEKILIS_BITIS, bitis: new Date(CEKILIS_BITIS).toISOString() });

export const onRequestPost = uc(async ({ request, db }) => {
  if (Date.now() > CEKILIS_BITIS) return json({ ok: false, hata: "kapandi" }, 403);
  const d = await govde(request);
  if (!d) return json({ ok: false, hata: "veri" }, 400);
  const ad = String(d.ad || "").replace(/\s+/g, " ").trim().slice(0, 60);
  const telefon = telefonYap(d.telefon);
  const instagram = String(d.instagram || "").trim().replace(/^@+/, "").toLowerCase().slice(0, 30);
  const tur = CEKILIS_TURLER.includes(d.tur) ? d.tur : "";
  const tarih = /^2027-\d{2}-\d{2}$/.test(String(d.tarih || "")) && !isNaN(Date.parse(d.tarih)) ? d.tarih : "";
  const eksik = [ad.length < 3 && "ad", !telefon && "telefon", !/^[a-z0-9._]{1,30}$/.test(instagram) && "instagram", !tur && "tur", !tarih && "tarih", d.onay !== true && "onay"].filter(Boolean);
  if (eksik.length) return json({ ok: false, hata: "eksik", alanlar: eksik }, 400);
  const r = await db.prepare("INSERT OR IGNORE INTO cekilis (telefon, ad, instagram, tur, tarih, izin, zaman) VALUES (?, ?, ?, ?, ?, ?, ?)")
    .bind(telefon, ad, instagram, tur, tarih, d.izin === true ? 1 : 0, new Date().toISOString()).run();
  return json({ ok: true, zaten: !(r.meta && r.meta.changes) });
});
