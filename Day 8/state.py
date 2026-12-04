from typing import Any, TypedDict

class RestaurantState(TypedDict, total=False):
    message: str
    tasks: list[str]
    completed: list[str]
    current_task: str
    steps: int
    answers: list[str]
    booking: dict[str, Any]
    final_reply: str
