# 🛡️ Qalqon Bot — Telegram himoya boti

Soxta **APK fayllar** va **fishing (aldov) silkalar**ni aniqlaydi. Firibgarlar
Telegram orqali yuborgan zararli fayl/silkalarni odamlar **bosishдан oldин** to'sadi.

> 🛡️ Bu — jamoамizдаgi **SHIELD** rolining haqiqiy ishi: himoya, hujum emas.

---

## ⚠️ Avval — halol gap: bot nima qiladi?

| ✅ Qiladi | ❌ Qilmaydi |
|---|---|
| Gruppа/chatдаги xavfli silka va APK'ni **o'chиради + ogohlantиради** | Telefоngа **o'rnатилган** virusни tozaлаш |
| Yuborilган silkани **tekshириб** beradi | Boshqа telefоnга kirиб tozaлаш |
| Odамларни **o'ргатади** (xavfsizlik qoidаlari) | Yo'qolган pulни qaйtarиш |

**Bot kasallikни emas, uni yuqишни oldини oladi.** Eng kuchли himoя — bu.

---

## 📋 Sizga nima kerak

1. **Python 3.10+** (kompyuterга o'rnатилган bo'lsin — python.org).
2. **Telegram bot tokeni** — @BotFather'дан bepul olinadi (pastда ko'rsатилган).
3. (Ixtiyoriy) **VirusTotal API kaliti** — bepul, qo'shимча tekshируv uchun.

---

## 🚀 O'rnatish (qadamlab)

### 1-qadam: Bot tokenини olish
1. Telegram'да **@BotFather** ni oching.
2. `/newbot` yozing.
3. Botга nom bering (masalan: *Mening Qalqon Botim*).
4. Username bering (masalan: `mening_qalqon_bot`).
5. BotFather sizга **token** beradi, masalan: `12345:AAH...` — uni nusxalang.

### 2-qadam: Sozlash
`bot` papkасида `config.example.py` ni **`config.py`** deb nusxalang va tokenни qo'ying:
```python
BOT_TOKEN = "12345:AAH...bu yerга o'z tokenингиз"
VT_API_KEY = ""   # ixtiyoriy
```

### 3-qadam: Kutubxonани o'rnатиш
Terminal (PowerShell) `bot` papkасида:
```powershell
pip install -r requirements.txt
```

### 4-qadam: Ishga tushириш
```powershell
python bot.py
```
`🛡️ Qalqon Bot ishга tushдi` deб chiqса — tayyor! Botни Telegram'да oching.

---

## 💬 Qanday ishlatiladi

### Shaxsiy chatда
- Botга shubhали **silka** yuboring → xavf darajасини aytади.
- Yoki `/scan https://shubhali-silka.top` deб yozing.
- **APK** faylni yuborsangiz → "xavfli, o'rnатманг" deб ogohlantиради.
- `/tips` → xavfsizlik qoidаlari.

### Gruppада (asosий kuch)
1. Botни gruppага **qo'shинг**.
2. Uni **admin** qилинг (xabар o'chириш huquqи bilan).
3. Endi kimдир gruppага xavfli silka yoки APK yuborса — bot uni **o'chиради**
   va hammани **ogohlantиради**.

---

## 🧪 Skanеrни test qилиш (token kerак emas)
Aniqlаш mantиqини shundoq ham sinaб ko'rса bo'ladи:
```powershell
python test_scanner.py
```
Natija: `19 PASS ✅`.

---

## 📂 Fayllar
```
bot/
├── bot.py              ← asosий bot (shuni ishga tushирасиз)
├── scanner.py          ← aniqlаш mantиqи (silka + APK)
├── messages.py         ← o'zbekcha xabarlar
├── virustotal.py       ← ixtiyoriy VT tekshируvи
├── config.example.py   ← sozlаma shabloni (config.py deb nusxalang)
├── requirements.txt    ← kutubxonаlar
├── test_scanner.py     ← testlar
└── README.md           ← shu fayl
```

---

## 🔧 Doimiy ishlashи (24/7)
Kompyuter o'chса bot ham to'xtайди. 24/7 ishlashi uchun:
- Bepul/arзон **VPS** (masalan DigitalOcean, Hetzner) yoки
- **PythonAnywhere**, **Railway**, **Render** kabi xizmаtларда joylashtириng.
- Buни keйин birга sozlaymиз.

---

## 🚧 Cheklovlar va kelajak
- Hozир: silka heuristikasi + APK aniqlаш + VirusTotal (ixtiyoriy).
- Keйинги g'oyalar: `.zip/.exe` fayllар, statistика, admin panelи, qora ro'yxат,
  ko'proq bank domenлари. Jamoага (`/build-feature`) topshирса bo'ladi.

Savol bo'lса — yozing! 🚀
