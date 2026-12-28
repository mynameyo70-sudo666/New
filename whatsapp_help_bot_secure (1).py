"""
بوت تليجرام لمساعدة المستخدم على التعامل مع أرقام واتساب المزعجة.
التثبيت: pip install python-telegram-bot
التشغيل: python whatsapp_help_bot.mkfrky
سيطلب منك البرنامج توكن البوت عند التشغيل.
"""
import re
import logging
from getpass import getpass
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

OWNER_ID = 7530823591  # Telegram user ID الخاص بمالك البوت

def normalize_phone(text):
    value = re.sub(r"[ \\-()]", "", text.strip())
    return value if re.fullmatch(r"\\+[1-9]\\d{7,14}", value) else None

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "أهلاً بك. أرسل رقم واتساب بالصيغة الدولية مثل +201XXXXXXXXX. "
        "أتحقق من التنسيق وأرشدك للحظر والإبلاغ الرسمي. "
        "لا يمكن للبوت حظر حساب واتساب مباشرة."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "لحظر رقم: افتح المحادثة في واتساب، واضغط اسم جهة الاتصال، ثم اختر حظر. "
        "استخدم الإبلاغ فقط عند وجود سلوك مخالف حقيقي."
    )

async def handle_number(update: Update, context: ContextTypes.DEFAULT_TYPE):
    phone = normalize_phone(update.message.text or "")
    if not phone:
        await update.message.reply_text("صيغة غير صحيحة. استخدم الصيغة الدولية مثل +201XXXXXXXXX.")
        return
    await update.message.reply_text(
        f"تنسيق الرقم صحيح: {phone}\n"
        "هذا لا يؤكد أن الرقم مسجل على واتساب. لا أستطيع إرسال بلاغات آلية أو ضمان الحظر. "
        "يمكنك حظره أو الإبلاغ عنه من داخل تطبيق واتساب."
    )


async def owner_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != OWNER_ID:
        await update.message.reply_text("هذا الأمر مخصص لمالك البوت فقط.")
        return
    await update.message.reply_text(
        f"تم التعرف عليك كمالك البوت.\\nOwner ID: {OWNER_ID}"
    )


def main():
    token = "9026650900:AAERLf1k-nPuxwAKP5kbiPbYuLxQ64_9fzw"  # توكن قديم مُلغى؛ استبدله بتوكنك الجديد
    if not token:
        raise SystemExit("لم يتم إدخال توكن.")
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("owner", owner_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_number))
    logger.info("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
