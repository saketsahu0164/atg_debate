from typing import TypedDict, Annotated, List
import operator
from langgraph.graph import StateGraph, END

# 1. Define the State
class DebateState(TypedDict):
    topic: str
    messages: Annotated[List[dict], operator.add]
    rounds: int
    next_speaker: str
    memory_slice: str  # This keeps it "relevant" memory only
    winner_data: str

# 2. The Logic nodes (Placeholders for now)
def scientist_node(state: DebateState):
    # Logic to call local LLM with Scientist Persona
    return {"messages": [{"role": "Scientist", "content": "..."}], "rounds": state["rounds"] + 1, "next_speaker": "philosopher"}

def philosopher_node(state: DebateState):
    # Logic to call local LLM with Philosopher Persona
    return {"messages": [{"role": "Philosopher", "content": "..."}], "rounds": state["rounds"] + 1, "next_speaker": "scientist"}

def judge_node(state: DebateState):
    # Logic to summarize and pick winner
    return {"winner_data": "Scientist wins because..."}