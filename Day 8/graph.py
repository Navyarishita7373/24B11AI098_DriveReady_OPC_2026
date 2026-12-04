from langgraph.graph import END, START, StateGraph
from agents import faq_agent, menu_agent, booking_agent
from state import RestaurantState
from tools import log_event

MAX_STEPS = 6
WORKERS = {"faq": faq_agent, "menu": menu_agent, "booking": booking_agent}

def detect_tasks(message):
    m = message.lower()
    tasks = []
    if any(w in m for w in ("open","close","hours","address","location","parking","delivery","pickup","policy")):
        tasks.append("faq")
    if any(w in m for w in ("menu","price","cost","cake","cupcake","pizza","sandwich","food","dish")):
        tasks.append("menu")
    if any(w in m for w in ("book","booking","reserve","reservation","table","guests","people")):
        tasks.append("booking")
    return tasks or ["faq"]

def supervisor(state: RestaurantState):
    step = state.get("steps", 0) + 1
    done = state.get("completed", [])
    task = next((x for x in state.get("tasks", []) if x not in done), "")
    log_event(f"Supervisor step {step}: {task or 'finish'}")
    return {"current_task": task, "steps": step}

def route(state):
    if state.get("steps", 0) >= MAX_STEPS: return "finish"
    task = state.get("current_task", "")
    return task if task in WORKERS else "finish"

def make_graph(workers=None):
    selected = workers or WORKERS
    builder = StateGraph(RestaurantState)
    builder.add_node("supervisor", supervisor)
    for task, worker in selected.items():
        builder.add_node(task, lambda s, w=worker, t=task: {
            **w(s), "completed": s.get("completed", []) + [t]})
    builder.add_node("finish", lambda s: {"final_reply":
        "\n\n".join(s.get("answers", [])) or "How can I help with the restaurant?"})
    builder.add_edge(START, "supervisor")
    builder.add_conditional_edges("supervisor", route,
        {**{task: task for task in selected}, "finish":"finish"})
    for task in selected: builder.add_edge(task, "supervisor")
    builder.add_edge("finish", END)
    return builder.compile()

def run_request(message):
    return make_graph().invoke(
        {"message":message, "tasks":detect_tasks(message), "completed":[],
         "answers":[], "steps":0}, config={"recursion_limit":20})
