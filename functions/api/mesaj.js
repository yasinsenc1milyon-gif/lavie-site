// Hatıra defteri: misafir çifte mesaj bırakır
import { ciftGetir, govde, json, ornekMi, uc } from "../../lib/ortak.js";

export const onRequestPost = uc(async ({ request, db }) => {
  const d = await govde(request);
  if (!d) return json({ ok: false, hata: "veri" }, 400);
  const c = await ciftGetir(db, d.c);
  if (!c || c.durum !== "aktif") return json({ ok: false, hata: "bulunamadi" }, 404);
  if (c.defter === "kapali") return json({ ok: false, hata: "kapali" }, 403);
  const onay = c.defter === "acik" ? 1 : 0;
  const isim = String(d.isim || "").trim().slice(0, 60);
  const mesaj = String(d.mesaj || "").trim().slice(0, 400);
  if (!isim || !mesaj) return json({ ok: false, hata: "eksik" }, 400);
  const kayit = { isim, mesaj, zaman: new Date().toISOString(), beklemede: !onay && !ornekMi(c.slug) };
  // örnek davetiyede mesajlar saklanmaz
  if (!ornekMi(c.slug)) {
    await db.prepare("INSERT INTO mesajlar (slug, isim, mesaj, zaman, onay) VALUES (?, ?, ?, ?, ?)").bind(c.slug, isim, mesaj, kayit.zaman, onay).run();
  }
  return json({ ok: true, mesaj: kayit });
});
