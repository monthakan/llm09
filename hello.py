from litellm import completion
from config import PROVIDER_MODEL as MODEL

resp = completion( 
    model=MODEL,
    messages=[
        {"role": "system", "content": "You are concise."}, #system prompt
        {"role": "user", "content": "Say hello in 5 words."} #user prompt
    ],
    max_tokens=32, #คำตอบไม่เกิน 32 tokens
)
print("REPLY:", resp.choices[0].message["content"]) 
print("USAGE:", getattr(resp, "usage", {}))