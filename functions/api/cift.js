// Misafirin gördüğü davetiye bilgileri (yalnızca onaylı çiftler) ve hatıra defteri
import { ciftGetir, json, mesajlariGetir, ornekMi, uc } from "../../lib/ortak.js";

const BOT = /bot|crawl|spider|slurp|facebookexternalhit|whatsapp|preview|headless|lighthouse/i;

export const onRequestGet = uc(async ({ request, db, waitUntil }) => {
  const c = await ciftGetir(db, new URL(request.url).searchParams.get("c"));
  if (!c || c.durum !== "aktif") return json({ ok: false, hata: "bulunamadi" }, 404);
  // Çiftin panelinde görünen açılma sayısı (yalnızca sayı; misafir bilgisi tutulmaz)
  if (!ornekMi(c.slug) && !BOT.test(request.headers.get("user-agent") || "")) {
    const say = db.prepare("INSERT INTO acilmalar (slug, adet) VALUES (?, 1) ON CONFLICT(slug) DO UPDATE SET adet = adet + 1").bind(c.slug).run().catch(() => {});
    if (waitUntil) waitUntil(say); else await say;
  }
  const { anahtar, durum, telefon, paket, olusturma, ...acik } = c;
  const mesajlar = c.defter === "kapali" ? [] : (await mesajlariGetir(db, c.slug)).filter(m => m.onay);
  return json({ ok: true, cift: acik, mesajlar: mesajlar.slice(0, 100).map(({ isim, mesaj, zaman }) => ({ isim, mesaj, zaman })) });
});
