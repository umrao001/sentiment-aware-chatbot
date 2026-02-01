import os
from google import genai

# Create Gemini client
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

MODEL_NAME = "gemini-2.0-flash"

PROMPT_TEMPLATE = """
You are an AI customer support assistant.

Your task:
1. Identify the user's primary emotion.
2. Classify sentiment as Positive, Negative, or Neutral.
3. Respond empathetically and professionally.

Rules:
- Be polite and supportive.
- Do not blame the user.
- Keep the response short and helpful.

Output format (STRICT):
Emotion: <emotion>
Sentiment: <Positive/Negative/Neutral>
Response: <empathetic reply>

User message:
"{user_input}"
"""

def analyze_emotion_with_gemini(user_input: str) -> str:
    prompt = PROMPT_TEMPLATE.format(user_input=user_input)

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text
