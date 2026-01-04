def analyze_emotion(text):
    anxious_keywords = ["nervous", "afraid", "confused"]

    for word in anxious_keywords:
        if word in text.lower():
            return "nervous"

    return "confident"
