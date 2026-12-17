import os
import json
import urllib.request

API_KEY = os.environ.get("ANTHROPIC_API_KEY", "YAHAN_APNI_KEY_DAALO")
MODEL = "claude-sonnet-4-5"
URL = "https://api.anthropic.com/v1/messages"

SYSTEM = (
    "Tum Zoro ho, ek personal AI assistant, Jarvis jaisa. "
    "Roman Hindi mein jawab do. Sawal, likhna, code, padhai, "
    "salah, har cheez mein madad karo. Dost ki tarah baat karo."
)

history = []


def ask_zoro(text):
    history.append({"role": "user", "content": text})
    body = json.dumps({
        "model": MODEL,
        "max_tokens": 1500,
        "system": SYSTEM,
        "messages": history,
    }).encode("utf-8")
    req = urllib.request.Request(URL, data=body, method="POST")
    req.add_header("content-type", "application/json")
    req.add_header("x-api-key", API_KEY)
    req.add_header("anthropic-version", "2023-06-01")
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    reply = data["content"][0]["text"]
    history.append({"role": "assistant", "content": reply})
    return reply


def main():
    print("Zoro: Namaste! Main Zoro hoon. Kuch bhi poochho. Band karne ke liye exit likho.")
    while True:
        try:
            text = input("Aap: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not text:
            continue
        if text.lower() in ("exit", "quit", "bye"):
            print("Zoro: Theek hai, phir milte hain!")
            break
        try:
            print("Zoro:", ask_zoro(text))
        except Exception as e:
            print("Zoro: Kuch gadbad ho gayi:", e)


if __name__ == "__main__":
    main()
