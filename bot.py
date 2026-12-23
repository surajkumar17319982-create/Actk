import logging
import os
import time
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.error import TelegramError
from telegram.ext import Application, CallbackQueryHandler, CommandHandler, ContextTypes

logging.basicConfig(
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    level=logging.INFO,
)
log = logging.getLogger("safe-gate-bot")
STARTED_AT = time.monotonic()
BOT_TOKEN = os.environ.get("BOT_TOKEN", "").strip()
GROUP_USERNAME = os.environ.get("GROUP_USERNAME", "@ddos_games").strip()
GROUP_LINK = os.environ.get("GROUP_LINK", "https://t.me/ddos_games").strip()


def join_markup() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Join the group", url=GROUP_LINK)],
        [InlineKeyboardButton("I joined — verify", callback_data="verify")],
    ])


async def is_member(user_id: int, context: ContextTypes.DEFAULT_TYPE) -> bool:
    try:
        member = await context.bot.get_chat_member(chat_id=GROUP_USERNAME, user_id=user_id)
        return member.status in ("creator", "administrator", "member") or (
            member.status == "restricted" and getattr(member, "is_member", False)
        )
    except TelegramError as exc:
        log.warning("Membership lookup failed: %s", exc)
        return False


async def send_gate(update: Update) -> None:
    message = update.effective_message
    if message:
        await message.reply_text(
            "Pehle hamara Telegram group join karein, phir Verify dabayein.",
            reply_markup=join_markup(),
        )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.effective_user:
        return
    if not await is_member(update.effective_user.id, context):
        await send_gate(update)
        return
    await update.effective_message.reply_text(
        "Welcome! Membership verify ho gayi.\n\n"
        "Commands: /help, /status, /demo\n"
        "Note: Demo sirf text simulation hai; koi network attack ya traffic nahi chalata."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.effective_user:
        return
    if not await is_member(update.effective_user.id, context):
        await send_gate(update)
        return
    await update.effective_message.reply_text(
        "Available safe commands:\n"
        "/status — bot status aur uptime\n"
        "/demo — harmless, clearly labeled simulated output\n"
        "/help — yeh madad\n\n"
        "Bot real flood, bypass, amplification, credit-drain, ya kisi target par attack nahi karta."
    )


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.effective_user:
        return
    if not await is_member(update.effective_user.id, context):
        await send_gate(update)
        return
    seconds = int(time.monotonic() - STARTED_AT)
    hours, rem = divmod(seconds, 3600)
    minutes, secs = divmod(rem, 60)
    await update.effective_message.reply_text(
        f"Bot online\nUptime: {hours}h {minutes}m {secs}s\nMode: Safe demo only"
    )


async def demo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.effective_user:
        return
    if not await is_member(update.effective_user.id, context):
        await send_gate(update)
        return
    await update.effective_message.reply_text(
        "DEMO MODE — SIMULATED OUTPUT ONLY\n"
        "[demo] Request accepted\n"
        "[demo] Progress: 25% ... 60% ... 100%\n"
        "[demo] Finished — no packets sent, no target contacted."
    )


async def verify_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    if not query or not query.from_user:
        return
    await query.answer()
    if await is_member(query.from_user.id, context):
        await query.edit_message_text(
            "Membership verify ho gayi. Ab /help ya /status bhejein."
        )
    else:
        await query.answer(
            "Abhi membership nahi dikh rahi. Join karke dobara try karein.",
            show_alert=True,
        )


def main() -> None:
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN environment variable is required")
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CommandHandler("demo", demo))
    app.add_handler(CallbackQueryHandler(verify_callback, pattern="^verify$"))
    log.info("Starting safe join-gated bot for %s", GROUP_USERNAME)
    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
