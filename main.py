import json
import requests

URL = "http://IP_ADDRESS:11434/api/chat"
messages = []

while True:
    content = input("Question: ")
    if content == "exit":
        break

    messages.append({"role": "user", "content": "Corrija e complete palavras ou frase, considerando que possam ser vocalizadas/ditadas, conter erros, coisas por extenso e anglicismos (SEM EXPLICAR, APENAS OUTPUT): " + content})

    payload = {
        "model": "qwen2.5-coder:7b",
        "messages": messages,
        "stream": True
    }

    answer = ""
    with requests.post(URL, json=payload, stream=True) as response:
        response.raise_for_status()
        for line in response.iter_lines():
            if line:
                piece = json.loads(line)["message"]["content"]
                print(piece, end="", flush=True)
                answer += piece
    print()

    messages.append({"role": "tool", "content": answer})
