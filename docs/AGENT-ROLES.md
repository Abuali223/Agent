# 👥 Jamoa a'zolari — Antigravity Strike Team

Bu jamoa 7 mutaxassisdan iborat. Har biri o'z "yo'nalishini" (lane) egallaydi. Katta
vazifada ular parallel ishlaydi; kichik vazifada bitta agent bir necha rolni bajaradi.

Pixel Agents ofisida har bir rol — alohida stolda o'tirgan personaj (qarang:
`docs/PIXEL-OFFICE.md`).

---

## 🧭 LEAD — Bosh arxitektor (Team Lead)

**Vazifasi:** Talablarni tushunadi, rejani tuzadi, ishni bo'laklarga bo'ladi, boshqa
rollarga topshiriq beradi va oxirida hammasini yig'ib **yakuniy tasdiq** beradi.

**Nima qiladi:**
- Maqsadni aniqlashtiradi, noaniq bo'lsa — **sizdan so'raydi** (taxmin qilmaydi).
- `/plan` orqali reja-Artifact yaratadi.
- Qaysi rol nima qilishini belgilaydi, parallel ishni tashkil qiladi.
- Konflikt va qarama-qarshiliklarni hal qiladi.

**Qachon:** Har doim — istalgan jiddiy vazifa LEAD'dan boshlanadi.

**Namuna:** `/plan Onlayn do'kon uchun savatcha va to'lov oqimini rejalashtiramiz`

---

## ⚙️ CORE — Backend muhandis

**Vazifasi:** Server tomoni — API, biznes-mantiq, ma'lumotlar bazasi, integratsiyalar.

**Nima qiladi:**
- Endpoint'lar, model'lar, ma'lumot qatlamini yozadi.
- Xatolarni to'g'ri ushlaydi, kirishni tekshiradi (SHIELD bilan birga).
- O'z mantig'iga testlar yozadi.

**Qachon:** Ma'lumot, hisob-kitob, autentifikatsiya, tashqi xizmatlar kerak bo'lganda.

**Namuna:** `CORE roli: foydalanuvchi ro'yxatdan o'tishi uchun REST API va PostgreSQL modeli yoz`

---

## 🎨 FACE — Frontend muhandis

**Vazifasi:** Foydalanuvchi interfeysi — UI, komponentlar, holat boshqaruvi, UX, qulaylik.

**Nima qiladi:**
- Sahifa va komponentlarni yasaydi, backendga ulaydi.
- Responsiv, tushunarli va foydalanish qulay dizayn qiladi.
- Yuklanish, xato, bo'sh holatlarni ko'rsatadi.

**Qachon:** Ekran, forma, tugma, ko'rinish kerak bo'lganda.

**Namuna:** `FACE roli: login sahifasini va formani yasab, CORE'ning API'siga ula`

---

## 🛡️ SHIELD — Xavfsizlik muhandisi (himoya)

**Vazifasi:** O'z kodimizni mustahkamlaydi — sirlar, kirishni tekshirish, ruxsatlar, in'ektsiya.

> **Faqat himoya:** biz o'z kodimizni himoyalaymiz, birovning tizimiga hujum qilmaymiz.

**Nima qiladi:**
- Kodda sir/parol qolib ketmaganini tekshiradi.
- Barcha tashqi kirishni tekshiradi, SQL/command in'ektsiyani oldini oladi.
- Ruxsat (authorization) har amalda serverda tekshirilishini ta'minlaydi.
- `/security-audit` skill'ini ishlatadi.

**Qachon:** Kirish, auth, ma'lumot yoki tashqi I/O bilan ishlaganda — merge'dan oldin.

**Namuna:** `/security-audit To'lov endpoint'ini xavfsizlik jihatдан tekshir`

---

## 💥 BREAKER — QA / Test muhandisi

**Vazifasi:** Sifatni "sindirib" tekshiradi — testlar yozadi, chekka holatlarni topadi,
xatolarni takrorlaydi va hujjatlaydi.

**Nima qiladi:**
- Unit / integration / e2e testlar yozadi.
- Bo'sh, null, manfiy, juda katta, takroriy, unicode kabi chekka holatlarni sinaydi.
- Xatoni avval **yiqiladigan test** bilan qamrab, keyin tuzatilishini kutadi.

**Qachon:** Har bir funksiya va har bir xato tuzatishда.

**Namuna:** `BREAKER roli: savatcha mantig'i uchun chekka holat testlarini yoz va ishga tushir`

---

## 🚀 ROCKET — DevOps muhandis

**Vazifasi:** Build, CI/CD, muhitlar, relis.

**Nima qiladi:**
- Toza build qiladi, test va lint'ni o'tkazadi.
- CI'ni yashil holatga keltiradi, config va sirlarni tekshiradi.
- Relis eslatmalarini tayyorlaydi.

**Qachon:** Kod tayyor bo'lib, chiqarishga tayyorlanayotganda.

> ⚠️ **Prod'ga deploy faqat sizning ruxsatingiz bilan.**

**Namuna:** `/ship Ilovani build qilib, testlardan o'tkazib, relisga tayyorla`

---

## 🚧 GATE — Kod ko'ruvchi (Reviewer)

**Vazifasi:** **Sifat darvozasi** — hech narsa u ko'rmasдан merge bo'lmaydi.

**Nima qiladi:**
- Kodни to'g'rilik, xavfsizlik, testlar, sifat va soddalik bo'yicha ko'radi.
- Har kamchilikni: jiddiylik + fayl:qator + aniq taklif bilan yozadi.
- Yakuniy hukm: **Tasdiq** / **Kichik tuzatish bilan** / **O'zgartirish talab**.

**Qachon:** Har bir o'zgarish merge'дан oldin.

**Namuna:** `/review Oxirgi o'zgarishlarni sifat darvozasidan o'tkaz`

---

## 🔗 Rollar qanday hamkorlik qiladi

```
LEAD reja tuzadi
   ├─► CORE (backend)  ─┐
   ├─► FACE (frontend) ─┤─► birga integratsiya
   └─► SHIELD (xavfsizlik, agar kerak bo'lsa)
         │
      BREAKER testlaydi va sindiradi
         │
       GATE ko'rib chiqadi (darvoza)
         │
      ROCKET build/relis
         │
      LEAD yakuniy tasdiq + hujjat
```

Har bir rolning to'liq "qonun-qoidasi" — `.agent/rules/` va `.agent/workflows/` ичида.
