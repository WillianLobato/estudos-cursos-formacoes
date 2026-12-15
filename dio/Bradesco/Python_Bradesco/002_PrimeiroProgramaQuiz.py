print("Hello World!\n")
print("QUIZ - Definindo o ambiente e primeiros passos com Python\n")

perguntas = [
    {
        "enunciado": "Questionário 1/6: Em Python 3, qual o comando correto para exibir a mensagem \"'Hello world!'\" na tela do usuário?",
        "opcoes": [
            "A - Nenhuma das alternativas.",
            "B - show(\"'Hello world!'\")",
            "C - PRINT(\"'hello world!'\")",
            "D - print \"'Hello world!'\".",
            "E - print(\"'Hello world!'\")"
        ],
        "correta": "E"
    },
    {
        "enunciado": "Questionário 2/6: Python está disponível para quais sistemas operacionais?",
        "opcoes": [
            "A - Apenas Windows",
            "B - Python é uma linguagem multiplataforma.",
            "C - Nenhuma das alternativas.",
            "D - Windows e Linux",
            "E - Windows e Mac"
        ],
        "correta": "B"
    },
    {
        "enunciado": "Questionário 3/6: Qual o comando utilizado para exibir a versão do interpretador Python?",
        "opcoes": [
            "A - python -version",
            "B - python -v",
            "C - python -V",
            "D - python --help",
            "E - Nenhuma das alternativas."
        ],
        "correta": "C"
    },
    {
        "enunciado": "Questionário 4/6: Quais são os paradigmas que Python implementa?",
        "opcoes": [
            "A - Apenas paradigma orientada a objetos",
            "B - Paradigma orientada a objetos e procedural",
            "C - Python é uma linguagem multiparadigma.",
            "D - Paradigma procedural e funcional",
            "E - Nenhuma das alternativas."
        ],
        "correta": "C"
    },
    {
        "enunciado": "Questionário 5/6: Sobre a tipagem de Python é correto afirmar que:",
        "opcoes": [
            "A - Possui tipagem dinâmica e fraca.",
            "B - Nenhuma das alternativas.",
            "C - Possui tipagem estática e fraca.",
            "D - Possui tipagem estática e forte.",
            "E - Possui tipagem dinâmica e forte."
        ],
        "correta": "E"
    },
    {
        "enunciado": "Questionário 6/6: Qual a extensão utilizada para criar um arquivo Python?",
        "opcoes": [
            "A - Nenhuma das alternativas.",
            "B - .pyo",
            "C - .py",
            "D - .python",
            "E - .pyc"
        ],
        "correta": "C"
    }
]

pontuacao = 0

for item in perguntas:
    print(item["enunciado"])
    for opcao in item["opcoes"]:
        print(opcao)
    
    resposta = input("Qual das alternativas está correta? ").strip().upper()
    
    if resposta == item["correta"]:
        print("Correto!\n")
        pontuacao += 1
    else:
        print(f"Incorreto! A resposta correta era {item['correta']}.\n")

print(f"Fim do quiz! Você acertou {pontuacao} de {len(perguntas)} perguntas.")