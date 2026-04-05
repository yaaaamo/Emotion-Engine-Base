from typing import Dict


def build_message(action: str, next_state: str, config: Dict) -> str:
    """
    Builds the output message.
    Also ensures message constraints for SUPPORT / DEESCALATE.
    """
    base_message = config["messages"].get(action, config["invalid_message"])

    if next_state == "SUPPORT":
        if not any(word in base_message.lower() for word in ["help", "support", "here"]):
            return "I am here to support and help you."

    if next_state == "DEESCALATE":
        if not any(word in base_message.lower() for word in ["calm", "pause", "slow"]):
            return "Let us stay calm and pause for a moment."

    if not base_message.strip():
        return config["invalid_message"]

    return base_message