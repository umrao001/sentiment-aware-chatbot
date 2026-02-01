from groq_sentiment import analyze_sentiment_with_groq

def chatbot():
    print("🤖 Sentiment-Aware Customer Support Chatbot")
    print("Type 'exit' to quit\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Bot: 👋 Thank you for chatting with us!")
            break

        result = analyze_sentiment_with_groq(user_input)
        print("\nBot:")
        print(result)
        print("-" * 50)

if __name__ == "__main__":
    chatbot()
