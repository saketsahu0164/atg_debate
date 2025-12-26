import os
# Disable LangSmith
os.environ["LANGCHAIN_TRACING_V2"] = "false"
os.environ["LANGCHAIN_ENDPOINT"] = ""
os.environ["LANGCHAIN_API_KEY"] = ""

from langgraph.graph import StateGraph, END
from typing import TypedDict, Annotated, List, Dict, Any
from nodes import (
    user_input_node, 
    scientist_node, 
    philosopher_node, 
    judge_node,
    router_logic as coordinator_node
)
from utils.validation import validate_topic

def user_input_node(state):
    """
    Accepts the debate topic via CLI and initializes the state.
    """
    print("\n--- ATG Debate System ---")
    topic = input("Enter topic for debate: ")
    
    # Basic validation
    if len(topic) < 5:
        print("Topic too short, using default.")
        topic = "Should AI be regulated like medicine?"
    
    try:
        topic = validate_topic(topic)
    except ValueError:
        print("Invalid topic, using default.")
        topic = "Should AI be regulated like medicine?"
        
    return {
        "topic": topic,
        "transcript": [{"role": "system", "content": f"Debate topic: {topic}"}],
        "next_speaker": "scientist",
        "rounds": 0,
        "memory_slice": f"The debate is starting. Topic: {topic}",
        "messages": []
    }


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

# Compile the workflow
app = workflow.compile()

if __name__ == "__main__":
    print("\n--- ATG Debate System ---")
    print("Type 'exit' at any time to end the debate.\n")
    
    # Initialize the state
    initial_state = {
        "topic": "",
        "transcript": [],
        "next_speaker": "scientist",
        "rounds": 0,
        "memory_slice": "The debate is starting.",
        "messages": []
    }
    
    # Run the workflow
    try:
        result = app.invoke(initial_state)
        print("\n--- Debate Concluded ---")
        print(f"Final state: {result}")
    except KeyboardInterrupt:
        print("\n--- Debate Interrupted ---")
    except Exception as e:
        print(f"\nAn error occurred: {e}")