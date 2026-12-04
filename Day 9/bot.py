import asyncio
import logging
import os
import sys
import uuid
from pathlib import Path

from dotenv import load_dotenv
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

# Reuse the Day 8 Gemini + LangGraph restaurant agents.
ROOT = Path(__file__).resolve().parent
DAY8_DIR = ROOT.parent / "Day 8"
sys.path.insert(0, str(DAY8_DIR))
load_dotenv(ROOT / ".env")

from graph import run_request  # noqa: E402
from models import get_llm  # noqa: E402
from integrations import save_approved_booking, send_owner_email  # noqa: E402

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[logging.FileHandler(ROOT / "team.log", encoding="utf-8"), logging.StreamHandler()],
)
logging.getLogger("httpx").setLevel(logging.WARNING)
log = logging.getLogger("restaurant_bot")

OWNER_CHAT_ID = int(os.getenv("OWNER_CHAT_ID", "0"))
pending_requests: dict[str, dict] = {}


def is_owner(chat_id: int) -> bool:
    return OWNER_CHAT_ID != 0 and chat_id == OWNER_CHAT_ID


def make_booking_message(booking: dict) -> str:
    return (
        "New table request\n"
        f"Name: {booking.get('customer_name', 'Not provided')}\n"
        f"Guests: {booking.get('guests', 'Not provided')}\n"
        f"Date: {booking.get('date', 'Not provided')}\n"
        f"Time: {booking.get('time', 'Not provided')}\n"
        f"Notes: {booking.get('notes', '')}\n\n"
        "This is a request only. No table is confirmed."
    )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.effective_message.reply_text(
        "Welcome to Sweet Crumbs Restaurant Assistant!\n"
        "Ask me about our menu, prices, opening hours or restaurant policies. "
        "You can also send a table request. Staff must review every request."
    )


async def myid(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.effective_message.reply_text(
        f"Your Telegram chat ID is: {update.effective_chat.id}\n"
        "Only the configured owner chat ID can approve or decline requests."
    )


async def owner_draft(message: str) -> str:
    prompt = [
        ("system", "You write concise, friendly social posts for a restaurant. "
                   "Do not invent prices, discounts, events or offers. "
                   "If the owner has not supplied an offer, keep the post general."),
        ("human", message),
    ]
    response = await asyncio.to_thread(get_llm().invoke, prompt)
    return str(response.content)


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    chat_id = update.effective_chat.id
    customer_text = (update.effective_message.text or "").strip()
    if not customer_text:
        return

    owner = is_owner(chat_id)
    log.info("Incoming Telegram message from %s", "owner" if owner else "customer")

    # Owner-only marketing drafts. A customer typing 'owner:' cannot gain privileges.
    if owner and customer_text.lower().startswith(("post:", "offer:", "promotion:")):
        draft = await owner_draft(customer_text.split(":", 1)[1].strip())
        await update.effective_message.reply_text("Draft for owner review:\n" + draft)
        return

    try:
        result = await asyncio.to_thread(run_request, customer_text)
    except Exception:
        log.exception("Restaurant agent workflow failed")
        await update.effective_message.reply_text(
            "Sorry, I couldn't process that right now. Please try again shortly."
        )
        return

    reply = result.get("final_reply", "Thanks for messaging us. Staff can help with your request.")
    booking = result.get("booking")

    if booking:
        request_id = str(uuid.uuid4())
        pending_requests[request_id] = {
            "customer_chat_id": chat_id,
            "booking": booking,
        }
        keyboard = InlineKeyboardMarkup([[
            InlineKeyboardButton("Approve", callback_data=f"approve|{request_id}"),
            InlineKeyboardButton("Decline", callback_data=f"decline|{request_id}"),
        ]])
        owner_chat = OWNER_CHAT_ID
        if not owner_chat:
            log.error("OWNER_CHAT_ID is not configured; cannot forward booking request")
            await update.effective_message.reply_text(
                "Your table request details were prepared, but staff notification is not configured. "
                "Please contact the restaurant directly. No table is confirmed."
            )
            pending_requests.pop(request_id, None)
            return

        try:
            await context.bot.send_message(
                chat_id=owner_chat,
                text=make_booking_message(booking),
                reply_markup=keyboard,
            )
            await update.effective_message.reply_text(
                reply + "\n\nYour table request has been sent to the restaurant for staff review. "
                "It is not confirmed yet."
            )
            await asyncio.to_thread(
                send_owner_email,
                "New restaurant table request",
                make_booking_message(booking),
            )
        except Exception:
            log.exception("Could not notify owner in Telegram")
            pending_requests.pop(request_id, None)
            await update.effective_message.reply_text(
                "We couldn't reach the restaurant staff just now. Please contact the restaurant directly."
            )
        return

    await update.effective_message.reply_text(reply)


async def handle_approval(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    if not is_owner(query.from_user.id):
        await query.answer("Only the configured restaurant owner can use these buttons.", show_alert=True)
        return
    await query.answer()

    try:
        action, request_id = query.data.split("|", 1)
    except (AttributeError, ValueError):
        await query.edit_message_text("Invalid request action.")
        return

    request = pending_requests.pop(request_id, None)
    if request is None:
        await query.edit_message_text((query.message.text or "") + "\n\nAlready handled or bot restarted.")
        return

    customer_chat_id = request["customer_chat_id"]
    booking = request["booking"]

    if action == "approve":
        try:
            destination = save_approved_booking(booking)
            status = (
                "Your table request has been approved by staff and saved for follow-up. "
                "Please wait for the restaurant to contact you to confirm availability. "
                "This bot does not confirm a table."
            )
            await query.edit_message_text((query.message.text or "") + f"\n\nApproved for follow-up ({destination}).")
            await context.bot.send_message(chat_id=customer_chat_id, text=status)
            log.info("Booking request approved for follow-up")
        except Exception:
            log.exception("Could not save approved booking request")
            pending_requests[request_id] = request
            await query.edit_message_text((query.message.text or "") + "\n\nSave failed. Please retry or contact staff.")
            return
    elif action == "decline":
        await query.edit_message_text((query.message.text or "") + "\n\nDeclined by staff.")
        await context.bot.send_message(
            chat_id=customer_chat_id,
            text="Sorry, the restaurant cannot accept this table request at the moment. Please contact staff for help.",
        )
        log.info("Booking request declined")
    else:
        pending_requests[request_id] = request
        await query.edit_message_text("Unknown action. The request remains pending.")


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    log.exception("Unhandled Telegram bot error", exc_info=context.error)


def main() -> None:
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN is missing. Add it to Day 9/.env.")
    if not os.getenv("GOOGLE_API_KEY"):
        raise RuntimeError("GOOGLE_API_KEY is missing. Add it to Day 9/.env.")
    if OWNER_CHAT_ID == 0:
        raise RuntimeError("OWNER_CHAT_ID is missing. Run /myid and configure it in .env.")

    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("myid", myid))
    app.add_handler(CallbackQueryHandler(handle_approval, pattern=r"^(approve|decline)\|"))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.add_error_handler(error_handler)
    log.info("Restaurant Telegram bot started")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
