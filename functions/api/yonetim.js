// Yönetim sayfası: siparişleri listele, onayla, düzenle, sil; çift yorumlarını onayla
import { shopierTest } from "../../lib/shopier.js";
import { trafikOzeti } from "./ziyaret.js";
import { indexNowGonder } from "../../lib/indexnow.js";
import { bildirimBagla, odemeAra, odemeAcik, urunId } from "../../lib/odeme.js";
import { bildir, bildirimKanali } from "../../lib/bildirim.js";
import { ALANLAR, DURUMLAR, ciftGetir, ciftKaydet, ciftVerisiniSil, govde, json, linkler, temizle, uc, yorumSatiri } from "../../lib/ortak.js";

export const onRequest = uc(async ({ request, env, db }) => {
  const sifre = env.ADMIN_SIFRE;
  if (!sifre) return json({ ok: false, hata: "sifre_ayarlanmamis" }, 503);
  if (request.headers.get("x-sifre") !== sifre) return json({ ok: false, hata: "sifre" }, 401);

  if (request.method === "GET") {
    const [cr, sr, yr] = await db.batch([
      db.prepare("SELECT veri, durum FROM ciftler ORDER BY olusturma DESC"),
      db.prepare("SELECT slug, COUNT(*) AS n FROM yanitlar GROUP BY slug"),
      db.prepare("SELECT * FROM yorumlar ORDER BY zaman DESC")
    ]);
    const sayac = Object.fromEntries((sr.results || []).map(r => [r.slug, r.n]));
    const ciftler = (cr.results || []).map(r => {
      const c = { ...JSON.parse(r.veri), durum: r.durum };
      return { ...c, foto: c.foto ? "var" : "", fotolar: (c.fotolar || []).length, linkler: linkler(request, c), yanitSayisi: sayac[c.slug] || 0 };
    });
    return json({ ok: true, ciftler, yorumlar: (yr.results || []).map(yorumSatiri) });
  }

  if (request.method !== "POST") return json({ ok: false, hata: "yontem" }, 405);
  const d = await govde(request);
  if (d && d.islem === "shopier-test") {
    const t = await db.prepare("SELECT 1 AS v FROM ayarlar WHERE anahtar = 'webhook_token'").first();
    return json({ ok: true, sonuc: { ...(await shopierTest(env)), urun: env.SHOPIER_URUN_URL || null, urunId: urunId(env), kartAcik: odemeAcik(env), bildirimBagli: !!t } });
  }
  // Telefon bildirimi (ntfy): kanal adını göster (yoksa oluştur) ve deneme bildirimi gönder
  if (d && d.islem === "bildirim-kanal") return json({ ok: true, sonuc: { konu: await bildirimKanali(db, true) } });
  if (d && d.islem === "bildirim-dene") {
    await bildirimKanali(db, true);
    const ok = await bildir(env, db, { baslik: "LaVie bildirimleri açık", mesaj: "Yeni sipariş ve ödeme geldiğinde buraya bildirim düşecek.", etiket: "tada", oncelik: 4 });
    return json({ ok: true, sonuc: { gonderildi: ok } });
  }
  if (d && d.islem === "cekilis") {
    const { results } = await db.prepare("SELECT * FROM cekilis ORDER BY zaman DESC").all();
    return json({ ok: true, sonuc: results || [] });
  }
  if (d && d.islem === "cekilis-sil") {
    await db.prepare("DELETE FROM cekilis WHERE telefon = ?").bind(String(d.telefon || "")).run();
    return json({ ok: true });
  }
  if (d && d.islem === "cekilis-kura") {
    // Kura: tüm katılımcılar arasından şifreleme düzeyinde rastgele, tekrarsız 5 kişi (1. Premium, 2-5 %20 indirim) + 2 yedek
    const { results } = await db.prepare("SELECT * FROM cekilis").all();
    const l = [...(results || [])];
    for (let i = l.length - 1; i > 0; i--) { const r = new Uint32Array(1); crypto.getRandomValues(r); const j = r[0] % (i + 1); [l[i], l[j]] = [l[j], l[i]]; }
    return json({ ok: true, sonuc: { toplam: l.length, kazananlar: l.slice(0, 5), yedekler: l.slice(5, 7), zaman: new Date().toISOString() } });
  }
  if (d && d.islem === "trafik") return json({ ok: true, sonuc: await trafikOzeti(db, d.gun) });
  if (d && d.islem === "indexnow") return json({ ok: true, sonuc: await indexNowGonder(env, new URL(request.url).origin) });
  if (d && d.islem === "shopier-bagla") return json({ ok: true, sonuc: await bildirimBagla(env, db, new URL(request.url).origin) });
  if (!d || !d.slug) return json({ ok: false, hata: "veri" }, 400);
  const slug = String(d.slug);

  if (d.islem === "yorum-onay" || d.islem === "yorum-sil") {
    const y = await db.prepare("SELECT * FROM yorumlar WHERE slug = ?").bind(slug).first();
    if (!y) return json({ ok: false, hata: "bulunamadi" }, 404);
    if (d.islem === "yorum-sil") { await db.prepare("DELETE FROM yorumlar WHERE slug = ?").bind(slug).run(); return json({ ok: true }); }
    await db.prepare("UPDATE yorumlar SET onay = ? WHERE slug = ?").bind(d.onay ? 1 : 0, slug).run();
    return json({ ok: true, yorum: yorumSatiri({ ...y, onay: d.onay ? 1 : 0 }) });
  }

  const c = slug === "ornek" ? null : await ciftGetir(db, slug);
  if (!c) return json({ ok: false, hata: "bulunamadi" }, 404);

  if (d.islem === "durum") {
    if (!DURUMLAR.includes(d.durum)) return json({ ok: false, hata: "durum" }, 400);
    c.durum = d.durum;
    // Süresi geçmiş davetiyeyi elle yeniden açarsanız otomatik kapanmaz
    if (d.durum === "aktif") c.elleAcik = true;
  } else if (d.islem === "guncelle") {
    const yeni = temizle({ ...c, ...d.alanlar });
    for (const k of ALANLAR) c[k] = yeni[k];
  } else if (d.islem === "gonderildi") {
    c.linkGonderildi = new Date().toISOString();
  } else if (d.islem === "odeme-ara") {
    const bulundu = await odemeAra(env, db, c);
    return json({ ok: true, bulundu, cift: { ...c, linkler: linkler(request, c) } });
  } else if (d.islem === "sil") {
    await ciftVerisiniSil(db, c.slug);
    return json({ ok: true });
  } else {
    return json({ ok: false, hata: "islem" }, 400);
  }
  await ciftKaydet(db, c);
  return json({ ok: true, cift: { ...c, linkler: linkler(request, c) } });
});
