"""
O que é escopo em Python e como funciona?
O escopo determina onde você pode usar uma variável no seu código.

Python possui regras de escopo adicionais. Por enquanto, concentre-se no escopo local e global.

Uma variável criada fora de uma função tem escopo global. Você pode usá-la tanto dentro quanto fora de funções.

Uma variável criada dentro de uma função tem escopo local. Você só pode usá-la dentro dessa função. Os parâmetros da função também são variáveis ​​locais.

Eis um exemplo de abrangência local e global:

Código de exemplo
"""

tax_rate = 0.1


def calculate_tax(price):
    tax = price * tax_rate
    return tax


print(calculate_tax(50))
print(tax_rate)
# print(tax)  # NameError: name 'tax' is not defined

"""
A tax_ratevariável é global porque é criada fora da função. A calculate_taxfunção pode lê-la, e a segunda print()chamada também pode lê-la.

O priceparâmetro e a taxvariável são locais a calculate_tax. Eles estão disponíveis enquanto essa função estiver em execução, mas não fora dela. A última print()chamada gera uma exceção NameErrorporque taxnão está definida no escopo global.

Em Python, os argumentos são passados ​​por atribuição. Quando você chama uma função, cada parâmetro se torna um nome local que inicialmente se refere ao objeto fornecido como argumento. O Python não copia esse objeto automaticamente.

Reatribuir um parâmetro faz com que esse nome local se refira a um objeto diferente. Isso não altera a variável que você passou para a função:

Código de exemplo
"""


def double_number(number):
    number = number * 2
    print(number)


original = 10
double_number(original)
print(original)

"""
Quando a função double_number(original)é chamada, tanto `x` quanto ` numbery` originalinicialmente se referem ao inteiro `x` 10. A atribuição number = number * 2faz com que o parâmetro local ` x` numberse refira a `y` 20. A variável `x` originalainda se refere a `y` 10, portanto, imprimi-la após a chamada da função mostra que seu valor não foi alterado.
"""
