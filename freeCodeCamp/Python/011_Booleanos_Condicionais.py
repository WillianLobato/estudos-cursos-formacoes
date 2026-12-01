"""
Como funcionam as declarações condicionais e os operadores de comparação?
As instruções condicionais, ou condicionais, permitem controlar o fluxo do programa com base no fato de determinadas condições serem verdadeiras ou falsas.

Mas antes de entrarmos em detalhes, vamos revisar os elementos básicos das instruções condicionais, começando pelos operadores de comparação. Os operadores de comparação permitem comparar dois ou mais valores e retornam um valor booleano.

Em uma lição anterior, você aprendeu que os valores booleanos são um dos tipos de dados em Python e só podem ser verdadeiros Trueou falsos False.

Usando operadores de comparação
Segue uma tabela com os operadores de comparação em Python:

Operador	Nome	Descrição
==	Igual	Verifica se dois valores são iguais.
!=	Não é igual a	Verifica se dois valores são diferentes.
>	Maior que	Verifica se o valor à esquerda é maior que o valor à direita.
<	Menos que	Verifica se o valor à esquerda é menor que o valor à direita.
>=	Maior ou igual a	Verifica se o valor à esquerda é maior ou igual ao valor à direita.
<=	Menor ou igual a	Verifica se o valor à esquerda é menor ou igual ao valor à direita.
Aqui estão algumas dessas expressões que resultam em Trueou False:
"""

print(3 > 4)  # False
print(3 < 4)  # True
print(3 == 4)  # False
print(4 == 4)  # True
print(3 != 4)  # True
print(3 >= 4)  # False
print(3 <= 4)  # True

"""
Usando ifinstruções
Esses operadores podem ser usados ​​em condicionais para comparar valores e executar determinado código com base no resultado da condicional, se verdadeira Trueou falsa False.

Em Python, a condicional mais básica é a ifinstrução `if`. Aqui está a sintaxe básica:

if condition:
    pass # Code to execute if condition is True
ifAs declarações começam com a ifpalavra-chave.

conditioné uma expressão seguida de dois pontos ( :).

O corpo da ifinstrução constitui um bloco de código , que é um grupo de instruções que pertencem ao mesmo contexto. Os espaços no início de uma linha são chamados de indentação. Em Python, a indentação determina quais instruções pertencem a um bloco de código.

No exemplo acima, o corpo da ifinstrução contém uma passinstrução. Quando uma passinstrução é executada, nada acontece. Esta é uma palavra-chave especial que pode ser usada como um marcador para código futuro e é útil quando blocos de código vazios não são permitidos.

O código dentro do corpo da ifinstrução é executado somente quando o Python considera a condição como verdadeira. As comparações mostradas aqui retornam `true` Trueou `false` False. Na próxima lição, você aprenderá como o Python trata outros valores em condições. Por exemplo:
"""
age = 18

if age >= 18:
    print("You are an adult.")  # This will print because the condition is True

"""
Os quatro espaços anteriores print('You are an adult')recuam essa linha e a posicionam dentro do ifbloco.

O código a seguir geraria uma exceção `\n` IndentationError, que é a maneira do Python sinalizar que a indentação é necessária em um determinado ponto do código:
"""
"""
age = 18

if age >= 18:
print('You are an adult') # IndentationError: expected an indented block after 'if' statement on line 3

Embora você possa usar qualquer número de espaços (desde que seja consistente) para determinar cada nível de indentação, o guia de estilo do Python recomenda o uso de quatro espaços.

Os blocos também são encontrados em loops e funções, sobre os quais você aprenderá em lições futuras.

Voltando ao nosso exemplo, se agefor menor que 18, nada será impresso no terminal:
"""
age = 12

if age >= 18:
    print("You are an adult.")  # Nothing shows up in the terminal

"""
Adicionando uma else cláusula
Mas e se você também quiser imprimir algo se `is` agefor menor que `is` 18? É aí que elseentra a cláusula `if`. A elsecláusula `if` é executada quando a ifcondição é falsa. Aqui está a sintaxe de uma if...elseinstrução `if`:

if condition:
    pass # Code to execute if condition is True
else:
    pass # Code to execute if condition is False
Por exemplo:
"""
age = 12

if age >= 18:
    print("You are an adult")  # Você é um adulto.
else:
    print("You are not an adult yet")  # You are not an adult yet / Você ainda não é um adulto.


'''
Observe que não é possível inserir nenhuma instrução entre o ifbloco e a elsecláusula. O código a seguir geraria um erro SyntaxError:

age = 12

if age >= 18:
    print('You are an adult')
print('Almost there!')
else: # SyntaxError: invalid syntax
    print('You are not an adult yet')
'''

'''
Adicionando elifCláusulas
Pode haver situações em que você queira levar em conta múltiplas condições. Para isso, o Python permite que você estenda sua ifinstrução com a elifpalavra-chave (else if).

Aqui está a sintaxe:

if condition1:
    pass # Code to execute if condition1 is True
elif condition2:
    pass # Code to execute if condition1 is False and condition2 is True
else:
    pass # Code to execute if all conditions are False
Por exemplo:
'''
age = 12

if age = >= 18
    print("You are an adult")
elif:
    print("You are a teenager")
else:
    print("You are a child")


# Observe que você pode usar quantas elifcláusulas quiser:
age = 2

if age >= 65:
    print('You are a senior citizen')
elif age >= 30:
    print('You are an adult in your prime')
elif age >= 18:
    print('You are a young adult')
elif age >= 13:
    print('You are a teenager')
elif age >= 3:
    print('You are a young child')
else:
    print('You are a toddler or an infant') # You are a toddler or an infant


'''
Perguntas:
Qual será o resultado do seguinte código?
'''
age = 12

if age >= 18:
    print('You are an adult')
elif age >= 13:
    print('You are a teenager')
else:
    print('You are a child') 