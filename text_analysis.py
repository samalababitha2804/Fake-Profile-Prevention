def analyze_text(bio):

    suspicious_keywords = [
        "free",
        "win",
        "money",
        "click",
        "offer",
        "cash",
        "urgent",
        "guaranteed"
    ]

    found = []

    bio = bio.lower()

    for word in suspicious_keywords:
        if word in bio:
            found.append(word)

    return found