
import os
from pathlib import Path

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

TOKEN = os.getenv("BOT_TOKEN")

WELCOME = (
    "⭐ WELCOME TO LUCKY STARS!\n\n"
    "👑 Добро пожаловать в Lucky Stars!\n\n"
    "🎁 Ежедневные бонусы\n"
    "🎮 Увлекательные мини-игры\n"
    "💎 Виртуальные монеты"
)


def main_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🎮 ИГРАТЬ", callback_data="play")]
    ])


def game_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🎁 Ежедневный бонус", callback_data="bonus")],
        [InlineKeyboardButton("🎲 Мини-игры", callback_data="games")],
        [InlineKeyboardButton("💎 Мои монеты", callback_data="coins")],
        [InlineKeyboardButton("⬅️ Назад", callback_data="back")]
    ])


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    image = Path("assets/lucky_stars.png")

    if image.exists():
        with image.open("rb") as photo:
            await update.message.reply_photo(
                photo=photo,
                caption=WELCOME,
                reply_markup=main_menu()
            )
    else:
        await update.message.reply_text(
            WELCOME,
            reply_markup=main_menu()
        )


async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "play":
        if query.message.photo:
            await query.edit_message_caption(
                caption="👑 LUCKY STARS — ИГРОВОЕ МЕНЮ",
                reply_markup=game_menu()
            )
        else:
            await query.edit_message_text(
                "👑 LUCKY STARS — ИГРОВОЕ МЕНЮ",
                reply_markup=game_menu()
            )

    elif query.data == "back":
        if query.message.photo:
            await query.edit_message_caption(
                caption=WELCOME,
                reply_markup=main_menu()
            )
        else:
            await query.edit_message_text(
                WELCOME,
                reply_markup=main_menu()
            )

    elif query.data == "bonus":
        await query.message.reply_text(
            "🎁 Ежедневные бонусы скоро появятся!"
        )

    elif query.data == "games":
        await query.message.reply_text(
            "🎲 Мини-игры скоро появятся!"
        )

    elif query.data == "coins":
        await query.message.reply_text(
            "💎 Твой баланс: 0 монет"
        )


def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN не настроен!")

    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))

    print("⭐ Lucky Stars запущен!")

    app.run_polling()


if __name__ == "__main__":
    main()
      
