from litellm import completion
from config import PROVIDER_MODEL as MODEL

prompt = "Give 3 creative names for na jeamin in Thai."
for temp in [0.0, 0.5, 1.0]: #varying creativity levels
    r = completion(
        model=MODEL,
        messages=[{"role":"user","content":prompt}],
        temperature=temp, #different creativity levels
        top_p=1.0,
        max_tokens=150,
    )
    print("--- temperature =", temp)
    print(r.choices[0].message["content"]) 