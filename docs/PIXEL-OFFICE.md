# 🏢 Pixel Agents ofisini sozlash

Pixel Agents — Antigravity agentlarini jonli **piksel-art ofis** qilib ko'rsatadigan
kengaytma. Har bir agent — stolда o'tirgan personaj; u real vaqtda nima qilayotganini
ko'rsatadi (yozayotgan, o'qiyotgan, kutayotgan).

> **Muhim:** Pixel Agents faqat **ko'rsatadi** — u agentga qobiliyat qo'shmaydi. Haqiqiy
> ishni Antigravity + Claude bajaradi. Ofis — bu jamoani "ko'rish" usuli.

---

## 1. Ofisni ochish

1. Pastki paneldagi **"Pixel Agents"** tab'ini bosing (Terminal, Ports yonида).
   - ⚠️ Terminalга `Pixel Agents` deb **yozmang** — bu buyruq emas, panel.
2. Agar tab ko'rinmasa: kengaytmani o'rnating (VS Code Marketplace / Open VSX):
   - `pablodelucca.pixel-agents` (asl), yoki
   - `caavera/antigravity-pixel-agents` (Antigravity uchun moslangan fork).

---

## 2. Agent (personaj) qo'shish

1. Pixel Agents panelida **"+ Agent"** tugmasini bosing → yangi personaj paydo bo'ladi.
2. Har bir rol uchun bittadan personaj qo'shing (jami 7 ta bo'lsa — to'liq jamoa).
3. Personajni bosib tanlang, so'ng stolni (seat) bosib unga joy bering.

---

## 3. Rollarni stollarga joylashtirish (tavsiya)

Ofisni jamoa tuzilishiga qarab joylashtiring. Namunaviy joylashuv:

```
        ┌──────────────── ANTIGRAVITY STRIKE TEAM OFISI ────────────────┐
        │                                                               │
        │     [🧭 LEAD]              (bosh stol — o'rtada/oldida)        │
        │                                                               │
        │  [⚙️ CORE]   [🎨 FACE]        (quruvchilar — yonma-yon)         │
        │                                                               │
        │  [🛡️ SHIELD] [💥 BREAKER]     (tekshiruvchilar)                 │
        │                                                               │
        │  [🚧 GATE]   [🚀 ROCKET]      (darvoza + relis)                 │
        │                                                               │
        └───────────────────────────────────────────────────────────────┘
```

- **Layout** tugmasi bilan ofis chizmasini tahrirlaysiz (grid **64×64 katakgacha** kengayadi).
- Personajни bosib, boshqa stolга bosib — joyini o'zgartirasiz.
- To'liq mebel katalogi uchun "Office Interior Tileset (16×16)" assetlari kerak; ularsiz
  ham asosiy personaj va chizma ishlayveradi.

---

## 4. Personaj holatlarini o'qish

| Personaj holati | Ma'nosi |
|---|---|
| ⌨️ Yozayotgan | Agent kod/matn yozyapti |
| 📖 O'qiyotgan | Fayllarни qidiryapti / o'qiyapti |
| 🏃 Yuryapti | Vazifalar orasida o'tyapti |
| 💤 / ❗ Kutayotgan | **Sizning e'tiboringiz kerak** — tasdiq yoki javob kutyapti |
| 💬 Speech bubble | Agent biror narsa aytyapti / so'rayapti |

Ovozли bildirishnomalar yoqilган bo'lsa, agent tugatganда yoki e'tibor so'raганда signal beradi.

---

## 5. Ofis + jamoa qanday birga ishlaydi

1. O'ng paneldagi **Agent**ga `/plan ...` bilan vazifa berasiz (LEAD).
2. LEAD ishни bo'lганда, `/agents` orqali subagent ochasiz — har biri ofisda alohida
   personaj bo'ladi.
3. Ofisga qarab, kim nima qilayotganини **jonli** ko'rasiz: CORE yozyapti, BREAKER o'qiyapti,
   GATE kutyapti...
4. Personaj ❗ holatда bo'lsa — o'ng panelга o'tib, uning savoliga javob berasiz.

---

## 6. Maslahatlar

- Personajлар soni = parallel ishlayotган agentлар soni. 5–7 tadan oshirmang — kuzatish
  qiyinlashadi va rate-limit tez tugaydi.
- Har personажga **aniq bitta rol** bering — chalkashlik kamayadi.
- Ofisни kichik boshlang (LEAD + CORE + FACE), keyin SHIELD/BREAKER/GATE/ROCKET qo'shing.

---

Ofis tayyor bo'lgach, `docs/SETUP.md` dagi birinchi `/plan` bilan sinov loyihasини boshlang. 🚀
