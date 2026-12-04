import csv
from datetime import datetime, timezone
from pathlib import Path
import chromadb

BASE = Path(__file__).resolve().parent
MENU = {"plum cake": 500, "chocolate cake": 650, "cupcake": 80,
        "veg sandwich": 120, "paneer pizza": 280}
FAQ = BASE / "knowledge" / "restaurant_faq.md"

def log_event(message: str):
    with open(BASE / "team.log", "a", encoding="utf-8") as f:
        f.write(f"{datetime.now(timezone.utc).isoformat()} | {message}\n")

def get_faq_collection():
    client = chromadb.PersistentClient(path=str(BASE / "chroma_db"))
    collection = client.get_or_create_collection("restaurant_faq")
    if collection.count() == 0:
        chunks = [x.strip() for x in FAQ.read_text(encoding="utf-8").split("\n\n") if x.strip()]
        collection.add(ids=[f"faq-{i}" for i in range(len(chunks))],
                       documents=chunks, metadatas=[{"source":"restaurant_faq.md"} for _ in chunks])
    return collection

def search_faq(question: str) -> str:
    result = get_faq_collection().query(query_texts=[question], n_results=3)
    docs = result.get("documents") or [[]]
    return "\n".join(docs[0]) if docs and docs[0] else "No matching FAQ found. Please ask staff."

def save_booking_request(booking: dict):
    path = BASE / "data" / "booking_requests.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = ["customer_name", "guests", "date", "time", "notes", "status"]
    new = not path.exists()
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        if new: writer.writeheader()
        writer.writerow({**booking, "status":"pending_staff_review"})
