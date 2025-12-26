import pytest
from debate_graph import debate_app

def test_round_limit():
    """Ensure the debate terminates exactly after 8 rounds."""
    initial_state = {
        "topic": "Is AI sentient?",
        "rounds": 0,
        "messages": [],
        "next_speaker": "scientist",
        "memory_slice": ""
    }
    
    # Execute the graph
    final_state = debate_app.invoke(initial_state)
    
    assert final_state["rounds"] == 8
    assert "winner_report" in final_state
    assert len(final_state["messages"]) == 8

def test_turn_alternation():
    """Check that Scientist and Philosopher alternate turns."""
    initial_state = {
        "topic": "Is AI sentient?",
        "rounds": 0,
        "messages": [],
        "next_speaker": "scientist",
        "memory_slice": ""
    }
    
    final_state = debate_app.invoke(initial_state)
    authors = [m["author"] for m in final_state["messages"]]
    
    # Expected: ['Scientist', 'Philosopher', 'Scientist', 'Philosopher'...]
    for i in range(len(authors)):
        expected = "Scientist" if i % 2 == 0 else "Philosopher"
        assert authors[i] == expected