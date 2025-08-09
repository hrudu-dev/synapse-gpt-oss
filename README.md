
# synapse-gpt-oss

**A reasoning, conversational, and creative robot powered by gpt-oss-20b, running fully on-device.**

---

## Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Setup](#setup)
- [Usage](#usage)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)
- [Security](#security)

---

## Overview
synapse-gpt-oss is a local-first, privacy-focused robot that combines advanced reasoning, natural conversation, and creative output. It leverages OpenAI's gpt-oss-20b model to:
- Understand and break down complex, real-world tasks
- Engage in natural, context-aware dialogue
- Generate creative content (poems, stories, etc.)
- Operate fully offline for privacy and reliability

## Features
- **Multi-step Reasoning & Task Planning:** Breaks down high-level commands into actionable steps using vision and language.
- **Conversational Agent:** Natural, context-aware dialogue with memory.
- **Creative Output:** Generates poems, stories, or commentary during tasks.
- **Offline & Private:** All processing is local; no cloud required.
- **Modular Design:** Easily extend vision, hardware, or creativity modules.

## Architecture
```
User <-> Conversation <-> Planning <-> (Vision, Creativity, Hardware)
```
- **Conversation:** Handles user input/output (text or speech)
- **Vision:** Simulates or processes camera input
- **Planning:** Uses gpt-oss-20b to generate plans and reasoning
- **Creativity:** Uses gpt-oss-20b for creative tasks
- **Hardware:** Simulates or controls robot actuators

## Project Structure
```
synapse-gpt-oss/
├── src/
│   ├── main.py           # Main entry point
│   ├── conversation.py   # Conversation module
│   ├── planning.py       # Planning/reasoning (gpt-oss-20b)
│   ├── creativity.py     # Creative outputs (gpt-oss-20b)
│   ├── vision.py         # Vision (simulated or real)
│   └── hardware.py       # Hardware control (simulated or real)
├── tests/                # Unit tests
├── requirements.txt      # Python dependencies
├── LICENSE               # Apache 2.0 License
├── SECURITY.md           # Security policy
├── .gitignore            # Git ignore rules
└── README.md             # This file
```

## Setup
1. **Clone the repository:**
    ```
    git clone https://github.com/yourusername/synapse-gpt-oss.git
    cd synapse-gpt-oss
    ```
2. **Install dependencies:**
    ```
    pip install -r requirements.txt
    pip install accelerate
    ```
3. **(Optional) Download gpt-oss-20b manually for offline use:**
    ```
    huggingface-cli download openai/gpt-oss-20b --include "original/*" --local-dir gpt-oss-20b/
    ```
    Or use [Ollama](https://ollama.com/) for local inference.

## Usage
Run the main application:
```
python src/main.py
```
You will be prompted for commands. The robot will simulate vision, planning, and creative output.

### Example
```
You: Organize my desk
Robot: [Plan steps...]
Robot (creative): [Poem or story]
Robot: Task complete: Organize my desk
```

## Troubleshooting
- **RuntimeError: Using MXFP4 quantized models requires a GPU**
   - gpt-oss-20b requires a CUDA GPU for inference via Hugging Face Transformers.
   - If you do not have a GPU, use Ollama or a smaller model for CPU inference, or mock the model output for development.
- **Model download issues:**
   - Ensure you have a stable internet connection and enough disk space.
- **Symlink warnings on Windows:**
   - Enable Developer Mode or run Python as administrator to avoid degraded caching.

## Contributing
Contributions are welcome! Please open issues or pull requests for bug fixes, features, or documentation improvements.

## License
This project is licensed under the [Apache 2.0 License](LICENSE).

## Security
See [SECURITY.md](SECURITY.md) for reporting vulnerabilities and security best practices.
