# Local AI Chat Assistant

A lightweight command-line chat interface for running AI models locally using Ollama. No cloud services, no API keys — just Python and a local model.

## How it works

Sends prompts to a local Ollama instance via its API and prints the AI's response directly in the terminal.

## Requirements

- Python 3
- [Ollama](https://ollama.com) installed and running
- A model pulled (e.g., `ollama pull huihui_ai/qwen2.5-coder-abliterate:3b`)

## Usage

```bash
python3 chat_with_ai.py
```

Type your prompts and the AI responds. Type `quit`, `exit`, or `bye` to stop.

## What this shows

- Python fundamentals (loops, conditionals, API calls)
- Working with REST APIs
- CLI application design
- Clean, readable code
