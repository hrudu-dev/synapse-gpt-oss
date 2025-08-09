# Handles planning and reasoning using gpt-oss-20b
from transformers import pipeline

class PlanningModule:
    def __init__(self):
        self.pipe = pipeline(
            "text-generation",
            model="openai/gpt-oss-20b",
            torch_dtype="auto",
            device_map="auto",
        )

    def create_plan(self, user_input, vision_data):
        prompt = f"User command: {user_input}\nVision: {vision_data}\nPlan the steps:"
        messages = [{"role": "user", "content": prompt}]
        outputs = self.pipe(messages, max_new_tokens=128)
        plan_text = outputs[0]["generated_text"][-1]
        # Simple split for demonstration
        return [step.strip() for step in plan_text.split('\n') if step.strip()]
