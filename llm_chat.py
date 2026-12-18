"""LLM: yerelde çalışan Llama 3.2 3B (Ollama)."""
import ollama

MODEL = "llama3.2:3b"

print("Çıkmak için 'q' yaz.\n")
history = []
while True:
    q = input("Sen: ").strip()
    if q.lower() in ("q", "quit", "exit"):
        break
    history.append({"role": "user", "content": q})
    response = ollama.chat(model=MODEL, messages=history)
    answer = response["message"]["content"]
    history.append({"role": "assistant", "content": answer})
    print("LLM:", answer, "\n")
