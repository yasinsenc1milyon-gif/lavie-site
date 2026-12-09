"""Önizleme sunucusu: public/ klasörünü sunar, /d sayfasını ve örnek davetiye API'sini taklit eder."""
import http.server, json, os, sys, urllib.parse

KOK = sys.argv[1]
ORNEK = {
    "slug": "ornek", "tur": "Nişan", "muzik": "",
    "gelin": "Elif", "damat": "Burak", "tarih": "2027-06-12", "saat": "19:30",
    "aile": "Yılmaz ve Demir aileleri",
    "not": "Hayatımızın en güzel gününde sizleri de aramızda görmekten mutluluk duyarız.",
    "mekan": "Dragos Kır Bahçesi", "adres": "Orhantepe Mah., Kartal / İstanbul", "konum": "",
    "program": "19:30 Karşılama\n20:00 Nişan töreni\n20:30 Akşam yemeği\n22:00 Eğlence",
    "katilimNotu": "Çocuklarımıza iyi uykular dileriz.", "durum": "aktif", "ibanAd": "Elif Yılmaz", "iban": "TR330006100519786457841326", "tasarim": "elele",
}


class Isleyici(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=KOK, **k)

    def log_message(self, *a):
        pass

    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        if u.path.startswith("/api/cift"):
            veri = json.dumps({"ok": True, "cift": ORNEK, "mesajlar": [
                {"isim": "Ayşe Teyze", "mesaj": "Ömür boyu mutluluklar dilerim, gözünüz aydın!", "zaman": "2026-11-20T10:00:00Z"}]}).encode()
            self.send_response(200); self.send_header("content-type", "application/json"); self.end_headers(); self.wfile.write(veri); return
        if u.path in ("/d", "/d.html"):
            self.path = "/d.html" + ("?" + u.query if u.query else "")
        elif u.path == "/":
            self.path = "/index.html"
        elif "." not in os.path.basename(u.path) and os.path.exists(os.path.join(KOK, u.path.strip("/") + ".html")):
            self.path = u.path + ".html"
        return super().do_GET()

    def do_POST(self):
        self.send_response(200); self.send_header("content-type", "application/json"); self.end_headers()
        self.wfile.write(b'{"ok":true}')


http.server.ThreadingHTTPServer(("127.0.0.1", 8790), Isleyici).serve_forever()
