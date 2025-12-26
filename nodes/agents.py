import os
from langchain_groq import ChatGroq  # Free tier recommended
from utils.validation import check_repetition
from dotenv import load_dotenv
# Force load the environment variables
load_dotenv()

# Initialize the LLM (Setting temperature to 0 for consistency)
llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"), 
    model_name="llama-3.3-70b-versatile",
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

    # 4. Format the response with a clear heading
    formatted_response = f"=== SCIENTIST'S VIEW ===\n{response}"
    
    # Update the transcript with the scientist's response
    new_transcript = state.get("transcript", []) + [
        {"role": "scientist", "content": formatted_response}
    ]
    
    return {
        "topic": state["topic"],
        "transcript": new_transcript,
        "next_speaker": "philosopher",
        "rounds": state.get("rounds", 0) + 1,
        "memory_slice": response,
        "messages": [{"author": "Scientist", "content": response}]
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

    # Format the response with a clear heading
    formatted_response = f"=== PHILOSOPHER'S VIEW ===\n{response}"
    
    # Update the transcript with the philosopher's response
    new_transcript = state.get("transcript", []) + [
        {"role": "philosopher", "content": formatted_response}
    ]
    
    return {
        "topic": state["topic"],
        "transcript": new_transcript,
        "next_speaker": "scientist",
        "rounds": state.get("rounds", 0) + 1,
        "memory_slice": response,
        "messages": [{"author": "Philosopher", "content": response}]
    }