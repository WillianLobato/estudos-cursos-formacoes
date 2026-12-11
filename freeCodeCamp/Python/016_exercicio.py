"""
Etapa 1
Neste workshop, você praticará a escrita de funções Python reutilizáveis ​​e a aplicação de escopo local e global para construir um rastreador de inventário de cozinha.

Para começar, você deve definir alguns dados básicos para o seu inventário de cozinha. Crie três variáveis: available_eggs, available_flour, e available_sugar, e atribua a elas os valores 1, 2, e 3, respectivamente.
"""

available_eggs = 1
available_flour = 2
available_sugar = 3

"""
Etapa 2
Chegou a hora de criar uma função para verificar o que você tem na sua cozinha. Em Python, você define funções usando a defpalavra-chave `function`, seguida pelo nome da função, parênteses ()e dois pontos :.

Aqui está um exemplo de como definir uma função simples:

Código de exemplo
def my_function():
    pass
Defina uma função vazia chamada check_kitchen_stock. Use a passpalavra-chave dentro do corpo da função por enquanto para que o Python não lance uma exceção SyntaxError.

Lembre-se de que o Python depende da indentação para definir blocos de código. Portanto, certifique-se de indentar o corpo da função.
"""
available_eggs = 1
available_flour = 2
available_sugar = 3


def check_kitchen_stock():
    pass


"""
Etapa 3
As funções têm seu próprio escopo local. Isso significa que as variáveis ​​criadas dentro de uma função são como ingredientes guardados na despensa da cozinha: elas só podem ser acessadas dentro dessa função específica.

No entanto, as funções não são completamente isoladas. Elas podem ler variáveis ​​globais definidas fora de seu escopo. Podem usar essas variáveis ​​para realizar cálculos, tomar decisões ou criar novas variáveis ​​locais.

Dentro da sua check_kitchen_stockfunção, substitua a passpalavra-chave por uma nova variável chamada total_itemse atribua a ela a soma de available_eggs, available_flour, e available_sugar.
"""
available_eggs = 1
available_flour = 2
available_sugar = 3


def check_kitchen_stock():
    total_items = available_eggs + available_flour + available_sugar


"""
Etapa 4
Agora que você calculou o total, deve exibir o inventário. Lembre-se das lições anteriores que você pode usar a print()função com f-strings para incluir variáveis ​​na sua saída.

Dentro da sua check_kitchen_stockfunção, abaixo da total_itemsvariável, adicione exatamente estas quatro instruções de impressão:

print(f'The kitchen has {total_items} total items:')
print(f'- {available_eggs} eggs')
print(f'- {available_flour} flour')
print(f'- {available_sugar} sugar')
"""
available_eggs = 1
available_flour = 2
available_sugar = 3


def check_kitchen_stock():
    total_items = available_eggs + available_flour + available_sugar

    print(f"The kitchen has {total_items} total items:")
    print(f"- {available_eggs} eggs")
    print(f"- {available_flour} flour")
    print(f"- {available_sugar} sugar")


"""
Etapa 5
O Python lê o defbloco e memoriza a função, mas não executa o código dentro dele imediatamente.

Para executar o código e ver o resultado, você precisa chamar (ou invocar) a função. Faça isso digitando o nome da função seguido de parênteses.

Por exemplo:

Código de exemplo
my_function()
Na parte inferior do seu código, fora da função, chame a sua check_kitchen_stockfunção.
"""
available_eggs = 1
available_flour = 2
available_sugar = 3


def check_kitchen_stock():
    total_items = available_eggs + available_flour + available_sugar
    print(f"The kitchen has {total_items} total items:")
    print(f"- {available_eggs} eggs")
    print(f"- {available_flour} flour")
    print(f"- {available_sugar} sugar")


check_kitchen_stock()

"""
Etapa 6
Agora que você sabe o que tem na sua cozinha, pode usar esses itens para cozinhar. Para isso, crie uma nova função que aceite parâmetros. Pense nos parâmetros como espaços reservados para os dados que você passa para a função ao chamá-la.

Aqui está uma função que aceita dois parâmetros, ax e y b, e imprime a soma deles no terminal.

Código de exemplo
def calculate_sum(a, b):
    print(a + b)

calculate_sum(3, 1) # Output: 4
Abaixo da sua check_kitchen_stockfunção, defina uma função vazia chamada use_eggsque aceite dois parâmetros: available_eggse eggs_to_use, nessa ordem.

Observe que, se você der a um parâmetro exatamente o mesmo nome de uma variável global (como ` available_eggs_`), a função usará seu próprio parâmetro local available_eggsem vez do global. Isso é conhecido como sombreamento de nome, já que a variável local "sombreia" a global.

passPor enquanto, use a palavra-chave dentro do corpo do texto.
"""
