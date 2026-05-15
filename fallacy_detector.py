def detect_fallacies(text):

    text = text.lower()

    fallacies = []

    # Hasty Generalization
    if "all" in text or "always" in text or "everyone" in text:
        fallacies.append("Hasty Generalization")

    # False Dilemma
    if "either" in text and "or" in text:
        fallacies.append("False Dilemma")

    # Ad Hominem
    insult_words = ["stupid", "idiot", "dumb", "fool"]

    if any(word in text for word in insult_words):
        fallacies.append("Ad Hominem")

    # Slippery Slope
    slippery_words = ["will lead to", "eventually", "soon everyone"]

    if any(word in text for word in slippery_words):
        fallacies.append("Slippery Slope")

    return fallacies