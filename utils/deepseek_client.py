import os
from openai import OpenAI

def ask_deepseek(prompt: str) -> str:
    """
    Query the DeepSeek API using your DeepSeek API key.
    """
    deepseek_key = os.getenv("DEEPSEEK_API_KEY")
    if not deepseek_key:
        raise RuntimeError("Set DEEPSEEK_API_KEY in your environment variables.")

    client = OpenAI(
        api_key=deepseek_key,               # <-- pass DeepSeek key here
        base_url="https://api.deepseek.com/v1"
    )

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
    )

    return response.choices[0].message.content.strip()
 