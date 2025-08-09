# Main entry point for synapse-gpt-oss
from conversation import ConversationModule
from planning import PlanningModule
from creativity import CreativityModule
from vision import VisionModule
from hardware import HardwareModule


def main():
    print("Starting synapse-gpt-oss robot...")
    # Initialize modules
    conversation = ConversationModule()
    planning = PlanningModule()
    creativity = CreativityModule()
    vision = VisionModule()
    hardware = HardwareModule()

    # Example: simple loop (expand as needed)
    while True:
        user_input = conversation.listen()
        if user_input.lower() in ("exit", "quit"):  # Simple exit
            print("Shutting down robot.")
            break
        vision_data = vision.observe()
        plan = planning.create_plan(user_input, vision_data)
        for step in plan:
            hardware.execute(step)
            creativity.maybe_create(step, user_input, vision_data)
        conversation.speak(f"Task complete: {user_input}")

if __name__ == "__main__":
    main()
