WAKE_WORD = "assistant"


def contains_wake_word(text: str) -> bool:

    if not text:
        return False

    text = text.lower().strip()

    return WAKE_WORD in text
