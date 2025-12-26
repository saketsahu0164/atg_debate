import os
from langchain_groq import ChatGroq  # Free tier recommended
from utils.validation import check_repetition

# Initialize the LLM (Setting temperature to 0 for consistency)
llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"), 
    model_name="llama3-70b-8192",
    temperature=0.2 
)

def scientist_node(state):
    """
    Node for Agent A: The Empirical Scientist.
    Focuses on data, physical constraints, and logic.
    """
    # 1. Load the specialized persona
    with open("personas/scientist.txt", "r") as f:
        persona = f.read()

    # 2. Build the prompt using the 'memory_slice' (Relevant Memory)
    # We don't give the agent the full transcript to save tokens and focus.
    prompt = f"""
    {persona}
    
    DEBATE TOPIC: {state['topic']}
    OPPONENT'S LAST POINT: {state['memory_slice']}
    
    YOUR TASK: Respond to the opponent and advance your empirical argument.
    """

    # 3. Generate response
    response = llm.invoke(prompt).content

    # 4. Return the update to the State
    # We append the message to the list and set the next speaker
    return {
        "messages": [{"author": "Scientist", "content": response}],
        "next_speaker": "philosopher"
    }

def philosopher_node(state):
    """
    Node for Agent B: The Axiomatic Philosopher.
    Focuses on ethics, values, and human agency.
    """
    with open("personas/philosopher.txt", "r") as f:
        persona = f.read()

    prompt = f"""
    {persona}
    
    DEBATE TOPIC: {state['topic']}
    OPPONENT'S LAST POINT: {state['memory_slice']}
    
    YOUR TASK: Respond to the opponent and advance your ethical/moral argument.
    """

    response = llm.invoke(prompt).content

    return {
        "messages": [{"author": "Philosopher", "content": response}],
        "next_speaker": "scientist"
    }