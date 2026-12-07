// Canva'da tasarlanıp "…my.canva.site/…" olarak yayınlanan davetiyeleri laviedavetiye.com/v/<ad>/ adresinden sunar.
// Alan adına (DNS) dokunulmaz: istek Canva'daki sayfaya iletilir, yanıt bizim adresimizden döner.
// Eşleştirmeler ayarlar tablosunda "canva:<ad>" anahtarıyla saklanır (yönetim panelinden eklenir).

export const CANVA_ONEK = "/v/";
const adTemiz = s => String(s || "").toLocaleLowerCase("tr").replace(/[çğıöşü]/g, c => ({ ç: "c", ğ: "g", ı: "i", ö: "o", ş: "s", ü: "u" })[c])
  .replace(/[^a-z0-9-]+/g, "-").replace(/-+/g, "-").replace(/^-|-$/g, "").slice(0, 60);

// Yalnızca Canva'nın yayın adreslerine izin ver (başka siteye vekillik yapılmasın)
export function canvaLinkTemiz(u) {
  try {
    const x = new URL(String(u || "").trim());
    if (x.protocol !== "https:" || !/^[a-z0-9-]+\.my\.canva\.site$/i.test(x.hostname)) return null;
    return x.origin + x.pathname.replace(/\/+$/, "");
  } catch { return null; }
}

export async function canvaListe(db) {
  const r = await db.prepare("SELECT anahtar, deger FROM ayarlar WHERE anahtar LIKE 'canva:%' ORDER BY anahtar").all();
  return (r.results || []).map(x => ({ ad: x.anahtar.slice(6), link: x.deger }));
}

export async function canvaEkle(db, ad, link) {
  const a = adTemiz(ad), l = canvaLinkTemiz(link);
  if (!a) return { ok: false, hata: "ad" };
  if (!l) return { ok: false, hata: "link" };
  await db.prepare("INSERT INTO ayarlar (anahtar, deger) VALUES (?, ?) ON CONFLICT(anahtar) DO UPDATE SET deger = excluded.deger").bind("canva:" + a, l).run();
  return { ok: true, ad: a, link: l };
}

export async function canvaSil(db, ad) {
  await db.prepare("DELETE FROM ayarlar WHERE anahtar = ?").bind("canva:" + adTemiz(ad)).run();
  return { ok: true };
}

// /v/<ad>/<geri kalan> isteğini Canva'daki sayfaya iletir
export async function canvaSun(request, db) {
  const u = new URL(request.url);
  const parca = u.pathname.slice(CANVA_ONEK.length);
  const i = parca.indexOf("/");
  const ad = adTemiz(decodeURIComponent(i < 0 ? parca : parca.slice(0, i)));
  if (!ad) return null;
  const row = await db.prepare("SELECT deger FROM ayarlar WHERE anahtar = ?").bind("canva:" + ad).first();
  if (!row) return null;
  // Göreli dosya yolları (ör. _assets/...) doğru çözülsün diye adres "/" ile bitmeli
  if (i < 0) return Response.redirect(u.origin + CANVA_ONEK + ad + "/" + u.search, 301);
  const kalan = parca.slice(i + 1);
  const hedef = row.deger + "/" + kalan + u.search;
  const r = await fetch(hedef, { method: request.method === "HEAD" ? "HEAD" : "GET", headers: { "user-agent": request.headers.get("user-agent") || "Mozilla/5.0", "accept": request.headers.get("accept") || "*/*", "accept-language": "tr-TR,tr;q=0.9" }, redirect: "follow", cf: { cacheTtl: 300, cacheEverything: true } });
  const h = new Headers(r.headers);
  ["content-security-policy", "x-frame-options", "set-cookie", "content-length", "strict-transport-security"].forEach(k => h.delete(k));
  const tip = h.get("content-type") || "";
  if (!tip.includes("text/html")) { h.set("cache-control", "public, max-age=3600"); return new Response(r.body, { status: r.status, headers: h }); }
  // HTML: Canva adresini bizim adresle değiştir, arama motorlarına kapat (kişisel davetiye)
  const kendi = u.origin + CANVA_ONEK + ad + "/";
  let html = await r.text();
  html = html.split(row.deger + "/").join(kendi).split(row.deger).join(kendi.slice(0, -1));
  html = html.replace(/<head([^>]*)>/i, `<head$1><meta name="robots" content="noindex">`);
  h.set("content-type", "text/html; charset=utf-8");
  h.set("cache-control", "public, max-age=120");
  h.set("x-robots-tag", "noindex");
  return new Response(html, { status: r.status, headers: h });
}
