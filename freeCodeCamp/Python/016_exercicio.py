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


def use_eggs(available_eggs, eggs_to_use):
    pass


"""
Etapa 7
Dentro da sua use_eggsfunção, você precisa verificar se tem ovos suficientes para cozinhar. Você pode fazer isso usando uma ifinstrução `if`.

Substitua a passpalavra-chave por uma ifinstrução que verifica se eggs_to_useé maior que ( >) available_eggs. Dentro do ifbloco, imprima a string The kitchen does not have enough eggs..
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


def use_eggs(available_eggs, eggs_to_use):
    if eggs_to_use > available_eggs:
        print("The kitchen does not have enough eggs.")


"""
Etapa 8
Se você não tiver ovos suficientes, não tente cozinhar! Você precisa de uma maneira de impedir que a função continue rodando.

Você pode usar a returnpalavra-chave para isso. Quando uma função encontra uma returninstrução `stop`, ela para de executar imediatamente e retorna o valor retornado para o local onde foi chamada.

Por exemplo:

Código de exemplo
def cook_dish():
    message = "The dish is ready to serve!"
    return message
    print("This line will never run.")

print(cook_dish())  # Output: The dish is ready to serve!
Dentro do seu ifbloco, abaixo da instrução print, use a returnpalavra-chave para retornar o valor de available_eggs.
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


def use_eggs(available_eggs, eggs_to_use):
    if eggs_to_use > available_eggs:
        print("The kitchen does not have enough eggs.")

        return available_eggs


"""
Etapa 9
Se a ifcondição for verdadeira False(ou seja, se você tiver ovos suficientes), a função ignorará o ifbloco e continuará executando o restante do código.

Agora você precisa processar seus dados e retornar um novo valor calculado.

Fora do seu ifbloco (no mesmo nível de indentação da ifpalavra-chave), use uma print()chamada e uma f-string para imprimir f'{eggs_to_use} egg(s) used out of {available_eggs} available.'.

Em seguida, na linha seguinte, returno número restante de ovos é obtido subtraindo-se eggs_to_usede available_eggs.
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


def use_eggs(available_eggs, eggs_to_use):
    if eggs_to_use > available_eggs:
        print("The kitchen does not have enough eggs.")
        return available_eggs

    print(f"{eggs_to_use} egg(s) used out of {available_eggs} available.")
    return available_eggs - eggs_to_use


"""
Etapa 10
Agora que sua use_eggsfunção está completa, você pode testá-la. Ao chamar uma função que requer parâmetros , você passa os valores específicos dentro dos parênteses. Esses valores são conhecidos como argumentos .

Aqui está um exemplo de como chamar uma função com argumentos:

Código de exemplo
def calculate_sum(a, b):
    print(a + b)
calculate_sum(3, 1) # Output: 4
Neste exemplo, as duas primeiras linhas são a definição da função, onde ae bsão os parâmetros. A última linha, calculate_sum(3, 1), é a chamada da função. Os valores 3e 1são os argumentos. Eles são associados aos parâmetros por posição, portanto 3é atribuído a ae 1é atribuído a b.

Na parte inferior do seu código, chame a sua use_eggsfunção e passe dois argumentos: a available_eggsvariável global e o número 1(que representa a quantidade de ovos que você deseja usar).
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


def use_eggs(available_eggs, eggs_to_use):
    if eggs_to_use > available_eggs:
        print("The kitchen does not have enough eggs.")
        return available_eggs

    print(f"{eggs_to_use} egg(s) used out of {available_eggs} available.")
    return available_eggs - eggs_to_use


use_eggs(available_eggs, 1)

"""
Etapa 11
Você acabou de chamar a função use_eggs(available_eggs, 1). Lembre-se da lição sobre escopo: os parâmetros de uma função são variáveis ​​locais e retornar um valor não atualiza automaticamente a variável global passada como argumento. Preveja o valor da available_eggsvariável global após essa chamada.

Na parte inferior do seu código, use a print()função para imprimir available_eggse verificar sua previsão.

O resultado ainda está como está 1porque você não atribuiu a contagem retornada de volta à variável global. Nos próximos passos, você usará o valor retornado para atualizar seu inventário.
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


def use_eggs(available_eggs, eggs_to_use):
    if eggs_to_use > available_eggs:
        print("The kitchen does not have enough eggs.")
        return available_eggs

    print(f"{eggs_to_use} egg(s) used out of {available_eggs} available.")
    return available_eggs - eggs_to_use


use_eggs(available_eggs, 1)

print(available_eggs)

"""
Etapa 12
Uma função pode chamar outra função e usar o valor retornado por ela. Por exemplo:

Código de exemplo
def calculate_sum(a, b):
    return a + b

def show_total(a, b):
    total = calculate_sum(a, b)
    print(total)

show_total(3, 4) # 7
Aqui, show_totala função chama a função calculate_sum, atribui o valor retornado à variável local totale o imprime.

Em seguida, você criará uma função que verifica se um ovo está disponível e use_eggso utiliza. Abaixo da sua print(available_eggs)declaração, defina uma função vazia chamada make_fried_eggque recebe available_eggscomo único parâmetro.

passPor enquanto, use a palavra-chave dentro do corpo do texto.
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


def use_eggs(available_eggs, eggs_to_use):
    if eggs_to_use > available_eggs:
        print("The kitchen does not have enough eggs.")
        return available_eggs

    print(f"{eggs_to_use} egg(s) used out of {available_eggs} available.")
    return available_eggs - eggs_to_use


use_eggs(available_eggs, 1)
print(available_eggs)


def make_fried_egg(available_eggs):
    pass


"""
Etapa 13
Antes de preparar um ovo frito, você precisa verificar se tem todos os ingredientes necessários. Para isso, compare a quantidade de ovos que você tem com a quantidade indicada na receita.

Dentro da sua make_fried_eggfunção, substitua a passpalavra-chave por uma variável chamada has_enough_eggs. Atribua a ela o resultado da verificação se available_eggsé maior ou igual a 1.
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


def use_eggs(available_eggs, eggs_to_use):
    if eggs_to_use > available_eggs:
        print("The kitchen does not have enough eggs.")
        return available_eggs

    print(f"{eggs_to_use} egg(s) used out of {available_eggs} available.")
    return available_eggs - eggs_to_use


use_eggs(available_eggs, 1)
print(available_eggs)


def make_fried_egg(available_eggs):
    has_enough_eggs = available_eggs >= 1


"""
Etapa 14
A chamada anterior use_eggsretornou o número restante de ovos, mas você não atribuiu esse resultado a uma variável. Desta vez, você usará o valor retornado para atualizar a contagem local de ovos em make_fried_egg.

Para atualizar efetivamente seu estoque, você precisa capturar o valor retornado, atribuindo-o a uma variável.

Dentro da sua make_fried_eggfunção, use uma if/elseinstrução para verificar a has_enough_eggsvariável.

Se has_enough_eggsfor True, reatribua sua available_eggsvariável ao resultado de use_eggs(available_eggs, 1)e imprima a mensagem Made a fried egg. Yummy!.

Caso contrário, dentro de um elsebloco, imprima a mensagem Could not make a fried egg. Not enough eggs!.
"""

