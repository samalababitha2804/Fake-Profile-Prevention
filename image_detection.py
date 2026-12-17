def detect_ai_image(uploaded_file):

    if uploaded_file is None:
        return False

    filename = uploaded_file.name.lower()

    suspicious_words = [
        "ai",
        "generated",
        "deepfake",
        "synthetic"
    ]

    for word in suspicious_words:
        if word in filename:
            return True

    return False