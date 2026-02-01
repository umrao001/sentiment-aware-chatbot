def get_response(sentiment):
    if sentiment == "positive":
        return "😊 I'm glad you're feeling good! How can I assist you further?"
    elif sentiment == "negative":
        return "😔 I'm sorry you're feeling this way. I'm here to help."
    else:
        return "🙂 I understand. How can I help you today?"
