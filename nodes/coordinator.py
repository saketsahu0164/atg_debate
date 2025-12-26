def router_logic(state):
    """Controls the flow of the DAG."""
    # Strict 8-round enforcement
    if state["rounds"] >= 8:
        return {
            "next_speaker": "judge",
            "rounds": state["rounds"],
            "topic": state["topic"],
            "transcript": state["transcript"],
            "memory_slice": state["memory_slice"],
            "messages": []
        }
    
    # Return the state with the next speaker
    return {
        "next_speaker": state["next_speaker"],
        "rounds": state["rounds"],
        "topic": state["topic"],
        "transcript": state["transcript"],
        "memory_slice": state["memory_slice"],
        "messages": []
    }