import json

prompt_configs = [
    {
        "topic": "Python",
        "level": "beginner"
    },
    {
        "topic": "Machine Learning",
        "level": "intermediate"
    },
    {
        "topic": "Transformers",
        "level": "advanced"
    }
]

def create_promt(topic, level):
    article = "an" if level[0].lower() in "aeiou" else "a"
    return f"Explain {topic} at {article} {level} level."

prompts = []

for prompt_config in prompt_configs:
    topic = prompt_config["topic"]
    level = prompt_config["level"]

    prompt = create_promt(topic, level)

    prompts.append(prompt)

with open("prompt.json", "w") as file:
    json.dump(prompts, file)

with open("prompt.json", "r") as file:
    saved_prompts = json.load(file)

for prompt in saved_prompts:
    print(prompt)