from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = "8984968889:AAE-N_csTQfgExAW9SDcVOlBTiZcP9oNa0A"


# ===== START =====
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "👋 أهلاً بك في *منصة منارة لتقصي الأخبار*\n\n"
        "🔍 اختر الخدمة التي تريدها:"
    )

    keyboard = [
        [InlineKeyboardButton("📰 تحقق من خبر", callback_data="news")],
        [InlineKeyboardButton("🖼️ تحقق من صورة", callback_data="image")],
        [InlineKeyboardButton("🎥 تحقق من فيديو", callback_data="video")],
        [InlineKeyboardButton("✍️ صياغة خبر", callback_data="rewrite")]
    ]

    await update.message.reply_text(
        text,
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode="Markdown"
    )


# ===== BUTTON HANDLER =====
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    choice = query.data
    context.user_data["action"] = choice  # نحفظ اختيار المستخدم

    if choice == "news":
        msg = "📰 أرسل الآن نص الخبر أو الرابط للتحقق منه."
    elif choice == "image":
        msg = "🖼️ أرسل الصورة للتحقق منها."
    elif choice == "video":
        msg = "🎥 أرسل رابط الفيديو أو الملف."
    elif choice == "rewrite":
        msg = "✍️ أرسل الخبر الذي تريد إعادة صياغته."

    await query.edit_message_text(msg)


# ===== USER MESSAGE HANDLER =====
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    action = context.user_data.get("action")

    user_text = update.message.text

    # ===== NEWS CHECK =====
    if action == "news":
        result = f"🔍 تم تحليل الخبر:\n\n'{user_text}'\n\n🧠 النتيجة: (Demo) الخبر يحتاج تحقق من مصادر متعددة."
    
    # ===== IMAGE CHECK =====
    elif action == "image":
        result = "🖼️ تم استلام الصورة.\n🔎 جاري فحصها (Demo: لا يوجد تحليل حقيقي بعد)."

    # ===== VIDEO CHECK =====
    elif action == "video":
        result = f"🎥 تم استلام الفيديو:\n{user_text}\n\n🔎 جاري التحليل (Demo)."

    # ===== REWRITE =====
    elif action == "rewrite":
        result = (
            "✍️ إعادة الصياغة:\n\n"
            f"{user_text}\n\n"
            "📰 الصياغة الصحفية: (Demo) سيتم تحويل النص لأسلوب صحفي احترافي."
        )

    else:
        result = "⚠️ اختر خدمة أولاً من /start"

    await update.message.reply_text(result)


# ===== APP =====
app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button_handler))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

app.run_polling()