import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

MODEL = "gemini-3.1-flash-lite"
INPUT_PRICE = 0.25
OUTPUT_PRICE = 1.50

client = OpenAI(
    api_key=api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {
            "role": "system",
            "content": "You are a helpful Python programming tutor. Explain things simply."
        },
        {
            "role": "user",
            "content": "Explain what an API is in simple terms and give one example."
        }
    ]
)

answer = response.choices[0].message.content

print("\n===== AI RESPONSE =====")
print(answer)

usage = response.usage

if usage is not None:
    input_tokens = usage.prompt_tokens
    output_tokens = usage.completion_tokens
    total_tokens = usage.total_tokens

    cost = (
        input_tokens * INPUT_PRICE +
        output_tokens * OUTPUT_PRICE
    ) / 1_000_000

    print("\n===== USAGE =====")
    print(f"Model: {MODEL}")
    print(f"Input tokens: {input_tokens}")
    print(f"Output tokens: {output_tokens}")
    print(f"Total tokens: {total_tokens}")
    print(f"Estimated cost: ${cost:.8f}")

else:
    print("\nToken usage information is not available.")
