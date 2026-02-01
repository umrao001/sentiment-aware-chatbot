def calculate_satisfaction(sentiment: str) -> int:
    if sentiment == "Positive":
        return 5
    elif sentiment == "Neutral":
        return 4
    elif sentiment == "Negative":
        return 3
    else:
        return 2
