"""
Primeiro programa
Ambiente de Desenvolvimento e Primeiros Passos com Python

Definindo o ambiente e primeiros passos com Python

Introdução ao Python

Configuração do ambiente de desenvolvimento

Primeiro programa
"""

print("Hello World!\n")
print("QUIZ - Definindo o ambiente e primeiros passos com Python\n")
print(
    "Questionário 1/6: Em Python 3, qual o comando correto para exibir a mensagem \"'Hello world!'\" na tela do usuário?"
)
print('B - show("Hello world!")')
print('C - PRINT("hello world!")')
print('D - print "Hello world!".')
print('E - print("Hello world!")')
quiz_01 = input("Qual das alternativas está correta? ").strip().upper()

if quiz_01 == "E":
    print("Resposta CORRETA :D !\n")
else:
    print("Resposta errada :/\n")

print("Questionário 2/6 - Python está disponível para quais sistemas operacionais?")
print("A - Apenas Windows")
print("B - Python é uma linguagem multiplataforma.")
print("C - Nenhuma das alternativas.")
print("D - Windows e Linux")
print("E - Windows e Mac")
quiz_02 = input("Qual das alternativas está correta? ").strip().upper()

if quiz_02 == "B":
    print("Resposta CORRETA :D !\n")
else:
    print("Respostas errada!\n")

print(
    "Questionário 3/6 - Qual o comando utilizado para exibir a versão do interpretador Python?"
)
print("A - python -version")
print("B - python -v")
print("C - python -V")
print("D - python --help")
print("E - Nenhuma das alternativas.")
quiz_03 = input("Qual das alterantivas está correta? \n").strip().upper()

if quiz_03 == "C":
    print("Resposta CORRETA :D !\n")
else:
    print("Respostas errada!\n")

"""
Questionário
4/6
Quais são os paradigmas que Python implementa?
( ) Apenas paradigma orientada a objetos
( ) Paradigma orientada e objetos e procedural
(X) Python é uma linguagem multiparadigma.
( ) Paradigma procedural e funcional
( ) Nenhuma das alternativas.

Questionário
5/6
Sobre a tipagem de Python é correto afirmar que:
( ) Possui tipagem dinâmica e fraca.
( ) Nenhuma das alternativas.
( ) Possui tipagem estática e fraca.
( ) Possui tipagem estática e forte.
(X) Possui tipagem dinâmica e forte.

Questionário
6/6
( ) Qual a extensão utilizada para criar um arquivo Python?
( ) Nenhuma das alternativas.
( ) .pyo
(X) .py
( ) .python
( ) .pyc
"""
