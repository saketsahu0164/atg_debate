def memory_node(state):
    """Increments rounds and slices the transcript for the next agent."""
    last_message = state["messages"][-1]
    
    # Create a 'slice' so the next agent only sees the immediate context
    # This fulfills the 'no full-state broadcast' requirement.
    new_slice = f"The {last_message['author']} just said: {last_message['content']}"
    
    return {
        "rounds": state["rounds"] + 1,
        "memory_slice": new_slice
    }