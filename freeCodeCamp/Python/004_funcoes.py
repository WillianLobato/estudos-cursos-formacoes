"""
Como funcionam as funções type() e isinstance()?
Na lição anterior, você aprendeu sobre os tipos de dados comuns em Python, incluindo os tipos string, inteiro e ponto flutuante. À medida que você desenvolve seus programas, precisará aprender como visualizar o tipo de uma variável.

Aqui está um exemplo de variável:
"""

developer = "Devin"

# Para ver qual developeré o tipo, você pode usar a type()função assim:

developer = "Devin"

print(type(developer))  # <class 'str'>

"""
O resultado <class 'str'>significa que developeré um tipo de string.

Se você não fornecer nenhum argumento para a type()função, receberá a seguinte mensagem de erro:

Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: type() takes 1 or 3 arguments

Aqui estão os tipos de dados que você aprendeu até agora, juntamente com o que a type()função imprime para cada um:
"""
my_integer_var = 10
print(type(my_integer_var))  # <class 'int'>

my_float_var = 4.50
print(type(my_float_var))  # <class 'float'>

my_string_var = "hello"
print(type(my_string_var))  # <class 'str'>

my_boolean_var = True
print(type(my_boolean_var))  # <class 'bool'>


"""
Haverá momentos em seu programa em que você precisará verificar se uma determinada variável é de um tipo específico antes de realizar operações com ela. É aí que a isinstance()função se torna útil.

Aqui está um exemplo de variável com uma string atribuída a ela:
"""
account_balance = "12"

"""
Se você tentar realizar operações matemáticas como divisão usando a account_balancevariável, receberá uma mensagem de erro.
"""
account_balance = "12"

account_balance / 2

# Traceback (most recent call last):
#   File "<stdin>", line 1, in <module>
# TypeError: unsupported operand type(s) for /: 'str' and 'int'

# Para verificar se account_balanceé um número inteiro, você pode usar a isinstance()função da seguinte forma:
account_balance = "12"

isinstance(account_balance, int)  # False

"""
A função integrada isinstance()permite verificar se uma variável corresponde a um tipo de dados específico. Ela recebe um valor e o tipo que você deseja comparar, retornando um valor booleano. Neste caso, como account_balanceé uma string, ela retornará False.

A isinstance()função também permite verificar vários tipos ao mesmo tempo.

Aqui está um exemplo para verificar se account_balanceé um intou float:
"""
account_balance = 12
isinstance(account_balance, (int, float))  # True

"""
Neste exemplo, account_balance`x` é um número inteiro, então `x` isinstance()retorna `0` True. Se ` account_balancex` fosse `0` 12.0, isinstance()`x` ainda retornaria `0`, Trueporque você está verificando se o valor é um número inteiro ou um número de ponto flutuante.

Em workshops e laboratórios futuros, você usará as funções type()`and` isinstance()para garantir que suas variáveis ​​contenham os tipos de dados corretos antes de realizar operações com elas.
"""
