def explain_scam(message):
    reasons = []

    msg_lower = message.lower()

    if any(word in msg_lower for word in ["won", "prize", "reward", "free"]):
        reasons.append("Uses reward-based language")

    if any(word in msg_lower for word in ["urgent", "now", "immediately"]):
        reasons.append("Creates urgency to pressure the user")

    if "click" in msg_lower or "link" in msg_lower:
        reasons.append("Encourages clicking on unknown links")

    if "otp" in msg_lower or "password" in msg_lower:
        reasons.append("Asks for sensitive information")

    if not reasons:
        reasons.append("Matches common scam patterns")

    explanation = "This message is likely a scam because it " + ", ".join(reasons) + "."

    advice = [
        "Do not click on any links",
        "Do not share personal or banking information",
        "Report or block the sender"
    ]

    return explanation, advice
