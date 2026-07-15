# 🚀 Antigravity Strike Team

**Google Antigravity + Claude uchun tayyor dasturchi-agentlar jamoasi.**
Elit "strike team" — 7 rolli agent, ularning qoidalari, ish oqimlari va skill'lari.
Maqsad: dastur va loyihalarni tez, xavfsiz va sifatli tayyorlash.

> Bu — agentlarni *boshqaradigan* konfiguratsiya to'plami. Ishni Antigravity ichidagi
> Claude bajaradi; Pixel Agents esa jamoani jonli "ofis" qilib ko'rsatadi.

## 📂 Nima bor

| Fayl / papka | Nima uchun | Til |
|---|---|---|
| `AGENTS.md` | Jamoaning "konstitutsiyasi" — Antigravity har sessiyada avtomatik o'qiydi | EN |
| `.agent/rules/` | Doimiy qoidalar: kod sifati, git, xavfsizlik, testlar | EN |
| `.agent/workflows/` | Ish oqimlari — `/plan`, `/build-feature`, `/fix-bug`, `/review`, `/ship` | EN |
| `.agent/skills/` | Skill'lar — loyiha yaratish, xavfsizlik auditi | EN |
| `docs/SETUP.md` | **To'liq o'rnatish qo'llanmasi (o'zbekcha)** | UZ |
| `docs/AGENT-ROLES.md` | Jamoa a'zolari — 7 rol batafsil | UZ |
| `docs/PIXEL-OFFICE.md` | Pixel Agents ofisini sozlash va rollarni joylashtirish | UZ |

> **Til haqida:** `.agent/` ichidagi fayllar inglizcha — bu agentlarning "ish tili"
> (standart, ishonchli). Xohlasangiz o'zbekchaga o'girishingiz mumkin, agentlar baribir
> tushunadi. Hujjatlar (`docs/`) o'zbekcha.

## ⚡ Tez boshlash (3 qadam)

1. Shu papkani (`Agent`) Antigravity IDE'da oching. Antigravity `AGENTS.md` va `.agent/`ni
   avtomatik o'qiydi.
2. Pixel Agents ofisini oching va rollarni joylashtiring → **`docs/PIXEL-OFFICE.md`**.
3. O'ng paneldagi Agentga birinchi vazifani bering, masalan:
   > `/plan Telegram bot yozamiz — foydalanuvchi ro'yxatga oladi va eslatma yuboradi`

To'liq qadamlar: **`docs/SETUP.md`**.

## 🧩 Jamoa (qisqacha)

| Callsign | Rol | Vazifa |
|---|---|---|
| **LEAD** | Bosh arxitektor | Reja, vazifalarni bo'lish, yakuniy tasdiq |
| **CORE** | Backend | API, mantiq, ma'lumotlar bazasi |
| **FACE** | Frontend | UI, komponentlar, UX |
| **SHIELD** | Xavfsizlik (himoya) | Audit, sirlar, kirishni tekshirish |
| **BREAKER** | QA / Test | Testlar, xatolarni topish |
| **ROCKET** | DevOps | Build, CI/CD, relis |
| **GATE** | Reviewer | Sifat darvozasi — kodni ko'rib chiqish |

Batafsil: **`docs/AGENT-ROLES.md`**.

## ⚠️ Muhim eslatmalar

- Xavfsizlik roli **faqat himoya** uchun — o'z kodimizni mustahkamlaymiz, birovning
  tizimiga hujum qilmaymiz.
- Antigravity agentlari sessiyalar orasida xotirani unutadi — muhim narsani `.agent/rules/`
  ichiga yozing.
- PR faqat siz so'raganda ochiladi.
