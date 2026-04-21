from langgraph.graph import StateGraph, END

from state import AgentState
from nodes.explain_node import explain_node
from nodes.quiz_node import quiz_node
from nodes.evaluate_node import evaluate_node


def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("explain", explain_node)
    graph.add_node("quiz", quiz_node)
    graph.add_node("evaluate", evaluate_node)

    graph.set_entry_point("explain")
    graph.add_edge("explain", "quiz")
    graph.add_edge("quiz", "evaluate")
    graph.add_edge("evaluate", END)

    return graph.compile()