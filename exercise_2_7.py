from openai import OpenAI
from dotenv import load_dotenv
import os, time, random

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

prompts = [
    "Say test",
    "Ping 123",
    "Complete: 'A summer day is...'"
]

# 1) Response time for different prompt lengths
print("Response time test:")
for p in prompts:
    t0 = time.time()
    resp = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role":"user","content":p}],
        max_tokens=20
    )
    duration = time.time() - t0
    print(f"Prompt: '{p[:20]}...' took {duration:.2f}s")

# 2) Behavior at different temperatures
temps = [0.1, 0.7, 1.2]
print("\nTemperature test:")
for temp in temps:
    resp = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role":"user","content":"Complete: 'A summer day is...'"}],
        temperature=temp,
        max_tokens=20
    )
    print(f"Temp {temp}: {resp.choices[0].message.content[:60]}...")

# 3) Simulated rate limiting
def fake_api_call():
    if random.random() < 0.3:
        raise Exception("429 Too Many Requests")
    return "Success"

def call_with_retry(max_retries=3):
    for attempt in range(max_retries):
        try:
            print(f"Attempt {attempt+1}")
            result = fake_api_call()
            print(result)
            return result
        except Exception as e:
            if "429" not in str(e):
                print("Error:", e)
                return None
            time.sleep(2 ** attempt)
    print("All retries failed")
    return None

print("\nSimulated rate limit test:")
call_with_retry()