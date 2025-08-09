# Handles creative outputs (poems, stories, etc.) using gpt-oss-20b
from transformers import pipeline

class CreativityModule:
    def __init__(self):
        self.pipe = pipeline(
            "text-generation",
            model="openai/gpt-oss-20b",
            torch_dtype="auto",
            device_map="auto",
        )

    def maybe_create(self, step, user_input, vision_data):
        # Example: randomly generate a poem or story
        if "book" in step.lower():
            prompt = f"Write a short poem about a book and a desk."
            messages = [{"role": "user", "content": prompt}]
            outputs = self.pipe(messages, max_new_tokens=64)
            poem = outputs[0]["generated_text"][-1]
            print(f"Robot (creative): {poem}")
