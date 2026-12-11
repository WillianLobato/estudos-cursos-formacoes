"""
1 - Concatenando Dados 🐾
Descrição: Vamos receber dois dados diferentes do usuário e concatena-los em uma única string?!

O que aprenderemos?

> Manipulação de Strings (string)
> Concatenação
> Entrada de dados
> Utilização eficiente do Github Copilot
"""

# 1. Recebe os dados do usuário (input sempre retorna uma string por padrão)
dado_1 = input("Digite o primeiro dado: ").strip()
dado_2 = input("Digite o segundo dado: ").strip()

# 2. Concatena os dados em uma única string com um espaço entre eles
resultado = dado_1 + " " + dado_2

# 3. Exibe o resultado final
print("Resultado concatenado:", resultado)
