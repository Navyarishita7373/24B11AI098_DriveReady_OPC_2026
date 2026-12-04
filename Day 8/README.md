# Day 8 - Restaurant AI Workforce

A fictional staff-operated restaurant multi-agent demo using Gemini, LangGraph, LangChain, Pydantic and ChromaDB. The workflow coordinates FAQ, menu and table-booking specialists. Booking requests are saved only as pending staff-review requests; no table is confirmed.

## Windows PowerShell setup

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
Copy-Item .env.example .env
python -m pip install -r requirements.txt
python -m pip check
python app.py
```

Add your own `GOOGLE_API_KEY` to `.env`. Internet is required for Gemini and Chroma's first embedding-model download.

## Test examples

- `What time do you open and where are you located?`
- `Show me the menu and the price of chocolate cake`
- `I am Ravi. Please request a table for 4 people on 24 December at 7 PM`
- `Tell me your opening hours and request a table for 2 tomorrow at 6 PM`

For a booking request, staff can enter yes to save it as `pending_staff_review` in `data/booking_requests.csv`, or no to discard it.

## Faculty sign-off

```powershell
python -m pytest -v
python -m pytest -s -v tests/test_recursion.py
```

Tests inject deterministic workers and do not call Gemini. The recursion test uses an isolated repeating graph with limit 6 and no write tools. For a live model-only routing experiment, use a separate copy, a no-op saver, a six-step limit and no write-capable tools; record actual results and restore the rule-based supervisor afterward. The deterministic test does not predict live model behavior.

## Files

- `app.py`: terminal interface and staff review
- `graph.py`: supervisor, task routing and hand-offs
- `agents.py`: FAQ, menu and booking agents
- `models.py`: Gemini configuration and Pydantic schema
- `tools.py`: Chroma RAG, menu, CSV and activity log
- `state.py`: shared state contract
- `knowledge/restaurant_faq.md`: fictional FAQ source
- `role_cards.md`, `state_contract.md`, `workflow.md`: design documents
- `tests/`: offline workflow tests

## Safety and privacy

Fictional training data only. No real appointments, table confirmations, payment processing or medical advice. The staff yes/no prompt is not authentication. Do not enter real customer data. Keep `.env`, `team.log`, `data/`, `.venv/` and `chroma_db/` out of GitHub. Actual results are pending local execution with your API key.
