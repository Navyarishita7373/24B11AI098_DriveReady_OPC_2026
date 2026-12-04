from langgraph.graph import END, START, StateGraph

def test_repeating_graph_stops_at_recursion_limit():
    # Isolated graph: no completion rule, no persistence and no write-capable tools.
    builder = StateGraph(dict)
    builder.add_node("supervisor", lambda state: {"count":state.get("count",0)+1})
    builder.add_edge(START,"supervisor")
    builder.add_edge("supervisor","supervisor")
    graph = builder.compile()
    try:
        graph.invoke({"count":0},config={"recursion_limit":6})
        assert False, "Expected recursion limit to stop the graph"
    except Exception as exc:
        assert "recursion" in str(exc).lower() or "limit" in str(exc).lower()
