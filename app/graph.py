from langgraph.graph import StateGraph
from app.state import EmailState
from app.nodes import generate_node, validate_node, refine_node

def build_graph():
    builder = StateGraph(EmailState)

    builder.add_node("generate", generate_node)
    builder.add_node("validate", validate_node)
    builder.add_node("refine", refine_node)

    builder.set_entry_point("generate")

    builder.add_edge("generate", "validate")

    builder.add_conditional_edges(
        "validate",
        lambda state: "valid" if state["is_valid"] else "invalid",
        {
            "valid": "__end__",
            "invalid": "refine"
        }
    )

    builder.add_edge("refine", "__end__")

    return builder.compile()