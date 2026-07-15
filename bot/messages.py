"""Qalqon Bot — o'zbekcha xabarlar (foydalanuvchiga ko'rinadigan matnlar)."""

from scanner import SAFE, SUSPICIOUS, DANGEROUS

LEVEL_LABEL = {
    SAFE: "🟢 XAVFSIZ",
    SUSPICIOUS: "🟡 SHUBHALI",
    DANGEROUS: "🔴 XAVFLI",
}

HELP = (
    "🛡️ *Qalqon Bot* — Telegram himoya boti\n\n"
    "Men soxta APK fayllar va fishing (aldov) silkalarni aniqlab beraman.\n\n"
    "*Shaxsiy chatда:*\n"
    "• Shubhali silkani menга yuboring — tekshirib beraman.\n"
    "• Yoki `/scan <silka>` deb yozing.\n\n"
    "*Gruppада:*\n"
    "• Meni gruppага admin qilib qo'shing.\n"
    "• Kimдир xavfli silka yoки APK yuborса — men uni *o'chираман* va "
    "hammани ogohlantираман.\n\n"
    "⚠️ *Eslatма:* men telefоngа o'rnатилган virusни tozaлай olmayman — "
    "faqat *bosишдan OLDIN* to'saман. Ilovаларни FAQAT Google Play'дан o'rnатинг!"
)

SAFETY_TIPS = (
    "✅ *Xavfsizlik qoidalari:*\n"
    "1. Chatда kelган *APK* fayllarни HECH QACHON o'rnатманг.\n"
    "2. Ilovаларни faqat *Google Play* / *App Store*'dан yuklаng.\n"
    "3. Bank/karta ma'lumоtini hech kimга, hech qандай silkага kiritmang.\n"
    "4. \"Sovrin yutdingiz\", \"kartаngizни tasdiqлang\" — bularга ishonманг.\n"
    "5. SMS'даги *kodни (OTP)* hech kimга aytманg — bank ham so'raмaydi.\n"
    "6. Silka ustигa bosishдан oldин domenини tekshиринg (click.uz ✅ / click-uz.top ❌)."
)


def _reasons_block(result):
    return "\n".join(f"• {r}" for r in result.reasons) if result.reasons else "• —"


def _safe(text):
    """Markdown kodли blok ичида buzilмаsлиги uchun backtick'ni olib tashlaydi."""
    return str(text).replace("`", "'")


def format_link_result(result):
    """Shaxsiy chatда silka natijasi."""
    label = LEVEL_LABEL[result.level]
    head = f"{label}\n🔗 `{_safe(result.target)}`\n\n*Sabab:*\n{_reasons_block(result)}"
    if result.level == DANGEROUS:
        head += "\n\n❌ *Bu silkага BOSMANG!*"
    elif result.level == SUSPICIOUS:
        head += "\n\n⚠️ *Ehtiyot bo'ling.* Ishonchингиз komил bo'lmаса, ochманг."
    else:
        head += "\n\n👍 Xavf belgилари topилмади. Baribир ehtiyot bo'ling."
    return head


def group_link_warning(result, user_mention, deleted):
    """Gruppада xavfli silka topилганда ogohlantириш."""
    status = "🗑️ Xabар o'chирилди." if deleted else "⚠️ (Xabарни o'chира olmadим — meni admin qилинг.)"
    return (
        f"🔴 *DIQQAT — XAVFLI SILKA!*\n\n"
        f"{user_mention} yuborган silka firibгарлик belgиларига ega:\n"
        f"{_reasons_block(result)}\n\n"
        f"❌ *Hech kim bosмасин!*\n{status}"
    )


def group_apk_warning(result, user_mention, deleted):
    """Gruppада APK topилганда ogohlantириш."""
    status = "🗑️ Fayl o'chирилди." if deleted else "⚠️ (Faylni o'chира olmadим — meni admin qилинг.)"
    return (
        f"🔴 *DIQQAT — XAVFLI APK FAYL!*\n\n"
        f"{user_mention} APK fayl yubordи. Bunday fayllар telefоnни zararлаб, "
        f"bank kartаларини bo'shатиши mumkин.\n\n"
        f"❌ *HECH KIM O'RNATМАSИN!* Ilovалар faqat Google Play'дан.\n{status}"
    )


def format_apk_result(result):
    """Shaxsiy chatда APK natijasi."""
    return (
        f"🔴 *XAVFLI — APK FAYL*\n📄 `{_safe(result.target)}`\n\n"
        f"{_reasons_block(result)}\n\n"
        f"❌ *Bu faylни o'rnатманг!* Haqiqий ilovалар Google Play'да bo'ladи."
    )
