from typing import TypedDict, List

class EmailState(TypedDict):
    intent: str
    facts: List[str]
    tone: str
    email: str
    is_valid: bool