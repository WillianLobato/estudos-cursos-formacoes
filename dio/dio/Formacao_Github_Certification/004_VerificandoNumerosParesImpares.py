"""
4 - Verificando Números Pares e Ímpares 🧮
Descrição: Como entrada, receba um número inteiro e verifique se ele é par ou ímpar. Uma dica é: Utilize condicionais para realizar a verificação e, se possível, faça uso do Github Copilot(ou outra IA) para otimizar a estrutura do código.

O que aprenderemos?

Utilização de condicionais em Python (if, else) para realizar verificações.
Introdução ao conceito de operador de módulo (%) para verificar se um número é par ou ímpar.
Exploração do uso de uma ferramenta de IA, como o Github Copilot, para otimizar a estrutura do código.
"""

# 1. Recebe um número inteiro do usuário
numero = int(input("Digite um número inteiro: "))

# 2. Verifica o resto da divisão por 2 usando condicionais (if / else)
if numero % 2 == 0:
    print(f"O número {numero} é PAR.")
else:
    print(f"O número {numero} é ÍMPAR.")
