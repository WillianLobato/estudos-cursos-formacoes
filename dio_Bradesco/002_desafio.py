"""
Desafios de Código sobre Condicionais e Laços com Python no Setor Bancário
2 / 2 - Antifraude Bancario com Condicionais e Lacos

Desafio
Em um banco digital, o sistema antifraude faz uma verificacao simples antes de liberar um cartao virtual para compras. Durante um turno, um analista recebe uma sequencia de codigos de operacoes e precisa identificar rapidamente se a conta deve ser liberada, revisada ou bloqueada. Para treinar novos desenvolvedores, a equipe criou uma versao reduzida dessa regra, baseada apenas na contagem de operacoes suspeitas.

Voce deve ler uma lista de codigos inteiros e contar quantos deles sao suspeitos. Um codigo e suspeito se for negativo ou se for multiplo de 7. Ao final, aplique a regra: se nao houver operacoes suspeitas, a resposta deve ser LIBERAR; se houver de 1 a 2 suspeitas, a resposta deve ser REVISAR; se houver 3 ou mais suspeitas, a resposta deve ser BLOQUEAR. O problema deve ser resolvido com leitura da entrada, uso de condicionais e um laco para analisar todos os codigos. Cada codigo deve ser avaliado de forma independente, mesmo que um mesmo valor atenda as duas condicoes; nesse caso, ele conta apenas uma vez como suspeito.

Entrada
A primeira linha contem um inteiro N, indicando a quantidade de codigos. A segunda linha contem N inteiros separados por espaco, representando os codigos das operacoes.

Saída
Exiba uma unica string: LIBERAR, REVISAR ou BLOQUEAR, de acordo com a quantidade de codigos suspeitos encontrada.

Exemplos
A tabela abaixo apresenta exemplos de entrada e saída:

Entrada	Saída
4 1 2 3 5	LIBERAR
5 7 1 2 3 4	REVISAR
5 -1 14 2 3 4	REVISAR
6 -7 14 -3 8 21 1	BLOQUEAR
"""

n = int(input())
codigos = list(map(int, input().split()))

suspeitos = 0

for codigo in codigos[:n]:
    if codigo < 0 or codigo % 7 == 0:
        suspeitos += 1
    pass

if suspeitos == 0:
    print("LIBERAR")
elif suspeitos <= 2:
    print("REVISAR")
else:
    print("BLOQUEAR")
