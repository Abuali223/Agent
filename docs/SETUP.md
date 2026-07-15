# 🛠️ O'rnatish qo'llanmasi — Antigravity Strike Team

Bu qo'llanma sizga Google Antigravity + Claude + Pixel Agents yordamida dasturchi-agentlar
jamoasini **noldan ishga tushirishni** o'rgatadi.

---

## 0. Kerakli narsalar

- **Google Antigravity IDE** o'rnatilgan (bepul, VS Code asosidagi).
- Antigravity ichida **Claude modeli** tanlangan (masalan, *Claude Opus 4.6 / Sonnet 4.5*).
  To'lov Google orqali ketadi, haftalik limit bor.
- **Pixel Agents** kengaytmasi (ixtiyoriy, lekin "ofis" uchun kerak).

---

## 1. Loyihani ochish

1. Antigravity IDE'ni oching.
2. **File → Open Folder** → shu `Agent` papkasini tanlang.
3. Tamom. Antigravity ochilганda **`AGENTS.md`** faylini va **`.agent/`** papkasidagi
   qoidalar/workflow/skill'larni **avtomatik o'qiydi** (v1.20.3+). Endi barcha agentlar
   jamoa qoidalariga bo'ysunadi.

> **Tekshiruv:** Settings → Agent bo'limida **"Load nested AGENTS.md files"** ni yoqing —
> shunda ichki papkalardagi qoidalar ham o'qiladi.

---

## 2. ⚠️ Avvalgi xato: "Pixel Agents" ni terminalga yozmang

Agar siz terminalда `Pixel Agents` deb yozsangiz, PowerShell xato beradi:

```
Pixel : Имя "Pixel" не распознано как имя командлета...
```

Chunki **Pixel Agents — terminal buyrug'i emas**, balki panel/kengaytma. To'g'ri yo'l:

- Pastki paneldagi **"Pixel Agents"** tab'ini (Terminal, Ports yonida) **sichqoncha bilan
  bosing**. Ofis oynasi ochiladi.
- Batafsil: **`docs/PIXEL-OFFICE.md`**.

---

## 3. Agentga vazifa berish (o'ng panel)

Haqiqiy ishni **o'ng tomondagi "Agent" paneli** bajaradi:

1. Model **Claude** ekanligiga ishonch hosil qiling.
2. **"Ask anything…"** maydoniga vazifa yozing (yoki **Ctrl + L**).
3. Ish oqimini `/` bilan chaqiring. Masalan:

   ```
   /plan Oddiy "todo" veb-ilova yozamiz: vazifa qo'shish, o'chirish, belgilash
   ```

Agent avval **reja** tuzadi (LEAD roli), siz tasdiqlaysiz, keyin quramiz.

---

## 4. Ish oqimlari (workflows) — buyruqlar

`/` yozib, quyidagilarni chaqirasiz:

| Buyruq | Nima qiladi | Kim |
|---|---|---|
| `/plan` | Vazifani rejaga aylantiradi | LEAD |
| `/build-feature` | Funksiyani boshdan-oxir quradi (test + review bilan) | CORE, FACE |
| `/fix-bug` | Xatoni takrorlaydi, tuzatadi, test-qalqon qo'yadi | BREAKER, CORE |
| `/review` | Kodni sifat darvozasidan o'tkazadi | GATE |
| `/ship` | Build, test, relisga tayyorlaydi | ROCKET |
| `/security-audit` | Xavfsizlik auditi (himoya) | SHIELD |

**Odatiy oqim:** `/plan` → tasdiqlash → `/build-feature` → `/review` → `/ship`.

---

## 5. Parallel jamoa (subagentlar)

Katta vazifada bir nechta agentni parallel ishlating:

1. LEAD reja tuzib, ishni bo'laklarga bo'ladi.
2. Antigravity Agent Manager / `/agents` orqali har rol uchun **alohida subagent** ochasiz
   (masalan, biri backend, biri frontend).
3. Har biri o'z bo'lagini bajaradi va qisqa hisobot qaytaradi; LEAD ularni birlashtiradi.

Pixel Agents ofisida har bir subagent alohida personaj bo'lib ko'rinadi.

---

## 6. Muhim: xotira sessiyalar orasida o'chadi

Antigravity agentlari har sessiyada **toza** boshlanadi (Claude Code'dan farqi shu). Agar
agentga loyiha haqida biror muhim narsani o'rgatgan bo'lsangiz — uni **`.agent/rules/`**
ichidagi mos faylga **yozib qo'ying**, aks holda keyingi sessiyada unutiladi.

---

## 7. Papka nomlari haqida eslatma (`.agent` vs `.agents`)

- Antigravity **runtime**'da **`.agent/`** (bitta "s"siz) papkasini o'qiydi:
  `rules/`, `workflows/`, `skills/`. Shu to'plam aynan shunday tuzilgan.
- Ba'zi manba/asboblar `.agents/skills/` (qo'sh) ishlatadi — u statik joylashuv bo'lib,
  runtime uchun `.agent/skills/` ga ko'chirish kerak bo'lishi mumkin.
- Agar sizning Antigravity versiyangiz boshqacha joyni kutsa, papkani mos ravishda
  nomlang — ichidagi mazmun o'zgarmaydi.

---

## 8. Keyingi qadam

1. `docs/AGENT-ROLES.md` — jamoa a'zolarini o'qing.
2. `docs/PIXEL-OFFICE.md` — ofisni sozlang.
3. Birinchi `/plan` bilan sinov loyihasini boshlang.

Savol yoki muammo bo'lsa — menga yozing, birga hal qilamiz. 🚀
