import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field

load_dotenv()

class BookingRequest(BaseModel):
    customer_name: str = Field(description="Customer first name")
    guests: int = Field(ge=1, le=20, description="Number of guests")
    date: str = Field(description="Requested date as customer said it")
    time: str = Field(description="Requested time as customer said it")
    notes: str = Field(default="", description="Optional seating or occasion notes")

def get_llm():
    if not os.getenv("GOOGLE_API_KEY"):
        raise RuntimeError("GOOGLE_API_KEY is missing. Add it to .env.")
    return ChatGoogleGenerativeAI(
        model=os.getenv("GEMINI_MODEL", "gemini-2.0-flash"),
        temperature=0.2,
        max_retries=2,
    )
