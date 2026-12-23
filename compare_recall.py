"""Assignment 3: recent-only vs semantic vs summarized recall. Needs Ollama running."""
import time
import requests
from server import OLLAMA, cosine, embed

TURNS = [
    "Customer: Where is order A101? Agent: It has shipped, ETA two days.",
    "Customer: Can I return an unopened item? Agent: Yes, within 30 days of delivery.",
    "Customer: How long is standard shipping? Agent: Three to five business days.",
]
QUESTION = "When will my parcel A101 arrive?"

def recent():
    return TURNS[-1]

def semantic():
    q = embed(QUESTION)
    return max(TURNS, key=lambda t: cosine(q, embed(t)))  # embeds every turn each time

def summarized():
    r = requests.post(f"{OLLAMA}/api/chat", timeout=120, json={
        "model": "qwen3.5:2b", "stream": False, "think": False, "options": {"temperature": 0},
        "messages": [{"role": "user", "content": "Summarize these turns in 2 sentences, keeping order numbers and dates:\n" + "\n".join(TURNS)}]})
    r.raise_for_status()
    return r.json()["message"]["content"]

for method in (recent, semantic, summarized):
    start = time.perf_counter()
    result = method()
    print(f"\n{method.__name__}: {time.perf_counter() - start:.2f}s | mentions A101: {'A101' in result}\n{result}")
