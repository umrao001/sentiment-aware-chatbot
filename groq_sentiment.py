import os
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

PROMPT_TEMPLATE = """
You are a customer support chatbot.

Tasks:
1. Identify the sentiment of the user's message as one of:
   - Positive
   - Negative
   - Neutral
2. Identify the user's primary emotion.
3. Respond empathetically and professionally.

Rules:
- Be polite and supportive.
- Do not blame the user.
- Keep the response short and helpful.

Output format (STRICT):
Sentiment: <Positive | Negative | Neutral>
Emotion: <emotion>
Response: <empathetic reply>

User message:
"{user_input}"
"""

def analyze_sentiment_with_groq(user_input: str) -> str:
    prompt = PROMPT_TEMPLATE.format(user_input=user_input)

    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )

    return completion.choices[0].message.content
