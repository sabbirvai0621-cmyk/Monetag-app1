from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, CommandHandler, CallbackContext, CallbackQueryHandler

TOKEN = "8133990535:AAFwkH4IHqT83ZoBjsQORoxKcGmuSvuNo3A"
MONETAG_LINK = "https://omg10.com/4/10950610"

user_balance = {}

def start(update: Update, context: CallbackContext):
    user_id = update.effective_user.id
    if user_id not in user_balance:
        user_balance[user_id] = 0

    keyboard = [
        [InlineKeyboardButton("💵 Watch Ads", callback_data="watch")],
        [InlineKeyboardButton("👥 Refer & Earn", callback_data="refer")],
        [InlineKeyboardButton("💰 Balance", callback_data="balance")],
        [InlineKeyboardButton("💳 Withdraw", callback_data="withdraw")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    update.message.reply_text(
        "🔥 Welcome to Earning Bot!\nEarn money by watching ads & referring friends.",
        reply_markup=reply_markup
    )

def button(update: Update, context: CallbackContext):
    query = update.callback_query
    user_id = query.from_user.id
    query.answer()

    if query.data == "watch":
        user_balance[user_id] += 5
        query.edit_message_text(
            f"🎯 Click below to watch ads and earn!\n\n{MONETAG_LINK}\n\nYou earned 5 points!"
        )

    elif query.data == "balance":
        balance = user_balance.get(user_id, 0)
        query.edit_message_text(f"💰 Your Balance: {balance} Points")

    elif query.data == "refer":
        ref_link = f"https://t.me/YOUR_BOT_USERNAME?start={user_id}"
        query.edit_message_text(f"👥 Share this link:\n{ref_link}\nEarn 10% from referrals!")

    elif query.data == "withdraw":
        balance = user_balance.get(user_id, 0)
        if balance >= 100:
            query.edit_message_text("✅ Withdrawal request sent!")
        else:
            query.edit_message_text("❌ Minimum 100 points required to withdraw.")

def main():
    updater = Updater(TOKEN)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CallbackQueryHandler(button))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()