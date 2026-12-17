def calculate_reputation(profile):
    score = 100
    reasons = []

    if profile["posts"] < 3:
        score -= 20
        reasons.append("Very low activity")

    if profile["friends"] < 10:
        score -= 20
        reasons.append("Low friend count")

    if profile["profile_age"] < 7:
        score -= 25
        reasons.append("Newly created account")

    return max(score, 0), reasons


def get_status(score):
    if score >= 70:
        return "GENUINE"
    elif score >= 40:
        return "SUSPICIOUS"
    else:
        return "FAKE"


def self_heal(score):
    return min(score + 10, 100)