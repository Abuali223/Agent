"""
scanner.py uchun testlar. Telegram kerak emas — shunchaki: python test_scanner.py
"""
import scanner
from scanner import scan_url, scan_text, scan_apk, extract_urls, SAFE, SUSPICIOUS, DANGEROUS

passed = 0
failed = 0

def check(label, cond):
    global passed, failed
    if cond:
        passed += 1
        print(f"PASS - {label}")
    else:
        failed += 1
        print(f"FAIL - {label}")


# --- Xavfsiz (rasmiy) silkalar ---
check("Rasmiy click.uz xavfsiz", scan_url("https://click.uz/login").level == SAFE)
check("Rasmiy payme.uz xavfsiz", scan_url("https://payme.uz").level == SAFE)
check("Telegram rasmiy xavfsiz", scan_url("https://telegram.org/apps").level == SAFE)
check("click.uz subdomeni xavfsiz", scan_url("https://my.click.uz/pay").level == SAFE)

# --- Xavfli silkalar ---
check("APK yuklovchi silka XAVFLI",
      scan_url("http://freegift.top/bonus.apk").level == DANGEROUS)
check("Brendga taqlid (click-uz.top) XAVFLI",
      scan_url("http://click-uz.top/login").level == DANGEROUS)
check("payme.ru (soxta) xavfli/shubhali",
      scan_url("http://payme.ru/karta").level in (DANGEROUS, SUSPICIOUS))
check("IP-manzilli silka shubhali/xavfli",
      scan_url("http://185.23.44.11/bank/login").level in (SUSPICIOUS, DANGEROUS))
check("uzcard-bonus.xyz XAVFLI",
      scan_url("https://uzcard-bonus.xyz/sovrin").level == DANGEROUS)

# --- Shubhali silkalar ---
check("Qisqartgich bit.ly shubhali+",
      scan_url("https://bit.ly/3xYz").score >= 2)
check("Punycode domen shubhali+",
      scan_url("http://xn--80ak6aa92e.com").score >= 3)

# --- Matndan silka ajratish ---
urls = extract_urls("Salom! Sovg'angizni oling: http://prize.top/win.apk hoziroq!")
check("Matndan silka ajratildi", len(urls) == 1 and urls[0].endswith(".apk"))
check("Matndagi APK silkasi XAVFLI deb topildi",
      scan_text("Yutuq: http://prize.top/win.apk")[0].level == DANGEROUS)

worst = scan_text("Ikki silka: https://click.uz va http://scam-bank.top/login")
check("Aralash matnда eng xavflisi birinchi", worst[0].level == DANGEROUS)

# --- APK fayl ---
check("APK fayl har doim XAVFLI", scan_apk("prize.apk").level == DANGEROUS)
check("APK sababи ko'rsatilgan",
      any("APK" in reason for reason in scan_apk("app.apk").reasons))
check("APK hash hisoblanadi",
      any("SHA-256" in r for r in scan_apk("x.apk", b"fake-apk-bytes").reasons))

# --- Chegara holatlari ---
check("Bo'sh matn — silka yo'q", extract_urls("") == [])
check("Oddiy matn xavfsiz", scan_text("Salom, qalaysan?") == [])

print(f"\n{'='*40}")
print(f"NATIJA: {passed} PASS, {failed} FAIL")
print("HAMMASI PASS ✅" if failed == 0 else "BA'ZILARI YIQILDI ❌")
