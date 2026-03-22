import time
import random

def fake_api():
    if random.random() < 0.3:
        raise Exception("429 Too Many Requests")
    return "Success response from API"

def call_with_retry(max_retries=4):
    for attempt in range(max_retries):
        try:
            print(f"Attempt {attempt+1}/{max_retries}")
            result = fake_api()
            print(result)
            return result
        except Exception as e:
            if "429" not in str(e):
                print("Error:", e)
                return None
            wait_time = 2 ** attempt
            print(f"429 error, waiting {wait_time} sec before retry")
            time.sleep(wait_time)
    print("All retries failed")
    return None

call_with_retry()