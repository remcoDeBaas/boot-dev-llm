import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

if not api_key:
    raise RuntimeError("OPENROUTER_API_KEY is not set in the environment variables.")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1", 
    api_key=api_key,
    )

response = client.chat.completions.create(
    model="openrouter/free",
    messages=[
        {
            "role": "user",
            "content": "Why is Boot.dev such a great platform to learn backend development? Use one paragraph maximum."
        }
    ],
)
print("Prompt tokens:", response.usage.prompt_tokens)
print("Response tokens:", response.usage.completion_tokens)
print(response.choices[0].message.content)