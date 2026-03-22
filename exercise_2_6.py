from openai import OpenAI
from dotenv import load_dotenv
import os, time, json
from datetime import datetime
from collections import defaultdict

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class AdvancedLogger:
    def __init__(self, log_file="llm_analytics.jsonl"):
        self.log_file = log_file

    def categorize(self, prompt):
        prompt_lower = prompt.lower()
        if any(w in prompt_lower for w in ["2+2", "calculate", "equation", "number", "integral"]):
            return "math"
        elif any(w in prompt_lower for w in ["war", "king", "empire", "century", "revolution"]):
            return "history"
        else:
            return "general"

    def estimate_cost(self, tokens_total, price_per_1k=0.002):
        return (tokens_total / 1000) * price_per_1k

    def log_event(self, event):
        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(json.dumps(event) + "\n")

    def daily_report(self, date_str):
        category_counts = defaultdict(int)
        total_requests = 0
        total_cost = 0.0
        success_count = 0
        error_count = 0
        try:
            with open(self.log_file, "r", encoding="utf-8") as f:
                for line in f:
                    event = json.loads(line)
                    if not event["timestamp"].startswith(date_str):
                        continue
                    total_requests += 1
                    total_cost += event.get("estimated_cost", 0.0)
                    category_counts[event.get("category", "general")] += 1
                    if event.get("status") == "success":
                        success_count += 1
                    else:
                        error_count += 1
        except FileNotFoundError:
            pass
        return {
            "date": date_str,
            "total_requests": total_requests,
            "total_cost": round(total_cost, 6),
            "category_counts": dict(category_counts),
            "success_count": success_count,
            "error_count": error_count
        }

def call_llm_with_json_logging(prompt, user_id, logger_obj, model="gpt-3.5-turbo", temperature=0.7, max_tokens=50):
    category = logger_obj.categorize(prompt)
    start = time.time()
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature,
            max_tokens=max_tokens,
            timeout=10
        )
        duration = time.time() - start
        text = response.choices[0].message.content
        tokens_total = response.usage.total_tokens
        estimated_cost = logger_obj.estimate_cost(tokens_total)
        event = {
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "user_id": user_id,
            "category": category,
            "model": model,
            "temperature": temperature,
            "max_tokens": max_tokens,
            "prompt": prompt,
            "duration_sec": round(duration,3),
            "tokens_total": tokens_total,
            "estimated_cost": round(estimated_cost,6),
            "status": "success"
        }
        logger_obj.log_event(event)
        return text
    except Exception as e:
        duration = time.time() - start
        event = {
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "user_id": user_id,
            "category": category,
            "model": model,
            "temperature": temperature,
            "max_tokens": max_tokens,
            "prompt": prompt,
            "duration_sec": round(duration,3),
            "tokens_total": 0,
            "estimated_cost": 0.0,
            "status": "error",
            "error_type": type(e).__name__
        }
        logger_obj.log_event(event)
        return " Failed to get response."

# Demo
logger_obj = AdvancedLogger()
print(call_llm_with_json_logging("What is 2+2?", "user_001", logger_obj, temperature=0.1))
print(call_llm_with_json_logging("Tell me about the Roman Empire", "user_002", logger_obj))
today = datetime.now().strftime("%Y-%m-%d")
print(logger_obj.daily_report(today))