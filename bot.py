import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))

running = False
target = 10000

def keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("▶️ تشغيل", callback_data="start"),
         InlineKeyboardButton("⏹ إيقاف", callback_data="stop")],
        [InlineKeyboardButton("📊 الإحصائيات", callback_data="stats")]
    ])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        return
    await update.message.reply_text(
        f"أهلاً بك في لوحة التحكم\nالهدف: {target}",
        reply_markup=keyboard()
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global running
    query = update.callback_query
    await query.answer()

    if query.from_user.id != ADMIN_ID:
        return

    if query.data == "start":
        running = True
        text = "✅ تم تشغيل لوحة التحكم"

    elif query.data == "stop":
        running = False
        text = "⏹ تم إيقاف لوحة التحكم"

    else:
        text = f"📊 الإحصائيات\nالحالة: {'يعمل' if running else 'متوقف'}\nالهدف: {target}\nالمتابعون المضافون: 0"

    await query.edit_message_text(text, reply_markup=keyboard())

def main():
    if not TOKEN or ADMIN_ID == 0:
        raise ValueError("أضف BOT_TOKEN و ADMIN_ID في إعدادات الاستضافة")

    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))
    app.run_polling()

if __name__ == "__main__":
    main()
