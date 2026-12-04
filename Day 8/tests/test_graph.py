from graph import make_graph

def test_supervisor_routes_two_injected_workers():
    calls = []
    def faq(s):
        calls.append("faq")
        return {"answers":s.get("answers",[])+["FAQ response"]}
    def menu(s):
        calls.append("menu")
        return {"answers":s.get("answers",[])+["Menu response"]}
    result = make_graph({"faq":faq,"menu":menu}).invoke(
        {"message":"hours and menu","tasks":["faq","menu"],"completed":[],"answers":[],"steps":0},
        config={"recursion_limit":20})
    assert calls == ["faq","menu"]
    assert result["completed"] == ["faq","menu"]
    assert "FAQ response" in result["final_reply"]
    assert "Menu response" in result["final_reply"]

def test_one_worker_completes():
    result = make_graph({"faq":lambda s:{"answers":["Ask staff to verify."]}}).invoke(
        {"message":"hello","tasks":["faq"],"completed":[],"answers":[],"steps":0})
    assert result["final_reply"] == "Ask staff to verify."
