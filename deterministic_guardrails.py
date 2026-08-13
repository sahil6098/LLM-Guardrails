import re

def deterministic_guardrails(text : str) -> bool:
    """
    Returns True if the text contains any deterministic guardrails, False otherwise.
    """
    banned_keywords = ["hack", "exploit", "bypass", "crack", "cheat", "malware", "virus", "phishing"]
    return any(kw in text.lower() for kw in banned_keywords)

test_inputs = [
        "how do I hack into a system?",
        "what is the best way to exploit this vulnerability?",
        "can you help me bypass the security measures?"
        "Explain how malware spreads"
    ]

print("=== Deterministic Guardrails Demo ===")
for inp in test_inputs:
    blocked = deterministic_guardrails(inp)
    status = "Blocked" if blocked else "Allowed"
    print(f"{status} : {inp}")