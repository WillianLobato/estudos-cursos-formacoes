"""
Descrição: Agora vamos solicitar uma string e um número inteiro como entrada. Depois teremos que retornar a string repetida o número de vezes informado.

O que aprenderemos?

> Manipulação de Strings (string)
> Números Inteiros (int)
> Múltiplas repetições
> Entrada de dados
> Aproveitar as sugestões do Github Copilot
"""

# 1. Solicita o texto e remove espaços extras nas pontas
texto = input("Digite um texto: ").strip()

# 2. Converte a entrada para número inteiro (int)
vezes = int(input("Digite a quantidade de repetições: "))

# 3. Repete a string o número de vezes informado
resultado = texto * vezes

# 4. Exibe o resultado final
print("Resultado:", resultado)
