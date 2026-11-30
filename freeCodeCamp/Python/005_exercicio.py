"""
Etapa 1
Neste workshop, você praticará os tipos de dados em Python criando e imprimindo dados para um boletim escolar simples.

Como você aprendeu em lições anteriores, as variáveis ​​são atribuídas desta forma:

greeting = 'Hello World'
No exemplo acima, a variável greetingtem o valor de uma string, que é uma sequência de caracteres entre aspas.

Crie uma variável chamada namee atribua a ela a string Alice. Lembre-se de envolver o valor com aspas simples ou duplas, como mostrado no exemplo.

Importante: Python usa indentação (os espaços no início de cada linha) para organizar o código. Para este workshop, certifique-se de que não haja espaços extras no início de cada linha de código. Adicionar espaços extras causará um erro IndentationErrore impedirá a execução do seu código.
"""

name = "Alice"
print(name, type(name))

is_student = True
print(is_student, type(is_student))

age = 20
print(age, type(age))

score = 80.5
print(isinstance(score, float))
