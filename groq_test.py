import os
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

completion = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[
        {
            "role": "user",
            "content": "I expected much better than this. Identify emotion and respond empathetically."
        }
    ],
    temperature=0.3
)

print(completion.choices[0].message.content)
