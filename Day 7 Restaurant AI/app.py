import uuid

from langgraph.types import Command

from graph import graph


def main() -> None:
    print("Restaurant Order Assistant")
    print("Example: I'm Ravi, 2 eggless plum cakes for 24 Dec")

    while True:
        message = input("\nCustomer (or 'quit'): ").strip()
        if message.lower() == "quit":
            print("Goodbye!")
            break
        if not message:
            continue

        config = {"configurable": {"thread_id": str(uuid.uuid4())}}

        try:
            result = graph.invoke({"message": message}, config)

            if "__interrupt__" in result:
                order = result["__interrupt__"][0].value["order"]
                print(
                    "\nOWNER - Please review this order:"
                    f"\nCustomer: {order['name']}"
                    f"\nItem: {order['qty']} x {order['item']}"
                    f"\nPickup date: {order['date']}"
                    f"\nEggless: {order['eggless']}"
                    f"\nTotal: Rs {order['total']}"
                )
                answer = input("Approve? (yes/no): ").strip()
                result = graph.invoke(Command(resume=answer), config)

            print("Bot:", result["reply"])

        except Exception as error:
            print(
                "Bot: Sorry, I couldn't read that order. Please include "
                "your name, menu item, quantity and pickup date."
            )
            print("(Error:", error, ")")


if __name__ == "__main__":
    main()
