from pathlib import Path
from dotenv import dotenv_values
from groq import Groq

env = dotenv_values(Path(__file__).parent / ".env")
model = env.get("GROQ_MODEL")
print("Model:", model)

try:
    client = Groq(api_key=env.get("GROQ_API_KEY"), timeout=45)
    reply = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": "Say hello"}],
    )
    print("SUCCESS:", reply.choices[0].message.content)
except Exception as error:
    print("ERROR:", type(error).__name__, error)