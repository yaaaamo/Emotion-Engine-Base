from typing import Dict, Tuple


def emotion_oracle(user_text: str, config: Dict) -> Tuple[str, str]:
    """
    Simple keyword-based oracle.
    Returns (emotion, confidence).
    """
    text = user_text.lower()

    keyword_map = {
        "joy": ["happy", "great", "good", "awesome", "glad", "love", "wonderful", "excited"],
        "sadness": ["sad", "cry", "failed", "failure", "down", "upset", "hurt", "lonely"],
        "anger": ["angry", "mad", "hate", "annoyed", "furious", "whatever", "stupid"],
        "fear": ["afraid", "scared", "fear", "worried", "anxious", "panic", "nervous"],
        "disgust": ["disgusting", "gross", "nasty", "revolting", "awful"],
        "surprise": ["wow", "omg", "unexpected", "surprised", "shocked", "really", "what"],
    }

    scores = {emotion: 0 for emotion in config["emotions"]}

    for emotion, words in keyword_map.items():
        if emotion not in config["emotions"]:
            continue
        for word in words:
            if word in text:
                scores[emotion] += 1

    best_emotion = max(scores, key=scores.get)
    best_score = scores[best_emotion]

    if best_score == 0:
        return "surprise", "low"
    if best_score >= 2:
        return best_emotion, "high"
    return best_emotion, "medium"