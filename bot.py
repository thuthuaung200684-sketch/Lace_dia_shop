import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ConversationHandler, MessageHandler, ContextTypes, filters

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("lace-dia")
PRODUCT, GAME_ID, ZONE_ID, CONTACT = range(4)
PRODUCTS = ["Starlight Normal", "Starlight Premium", "MLBB Diamonds", "Weekly Pass"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to Lace Dia Shop 🖤\nChoose a product:\n" +
        "\n".join(f"{i+1}. {p}" for i, p in enumerate(PRODUCTS)) +
        "\n\nSend the number (1-4)."
    )
    return PRODUCT

async def product(update: Update, context: ContextTypes.DEFAULT_TYPE):
    raw = update.message.text.strip()
    if not raw.isdigit() or not 1 <= int(raw) <= len(PRODUCTS):
        await update.message.reply_text("Please send a number from 1 to 4.")
        return PRODUCT
    context.user_data["product"] = PRODUCTS[int(raw)-1]
    await update.message.reply_text("Enter your MLBB Game ID:")
    return GAME_ID

async def game_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["game_id"] = update.message.text.strip()
    await update.message.reply_text("Enter your Zone ID:")
    return ZONE_ID

async def zone_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["zone_id"] = update.message.text.strip()
    await update.message.reply_text("Enter your Telegram username or contact:")
    return CONTACT

async def contact(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["contact"] = update.message.text.strip()
    admin_id = os.getenv("ADMIN_CHAT_ID")
    summary = (
        "NEW LACE DIA ORDER REQUEST\\n"
        f"Product: {context.user_data['product']}\\n"
        f"Game ID: {context.user_data['game_id']}\\n"
        f"Zone ID: {context.user_data['zone_id']}\\n"
        f"Contact: {context.user_data['contact']}\\n"
        f"Telegram user ID: {update.effective_user.id}\\n"
        "Status: PENDING MANUAL REVIEW"
    )
    if admin_id:
        await context.bot.send_message(chat_id=int(admin_id), text=summary)
    await update.message.reply_text(
        "Your order request has been received. Status: Pending review.\\n"
        "Payment is not confirmed and delivery is not automatic in this starter bot."
    )
    return ConversationHandler.END

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Order request cancelled.")
    return ConversationHandler.END

def main():
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise RuntimeError("Set BOT_TOKEN in your environment.")
    app = Application.builder().token(token).build()
    conv = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            PRODUCT: [MessageHandler(filters.TEXT & ~filters.COMMAND, product)],
            GAME_ID: [MessageHandler(filters.TEXT & ~filters.COMMAND, game_id)],
            ZONE_ID: [MessageHandler(filters.TEXT & ~filters.COMMAND, zone_id)],
            CONTACT: [MessageHandler(filters.TEXT & ~filters.COMMAND, contact)],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
    )
    app.add_handler(conv)
    app.run_polling()

if __name__ == "__main__":
    main()
