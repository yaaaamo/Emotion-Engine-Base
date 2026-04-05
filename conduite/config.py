CONFIG = {
    "emotions": {
        "joy",
        "sadness",
        "anger",
        "fear",
        "disgust",
        "surprise",
    },
    "confidence_levels": {
        "low",
        "medium",
        "high",
    },
    "actions": {
        "continue",
        "slow_down",
        "ask_clarification",
        "offer_support",
        "de_escalate",
        "suggest_pause",
    },
    "states": {
        "START",
        "SUPPORT",
        "DEESCALATE",
        "END",
    },
    "initial_state": "START",
    "invalid_action": "ask_clarification",
    "invalid_message": "Could you clarify how you are feeling?",
    "policy": {
        ("joy", "low"): "ask_clarification",
        ("joy", "medium"): "continue",
        ("joy", "high"): "continue",

        ("sadness", "low"): "ask_clarification",
        ("sadness", "medium"): "slow_down",
        ("sadness", "high"): "offer_support",

        ("anger", "low"): "ask_clarification",
        ("anger", "medium"): "slow_down",
        ("anger", "high"): "de_escalate",

        ("fear", "low"): "ask_clarification",
        ("fear", "medium"): "offer_support",
        ("fear", "high"): "suggest_pause",

        ("disgust", "low"): "ask_clarification",
        ("disgust", "medium"): "slow_down",
        ("disgust", "high"): "de_escalate",

        ("surprise", "low"): "ask_clarification",
        ("surprise", "medium"): "continue",
        ("surprise", "high"): "ask_clarification",
    },
    "messages": {
        "continue": "Please continue.",
        "slow_down": "Let us slow down and talk through this calmly.",
        "ask_clarification": "Could you clarify what you mean?",
        "offer_support": "I am here to support and help you.",
        "de_escalate": "Let us stay calm and pause for a moment.",
        "suggest_pause": "Let us pause for a moment and breathe.",
    },
    "transitions": {
        "offer_support": "SUPPORT",
        "de_escalate": "DEESCALATE",
        "suggest_pause": "END",
    },
}