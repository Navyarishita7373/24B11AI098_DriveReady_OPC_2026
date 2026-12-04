from typing import Literal
from typing_extensions import TypedDict

from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

from tools import llm, MENU, save_order


class Order(BaseModel):
    name: str = Field(description="Customer's first name")
    item: Literal["plum cake", "chocolate cake", "cupcake"] = Field(
        description="Menu item"
    )
    qty: int = Field(description="How many", ge=1)
    date: str = Field(description="Pickup date as the customer said it")
    eggless: bool = Field(description="True if the customer asked for eggless")


class BakeryState(TypedDict, total=False):
    message: str
    order: dict
    approved: bool
    reply: str


extractor = llm.with_structured_output(Order)


def sales(state: BakeryState) -> dict:
    """Extract and validate order details, then calculate the total."""
    order = extractor.invoke(state["message"])
    order_data = order.model_dump()
    order_data["total"] = MENU[order.item] * order.qty
    return {"order": order_data}


def owner_approval(state: BakeryState) -> dict:
    """Pause the graph until the owner approves or rejects the order."""
    decision = interrupt(
        {"question": "Approve this order?", "order": state["order"]}
    )
    return {"approved": str(decision).strip().lower() in ("yes", "y")}


def operations(state: BakeryState) -> dict:
    """Save the order only after owner approval."""
    order = state["order"]
    save_order(order)
    return {
        "reply": (
            f"Confirmed, {order['name']}! {order['qty']} x {order['item']} "
            f"for {order['date']}, Rs {order['total']}."
        )
    }


def decline(state: BakeryState) -> dict:
    return {
        "reply": "Sorry, we can't confirm this order right now. "
        "The owner will contact you shortly."
    }


def after_approval(state: BakeryState) -> str:
    return "operations" if state["approved"] else "decline"


builder = StateGraph(BakeryState)
builder.add_node("sales", sales)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

builder.add_edge(START, "sales")
builder.add_edge("sales", "owner_approval")
builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {"operations": "operations", "decline": "decline"},
)
builder.add_edge("operations", END)
builder.add_edge("decline", END)

# In-memory checkpointing works while this Python process is running.
graph = builder.compile(checkpointer=InMemorySaver())
