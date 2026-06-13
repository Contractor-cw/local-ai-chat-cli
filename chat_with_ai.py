import requests

print("=== Local AI Chat Assistant ===")
print("Type 'quit' to exit\n")

while True:
    prompt = input("You: ")

    if prompt.lower() in ['quit', 'exit', 'bye']:
        print("Goodbye!")
        break

    print("\nAI is thinking...")

    response = requests.post('http://localhost:11434/api/generate', json={
        'model': 'huihui_ai/qwen2.5-coder-abliterate:3b',
        'prompt': prompt,
        'stream': False
    })

    if response.status_code == 200:
        print(f"\nAI: {response.json()['response']}\n")
    else:
        print(f"\nError: {response.status_code}\n")
