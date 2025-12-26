from langgraph.graph import StateGraph, END
from typing import TypedDict, Annotated, List

# 1. Define State
class DebateState(TypedDict):
    topic: str
    transcript: List[dict] # Full history for the Judge
    next_speaker: str      # "Scientist" or "Philosopher"
    rounds: int            # Exactly 8
    memory_slice: str      # What the current agent is allowed to see

# 2. Define the Graph
workflow = StateGraph(DebateState)

# Add Nodes
workflow.add_node("user_input", user_input_node)
workflow.add_node("scientist", scientist_node)
workflow.add_node("philosopher", philosopher_node)
workflow.add_node("coordinator", coordinator_node)
workflow.add_node("judge", judge_node)

# 3. Define Edges & Routing
workflow.set_entry_point("user_input")
workflow.add_edge("user_input", "coordinator")

# The Coordinator decides who speaks or if the debate ends
workflow.add_conditional_edges(
    "coordinator",
    lambda x: "judge" if x["rounds"] >= 8 else x["next_speaker"]
)

workflow.add_edge("scientist", "coordinator")
workflow.add_edge("philosopher", "coordinator")
workflow.add_edge("judge", END)

app = workflow.compile()