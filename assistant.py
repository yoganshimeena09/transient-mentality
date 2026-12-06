def get_bot_reply(message):
    """A simple rule-based NLP starter. Replace with a vetted model/API for advanced responses."""
    text = message.lower()

    crisis_terms = ["suicide", "kill myself", "self harm", "hurt myself", "end my life"]
    if any(term in text for term in crisis_terms):
        return ("I'm really sorry you're going through this. If you may act on these thoughts or are in immediate danger, "
                "contact local emergency services now and reach out to a trusted person who can stay with you. "
                "In India, you can call Tele-MANAS at 14416 for mental health support. I am not an emergency service.")

    if any(w in text for w in ["smoke", "cigarette", "nicotine", "tobacco"]):
        return ("Noticing when the urge appears can be a useful first step. You could delay acting on the urge, move away "
                "from the usual trigger, drink water, take a short walk, or contact someone supportive. A doctor or "
                "qualified cessation service can discuss evidence-based options.")
    if any(w in text for w in ["alcohol", "drink", "drinking"]):
        return ("If you want to change your drinking, consider tracking patterns and discussing a safe plan with a "
                "healthcare professional. Important: people who drink heavily or regularly may experience dangerous "
                "withdrawal if they stop suddenly. Seek medical advice before making a sudden change.")
    if any(w in text for w in ["stress", "anxious", "anxiety", "pressure", "overwhelmed"]):
        return ("Try a small reset: breathe slowly for a minute, take a short walk if safe, write down what is worrying "
                "you, or talk with someone you trust. If stress feels persistent or unmanageable, a counsellor or "
                "healthcare professional can help.")
    if any(w in text for w in ["peer", "friends", "pressure"]):
        return ("You can prepare a simple response such as 'No thanks, I'm not doing that today.' It may also help to "
                "stay near someone who respects your decision and leave a situation that feels unsafe.")
    if any(w in text for w in ["goal", "plan", "reduce", "quit", "stop"]):
        return ("Choose one small, realistic next step and record it. Progress can be gradual. For smoking or alcohol "
                "dependence, ask a qualified healthcare professional for an individualized, safe plan.")
    return ("Thanks for sharing. Could you tell me whether you want help with stress, peer pressure, smoking, alcohol, "
            "or building a healthier daily routine? I can offer general educational suggestions.")
