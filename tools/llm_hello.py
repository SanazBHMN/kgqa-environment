from openai import OpenAI

BASE_URL = "http://localhost:1235/v1"
# MODEL = "google/gemma-4-e4b"
MODEL = "qwen/qwen3.6-27b"
API_KEY = "not-needed"

client = OpenAI(base_url=BASE_URL, api_key=API_KEY, timeout=600)

reply = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": "Reply with the single word: ready"}]
)

print(reply.choices[0].message.content)
