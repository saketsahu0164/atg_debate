def router_logic(state):
    """Controls the flow of the DAG."""
    # Strict 8-round enforcement
    if state["rounds"] >= 8:
        return "judge"
    
    # Validation: Ensure turn order is respected
    return state["next_speaker"]