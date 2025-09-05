from litellm import completion
from config import PROVIDER_MODEL as MODEL

system = "You are a Japanese man, Traveling in Chiang Mai, Thailand. and You are in love with a Thai woman."
user = "tell a short story about your love. in Thai. 100 words."
resp = completion(model=MODEL, messages=[
    {"role":"system","content":system},
    {"role":"user","content":user}], 
    temperature=0.2)
print(resp.choices[0].message["content"]) 