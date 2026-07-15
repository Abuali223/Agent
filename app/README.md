# 🚀 Strike Team — Mission Board (namunaviy loyiha)

Bu — agentlar jamoasi bilan qurishingiz mumkin bo'lgan **ishlaydigan namunaviy ilova**.
Vazifalarni qo'shasiz, jamoa a'zolariga (LEAD, CORE, FACE...) biriktirasiz, bajarilganini
belgilaysiz. Ma'lumot brauzerda (`localStorage`) saqlanadi — sahifani yangilasangiz ham
yo'qolmaydi.

**Texnologiya:** faqat HTML + CSS + JavaScript. **Hech qanday o'rnatish, build yoki
internet kerak emas.**

![Ilova ko'rinishi](preview.png)

---

## ▶️ Qanday ishga tushiraman

### Variant 1 — Eng oson (2 soniya)
`app` papkasidagi **`index.html`** faylini **ikki marta bosing** (yoki brauzerga tashlang).
Tamom — ilova ochiladi va ishlaydi. ✅

### Variant 2 — Antigravity/VS Code ichida
1. `app/index.html` faylini oching.
2. O'ng tuunc bosib **"Open with Live Server"** (agar Live Server kengaytmasi bo'lsa),
   yoki yuqoridagi **"Go Live"** tugmasini bosing.

### Variant 3 — Mahalliy server (ixtiyoriy, agar Python bor bo'lsa)
Terminalда `app` papkasида:
```powershell
python -m http.server 8000
```
So'ng brauzerда oching: **http://localhost:8000**

---

## 🎮 Qanday ishlataman

1. Yuqoridagi maydonga vazifa yozing (masalan: *"login sahifasini yasash"*).
2. O'ngdagi ro'yxatdан **mas'ul rolni** tanlang (LEAD / CORE / FACE / ...).
3. **"Qo'shish"** ni bosing (yoki Enter).
4. Vazifa yonidagi ✅ katakcha — bajarilganini belgilaydi.
5. **✕** — vazifani o'chiradi.
6. **Hammasi / Faol / Bajarilgan** — filtrlaydi.
7. **"Bajarilganlarni tozalash"** — tugatilganlarni birdaniga o'chiradi.

---

## 📂 Fayllar

```
app/
├── index.html   ← sahifa tuzilishi (shuni oching)
├── styles.css   ← dizayn (dark UI)
├── app.js       ← mantiq + localStorage
└── README.md    ← shu fayl
```

---

## 🤖 Agentlar jamoasi bilan bog'liqligi

Bu loyiha **agentlar jamoasi nima qura olishiga** namuna. Xohlasangiz, uni jamoaga
rivojlantirtiring. Antigravity'da o'ng paneldagi Claude'ga, masalan:

```
/build-feature Mission Board ilovasiga "muddat (deadline)" maydonini qo'sh:
har vazifaga sana biriktirilsin va muddati o'tганlari qizil rangда ko'rsatilsin
```

LEAD reja tuzadi → CORE/FACE quradi → BREAKER testlaydi → GATE ko'radi. Butun oqim
`docs/SETUP.md` da tushuntirilgan.

## 💡 Keyingi g'oyalar (jamoaga topshiring)
- Muddat (deadline) va saralash
- Rol bo'yicha filtr
- Qorong'u/yorug' rejim almashtirgich
- Vazifalarni faylga eksport/import
