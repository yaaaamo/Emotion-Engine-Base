from typing import Dict


def is_valid_label(emotion: str, confidence: str, config: Dict) -> bool:
    return (
        emotion in config["emotions"]
        and confidence in config["confidence_levels"]
    )


def choose_action(emotion: str, confidence: str, config: Dict) -> str:
    """
    Generic dialogue policy lookup.
    """
    if not is_valid_label(emotion, confidence, config):
        return config["invalid_action"]

    return config["policy"].get(
        (emotion, confidence),
        config["invalid_action"]
    )