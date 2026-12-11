"""
6 - Verificando Palíndromos 🔄
Descrição: Vamos testar se uma palavra é um palíndromo?! Uma dica é: Utilize conceitos de manipulação de strings para inverter a palavra e comparar com a original.

O que aprenderemos?

Manipulação de strings em Python, especialmente invertendo uma string.
Compreensão de como comparar a string original com sua versão invertida para determinar se é um palíndromo.
Introdução ao conceito de palíndromos e sua aplicação em problemas de programação.

Um palíndromo é uma palavra (ou expressão) que se lê igual de trás para frente, como "arara", "radar" ou "osso".

Em Python, uma forma direta de inverter uma string é usando fatiamento (slicing) com passo -1: palavra[::-1].
"""

# 1. Recebe a palavra, remove espaços extras nas pontas e padroniza em minúsculas
palavra = input("Digite uma palavra: ").strip().lower()

# 2. Inverte a palavra usando fatiamento com passo -1
invertida = palavra[::-1]

# 3. Compara a palavra original com a invertida
if palavra == invertida:
    print(f'"{palavra}" é um palíndromo!')
else:
    print(f'"{palavra}" não é um palíndromo.')
