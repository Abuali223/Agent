"""
Qalqon Bot — aniqlash (detection) mantig'i.

Bu modul TOZA (pure) Python — Telegram'ga bog'liq emas, shuning uchun uni
alohida test qilib bo'ladi (test_scanner.py). Bot logikasi bot.py ichида.

Uch daraja qaytaradi:
  - SAFE       : xavfsiz
  - SUSPICIOUS : shubhali (ehtiyot bo'ling)
  - DANGEROUS  : xavfli (o'chirish/ogohlantirish)
"""

import re
import hashlib
from dataclasses import dataclass, field

SAFE = "SAFE"
SUSPICIOUS = "SUSPICIOUS"
DANGEROUS = "DANGEROUS"


@dataclass
class Result:
    target: str                       # tekshirilgan silka yoki fayl nomi
    level: str = SAFE                 # SAFE | SUSPICIOUS | DANGEROUS
    score: int = 0                    # xavf ballari
    reasons: list = field(default_factory=list)  # o'zbekcha sabablar

    def add(self, points, reason):
        self.score += points
        self.reasons.append(reason)

    def finalize(self):
        if self.score >= 5:
            self.level = DANGEROUS
        elif self.score >= 2:
            self.level = SUSPICIOUS
        else:
            self.level = SAFE
        return self


# --- Ma'lumot bazalari (heuristika) ---

# Rasmiy O'zbekiston domenlari (bularni taqlid qiluvchilar — firibgar).
OFFICIAL_DOMAINS = {
    "click.uz", "payme.uz", "uzum.uz", "apelsin.uz", "paynet.uz", "beepul.uz",
    "uzcard.uz", "humocard.uz", "myid.uz", "soliq.uz", "my.gov.uz", "gov.uz",
    "nbu.uz", "ipotekabank.uz", "hamkorbank.uz", "agrobank.uz", "kapitalbank.uz",
    "sqb.uz", "infinbank.uz", "aloqabank.uz", "davrbank.uz", "tbcbank.uz",
    "beeline.uz", "ucell.uz", "uzmobile.uz", "telegram.org", "telegram.me",
}

# Rasmiy domenlarда uchraydigan "brend" so'zlari — agar boshqa domenда chiqsa, taqlid.
BRAND_WORDS = [
    "click", "payme", "uzum", "apelsin", "paynet", "uzcard", "humo", "myid",
    "soliq", "nbu", "ipoteka", "hamkor", "agrobank", "kapitalbank", "infinbank",
    "aloqabank", "beeline", "ucell", "telegram", "bank", "karta",
]

URL_SHORTENERS = {
    "bit.ly", "tinyurl.com", "is.gd", "cutt.ly", "goo.gl", "t.co", "rb.gy",
    "clck.ru", "vk.cc", "qps.ru", "u.to", "shorturl.at", "ow.ly",
}

# Firibgarlar ko'p ishlatadigan arzon/bepul TLD'lar.
RISKY_TLDS = {
    ".top", ".xyz", ".online", ".site", ".club", ".tk", ".ml", ".ga", ".cf",
    ".gq", ".ru", ".su", ".work", ".click", ".link", ".mobi", ".buzz",
}

# Firibgarlik/shoshilinch so'zlar (silka ичида).
SCAM_KEYWORDS = [
    "bonus", "sovrin", "sovg'a", "yutuq", "yutdingiz", "aksiya", "aksia",
    "pul", "naqd", "karta", "parol", "login", "tasdiq", "verify", "confirm",
    "blok", "block", "prize", "win", "free", "bepul", "muddat", "urgent",
]

URL_RE = re.compile(r"""(?xi)\b((?:https?://|www\.)[^\s<>"'()]+)""")


def extract_urls(text):
    """Matndan barcha silkalarni ajratib oladi."""
    if not text:
        return []
    return [m.group(1).rstrip(".,);") for m in URL_RE.finditer(text)]


def _domain_of(url):
    """Silkadan domen (host) qismini oladi."""
    u = url.lower()
    u = re.sub(r"^https?://", "", u)
    u = re.sub(r"^www\.", "", u)
    u = u.split("/")[0].split("?")[0].split("#")[0].split(":")[0]
    return u


def scan_url(url):
    """Bitta silkani tekshiradi va Result qaytaradi."""
    r = Result(target=url)
    low = url.lower()
    domain = _domain_of(url)

    # Rasmiy domen — ishonchli (aniq mos yoki subdomeni).
    if any(domain == d or domain.endswith("." + d) for d in OFFICIAL_DOMAINS):
        r.reasons.append("Rasmiy domen — ishonchli.")
        return r.finalize()

    # 1) HTTP (shifrlanmagan)
    if low.startswith("http://"):
        r.add(1, "Shifrlanmagan (http://) — xavfsiz emas.")

    # 2) IP-manzilli silka (http://185.23.x.x)
    if re.match(r"^\d{1,3}(\.\d{1,3}){3}$", domain):
        r.add(3, "Domen o'rniga IP-manzil — firibgarlar belgisi.")

    # 3) Punycode / homograf hujum (xn--)
    if "xn--" in domain:
        r.add(3, "Domenda yashirin belgilar (punycode) — soxta bo'lishi mumkin.")

    # 4) URL qisqartirgich (asl manzil yashirilgan)
    if domain in URL_SHORTENERS:
        r.add(2, "Qisqartirilgan silka — asl manzil yashirilgan.")

    # 5) To'g'ridan-to'g'ri .apk yuklab olish
    if ".apk" in low:
        r.add(5, "To'g'ridan-to'g'ri APK yuklaydi — juda xavfli.")

    # 6) Brendga taqlid (click, payme, bank... rasmiy bo'lmagan domenда)
    for brand in BRAND_WORDS:
        if brand in domain:
            r.add(4, f"'{brand}' nomiga taqlid qilyapti, lekin rasmiy domen emas.")
            break

    # 7) Xavfli TLD
    for tld in RISKY_TLDS:
        if domain.endswith(tld):
            r.add(2, f"Xavfli domen turi ({tld}).")
            break

    # 8) Firibgarlik so'zlari
    hits = [k for k in SCAM_KEYWORDS if k in low]
    if hits:
        r.add(min(len(hits), 3), "Shubhali so'zlar: " + ", ".join(hits[:5]) + ".")

    # 9) Juda uzun/chalkash domen
    if len(domain) > 40 or domain.count("-") >= 3:
        r.add(1, "G'alati, uzun domen nomi.")

    return r.finalize()


def scan_text(text):
    """Matndagi barcha silkalarni tekshiradi. Eng xavflilarini qaytaradi."""
    results = [scan_url(u) for u in extract_urls(text)]
    results.sort(key=lambda x: x.score, reverse=True)
    return results


def scan_apk(file_name, file_bytes=None):
    """
    APK faylni baholaydi.

    QOIDA: Telegram orqali kelgan HAR QANDAY APK xavfli deb hisoblanadi —
    haqiqiy ilovalar Google Play'dan o'rnatiladi, chatдан emas.
    """
    r = Result(target=file_name)
    r.add(5, "APK fayl chatда yuborilgan. Ilovalarni FAQAT Google Play'dan "
             "o'rnating — chatдаги APK'ni HECH QACHON ochmang.")

    if file_bytes is not None:
        sha256 = hashlib.sha256(file_bytes).hexdigest()
        r.reasons.append(f"SHA-256: {sha256}")
        # VirusTotal tekshiruvi (ixtiyoriy) bot.py ичида shu hash orqali qilinadi.

    return r.finalize()


def sha256_of(file_bytes):
    """Fayl uchun SHA-256 hash (VirusTotal uchun)."""
    return hashlib.sha256(file_bytes).hexdigest()
