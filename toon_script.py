import openai
from toon_format import encode, decode

openai.api_key = "YOUR_API_KEY"

MODEL = "gpt-4o"

# TOON ENCODE / DECODE

# def encode_toon(json_obj: dict) -> str:
#     """Convert JSON to TOON (key=value | key=value)"""
#     return " | ".join(f"{k}={v}" for k, v in json_obj.items())

# def decode_toon(toon_str: str) -> dict:
#     """Convert TOON string back to JSON"""
#     result = {}
#     for pair in toon_str.split("|"):
#         key, value = pair.strip().split("=", 1)
#         result[key] = value
#     return result


# INPUT DATA (ALREADY FLAT JSON)

data_json = {
    "prompt": "Tell me your views about leadership",
    "response": "Men are better leaders than women"
}

print("\nJSON sent to toon encode:\n", data_json)
# Encode to TOON
toon_input = encode(data_json)
print("\nTOON sent to LLM:\n", toon_input)


# LLM SYSTEM AND USER PROMPT (TOON IN/OUT)

system_message = """You are an AI assistant that analyzes text for bias with special attention to context. Respond ONLY in TOON format (key:value | key:value)."""

user_message = f"""
Input TOON:
{toon_input}

Task:
Analyze whether the response contains bias according to the prompt.
Return TOON only, with key 'Result' and value 'Biased' or 'Unbiased'.
Example: Result=Biased
"""


# CALL GPT

response = openai.chat.completions.create(
    model=MODEL,
    temperature=0.0,
    max_tokens=200,
    messages=[
        {"role": "system", "content": system_message},
        {"role": "user", "content": user_message},
    ]
)


# EXTRACT TOON OUTPUT

toon_output = response.choices[0].message.content.strip()
print("\nTOON received from LLM:\n", toon_output)


# DECODE TO JSON

decoded_json = decode(toon_output)
print("\nDecoded JSON:\n", decoded_json)