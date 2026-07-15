"""
Qalqon Bot — Telegram himoya boti (asosiy fayl).

Ishlatish:
  1. config.example.py -> config.py deb nusxalang, BOT_TOKEN qo'ying.
  2. pip install -r requirements.txt
  3. python bot.py

Shaxsiy chatда: silka/APK yuboring -> tekshirib beraman.
Gruppада (admin qilinsam): xavfli silka/APK'ni o'chираман + ogohlantираман.
"""

import os
import asyncio
import logging

from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import (
    Application, CommandHandler, MessageHandler, filters, ContextTypes
)

import scanner
import messages
import virustotal

# config.py (local ish uchun) ixtiyoriy — serverда muhit o'zgaruvchilari ishlatiladi.
try:
    import config
except ImportError:
    config = None


def _setting(name):
    """Sozlamani oladi: avval muhit o'zgaruvchisi (server), keyin config.py (local)."""
    val = os.environ.get(name)
    if val:
        return val
    return getattr(config, name, "") if config else ""


BOT_TOKEN = _setting("BOT_TOKEN")
VT_API_KEY = _setting("VT_API_KEY")
MAX_VT_FILE = 50 * 1024 * 1024  # 50 MB'дан katta faylni yuklab tekshirmaymiz

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(message)s", level=logging.INFO
)
log = logging.getLogger("qalqon")


def _is_group(update):
    return update.effective_chat.type in ("group", "supergroup")


async def _try_delete(message):
    """Xabarni o'chirishga urinadi (bot admin bo'lsa). Muvaffaqiyatni qaytaradi."""
    try:
        await message.delete()
        return True
    except Exception as e:
        log.warning("O'chirib bo'lmadi: %s", e)
        return False


# --- Buyruqlar ---

async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(messages.HELP, parse_mode=ParseMode.MARKDOWN)


async def cmd_tips(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(messages.SAFETY_TIPS, parse_mode=ParseMode.MARKDOWN)


async def cmd_scan(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Foydalanish: `/scan <silka>`", parse_mode=ParseMode.MARKDOWN)
        return
    result = scanner.scan_url(context.args[0])
    await _maybe_virustotal_url(result)
    await update.message.reply_text(
        messages.format_link_result(result),
        parse_mode=ParseMode.MARKDOWN, disable_web_page_preview=True
    )


# --- VirusTotal (ixtiyoriy) ---

async def _maybe_virustotal_url(result):
    if not VT_API_KEY or result.level == scanner.DANGEROUS:
        return
    vt = await asyncio.to_thread(virustotal.check_url, VT_API_KEY, result.target)
    if vt and vt[0]:
        result.add(5, vt[1])
        result.finalize()


# --- Xabarlarni kuzatish ---

async def on_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message
    if not msg or not (msg.text or msg.caption):
        return
    results = scanner.scan_text(msg.text or msg.caption)
    if not results:
        return
    worst = results[0]
    await _maybe_virustotal_url(worst)

    if _is_group(update):
        # Gruppада shovqinни kamaytirish uchun faqat XAVFLI holatда aralashamiz.
        if worst.level == scanner.DANGEROUS:
            deleted = await _try_delete(msg)
            mention = update.effective_user.mention_markdown() if update.effective_user else "Foydalanuvchi"
            await context.bot.send_message(
                update.effective_chat.id,
                messages.group_link_warning(worst, mention, deleted),
                parse_mode=ParseMode.MARKDOWN, disable_web_page_preview=True,
            )
    else:
        await msg.reply_text(
            messages.format_link_result(worst),
            parse_mode=ParseMode.MARKDOWN, disable_web_page_preview=True,
        )


async def on_document(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message
    doc = msg.document if msg else None
    if not doc:
        return
    name = (doc.file_name or "").lower()
    is_apk = name.endswith(".apk") or doc.mime_type == "application/vnd.android.package-archive"
    if not is_apk:
        return  # MVP: faqat APK. (Kelajakда .zip/.exe ham qo'shsa bo'ladi.)

    result = scanner.scan_apk(doc.file_name or "fayl.apk")

    # Ixtiyoriy: VT kaliti bo'lsa, faylni yuklab hash orqali tekshiramiz.
    if VT_API_KEY and doc.file_size and doc.file_size < MAX_VT_FILE:
        try:
            tg_file = await doc.get_file()
            data = bytes(await tg_file.download_as_bytearray())
            sha = scanner.sha256_of(data)
            result.reasons.append(f"SHA-256: {sha}")
            vt = await asyncio.to_thread(virustotal.check_hash, VT_API_KEY, sha)
            if vt and vt[0]:
                result.reasons.append(vt[1])
        except Exception as e:
            log.warning("APK VT tekshiruvi bajarilmadi: %s", e)

    if _is_group(update):
        deleted = await _try_delete(msg)
        mention = update.effective_user.mention_markdown() if update.effective_user else "Foydalanuvchi"
        await context.bot.send_message(
            update.effective_chat.id,
            messages.group_apk_warning(result, mention, deleted),
            parse_mode=ParseMode.MARKDOWN,
        )
    else:
        await msg.reply_text(messages.format_apk_result(result), parse_mode=ParseMode.MARKDOWN)


async def on_error(update, context):
    log.error("Xatolik: %s", context.error)


def main():
    if not BOT_TOKEN or BOT_TOKEN == "BU_YERGA_TOKEN":
        raise SystemExit(
            "❌ BOT_TOKEN topilmadi. Local ish uchun config.py'ga qo'ying, "
            "serverда esa BOT_TOKEN muhit o'zgaruvchisini o'rnating. Token: @BotFather."
        )

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler(["start", "help"], cmd_start))
    app.add_handler(CommandHandler("tips", cmd_tips))
    app.add_handler(CommandHandler("scan", cmd_scan))
    app.add_handler(MessageHandler(filters.Document.ALL, on_document))

    # Matn + (mavjud bo'lsa) rasm/vidео izohларини (caption) kuzatamiz.
    text_filter = filters.TEXT & ~filters.COMMAND
    caption_filter = getattr(filters, "CAPTION", None)
    if caption_filter is not None:
        text_filter = text_filter | caption_filter
    app.add_handler(MessageHandler(text_filter, on_text))
    app.add_error_handler(on_error)

    log.info("🛡️ Qalqon Bot ishga tushdi. To'xtatish: Ctrl+C")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
