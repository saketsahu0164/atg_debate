def judge_node(state):
    """Aggregates all turns and declares a winner with justification."""
    # Get the full transcript
    full_transcript = "\n".join([
        f"{msg.get('author', 'System')}: {msg.get('content', '')}" 
        for msg in state.get("transcript", [])
    ])
    
    prompt = f"""
    You are an impartial judge. Review this debate on '{state['topic']}':
    
    {full_transcript}
    
    Provide:
    1. A summary of the key arguments.
    2. A winner (Scientist or Philosopher).
    3. A reasoned justification based on logical coherence and persona adherence.
    """
    
    # Initialize LLM if not already done
    from langchain_groq import ChatGroq
    import os
    llm = ChatGroq(
        api_key=os.getenv("GROQ_API_KEY"), 
        model_name="llama-3.3-70b-versatile",
        temperature=0.2
    )
    
    verdict = llm.invoke(prompt)
    
    # Return the final state with the verdict
    return {
        "topic": state["topic"],
        "transcript": state["transcript"],
        "next_speaker": "end",
        "rounds": state["rounds"],
        "memory_slice": "The debate has concluded.",
        "messages": [{"author": "Judge", "content": verdict.content}],
        "winner_report": verdict.content
    }