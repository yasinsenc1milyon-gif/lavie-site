// Lavie müzik çalar: Pixabay lisanslı gerçek kayıtlar (Leberch). Yumuşak giriş/çıkış, döngü.
(function () {
  const PARCALAR = [
    { id: "piyano", ad: "Düğün Piyanosu", dosya: "muzik/dugun-piyanosu.mp3" },
    { id: "kirlar", ad: "Yeşil Kırlar", dosya: "muzik/yesil-kirlar.mp3" },
    // Premium arşivi: Pixabay lisanslı kayıtlar (Pixabay CDN üzerinden çalınır)
    { id: "vals", ad: "Davet Valsi", dosya: "https://cdn.pixabay.com/audio/2025/07/16/audio_1cf135cdaa.mp3", pro: true },
    { id: "toren", ad: "Tören", dosya: "https://cdn.pixabay.com/audio/2026/08/10/audio_8e1c47fdbd.mp3", pro: true },
    { id: "klasik", ad: "Modern Klasik", dosya: "https://cdn.pixabay.com/audio/2026/02/16/audio_d7b2fbfb23.mp3", pro: true },
    { id: "romantik", ad: "Romantik Aşk", dosya: "https://cdn.pixabay.com/audio/2026/01/22/audio_bed571a7ee.mp3", pro: true },
    { id: "davet", ad: "Düğün Daveti", dosya: "https://cdn.pixabay.com/audio/2024/11/08/audio_bc6e7ec41f.mp3", pro: true },
    { id: "melodi", ad: "Aşk Melodisi", dosya: "https://cdn.pixabay.com/audio/2026/06/19/audio_ea9ec6ea3a.mp3", pro: true },
    { id: "aksam", ad: "Zarif Akşam", dosya: "https://cdn.pixabay.com/audio/2024/12/18/audio_f5eb3fab1f.mp3", pro: true },
    { id: "yildizli", ad: "Yıldızlı Gece Valsi", dosya: "muzik/yildizli-gece.mp3", pro: true },
    { id: "kanon", ad: "Müzik Kutusu Kanon", dosya: "muzik/muzik-kutusu-kanon.mp3", pro: true },
    { id: "kanun", ad: "Kına Kanunu", dosya: "muzik/kina-kanun.mp3", pro: true },
    { id: "kabuk", ad: "Deniz Kabuğu", dosya: "muzik/deniz-kabugu.mp3", pro: true },
    { id: "gulmuhur", ad: "Gül Mühür Piyanosu", dosya: "muzik/gul-muhur.mp3", pro: true },
    { id: "yildonumu", ad: "Yıldönümü", dosya: "https://cdn.pixabay.com/audio/2024/11/11/audio_1cd05ca83b.mp3", pro: true }
  ];
  const ESKI = { kutu: "piyano" }; // eski kayıtlar için
  const bul = id => PARCALAR.find(p => p.id === (ESKI[id] || id)) || null;
  // Standart paket ilk parçaları, Premium tüm arşivi kullanır (pro: true olan parçalar yalnızca Premium)
  const liste = pro => PARCALAR.filter(p => pro || !p.pro);

  let ses = null, aktif = null, sonId = null, zaman = null, acik = false;

  // iOS'ta ses düzeyi değiştirilemez; adım sayısıyla sınırlı solma her cihazda biter
  function solma(hedef, sure, bitince) {
    clearInterval(zaman);
    const adim = 40, n = Math.max(1, Math.round(sure / adim)), bas = ses.volume;
    let i = 0;
    zaman = setInterval(() => {
      i++;
      try { ses.volume = Math.min(1, Math.max(0, bas + (hedef - bas) * i / n)); } catch {}
      if (i >= n) { clearInterval(zaman); bitince && bitince(); }
    }, adim);
  }

  function baslat(id) {
    const p = bul(id || sonId || "piyano");
    if (!p) return;
    sonId = p.id;
    if (!ses) { ses = new Audio(); ses.loop = true; ses.preload = "auto"; }
    if (aktif !== p.id) { ses.src = p.dosya; aktif = p.id; }
    ses.volume = 0; acik = true;
    const s = ses.play();
    if (s && s.catch) s.catch(() => { acik = false; });
    solma(.85, 1500);
  }
  function durdur() {
    if (!ses || !acik) return;
    acik = false;
    solma(0, 400, () => { if (!acik) ses.pause(); });
  }
  const calisiyor = () => acik;
  document.addEventListener("visibilitychange", () => { if (document.hidden) durdur(); });

  window.LavieMuzik = { PARCALAR, bul, liste, baslat, durdur, calisiyor, calan: () => (calisiyor() ? aktif : null) };
})();
