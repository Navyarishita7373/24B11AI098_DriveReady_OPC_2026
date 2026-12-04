from pydantic import ValidationError
from graph import run_request
from tools import save_booking_request

def main():
    print("Restaurant AI Workforce - Day 8")
    print("Fictional staff-operated demo. No real table is confirmed.")
    while True:
        message = input("\nCustomer request (or quit): ").strip()
        if message.lower() == "quit": break
        if not message: continue
        try:
            result = run_request(message)
            print("\nAssistant:\n" + result.get("final_reply", "No response."))
            if result.get("booking"):
                print("\nSTAFF REVIEW:", result["booking"])
                choice = input("Save as pending staff-review request? yes/no: ").strip().lower()
                if choice in ("yes","y"):
                    save_booking_request(result["booking"])
                    print("Saved as PENDING STAFF REVIEW. No table is confirmed.")
                else: print("Request not saved.")
        except (ValidationError, ValueError) as exc:
            print("Please include your name, guest count, requested date and time.")
            print("Details:", exc)
        except Exception as exc:
            print("Demo error:", exc)

if __name__ == "__main__": main()
