from utils.validation import validate_topic

def user_input_node(state):
    """
    Captures the debate topic from the CLI and initializes the graph state.
    """
    print("\n--- ATG Debate System ---")
    raw_topic = input("Enter topic for debate: ")
    
    try:
        # Sanitize and validate the topic using your util function
        topic = validate_topic(raw_topic)
    except ValueError as e:
        print(f"Validation Error: {e}. Using default topic.")
        topic = "Should AI be regulated like medicine?"

    print(f"Starting debate on: {topic}\n" + "="*30)

    # Returns the initial state keys required for the agents to function
    return {
        "topic": topic,
        "rounds": 0,
        "next_speaker": "scientist",
        "messages": [],
        "memory_slice": "The debate is just beginning."
    }