from models import BookingRequest, get_llm
from tools import MENU, log_event, search_faq

def faq_agent(state):
    log_event("FAQ agent started")
    context = search_faq(state["message"])
    prompt = ("Answer using only this restaurant FAQ context. If missing, say staff must verify; "
              "do not invent facts.\nFAQ:\n" + context + "\nCustomer: " + state["message"])
    answer = get_llm().invoke(prompt).content
    log_event("FAQ agent completed")
    return {"answers": state.get("answers", []) + [str(answer)]}

def menu_agent(state):
    menu = "\n".join(f"{k.title()}: Rs. {v}" for k,v in MENU.items())
    prompt = ("Answer using only this sample menu and prices. Do not invent items or discounts.\n"
              + menu + "\nCustomer: " + state["message"])
    answer = get_llm().invoke(prompt).content
    log_event("Menu agent completed")
    return {"answers": state.get("answers", []) + [str(answer)]}

def booking_agent(state):
    extractor = get_llm().with_structured_output(BookingRequest)
    booking = extractor.invoke(
        "Extract name, guest count, requested date and time from this booking request. "
        "Do not invent missing values.\nCustomer: " + state["message"])
    log_event("Booking agent extracted request")
    return {"booking": booking.model_dump(),
            "answers": state.get("answers", []) + [
                "I prepared a table request. It still needs staff review; it is not confirmed."]}
