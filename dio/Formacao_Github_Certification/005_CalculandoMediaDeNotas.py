"""
5 - Calculando Média de Notas 📚
Descrição: Agora vamos calcular a média de três notas fornecidas na entrada do usuário. Uma dica é: Utilize operadores aritméticos para realizar o cálculo da média.

O que aprenderemos?

Uso de variáveis para armazenar dados fornecidos pelo usuário.
Aplicação de operadores aritméticos (+, /) para calcular a média de um conjunto de valores.
Prática na solicitação e manipulação de entrada do usuário.

"""

# 1. Solicita as três notas (float aceita valores decimais)
nota_1 = float(input("Digite a primeira nota: "))
nota_2 = float(input("Digite a segunda nota: "))
nota_3 = float(input("Digite a terceira nota: "))

# 2. Soma as notas e divide por 3 (parênteses garantem a ordem correta)
soma_nota = (nota_1 + nota_2 + nota_3) / 3

# 3. Exibe o resultado formatado com 2 casas decimais
print(f"A média das notas é: {soma_nota:.2f}")
