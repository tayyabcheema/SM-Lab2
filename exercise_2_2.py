from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# a) Pythagorean theorem (precise)
prompt_math = "Explain the Pythagorean theorem in simple terms."
response_math = client.responses.create(
    model="gpt-4.1-mini",
    input=prompt_math,
    temperature=0.1,
    max_output_tokens=200
)
print("Math response:", response_math.output_text)

# b) Short poem (creative)
prompt_poem = "Write a short poem about spring."
response_poem = client.responses.create(
    model="gpt-4.1-mini",
    input=prompt_poem,
    temperature=1.5,
    max_output_tokens=50
)
print("Poem response:", response_poem.output_text)