// Shopier'den gelen "yeni sipariş" bildirimi: imzayı doğrular, bekleyen kart ödemelerini eşleştirir.
import { json, uc } from "../../lib/ortak.js";
import { bekleyenleriKontrolEt, imzaDogru } from "../../lib/odeme.js";

export const onRequestPost = uc(async ({ request, env, db, waitUntil }) => {
  const metin = await request.text();
  const t = await db.prepare("SELECT deger FROM ayarlar WHERE anahtar = 'webhook_token'").first();
  if (!t || !(await imzaDogru(metin, request.headers.get("shopier-signature"), t.deger))) return json({ ok: false, hata: "imza" }, 401);
  const olay = request.headers.get("shopier-event") || "";
  if (olay !== "order.created") return json({ ok: true, atlandi: olay });
  const n = await bekleyenleriKontrolEt(env, db);
  // Sipariş Shopier listesine birkaç saniye geç düşebilir: eşleşme yoksa 20 sn sonra bir kez daha dene
  // (kaçarsa 10 dakikalık otomatik kontrol yakalar)
  if (!n && waitUntil) waitUntil(new Promise(r => setTimeout(r, 20000)).then(() => bekleyenleriKontrolEt(env, db)).catch(e => console.error("bildirim tekrar", e && e.message)));
  return json({ ok: true, eslesen: n });
});
