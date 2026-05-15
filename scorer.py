def calculate_scores(text):

    text_lower = text.lower()

    logic_score = 5
    clarity_score = 5
    aggression_score = 0
    strength_score = 5

    # Aggression detection
    insults = ["stupid", "idiot", "dumb", "fool"]

    for word in insults:
        if word in text_lower:
            aggression_score += 2
            logic_score -= 1

    # Evidence words improve strength
    evidence_words = [
        "because",
        "according to",
        "research",
        "evidence",
        "study"
    ]

    for word in evidence_words:
        if word in text_lower:
            strength_score += 1

    # Short unclear arguments
    if len(text.split()) < 5:
        clarity_score -= 2

    # Overgeneralization lowers logic
    general_words = ["all", "always", "everyone", "never"]

    for word in general_words:
        if word in text_lower:
            logic_score -= 1

    # Clamp scores
    logic_score = max(0, min(logic_score, 10))
    clarity_score = max(0, min(clarity_score, 10))
    aggression_score = max(0, min(aggression_score, 10))
    strength_score = max(0, min(strength_score, 10))

    return {
        "Logic Score": logic_score,
        "Clarity Score": clarity_score,
        "Aggression Level": aggression_score,
        "Argument Strength": strength_score
    }