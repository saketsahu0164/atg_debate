def check_topic_drift(response, topic):
    """
    A lightweight coherence check. 
    In a production setting, you'd use embeddings (Cosine Similarity).
    For the intern task, a keyword-overlap or LLM-verify is sufficient.
    """
    topic_words = set(topic.lower().split())
    response_words = set(response.lower().split())
    
    # Check what percentage of topic keywords are present
    overlap = len(topic_words.intersection(response_words))
    drift_score = overlap / len(topic_words) if topic_words else 1.0
    
    # If less than 10% of topic keywords are present, flag as drift
    return drift_score > 0.1