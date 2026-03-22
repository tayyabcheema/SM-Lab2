from openai import OpenAI
from openai import AuthenticationError, RateLimitError, APIConnectionError, APIError
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

CACHE = {}

def ask_llm(prompt):
    if prompt in CACHE:
        print("CACHE HIT")
        return CACHE[prompt]
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=50,
            timeout=10
        )
        text = response.choices[0].message.content
        CACHE[prompt] = text
        return text
    except AuthenticationError:
        return "Authentication failed."
    except RateLimitError:
        return "Rate limit reached."
    except (APIConnectionError, APIError):
        return "Temporary server issue."
    except Exception:
        return "Unexpected error occurred."

# Test
print(ask_llm("Say hello"))
print(ask_llm("Say hello"))  # should use cache