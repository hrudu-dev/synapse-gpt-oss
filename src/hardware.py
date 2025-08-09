# Handles hardware control (motors, grippers, etc.)
class HardwareModule:
    def __init__(self):
        pass

    def execute(self, step):
        print(f"[Hardware] Executing: {step}")
