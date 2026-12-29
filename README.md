# trendsia-p0-corretor-transcricao

Programa de terminal que corrige textos gerados por reconhecimento de voz (ditado) em português do Brasil, usando um LLM local para entender o contexto e consertar termos técnicos, palavras trocadas pelo som, números e pontuação.

---

## O Problema

Quando eu dito mensagens no celular, o reconhecimento de voz erra de um jeito previsível: termos técnicos viram palavras comuns, siglas viram sílabas soltas e o texto chega sem pontuação. Por exemplo:

| Transcrito | Correto |
|---|---|
| o pico dáblio conversa com o sensor pelo i dois cê | O Pico W conversa com o sensor pelo I2C. |
| fiz o comite e dei puxe na Breno te nova | Fiz o commit e dei push na branch nova. |
| comprei ingresso pro conserto da orquestra | Comprei ingresso pro concerto da orquestra. |

*(Todos os exemplos deste repositório são fictícios.)*

### Por que um LLM e não uma regex?

No início eu estava procurando um caso de uso que o regex não resolveria, então decidi fazer o projeto sobre texto ditado, pois percebi que muitos softwares de speech-to-text acabam transcrevendo o que é falado com erros: usando erroneamente palavras em português ao decodificar anglicismos, gerando saídas com erros em palavras que acabam fora de contexto numa frase e outras situações.

As situações demonstradas a seguir mostram quando o modelo de linguagem é uma alternativa interessante:
- "rati sinco" só vira "RAID 5" se o modelo souber que o assunto é armazenamento.
- "conserto" está errado em "conserto da orquestra", mas certo em "conserto do ar-condicionado".
- "sessão de cinema" e "seção de eletrônicos" estão **ambas certas**, e uma regex de substituição trocaria uma delas.

Nenhuma lista fixa de substituições resolve esses casos sem quebrar outros.

---

## Como funciona

```
texto ditado → prompt de sistema com regras + texto → Ollama (API REST) → texto corrigido no terminal
```

- Cada correção é **independente**: o programa não guarda histórico entre uma pergunta e outra.
- As regras do corretor ficam num prompt de sistema (não inventar nem remover informação, manter gírias, marcar dúvidas como `[opção1/opção2]`, responder sem markdown).

---

## Requisitos

Para o código
- **Python** 3.X *(preencher com a versão usada: `python --version`)*

Para o modelo (se for rodar em casa ou em uma nuvem que tenha acesso)
- **Ollama** 0.30.0 ou superior: https://ollama.com/download
- Uns **4 GB de RAM >>livres<<** para o modelo `qwen3.5:4b` (roda só na CPU)

---

## Instalação

```bash
git clone https://github.com/JacoMartins/trendsia-p0-corretor-transcricao.git
cd trendsia-p0-corretor-transcricao

python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

pip install -r requirements.txt
```

---

## Execução

```bash
python main.py
```

Digite ou cole o texto transcrito e pressione Enter. Para sair, digite `exit`.

```
Question: o técnico veio fazer o concerto do ar condicionado
O técnico veio fazer o conserto do ar-condicionado.
```

---

## Testes realizados

### Casos de sucesso

Frases curtas com o `qwen3.5:4b`, `temperature 0` e `think: false`:

| Tipo de erro | Resultado |
|---|---|
| Termo técnico ("páiton três ponto doze") | ✅ Python 3.12 |
| Sigla ("jeiço", "ápi") | ✅ JSON, API |
| Homófono dependente do contexto ("concerto" do técnico) | ✅ conserto |
| Palavras certas parecidas (sessão/seção) | ✅ manteve as duas |
| Frase sem erro | ✅ devolveu igual |
| Gíria e palavrão | ✅ manteve |
| Sigla soletrada desconhecida ("ene vê eme") | ❌ inventou texto |

Placar: **7 certas, 2 parciais, 1 errada** em 10 frases. Em um texto longo (~150 palavras, 14 armadilhas), acertou **8 de 14** sem resumir nem cortar informação.

### Casos de falha

| Situação | Comportamento atual |
|---|---|
| Ollama fora do ar ou IP errado | *(preencher após o tratamento de erros)* |
| Timeout | *(preencher)* |
| Modelo não baixado (erro 404) | *(preencher)* |
| Entrada vazia | *(preencher)* |
| Credencial ausente/inválida | *(simulado com mock, já que o Ollama não usa chave)* |

---

### Hardware de referência

Testado com o Ollama num notebook antigo usado como servidor: Ryzen 5 3500U, 8 GB de RAM (6 GB disponíveis), Ubuntu Server mínimo, inferência só na CPU. O cliente rodou no Windows, pela rede local.

---

## Limitações conhecidas

- Em textos longos, o modelo às vezes corrige um termo e deixa "restos" do som original ("Raspberry Pi pai cinco").
- Termos raros que o modelo não conhece (ex.: "NVMe" soletrado) podem ser trocados por texto inventado.
- Ainda formaliza algumas gírias ("pra" → "para") em parte dos casos.

---

## Uso de ferramentas de IA

Usei o Claude (Anthropic) como **fonte de informações e revisor** durante o projeto:

- explicação de conceitos (papéis de mensagem da API, quantização, parâmetros de amostragem);
- revisão do código que eu escrevi, apontando bugs (ex.: `role: "tool"` causando o vazamento de `<tool_response>`, parâmetros no lugar errado do payload);
- redação das frases de teste;
- **rascunho/template deste README**.

---

## Estrutura

```
.
├── main.py           # programa principal
├── requirements.txt  # dependências
├── .env.example      # modelo das variáveis de ambiente
└── README.md
```
