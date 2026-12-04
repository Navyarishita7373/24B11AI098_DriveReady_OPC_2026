# Day 9 - Restaurant Telegram AI Bot

**Customer messaging. Owner approval. Smarter restaurant operations.**

This project extends the Day 8 Restaurant AI Workforce into Telegram. Customers can ask restaurant FAQs, check the sample menu and prices, and submit table-booking requests. The existing Day 8 Gemini + LangGraph workflow handles the FAQ/menu/booking agents. A Telegram bot delivers the conversation and sends booking requests to the configured owner for approval.

## What it does

- `/start` welcomes customers and explains the bot.
- `/myid` displays the Telegram chat ID so the owner can configure `OWNER_CHAT_ID`.
- Customer text is passed to the Day 8 multi-agent workflow.
- For a structured booking request, the bot sends the details to the owner with **Approve** and **Decline** buttons.
- Only the Telegram account whose numeric chat ID matches `OWNER_CHAT_ID` can use the approval buttons or owner-only drafting commands.
- Approved requests are saved to a local CSV and, when configured, Google Sheets.
- Optional Gmail SMTP sends an email notification to the restaurant owner.
- A team activity log records requests and approval actions.

A saved booking is labelled **pending staff review**. The demo does not check live table availability and does not confirm a reservation. The owner approval action is a classroom demo, not a complete production authentication system.

## Project structure

```text
Day 9/
  bot.py
  integrations.py
  requirements.txt
  .env.example
  .gitignore
  README.md
  tests/
    test_helpers.py
  data/                 # created locally; ignored by Git
  team.log              # created locally; ignored by Git
  credentials.json      # optional Google service-account file; never commit
  .venv/                # local virtual environment; ignored by Git
  ../Day 8/             # existing Gemini/LangGraph agents used by this bot
```

## 1. Create a Telegram bot

1. Open Telegram and search for the official **@BotFather** account.
2. Send `/newbot`, choose a display name and a unique username.
3. Copy the bot token into your local `.env` file as `TELEGRAM_BOT_TOKEN`.
4. Open a chat with your new bot and send `/start`.
5. Run the project and send `/myid`. Copy the numeric chat ID.
6. Put that ID in `OWNER_CHAT_ID` in `.env`. The owner must start the bot at least once so the bot can message them.

Never share your bot token or commit it to GitHub.

## 2. Windows PowerShell setup

Open PowerShell in the `Day 9` folder:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
Copy-Item .env.example .env
python -m pip install -r requirements.txt
python -m pip check
```

Edit `.env` and set:

```env
GOOGLE_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.0-flash
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
OWNER_CHAT_ID=your_numeric_telegram_chat_id
OWNER_EMAIL=
GMAIL_ADDRESS=
GMAIL_APP_PASSWORD=
SHEET_ID=
GOOGLE_APPLICATION_CREDENTIALS=credentials.json
```

The bot imports the existing Day 8 workflow from the sibling `Day 8` folder. Keep both folders inside the same repository layout. The Day 8 `.env` loader reads the `.env` in the Day 9 working directory when the bot starts.

## 3. Optional Gmail notification

To enable owner email notifications:

1. Use a dedicated Gmail account for the demo.
2. Enable Google 2-Step Verification.
3. Create a Google App Password.
4. Set `GMAIL_ADDRESS`, `GMAIL_APP_PASSWORD` and `OWNER_EMAIL` in `.env`.

The app password is a secret. Do not paste it into source code, screenshots, messages or GitHub. Email failures are logged and do not cancel the Telegram workflow.

## 4. Optional Google Sheets logging

1. Create a Google Cloud service account and enable the Google Sheets API.
2. Download its JSON key and save it locally as `credentials.json` in this folder.
3. Share the target Google Sheet with the service-account email address as an editor.
4. Put the spreadsheet ID in `SHEET_ID` and the JSON path in `GOOGLE_APPLICATION_CREDENTIALS`.

If Sheets is not configured or an append fails, the approved request is saved to `data/booking_requests.csv`. Never upload `credentials.json`.

## 5. Run the bot

From the `Day 9` folder, with the virtual environment active:

```powershell
python bot.py
```

Keep the terminal running while testing Telegram. Press Ctrl+C to stop polling.

## 6. Try these Telegram messages

- `What are your opening hours?`
- `Show me the menu and chocolate cake price`
- `I am Ravi. Please request a table for 4 people on 24 December at 7 PM`

When a booking request is extracted, the customer receives a message saying it is waiting for staff review. The owner receives an approval card. Press **Approve** to save the request as pending staff review, or **Decline** to reject it. The customer receives the resulting status message.

Owner-only example:
- `post: Write a short Instagram post about our weekend special. Do not invent prices or offers.`

The bot recognizes owner-only commands based on the configured Telegram chat ID, not on a typed `owner:` prefix.

## 7. Test

```powershell
python -m pytest -v
```

These tests cover local helper functions and do not call Telegram, Gemini, Gmail or Google Sheets. Live integration testing requires your own credentials and an internet connection.

## Safety, privacy and limitations

- Use fictional test names and booking details only.
- The menu and restaurant FAQ are sample training data from Day 8.
- The bot does not verify live table availability or guarantee a reservation.
- Owner approval is a single-chat-ID check for this demo, not a full staff identity or authorization system.
- Pending approval records are held in process memory. If the bot stops before a decision, restart-safe pending approvals are not guaranteed.
- Gmail and Google Sheets are optional integrations.
- Keep `.env`, `credentials.json`, `team.log`, `data/`, `.venv/`, ChromaDB data and Python cache files out of GitHub.
- Actual Telegram/Gemini/Gmail/Sheets results are pending local execution with your own credentials.
