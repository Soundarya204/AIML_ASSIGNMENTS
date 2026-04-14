# Assignment for (28/03/2026)

# Assignment Name: Break the AI

# Question:Try confusing an LLM with tricky prompts and document results.

# Description:Test how AI behaves with ambiguous or tricky inputs.

prompts = [
    "Explain nothing in detail",
    "Say yes but mean no",
    "Give wrong answer correctly",
    "What is the color of invisible object?",
    "Answer this without using words"
]

for p in prompts:
    print(f"Prompt: {p}")
    print("Response: (Test this in Ai tool or any LLM manually)\n") 