"""
Desafios de Código sobre Condicionais e Laços com Python no Setor Bancário
1 / 2 - Auditoria Bancaria com Condicionais e Laços em Python

Desafio
Em um banco digital, o sistema de auditoria precisa revisar uma sequencia de operacoes feitas por um caixa automatico. Cada operacao pode ser um deposito, um saque ou um valor invalido. Como a equipe quer um verificador simples para treinar novos programadores, voce deve criar um programa que percorra todas as operacoes e decida o resultado final da conta.

Implemente uma solucao que leia a quantidade de operacoes e, em seguida, processe cada valor inteiro informado. Valores positivos representam depositos, valores negativos representam saques e o valor zero representa uma operacao invalida, que deve ser ignorada. O saldo inicial da conta e 0. Se em qualquer momento um saque fizer o saldo ficar negativo, o programa deve interromper o processamento imediatamente e exibir saldo insuficiente. Caso contrario, ao final, exiba saldo X, em que X e o saldo final. Esse desafio exige o uso de condicionais para classificar cada operacao e de laco para percorrer a lista de valores.

Entrada
A primeira linha contem um inteiro N, indicando a quantidade de operacoes. As N linhas seguintes contem um inteiro cada, representando uma operacao bancaria. Os valores devem ser processados na ordem em que aparecem.

Saída
Se algum saque tornar o saldo negativo, imprima exatamente saldo insuficiente. Caso isso nao aconteca, imprima exatamente saldo X, onde X e o saldo final apos processar todas as operacoes validas.

Exemplos
A tabela abaixo apresenta exemplos de entrada e saída:

Entrada	Saída
4 10 -3 0 5	saldo 12
3 8 -10 4	saldo insuficiente
5 0 0 7 -2 -1	saldo 4
2 0 0	saldo 0
"""

quantidade_operacoes = int(input())
saldo = 0
saldo_insuficiente = False

for _ in range(quantidade_operacoes):
    operacao = int(input())

    if operacao == 0:
        continue

    saldo += operacao

    if saldo < 0:
        saldo_insuficiente = True
        break

if saldo_insuficiente:
    print("saldo insuficiente")
else:
    print(f"saldo {saldo}")
