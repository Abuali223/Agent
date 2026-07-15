# 🚀 Qalqon Bot'ni serverga joylashtirish (24/7 ishlashi)

Bot doim ishlashi uchun uni server(ga) qo'yamiz. Bot **long-polling** ishlatadi —
ya'ni oddiy "worker" (fon jarayoni) yetarli, alohida veb-server shart emas.

> 🔑 Muhim: serverда token `config.py`да EMAS, **muhit o'zgaruvchisида** (`BOT_TOKEN`)
> turadi — bu xavfsizроq. Bot allaqачон shунга tayyor.

Uch asosий variant. O'zингizга mosini tanlang.

---

## 📊 Qisqacha taqqoslash

| Variant | Narx | Qulaylik | Izoh |
|---|---|---|---|
| **Railway** | ~$5/oy (bepul sinov krediti) | ⭐⭐⭐ eng oson | GitHub'ga ulanib avtomat deploy. Linux shart emas. |
| **VPS + systemd** | ~$4-5/oy | ⭐⭐ | To'liq nazorat, abadiy ishlaydi. Biroz Linux kerak. |
| **O'z kompyuteringiz** | Bepul | ⭐⭐⭐ | Faqat PC yoniq bo'lganda. Sinash uchun ideal. |

> ⚠️ To'lovли variantlar (Railway, VPS) uchun **xalqаро karta** kerak bo'ladi.
> Karta muammоsi bo'lsa — avval "O'z kompyuteringiz" bilan sinаб turing.

---

## 🟢 1) Railway — eng oson (git orqали)

1. **railway.app** ga kirиб, **GitHub bilan** ro'yxatдан o'ting.
2. **New Project → Deploy from GitHub repo** → `Abuali223/Agent` ni tanlang
   (branch: `claude/antigravity-pixel-agents-qjb154`). Railwayга repoga ruxsат bering.
3. **Settings → Root Directory** ни `bot` qilib qo'ying (shунда `requirements.txt` va
   `bot.py` topiladi). Start buyrug'i: `python bot.py` (yoки Procfile o'zi topadi).
4. **Variables** bo'limида muhit o'zgaruvchисини qo'shing:
   - `BOT_TOKEN` = `@BotFather'дан olган tokeningiz`
   - (ixtiyoriy) `VT_API_KEY` = `virustotal kaliti`
5. **Deploy**. **Logs** bo'limида `🛡️ Qalqon Bot ishга tushди` chiqса — tayyor!

---

## 🟡 2) VPS + systemd — mustahkam (Hetzner / DigitalOcean)

Serverни oldингиз deб faraz qilamiz (Ubuntu). SSH orqали ulanиб:

```bash
# 1. Kerakли dasturlar
apt update && apt install -y python3 python3-pip python3-venv git

# 2. Loyihани serverга oling (git clone yoки ZIP'ni yuklang), keyin:
cd agent/bot

# 3. Virtual muhit + kutubxonаlar
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**systemd xizmати** — botни abadiy ishlаб turади va yiqilса qaytа ishга tushиради.
`/etc/systemd/system/qalqon.service` faylини yaratиng:

```ini
[Unit]
Description=Qalqon Telegram Bot
After=network.target

[Service]
WorkingDirectory=/root/agent/bot
Environment=BOT_TOKEN=BU_YERGA_TOKEN
# Environment=VT_API_KEY=BU_YERGA_VT_KALIT
ExecStart=/root/agent/bot/.venv/bin/python bot.py
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

So'ng:
```bash
systemctl daemon-reload
systemctl enable --now qalqon      # yoqib, ishga tushiradi
systemctl status qalqon            # holatini ko'rish
journalctl -u qalqon -f            # loglarni jonli ko'rish
```

---

## 🆓 3) O'z kompyuteringiz — bepul (sinash uchun)

Server ijara qilmasдан, hoziroq sinаб ko'риш:

```powershell
cd D:\Agent\bot
python bot.py
```

- `config.py`да token bo'lsin (README'да ko'rsатилган).
- **Kamчилиги:** faqat kompyuter yoниq va bu oyna ochиq turганда ishlaydi.
- Sinаб bo'lgach, doimий ishlаш uchun yuqoridаги 1 yoки 2-variantга o'tасiz.

---

## ✅ Ishlаяptимi — qanday bilaman?

- **Loglarда** `🛡️ Qalqon Bot ishга tushди` chiqса — bot yoqilgan.
- Telegram'да botга `/start` yozing — javob berса, tayyor.
- Botни gruppага admin qилиб qo'shиб, sinов uchun shubhали silка tashlaб ko'ринг.

Muammо bo'lса — logдаги xatoни menга yuboring, birга hал qиламиз. 🚀
