from difflib import SequenceMatcher

def check_repetition(new_text, history, threshold=0.8):
    """
    Checks if the new text is too similar to any previous message 
    from the same agent.
    """
    for msg in history:
        similarity = SequenceMatcher(None, new_text.lower(), msg['content'].lower()).ratio()
        if similarity > threshold:
            return True, similarity
    return False, 0.0

def validate_topic(topic):
    """Sanitizes and validates the length of the debate topic."""
    if len(topic) < 10 or len(topic) > 200:
        raise ValueError("Topic must be between 10 and 200 characters.")
    return topic.strip()