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
    print(
        "You are not an adult yet"
    )  # You are not an adult yet / Você ainda não é um adulto.


"""
Observe que não é possível inserir nenhuma instrução entre o ifbloco e a elsecláusula. O código a seguir geraria um erro SyntaxError:

age = 12

if age >= 18:
    print('You are an adult')
print('Almost there!')
else: # SyntaxError: invalid syntax
    print('You are not an adult yet')
"""

"""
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
"""
age = 12

if age >= 18:
    print("You are an adult")
elif age >= 13:
    print("You are a teenager")
else:
    print("You are a child")  # You are a child

# Observe que você pode usar quantas elifcláusulas quiser:
age = 2

if age >= 65:
    print("You are a senior citizen")
elif age >= 30:
    print("You are an adult in your prime")
elif age >= 18:
    print("You are a young adult")
elif age >= 13:
    print("You are a teenager")
elif age >= 3:
    print("You are a young child")
else:
    print("You are a toddler or an infant")  # You are a toddler or an infant


"""
Perguntas:
Qual será o resultado do seguinte código?
"""
age = 12

if age >= 18:
    print("You are an adult")  # Você é adulto
elif age >= 13:
    print("You are a teenager")  # Você é adolescente
else:
    print("You are a child")  #  Você é uma criança


"""
O que são valores verdadeiros e falsos, e como funcionam os operadores booleanos e o curto-circuito?
Na lição anterior, você aprendeu como usar operadores de comparação e instruções condicionais para controlar o fluxo de seus programas.

Embora essas funções sejam muito poderosas, você frequentemente se deparará com situações em que precisará comparar vários valores simultaneamente. Isso pode levar a instruções condicionais aninhadas, por exemplo:
"""
is_citizen = True
age = 25

if is_citizen:
    if age >= 18:
        print(
            "You are eligible to vote"
        )  # You are eligible to vote - Você é elegível para votar
    else:
        print("You are not eligible to vote")  # Você não é elegível para votar
else:
    print("You are not eligible to vote")  # Você não é elegível para votar


"""
O exemplo acima primeiro verifica se ` is_citizenis` é ` True. Se for, ele então passa para a ifinstrução aninhada e verifica se ` ageis` é maior ou igual a 18`. Como ` ageis` é maior ou igual a ` 18,`, a mensagem impressa no terminal será ` You are eligible to vote. Se ` is_citizenis` fosse ` False,`, a mensagem impressa no terminal seria ` You are not eligible to vote.

Se você estiver trabalhando com instruções condicionais mais complexas, poderá usar os operadores `if` and, or`else` e ​​`while` do Python not.

Mas antes de nos aprofundarmos nesses operadores, vamos dar uma olhada no que são valores verdadeiros e valores falsos.

Valores verdadeiros e falsos
Em Python, todo valor possui um valor booleano inerente, ou seja, um sentido embutido que indica se ele deve ser tratado como verdadeiro Trueou falso Falseem um contexto lógico. Muitos valores são considerados verdadeiros (truthy) , o que significa que são tratados como verdadeiros Trueem um contexto lógico. Outros são falsos (falsy) , o que significa que são avaliados como falsos False.

Aqui estão alguns valores falsos:

False
Número inteiro0
Flutuar0.0
Cadeias vazias""
Outros valores, como números diferentes de zero e sequências não vazias, são considerados verdadeiros.

Se você quiser verificar se um valor é verdadeiro (truthy) ou falso (falsy), pode usar a função integrada bool(). Ela converte explicitamente um valor para seu equivalente booleano e retorna verdadeiro True(truthy) para valores verdadeiros e falso False(falsy) para valores falsos. Aqui estão alguns exemplos:
"""
print(bool(False))  # False
print(bool(0))  # False
print(bool(""))  # False

print(bool(True))  # True
print(bool(1))  # True
print(bool("Hello"))  # True

"""
Operadores Booleanos
Agora que você entende os valores verdadeiros (truthy) e falsos (falsy), podemos dar uma olhada nos operadores booleanos, também conhecidos como operadores lógicos. Esses operadores especiais permitem combinar múltiplas expressões para criar uma lógica de tomada de decisão mais complexa em seu código.

Existem três operadores booleanos em Python: and`&` or, `&` e `& not`.

O andOperador
Vamos primeiro analisar o andoperador.

O andoperador recebe dois operandos e retorna o primeiro se for falso; caso contrário, retorna o segundo. Ambos os operandos devem ser verdadeiros para que uma expressão resulte em um valor verdadeiro.

Eis um exemplo:

Código de exemplo
is_citizen = True
age = 25

print(is_citizen and age) # 25
No exemplo acima, o número 25 é impresso no terminal porque o andoperador avaliará o segundo operando se o primeiro operando for verdadeiro True. O andoperador é conhecido como operador de curto-circuito. Curto-circuito significa que o Python verifica os valores da esquerda para a direita e para assim que determina o resultado final.

Você frequentemente usará instruções and`within` ifpara verificar se várias condições são atendidas. Veja como você pode refatorar o exemplo anterior para usar o andoperador `within` em vez de instruções aninhadas if:
"""
is_citizen = True
age = 25

if is_citizen and age >= 18:
    print("You are eligible to vote")  # Você é elegível para votar
else:
    print("You are not eligible to vote")  # Você não é elegível para votar

"""
No exemplo acima, is_citizen`is` é verdadeiro Truee age >= 18avalia para True`true`. Como ambos os operandos do andoperador são verdadeiros, a condição is_citizen and age >= 18avalia para True`true` e a printchamada no ifbloco é executada.

O or Operador
Agora, vamos dar uma olhada no oroperador. Este operador retorna o primeiro operando se ele for verdadeiro; caso contrário, retorna o segundo operando. Uma orexpressão resulta em um valor verdadeiro se pelo menos um operando for verdadeiro. O oroperador também é conhecido como operador de curto-circuito. Aqui está um exemplo:

Código de exemplo
age = 19
is_employed = False

print(age or is_employed) # 19
O código anterior imprimirá o número 19 porque o primeiro operando ageé verdadeiro.

Se você precisar verificar se pelo menos uma expressão é verdadeira, pode usar o oroperador em uma condicional como esta:
"""
age = 19
is_student = True

if age < 18 or is_student:
    print(
        "You are eligible dor a student discount"
    )  # Você é elegível para um desconto estudantil
else:
    print(
        "You are not eligible for a student discount"
    )  # Você não é elegível para um desconto estudantil

"""
Neste caso, age < 18é False, mas is_studenté True. Como pelo menos uma condição é verdadeira, toda a orexpressão é avaliada como True, e a mensagem de desconto no ifbloco é impressa.

O notOperador
O último operador que vamos analisar é o notoperador `invert`, que recebe um único operando e inverte seu valor booleano. Ele converte valores verdadeiros (true) em `true` Falsee valores falsos (false) em `false` True. Ao contrário dos operadores anteriores que vimos, o operador ` invert` notsempre retorna `true` Trueou `false` False.

Aqui estão alguns exemplos:
"""
print(
    not ""
)  # True, because empty string is falsy - Verdadeiro, porque a string vazia é falsa
print(
    not "Hello"
)  # False, because non-empty string is truthy - Falso, porque a string não vazia é verdadeira
print(not 0)  # True, because 0 is falsy - Verdadeiro, porque 0 é falso
print(not 1)  # False, because 1 is truthy - Falso, porque 1 é verdadeiro
print(not False)  # True, because False is falsy - Verdadeiro, porque Falso é falso
print(not True)  # False, because True is truthy - Falso, porque Verdadeiro é verdadeiro

"""
É comum usar o notoperador em condicionais para verificar se um valor é falso, como neste exemplo:
"""

is_admin = False

if not is_admin:
    print(
        "Acess denied for non-adminitrators"
    )  # Acesso negado para não administradores
else:
    print("Welcome, administrator")  # Bem-vindo, administrador

"""
Como is_adminé False, not is_adminavalia para True. Portanto, a mensagem Access denied for non-administrators.será impressa.

Agora que você entende os valores verdadeiros e falsos, os operadores `if` and, or`else` e ​​` notwhile`, e como funciona o curto-circuito, você pode escrever uma lógica condicional mais flexível e legível.
"""

"""
Como funcionam os operadores de identidade?
Em Python, variáveis ​​são nomes que se referem a dados específicos armazenados na memória, chamados objetos. Os operadores de identidade verificam se dois operandos se referem ao mesmo objeto na memória, em vez de apenas comparar seus valores. O isoperador retorna verdadeiro Truese a referência for verdadeira e Falsefalso caso contrário. O is notoperador retorna o resultado oposto.

Identidade difere de igualdade: `identity` ==e ` !=quality` comparam valores, enquanto ` identity` ise is not`quality` comparam a identidade de objetos. Use operadores de igualdade ao comparar valores numéricos ou de texto.

None Representa a ausência de um valor. É o único valor possível para esse NoneTypetipo de dado.

Três objetos que você pode verificar com operadores de identidade são None, True, e False. Cada um é um singleton, o que significa que existe exatamente um objeto para cada um.

VerificandoNone
Você pode usar `is` is Nonepara verificar se um valor está ausente ou `is` is not Nonepara verificar se ele está presente:

response = None

print(response is None) # True
print(response is not None) # False
None é falso, mas não é o mesmo objeto que False. Por exemplo, uma resposta poderia ser Truepara sim, Falsepara não, ou Nonese nenhuma resposta foi dada:
"""
response = False

if response is None:
    print("No answer was given")  # Nenhuma resposta foi dada
else:
    print("An answer was given")  # Uma resposta foi dada

"""
Usar if not response`instead` trataria ambos Falseos casos Noneda mesma forma. A verificação de identidade distingue uma resposta negativa de uma resposta ausente.

Verificando TrueeFalse
Você também pode usar a identidade para verificar especificamente os objetos booleanos:
"""

response = False

print(response is True)  # False
print(response is False)  # True
print(response is not True)  # True

"""
Essas verificações questionam se responseé exatamente True, False, ou um objeto diferente de None. Elas não testam simplesmente a veracidade.

Para indicadores booleanos comuns, use testes de verdade diretos, como if is_ready`true` ou `false` if not is_ready. Use is True`true` ou `false` is Falsequando precisar distinguir especificamente um objeto booleano de outros valores possíveis, como em uma resposta que também pode ser `false` None.
"""
