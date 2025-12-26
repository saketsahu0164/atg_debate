def judge_node(state):
    """Aggregates all turns and declares a winner with justification."""
    full_transcript = "\n".join([f"{m['author']}: {m['content']}" for m in state["messages"]])
    
    prompt = f"""
    You are an impartial judge. Review this 8-round debate on '{state['topic']}':
    
    {full_transcript}
    
    Provide:
    1. A summary of the key arguments.
    2. A winner (Scientist or Philosopher).
    3. A reasoned justification based on logical coherence and persona adherence.
    """
    
    verdict = llm.invoke(prompt)
    return {"winner_report": verdict.content}