// Lavie · Cloudflare Worker girişi (laviedavetiye.com)
// Her istek önce buraya gelir (adres yönlendirmesi için); statik dosyalar ASSETS üzerinden sunulur.
import * as cift from "./functions/api/cift.js";
import * as yanit from "./functions/api/yanit.js";
import * as mesaj from "./functions/api/mesaj.js";
import * as panel from "./functions/api/panel.js";
import * as siparis from "./functions/api/siparis.js";
import * as yonetim from "./functions/api/yonetim.js";
import * as yorumlar from "./functions/api/yorumlar.js";
import * as durum from "./functions/api/durum.js";
import * as istatistik from "./functions/api/istatistik.js";
import * as odeme from "./functions/api/odeme.js";
import * as odemeBildirim from "./functions/api/odeme-bildirim.js";
import * as ziyaret from "./functions/api/ziyaret.js";
import * as cekilis from "./functions/api/cekilis.js";
import { gunAnahtari } from "./functions/api/ziyaret.js";
import { veritabani } from "./lib/ortak.js";
import { davetiyeSayfasi } from "./lib/onizleme.js";
import { indexNowGonder } from "./lib/indexnow.js";
import { sureTemizligi } from "./lib/temizlik.js";
import { bekleyenleriKontrolEt } from "./lib/odeme.js";

const ROTALAR = {
  "/api/cift": cift, "/api/yanit": yanit, "/api/mesaj": mesaj, "/api/panel": panel,
  "/api/siparis": siparis, "/api/yonetim": yonetim, "/api/yorumlar": yorumlar, "/api/durum": durum, "/api/istatistik": istatistik, "/api/odeme": odeme, "/api/odeme/bildirim": odemeBildirim, "/api/ziyaret": ziyaret, "/api/cekilis": cekilis,
  "/d": { onRequestGet: davetiyeSayfasi }, "/d.html": { onRequestGet: davetiyeSayfasi }
};

// Asıl adres: eski workers.dev ve www. adresleri buraya kalıcı (301) yönlenir. /api/ hariç (ödeme bildirimi vb. bozulmasın).
const ASIL_ALAN = "laviedavetiye.com";
const ESKI_ALANLAR = new Set(["www.laviedavetiye.workers.dev", "laviedavetiye.workers.dev", "www.laviedavetiye.com"]);

// Google Search Console doğrulama dosyası (yönlendirmesiz, birebir içerik)
const GOOGLE_DOGRULAMA = "google26fc845d62d4047b.html";
const YANDEX_DOGRULAMA = "yandex_414810aa8ce1325a.html";

// Ana sayfa: onaylı gerçek müşteri yorumu varsa Google ürün bilgisine puan ve yorumları ekler
// (yorumlar sayfada da görünür; yorum yoksa hiçbir şey eklenmez, uydurma puan gösterilmez)
async function anaSayfa(request, env) {
  const r = await env.ASSETS.fetch(request);
  if (!r.ok || !(r.headers.get("content-type") || "").includes("text/html")) return r;
  let yorumlar = [];
  try {
    const db = await veritabani(env);
    yorumlar = (await db.prepare("SELECT ad, puan, yorum, zaman FROM yorumlar WHERE onay = 1 ORDER BY zaman DESC LIMIT 20").all()).results || [];
  } catch { return r; }
  if (!yorumlar.length) return r;
  const ort = yorumlar.reduce((a, y) => a + Number(y.puan || 0), 0) / yorumlar.length;
  const ek = {
    aggregateRating: { "@type": "AggregateRating", ratingValue: ort.toFixed(1), reviewCount: yorumlar.length, bestRating: "5", worstRating: "1" },
    review: yorumlar.slice(0, 5).map(y => ({ "@type": "Review", author: { "@type": "Person", name: String(y.ad || "Müşteri") },
      datePublished: String(y.zaman || "").slice(0, 10), reviewBody: String(y.yorum || ""),
      reviewRating: { "@type": "Rating", ratingValue: String(y.puan), bestRating: "5", worstRating: "1" } }))
  };
  const ekStr = JSON.stringify(ek).slice(1, -1).replace(/</g, "\\u003c");
  const html = (await r.text()).replace('"@type": "Product",', '"@type": "Product", ' + ekStr + ',');
  const h = new Headers(r.headers); h.delete("content-length"); h.set("cache-control", "public, max-age=300");
  return new Response(html, { status: r.status, headers: h });
}

export default {
  async fetch(request, env, ctx) {
    const adres = new URL(request.url);
    // http:// ile gelenleri güvenli adrese kalıcı yönlendir (Google tek adres görsün)
    if (adres.protocol === "http:" && adres.hostname === ASIL_ALAN && (request.method === "GET" || request.method === "HEAD")) {
      adres.protocol = "https:"; adres.port = "";
      return Response.redirect(adres.toString(), 301);
    }
    if (ESKI_ALANLAR.has(adres.hostname) && !adres.pathname.startsWith("/api/") && (request.method === "GET" || request.method === "HEAD")) {
      adres.hostname = ASIL_ALAN; adres.protocol = "https:"; adres.port = "";
      return Response.redirect(adres.toString(), 301);
    }
    const yol = adres.pathname.replace(/\/+$/, "") || "/";
    if (yol === "/" + GOOGLE_DOGRULAMA) return new Response("google-site-verification: " + GOOGLE_DOGRULAMA, { headers: { "content-type": "text/html; charset=utf-8" } });
    if (yol === "/" + YANDEX_DOGRULAMA) return new Response('<html>\n<head>\n<meta http-equiv="Content-Type" content="text/html; charset=UTF-8">\n</head>\n<body>Verification: 414810aa8ce1325a</body>\n</html>\n', { headers: { "content-type": "text/html; charset=utf-8" } });
    // Kısa örnek linki: /o/Ferhat-ve-Yasin → isimlerle örnek davetiye
    if (yol.startsWith("/o/")) {
      let ad = ""; try { ad = decodeURIComponent(yol.slice(3)); } catch {}
      const [g, d] = ad.replace(/_/g, " ").split("-ve-");
      const q = new URLSearchParams({ c: "ornek" });
      if (g && d) { q.set("gelin", g.trim().slice(0, 20)); q.set("damat", d.trim().slice(0, 20)); }
      const gelen = new URL(request.url).searchParams;
      for (const k of ["t", "tur", "ref"]) if (gelen.get(k)) q.set(k, gelen.get(k));
      return Response.redirect(new URL("/d?" + q.toString(), request.url).toString(), 302);
    }
    if (yol === "/blog") return Response.redirect(new URL("/rehber", request.url).toString(), 301);
    if ((yol === "/" || yol === "/index.html") && request.method === "GET") return anaSayfa(request, env);
    const mod = ROTALAR[yol];
    if (!mod) {
      const r = await env.ASSETS.fetch(request);
      // Kısa davetiye adresi: laviedavetiye.com/esra-yasin (sayfa/dosya yoksa ve böyle bir çift varsa)
      const k = yol.slice(1);
      if (r.status === 404 && (request.method === "GET" || request.method === "HEAD") && /^[a-z0-9][a-z0-9-]{1,59}$/.test(k)) {
        const d = await davetiyeSayfasi({ request, env }, k);
        if (d) return d;
      }
      return r;
    }
    const yontem = request.method.charAt(0) + request.method.slice(1).toLowerCase();
    const h = mod["onRequest" + yontem] || mod.onRequest;
    if (!h) return new Response(JSON.stringify({ ok: false, hata: "yontem" }), { status: 405, headers: { "content-type": "application/json; charset=utf-8" } });
    return h({ request, env, params: {}, waitUntil: p => ctx.waitUntil(p), next: () => env.ASSETS.fetch(request) });
  },
  // Haftalık: arama motorlarına güncel sayfaları bildir
  async scheduled(event, env, ctx) {
    // 10 dakikada bir: kartla ödenmiş ama henüz yayına alınmamış siparişleri Shopier'de ara
    if (event.cron === "*/10 * * * *") {
      ctx.waitUntil(veritabani(env).then(db => bekleyenleriKontrolEt(env, db)).then(n => { if (n) console.log("odeme kontrol", n); }).catch(e => console.error("odeme kontrol", e && e.message)));
      return;
    }
    // 400 günden eski ziyaret sayılarını temizle
    ctx.waitUntil(veritabani(env).then(db => db.prepare("DELETE FROM ziyaretler WHERE gun < ?").bind(gunAnahtari(Date.now() - 400 * 864e5)).run()).catch(e => console.error("temizlik", e && e.message)));
    // Her gün: süresi dolan davetiyeleri kapat, verileri sil
    ctx.waitUntil(veritabani(env).then(db => sureTemizligi(db)).then(r => console.log("sure", JSON.stringify(r))).catch(e => console.error("sure", e && e.message)));
    // Pazartesi: arama motorlarına güncel sayfaları bildir
    if (new Date(event.scheduledTime || Date.now()).getUTCDay() === 1)
      ctx.waitUntil(indexNowGonder(env, env.SITE_ADRESI || "https://laviedavetiye.com").then(r => console.log("indexnow", JSON.stringify(r))));
  }
};
