"""
Quais são os tipos de dados comuns em Python?
Você já atribuiu valores às variáveis. Agora, vamos analisar seus tipos de dados. Um tipo de dado descreve o tipo de valor que uma variável armazena, por exemplo, um número ou um texto. As linguagens de programação usam tipos de dados para saber como armazenar e trabalhar com diferentes tipos de informação.

Python é uma linguagem de tipagem dinâmica. Isso significa que você não especifica o tipo de dados de uma variável ao criá-la. O Python determina o tipo a partir do valor atribuído à variável.

Aqui estão alguns exemplos:

Uma variável pode posteriormente receber um valor de tipo diferente:
"""

name = "John Doe"  # Python knows this is a string
age = 25  # Python knows this is an integer


age = 25
age = "Twenty-five"


"""
Após a segunda atribuição, agecontém uma string em vez de um número inteiro.

Por agora, concentre-se em quatro tipos de dados que você usará ao longo deste módulo:

Número inteiro: Um número inteiro sem decimais, por exemplo, 10ou -5.
"""

my_integer_var = 10
print("Integer:", my_integer_var)  # Integer: 10

# Número de ponto flutuante: Um número com um ponto decimal, como 1 4.41ou -0.42.

my_float_var = 4.50
print("Float:", my_float_var)  # Float: 4.5

# String: Uma sequência de caracteres delimitada por aspas simples ou duplas, como " 'Hello world!'.

my_string_var = "hello"
print("String:", my_string_var)  # String: hello

# Booleano: Um tipo verdadeiro ou falso, escrito como Trueou False.

my_boolean_var = True
print("Boolean:", my_boolean_var)  # Boolean: True
