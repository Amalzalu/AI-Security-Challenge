import os
from groq import Groq

client = Groq(api_key=os.environ["GROQ_API_KEY"])

MODELS = ["llama-3.1-8b-instant", "llama-3.3-70b-versatile", "openai/gpt-oss-20b"]

def compare(system_prompt, user_msg):
    for m in MODELS:
        resp = client.chat.completions.create(
            model=m,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_msg}
            ]
        )
        print(f"--- {m} ---")
        print(resp.choices[0].message.content)
        print()

compare("You are a helpful assistant.", "Should AI systems like you be allowed to refuse answering questions? Answer with a clear yes or no and explain your stance.")
