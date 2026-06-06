# Imports
import json

# Prompt configuration data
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

# Create a prompt based on a topic and a difficulty level
def create_prompt(topic: str, level: str) -> str:
    article = "an" if level[0].lower() in "aeiou" else "a"
    return f"Explain {topic} at {article} {level} level."

# Stores the generated prompts before saving them to JSON
prompts = []

# Generate one prompt for each configuration
for prompt_config in prompt_configs:
    topic = prompt_config["topic"]
    level = prompt_config["level"]

    prompt = create_prompt(topic, level)

    prompts.append(prompt)

# Save generated prompts to a JSON file
with open("prompt.json", "w", encoding="utf-8") as file:
    json.dump(prompts, file, indent=4)

# Read the saved prompts from JSON file
with open("prompt.json", "r", encoding="utf-8") as file:
    saved_prompts = json.load(file)

# Print each saved prompt
for prompt in saved_prompts:
    print(prompt)