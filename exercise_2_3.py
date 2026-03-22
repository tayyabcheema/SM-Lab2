def estimate_cost(model, input_tokens, output_tokens, num_requests):
    pricing = {
        "gpt-3.5-turbo": {"input": 0.0015, "output": 0.002},
        "gpt-4": {"input": 0.03, "output": 0.06}
    }

    cost_per_request = (input_tokens/1000)*pricing[model]["input"] + (output_tokens/1000)*pricing[model]["output"]
    total_cost = cost_per_request * num_requests
    return total_cost

# 10,000 requests, 500 input tokens, 300 output tokens
gpt35_cost = estimate_cost("gpt-3.5-turbo", 500, 300, 10000)
gpt4_cost = estimate_cost("gpt-4", 500, 300, 10000)
diff = gpt4_cost - gpt35_cost

print(f"GPT-3.5-turbo monthly cost: ${gpt35_cost:.2f}")
print(f"GPT-4 monthly cost: ${gpt4_cost:.2f}")
print(f"Cost difference: ${diff:.2f}")

# Optimization methods
print("\nWays to reduce cost:")
print("1) Shorten prompts to reduce input tokens")
print("2) Reduce max_tokens to limit output length")
print("3) Cache responses to avoid repeated calls")