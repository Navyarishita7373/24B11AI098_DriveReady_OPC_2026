import csv
import logging
import os
import smtplib
from email.message import EmailMessage
from pathlib import Path

log = logging.getLogger("restaurant_bot")
BASE_DIR = Path(__file__).resolve().parent


def save_booking_csv(booking: dict) -> None:
    path = BASE_DIR / "data" / "booking_requests.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = ["customer_name", "guests", "date", "time", "notes", "status"]
    is_new = not path.exists()
    row = {**booking, "status": "pending_staff_review"}
    with path.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        if is_new:
            writer.writeheader()
        writer.writerow(row)


def append_booking_to_sheet(booking: dict) -> bool:
    sheet_id = os.getenv("SHEET_ID")
    credentials = os.getenv("GOOGLE_APPLICATION_CREDENTIALS", "credentials.json")
    if not sheet_id or not Path(credentials).exists():
        return False
    try:
        import gspread
        client = gspread.service_account(filename=credentials)
        sheet = client.open_by_key(sheet_id).sheet1
        sheet.append_row([
            booking.get("customer_name", ""),
            booking.get("guests", ""),
            booking.get("date", ""),
            booking.get("time", ""),
            booking.get("notes", ""),
            "pending_staff_review",
        ])
        log.info("Google Sheets: pending booking row added")
        return True
    except Exception:
        log.exception("Google Sheets append failed")
        return False


def save_approved_booking(booking: dict) -> str:
    if append_booking_to_sheet(booking):
        return "Google Sheets"
    save_booking_csv(booking)
    return "local CSV"


def send_owner_email(subject: str, body: str) -> bool:
    sender = os.getenv("GMAIL_ADDRESS")
    password = os.getenv("GMAIL_APP_PASSWORD")
    recipient = os.getenv("OWNER_EMAIL")
    if not all((sender, password, recipient)):
        return False
    message = EmailMessage()
    message["From"] = sender
    message["To"] = recipient
    message["Subject"] = subject
    message.set_content(body)
    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=20) as server:
            server.login(sender, password)
            server.send_message(message)
        log.info("Gmail notification sent")
        return True
    except Exception:
        log.exception("Gmail notification failed")
        return False
