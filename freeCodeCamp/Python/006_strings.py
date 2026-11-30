"""
O que são strings e o que é imutabilidade de strings?
Uma string é uma sequência de caracteres delimitada por aspas simples ou duplas. O Python trata ambas as formas como strings, então você pode usar qualquer uma delas. Aqui estão alguns exemplos:
"""

my_str_1 = "Hello"
my_str_2 = "World"

"""
Se você precisar de uma string com várias linhas, pode usar três aspas duplas ou três aspas simples:
"""

my_str_3 = """Multiline
string"""
my_str_4 = """Another
multiline
string"""

"""
Se a sua string contiver aspas simples ou duplas, você tem duas opções:

Use o tipo oposto de aspas. Ou seja, se sua string contém aspas simples, use aspas duplas para envolvê-la, e vice-versa:
"""
msg = "It's a sunny day"
quote = 'She said, "Hello World!"'


"""
Para escapar as aspas simples ou duplas na string, utilize uma barra invertida (\ \). Com esse método, você pode usar aspas simples ou duplas para envolver a própria string:
"""
msg = "It's a sunny day"
quote = 'She said, "Hello!"'


"""
A barra invertida também pode ser combinada com outros caracteres para representar caracteres difíceis de digitar diretamente em uma string. Essas combinações são chamadas de sequências de escape . Aqui estão algumas comuns:

\n: uma nova linha
\t: uma aba
\\: uma única barra invertida
"""
print("Hello\nworld")
# Hello
# world

print("Name:\tAlice")  # Name:   Alice
print("C:\\Users\\Alice")  # C:\Users\Alice

"""
No primeiro exemplo, \no caractere `\` worldaparece em uma nova linha. No segundo exemplo, \tuma tabulação é adicionada entre `\ Name:` e `\ Alice`. No último exemplo, cada um \\se torna uma única barra invertida na saída.

Às vezes, você pode precisar verificar se uma string contém um ou mais caracteres. Para isso, o Python fornece o inoperador `is`, que retorna um valor booleano especificando se o(s) caractere(s) existe(m) na string ou não.

Aqui estão alguns exemplos:
"""
my_str = "Hello world"

print("Hello" in my_str)  # True
print("hey" in my_str)  # False
print("hi" in my_str)  # False
print("e" in my_str)  # True
print("f" in my_str)  # False

"""
Agora, vamos ver como você pode obter o comprimento de uma string e trabalhar com os caracteres individuais dentro dela, um processo chamado indexação . Para obter o comprimento de uma string, você pode usar a função integrada len(). Aqui está um exemplo:
"""
my_str = "Hello world"
print(len(my_str))  # 11

"""
Cada caractere em uma string possui uma posição chamada índice. O índice começa em zero, o que significa que o índice do primeiro caractere de uma string é 0 0, o índice do segundo caractere é 1 1e assim por diante. Para acessar um caractere pelo seu índice, você usa colchetes (" []) com o índice do caractere que deseja acessar dentro deles. Aqui estão alguns exemplos:
"""

my_str = "Hello world"

print(my_str[0])  # H
print(my_str[6])  # w

"""
A indexação negativa também é permitida, então você pode obter o último caractere de qualquer string com -1, o penúltimo caractere com -2, e assim por diante:
"""
my_str = "Hello world"
print(my_str[-1])  # d
print(my_str[-2])  # l

"""
Em Python, os valores podem ser mutáveis ​​ou imutáveis. Um valor mutável pode ser alterado após ser criado, enquanto um valor imutável não pode.

Você pode atribuir um novo valor a uma variável, o que se chama reatribuição, mas não pode alterar um valor imutável adicionando, removendo ou substituindo qualquer um de seus elementos.

As strings são imutáveis ​​em Python, mas você ainda pode reatribuir uma variável a uma string diferente:
"""
greeting = "hi"
greeting = "hello"
print(greeting)  # hello

greeting = "hi"
greeting[0] = "H"  # TypeError: 'str' object does not support item assignment


"""
O que são concatenação de strings e interpolação de strings?
Ao trabalhar com strings, combinar diferentes trechos de texto é uma operação comum com a qual você se deparará frequentemente.

Concatenando strings
Em Python, você pode combinar várias strings usando o +operador de adição (+). Esse processo é chamado de concatenação de strings . Veja como concatenar duas strings com o operador de adição:
"""
my_str_1 = "Hello"
my_str_2 = "World"

str_plus_str = my_str_1 + " " + my_str_2
print(str_plus_str)  # Hello World

"""
Cadeias repetidas
Você também pode repetir uma string multiplicando-a por um número inteiro usando o *operador `&`. A string será repetida o número de vezes especificado:
"""
sound = "ha"
repeated_sound = sound * 3
print(repeated_sound)  # hahaha

"""
Concatenando strings com números
A concatenação só funciona com strings. Se você tentar concatenar uma string com um número, obterá um erro TypeError.
"""
name = "John Doe"
age = 26

name_and_age = name + age  # TypeError: can only concatenate str (not "int") to str

"""
Isso acontece porque o Python não converte automaticamente outros tipos de dados, como inteiros, em strings ao concatená-los. O Python exige que todos os elementos sejam strings antes de poder concatená-los. Para corrigir isso, você pode converter o número em uma string com a str()função integrada `concat`, que retorna a representação em string do valor fornecido sem modificar o valor original:
"""
name = "John Doe"
age = 26

name_and_age = name + str(age)
print(name_and_age)  # John Doe26

"""
Você também pode usar o operador de atribuição aumentado para concatenação. Ele é representado por um sinal de mais e igual (+ +=) e realiza tanto a concatenação quanto a atribuição em uma única etapa. Veja como funciona:
"""
name = "John Doe"
age = 26

name_and_age = name  # Start with the name
name_and_age += str(age)  # Append the age as string

print(name_and_age)  # John Doe26

"""
Você também pode usar *=para repetir uma string e atribuir o resultado de volta à mesma variável:
"""
sound = "ha"
sound *= 3
print(sound)  # hahaha

"""
Aqui, sound *= 3é equivalente a sound = sound * 3. Tanto quanto +=criam *=uma nova string e a atribuem à variável; eles não modificam a string original.

Interpolação de strings
O processo de inserir variáveis ​​e expressões em uma string é chamado de interpolação de strings . Python possui uma categoria de strings chamada f-strings (abreviação de literais de string formatados), que permite lidar com interpolação usando uma sintaxe compacta e legível.

As F-strings começam com f(em minúsculas ou maiúsculas) antes das aspas e permitem inserir variáveis ​​ou expressões dentro de campos de substituição indicados por chaves ( {}). Aqui está um exemplo:
"""
name = "John Doe"
age = 26
name_and_age = f"My name is {name} and I am {age} years old"
print(name_and_age)  # My name is John Doe and I am 26 years old

num1 = 5
num2 = 10
print(f"The sum of {num1} and {num2} is {num1 + num2}")  # The sum of 5 and 10 is 15

"""
Observe que não é necessário converter tipos que não sejam strings com a str()função. No exemplo acima, o valor das variáveis age​​`x`, num1`y` e ` num2z` é convertido internamente em uma string durante o processo de interpolação.
"""


"""
O que é o fatiamento de strings e como funciona?
Em uma lição anterior, você aprendeu como cada caractere em uma string pode ser identificado por seu índice (começando do zero) e acessado usando a notação de colchetes:
"""
my_str = "Hello world"

print(my_str[0])  # H
print(my_str[6])  # w
print(my_str[-1])  # d

"""
O fatiamento de strings permite extrair uma porção de uma string ou trabalhar apenas com uma parte específica dela. Aqui está a sintaxe básica:

string[start:stop]

Se você quiser extrair caracteres de um determinado índice para outro, basta separar os startíndices stopcom dois pontos:
"""

my_str = "Hello world"
print(my_str[1:4])  # ell

"""
Observe que o stopíndice não é inclusivo, portanto, [1:4]foram extraídos apenas os caracteres do índice 1, e até, mas não incluindo, o caractere no índice 4.

Você também pode omitir os índices start`x` e `y` stop, e o Python usará como padrão o 0final da string ou o início da string, respectivamente. Por exemplo, veja o que acontece se você omitir o startíndice:
"""
my_str = "Hello world"
print(my_str[:7])  # Hello w


"""
Isso extrai tudo do índice 0até (mas não incluindo) o caractere no índice 7. E aqui está o que acontece se você omitir o stopíndice:
"""
my_str = "Hello world"
print(my_str[8:])  # rld

"""
Isso extrai tudo desde o caractere no índice 8até o final da string.

Note que fatiar uma string não modifica a string original:
"""
my_str = "Hello world"
print(my_str[8:])  # rld
print(my_str)  # Hello world

"""
Você também pode omitir os índices start`and` stop, o que extrairá a string inteira:
"""
my_str = "Hello world"
print(my_str[:])  # Hello world

"""
Além dos índices start`x` e `y` stop, existe também um stepparâmetro opcional, usado para especificar o incremento entre cada índice na fatia.

Eis a sintaxe para isso:
string[start:stop:step]
No exemplo abaixo, o fatiamento começa no índice 0, para antes de 11, e extrai um caractere a cada dois:
"""
my_str = "Hello world"
print(my_str[0:11:2])  # Hlowrd

"""
Um truque útil que você pode usar com o stepparâmetro é inverter uma string definindo step-o como -1, e deixando starte stopem branco:
"""
my_str = "Hello world"
print(my_str[::-1])  # dlrow olleH


"""
Quais são alguns métodos comuns de manipulação de strings?
Um método é uma função que você chama em um valor. Para chamar um método de string, escreva a string ou o nome da variável, seguido por um ponto e a chamada do método. Você aprenderá mais sobre métodos quando estudar classes e objetos. Aqui estão alguns métodos de string comuns:

upper()Retorna uma nova string com todos os caracteres convertidos para maiúsculas.
"""
my_str = "hello world"

uppercase_my_str = my_str.upper()
print(uppercase_my_str)  # HELLO WORLD

"""
lower()Retorna uma nova string com todos os caracteres convertidos para minúsculas.
"""
my_str = "Hello World"

lowercase_my_str = my_str.lower()
print(lowercase_my_str)  # hello world

"""
strip()Retorna uma nova string com os caracteres iniciais e finais especificados removidos. Se nenhum argumento for passado, remove os espaços em branco iniciais e finais.
"""
my_str = "  hello world  "

trimmed_my_str = my_str.strip()
print(trimmed_my_str)  # hello world

"""
replace(old, new): Retorna uma nova string com todas as ocorrências de oldsubstituídas por new.
"""
my_str = "hello world"

replaced_my_str = my_str.replace("hello", "hi")
print(replaced_my_str)  # hi world

"""
split(separator)Divide uma string em uma lista de strings com base em um separador especificado. Uma lista agrupa valores entre colchetes. Se nenhum separador for especificado, split()a divisão ocorre por espaços em branco.
"""
my_str = "hello world"

split_words = my_str.split()
print(split_words)  # ['hello', 'world']

"""
join(): Une as strings de uma coleção em uma única string com um separador.
"""
my_list = ["hello", "world"]

joined_my_str = " ".join(my_list)
print(joined_my_str)  # hello world

"""
startswith(prefix)Retorna um valor booleano indicando se uma string começa com o prefixo especificado.
"""
my_str = "hello world"

starts_with_hello = my_str.startswith("hello")
print(starts_with_hello)  # True

"""
endswith(suffix)Retorna um valor booleano indicando se uma string termina com o sufixo especificado.
"""
my_str = "hello world"

ends_with_world = my_str.endswith("world")
print(ends_with_world)  # True

"""
find(substring): Retorna o índice da primeira ocorrência de substring, ou -1se não encontrar nenhuma.
"""
my_str = "hello world"

world_index = my_str.find("world")
print(world_index)  # 6

"""
count(substring)Retorna o número de ocorrências não sobrepostas de uma substring em uma string.
"""
my_str = "hello world"

o_count = my_str.count("o")
print(o_count)  # 2

"""
capitalize()Retorna uma nova string com a primeira letra maiúscula e as demais minúsculas.
"""
my_str = "hello world"

capitalized_my_str = my_str.capitalize()
print(capitalized_my_str)  # Hello world

"""
isupper(): Retorna verdadeiro Truese a string contém pelo menos um caractere com maiúsculas e minúsculas e todos os caracteres com maiúsculas e minúsculas são maiúsculos. Caso contrário, retorna falso False.
"""
my_str = "hello world"

is_all_upper = my_str.isupper()
print(is_all_upper)  # False

"""
islower(): Retorna verdadeiro Truese a string contém pelo menos um caractere com maiúsculas e minúsculas e todos os caracteres com maiúsculas e minúsculas são minúsculos. Caso contrário, retorna falso False.
"""
my_str = "hello world"

is_all_lower = my_str.islower()
print(is_all_lower)  # True

"""
title()Retorna uma nova string com a primeira letra de cada palavra em maiúscula e as letras restantes em minúsculas.
"""

my_str = "hello world"

title_case_my_str = my_str.title()
print(title_case_my_str)  # Hello World
