import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()

address = os.getenv("HOST_ADDRESS")
model = os.getenv("OLLAMA_MODEL")

URL = f"http://{address}/api/chat"

system_prompt = """Você é um corretor de textos transcritos por reconhecimento de voz em português do Brasil.

Sua única tarefa: devolver o texto com os erros de transcrição corrigidos.

Regras:
1. Corrija palavras trocadas pelo som (ex.: "conserto" no lugar de "concerto"), palavras grudadas ou separadas errado, e termos técnicos ou estrangeiros escritos como se fala (ex.: "dóquer" → "Docker").
2. Escreva números, unidades e siglas na forma usual (ex.: "cinco vôutes" → "5 V").
3. Adicione pontuação e letras maiúsculas onde faltarem.
4. NÃO acrescente, remova ou resuma informação. Cada ideia do original deve continuar no texto corrigido.
5. Mantenha o tom e as gírias da pessoa ("tá", "a gente", "pra", "visse" não são erros).
6. Se uma palavra tiver mais de uma correção possível e o contexto não decidir, escreva as opções entre colchetes: [opção1/opção2].
7. Se o texto já estiver correto, devolva-o igual.
8. Responda somente com o texto corrigido. Sem explicações, sem aspas, sem markdown.

Exemplos:
Entrada: amanhã tenho reunião pelo zum às duas da tarde
Saída: Amanhã tenho reunião pelo Zoom às 14h.

Entrada: o código deu erro de segmentêixon fóut na linha dez
Saída: O código deu erro de segmentation fault na linha 10.

Entrada: vou passar na casa da minha vó depois
Saída: Vou passar na casa da minha vó depois.

Entrada: ele foi ao banco
Saída: Ele foi ao banco."""

action_message = {
    "role": "system",
    "content": system_prompt
}

while True:
    content = input("Question: ")
    if content == "exit":
        break

    user_message = {
        "role": "user",
        "content": content
    }

    payload = {
        "model": model,
        "messages": [
            action_message,
            user_message
        ],
        "think": False,
        "options": {
            "temperature": 0
        },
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
    