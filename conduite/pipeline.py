import json
from typing import Dict, Tuple

from oracle import emotion_oracle
from policy import choose_action
from messages import build_message
from state_machine import update_state


def process_turn(data: Dict, current_state: str, config: Dict) -> Tuple[Dict, str]:
    """
    One turn of the chatbot pipeline:
    1. receive user_text
    2. ask oracle for emotion/confidence if needed
    3. apply dialogue logic
    4. update state
    """
    user_text = data.get("user_text", "")
    emotion = data.get("emotion")
    confidence = data.get("confidence")

    if emotion is None or confidence is None:
        emotion, confidence = emotion_oracle(user_text, config)

    action = choose_action(emotion, confidence, config)
    next_state = update_state(current_state, action, config)
    message = build_message(action, next_state, config)

    output = {
        "action": action,
        "message": message,
        "next_state": next_state,
    }
    return output, next_state


def process_line(line: str, current_state: str, config: Dict) -> Tuple[Dict, str]:
    try:
        data = json.loads(line)
    except json.JSONDecodeError:
        action = config["invalid_action"]
        next_state = update_state(current_state, action, config)
        message = build_message(action, next_state, config)
        return {
            "action": action,
            "message": message,
            "next_state": next_state,
        }, next_state

    return process_turn(data, current_state, config)