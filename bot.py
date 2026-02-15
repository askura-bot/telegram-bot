print("BOT STARTED")

import os
import logging
from datetime import datetime

import gspread
from pytz import timezone
from google.oauth2.service_account import Credentials
from telegram.ext import ApplicationBuilder, MessageHandler, filters
from dotenv import load_dotenv

# =========================
# LOAD ENV
# =========================
load_dotenv()

TOKEN = os.getenv("TOKEN")
SHEET_ID = os.getenv("SHEET_ID")
CREDS_FILE = os.getenv("CREDS_FILE", "credentials.json")
TIMEZONE = timezone("Asia/Jakarta")

if not TOKEN or not SHEET_ID:
    raise ValueError("TOKEN atau SHEET_ID tidak ditemukan di .env")

HEADER = [
    "Message ID",
    "User ID",
    "Username",
    "Pesan",
    "Waktu Kirim",
    "Edited",
    "Waktu Edit"
]

# =========================
# LOGGING
# =========================
logging.basicConfig(
    filename="bot.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Bot starting...")

# =========================
# GOOGLE SHEETS
# =========================
def init_sheet():
    scope = ["https://www.googleapis.com/auth/spreadsheets"]
    creds = Credentials.from_service_account_file(CREDS_FILE, scopes=scope)
    client = gspread.authorize(creds)
    sheet = client.open_by_key(SHEET_ID).sheet1

    if not sheet.row_values(1):
        sheet.insert_row(HEADER, 1)
        logging.info("Header created")

    return sheet


sheet = init_sheet()

# =========================
# UTILITIES
# =========================
def find_message_row(message_id: int):
    ids = sheet.col_values(1)
    for idx, existing_id in enumerate(ids, start=1):
        if existing_id == str(message_id):
            return idx
    return None


def now_wib(dt: datetime):
    return dt.astimezone(TIMEZONE).strftime("%Y-%m-%d %H:%M:%S")


def update_message_row(row_index, text, waktu_kirim, edited=False, edit_time=""):
    sheet.update(
        f"D{row_index}:G{row_index}",
        [[
            text,
            waktu_kirim,
            "TRUE" if edited else "FALSE",
            edit_time
        ]]
    )

# =========================
# HANDLERS
# =========================
async def new_message(update, context):
    msg = update.message
    if not msg or not msg.text:
        return

    row_index = find_message_row(msg.message_id)

    row = [
        str(msg.message_id),
        str(msg.from_user.id),
        msg.from_user.username or "(no username)",
        msg.text,
        now_wib(msg.date),
        "FALSE",
        ""
    ]

    if row_index:
        sheet.update(f"A{row_index}:G{row_index}", [row])
        logging.info(f"Message refreshed: {msg.message_id}")
    else:
        sheet.append_row(row)
        logging.info(f"New message saved: {msg.message_id}")


async def edited_message(update, context):
    msg = update.edited_message
    if not msg or not msg.text:
        return

    logging.info(f"EDIT DETECTED: {msg.message_id}")

    row_index = find_message_row(msg.message_id)
    edit_time = now_wib(msg.edit_date or msg.date)

    if row_index:
        waktu_kirim = sheet.cell(row_index, 5).value

        update_message_row(
            row_index=row_index,
            text=msg.text,
            waktu_kirim=waktu_kirim,
            edited=True,
            edit_time=edit_time
        )

        logging.info(f"Message updated correctly: {msg.message_id}")

# =========================
# MAIN
# =========================
def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND & ~filters.UpdateType.EDITED_MESSAGE,
            new_message
        )
    )

    app.add_handler(
        MessageHandler(filters.UpdateType.EDITED_MESSAGE, edited_message)
    )

    logging.info("Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()