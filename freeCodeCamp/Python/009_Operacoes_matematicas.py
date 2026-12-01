"""
Como você trabalha com números inteiros e números de ponto flutuante?
Os tipos de dados numéricos principais em Python são inteiros e de ponto flutuante. Com eles, você pode armazenar dados numéricos e realizar operações matemáticas.

Vamos analisar o que são números inteiros e números de ponto flutuante, como realizar cálculos aritméticos com eles e algumas funções integradas que o Python oferece para trabalhar com ambos.

Trabalhando com números inteiros
Os números inteiros são números sem casas decimais, incluindo números positivos, números negativos e zero:
"""

my_int_1 = 56
my_int_2 = 14

print(type(my_int_1))  # <class 'int'>
print(type(my_int_2))  # <class 'int'>

"""
Eis como realizar uma operação de adição com números inteiros:
"""
my_int_1 = 56
my_int_2 = 12

sum_inst = my_int_1 + my_int_2
print("integer Addiction:", sum_inst)  # integer Addition: 68

"""
Eis como realizar uma subtração com números inteiros:
"""
my_int_1 = 56
my_int_2 = 12

# Subtraction
diff_ints = my_int_1 - my_int_2
print("Integer Subtraction:", diff_ints)  # Integer Subtraction: 44

"""
Eis como realizar uma operação de multiplicação com números inteiros:
"""
my_int_1 = 12
my_int_2 = 4

# Multiplication
product_ints = my_int_1 * my_int_2
print("Integer Multiplication:", product_ints)  # Integer Multiplication: 48

"""
E aqui está como realizar uma operação de divisão com números inteiros:
"""
my_int_1 = 56
my_int_2 = 12

# Division
div_ints = my_int_1 / my_int_2
print("Division:", div_ints)  # Division: 4.666666666666667

"""
Trabalhando com números de ponto flutuante
Os números de ponto flutuante representam números em formato de ponto flutuante, incluindo zero, como 3.14, -0.5, ou 0.0.
"""
my_float_1 = -12.0
my_float_2 = 4.9

print(type(my_float_1))  # <class 'float'>
print(type(my_float_2))  # <class 'float'>

"""
Eis uma operação de adição com números de ponto flutuante:
"""
my_float_1 = 5.4
my_float_2 = 12.0

float_addition = my_float_1 + my_float_2
print("Float Addition:", float_addition)  # Float Addition: 17.4

"""
Aqui está uma operação de subtração com números de ponto flutuante:
"""
my_float_1 = 5.4
my_float_2 = 12.0

float_subtraction = my_float_2 - my_float_1
print("Float Subtraction:", float_subtraction)  # Float Subtraction: 6.6

"""
Eis uma operação de multiplicação com números de ponto flutuante:
"""
my_float_1 = 5.4
my_float_2 = 12.0

float_multiplication = my_float_2 * my_float_1
print(
    "Float Multiplication:", float_multiplication
)  # Float Multiplication: 64.80000000000001

"""
E aqui está uma operação de divisão com números de ponto flutuante:
"""
my_float_1 = 5.4
my_float_2 = 12.0

float_division = my_float_2 / my_float_1
print("Float Division:", float_division)  # Float Division: 2.222222222222222


"""
Misturando números inteiros e de ponto flutuante
Se você somar um número inteiro e um número de ponto flutuante, o resultado será automaticamente convertido para um número de ponto flutuante:
"""
my_int = 56
my_float = 5.4

sum_int_and_float = my_int + my_float

print(sum_int_and_float)  # 61.4
print(type(sum_int_and_float))  # <class 'float'>

"""
Isso também vale para outras operações aritméticas básicas, como subtração, multiplicação e divisão. Se você misturar números inteiros e números de ponto flutuante, o Python retornará um número de ponto flutuante como resultado.

Executando operações aritméticas complexas
Você também pode realizar cálculos aritméticos mais complexos, como obter o resto da divisão de dois números com o operador módulo, divisão inteira e exponenciação, tanto com números inteiros quanto com números de ponto flutuante.

O operador módulo ( %) retorna o resto da divisão do valor à esquerda pelo valor à direita:
"""
my_int_1 = 56
my_int_2 = 12

my_float_1 = 5.4
my_float_2 = 12.0

mod_ints = my_int_1 % my_int_2
mod_floats = my_float_2 % my_float_1

print("Integer Modulo:", mod_ints)  # Integer Modulo: 8
print("Float Modulo:", mod_floats)  # Float Modulo: 1.1999999999999993

"""
A divisão inteira divide dois números e retorna o maior inteiro menor ou igual ao resultado. Isso é feito com o operador de barra dupla ( //):
"""
my_int_1 = 56
my_int_2 = 12

my_float_1 = 5.4
my_float_2 = 12.0

floor_div_ints = my_int_1 // my_int_2
floor_div_floats = my_float_2 // my_float_1

print("Integer Floor Division:", floor_div_ints)  # Integer Floor Division: 4
print("Float Floor Division:", floor_div_floats)  # Float Floor Division: 2.0

"""
A exponenciação eleva um número à potência de outro e é feita com o operador de asterisco duplo ( **):
"""
my_int_1 = 56
my_int_2 = 12

my_float_1 = 5.4
my_float_2 = 12.0

exp_ints = my_int_1**my_int_2
exp_floats = my_float_1**my_float_2

print(
    "Integer Exponentiation:", exp_ints
)  # Integer Exponentiation: 951166013805414055936
print("Float Exponentiation:", exp_floats)  # Float Exponentiation: 614787626.1765089


"""
Representação de ponto flutuante e erros de arredondamento
Às vezes, você pode notar que o resultado de uma operação envolvendo números de ponto flutuante tem mais casas decimais do que o esperado. Por exemplo, a soma 0.1 + 0.2é igual 0.30000000000000004a em vez de 0.3.

Isso acontece porque os números são armazenados em formato binário e algumas frações não podem ser representadas exatamente em binário. Como resultado, elas são armazenadas como aproximações finitas, da mesma forma que a fração 1/3não pode ser representada com um número finito de dígitos em decimal e é truncada após um certo número de seus infinitos dígitos ( 0.33333...).

Isso leva a pequenos erros de arredondamento.

Converter dados em números inteiros ou de ponto flutuante
O Python também fornece funções integradas para converter dados numéricos ou strings em números inteiros ou de ponto flutuante.

A float()função retorna um número de ponto flutuante construído a partir do número fornecido:
"""
my_int_1 = 56
my_float_1 = float(my_int_1)

print(my_float_1)  # 56.0
print(type(my_float_1))  # <class 'float'>

"""
A int()função retorna um número inteiro construído a partir do número fornecido:
"""
my_float = 12.92563
my_int = int(my_float)

print(my_int)  # 12
print(type(my_int))  # <class 'int'>

"""
Você também pode usar as mesmas funções integradas para converter uma string em um número de ponto flutuante ou em um número inteiro:
"""
my_str_int = "45"
my_str_float = "7.8"

converted_int = int(my_str_int)
converted_float = float(my_str_float)

print(converted_int, type(converted_int))  # 45 <class 'int'>
print(converted_float, type(converted_float))  # 7.8 <class 'float'>

"""
A float()função também pode criar um valor especial que representa o infinito positivo quando você passa a string como argumento 'inf'. O infinito positivo é maior que qualquer número inteiro ou de ponto flutuante finito.
"""
infinity = float("inf")

print(infinity)  # inf
print(type(infinity))  # <class 'float'>

"""
Isso é útil quando você precisa de um valor inicial que seja garantidamente maior do que qualquer número com o qual você o comparará.

Outras funções para trabalhar com números inteiros e de ponto flutuante
Aqui estão algumas outras funções integradas que o Python fornece para trabalhar com números inteiros e de ponto flutuante.

round()Arredonda um número para o número de casas decimais especificado. Por padrão, esta função arredonda para o inteiro mais próximo e retorna um número inteiro sem casas decimais.
"""

my_int_1 = 4.798
my_int_2 = 4.253

rounded_int_1 = round(my_int_1)
rounded_int_2 = round(my_int_2, 1)

print(rounded_int_1)  # 5
print(rounded_int_2)  # 4.3

"""
abs()Retorna o valor absoluto de um número:
"""
num = -15

absolute_value = abs(num)
print(absolute_value)  # 15

"""
pow(): eleva um número à potência de outro ou realiza exponenciação modular.
"""
result_1 = pow(2, 3)  # Equivalent to 2 ** 3
print(result_1)  # 8

result_2 = pow(2, 3, 5)  # (2 ** 3) % 5
print(result_2)  # 3


"""
Como funcionam as tarefas aumentadas?
Você já usou atribuição aumentada com strings. Agora, vamos ver como ela funciona com números. A atribuição aumentada aplica uma operação e armazena o resultado de volta na mesma variável, tudo em uma única etapa.

A sintaxe básica de uma atribuição aumentada é a seguinte:

variable <operator>= value
Para variáveis ​​numéricas, esta é uma forma mais concisa de escrever a seguinte atribuição:

variable = variable <operator> value
Por exemplo, você pode usar a atribuição aumentada para adicionar valores 5a uma variável existente:
"""
my_var = 10
my_var += 5

print(my_var)  # Output: 15

"""
E aqui está a mesma coisa, mas sem atribuição aumentada:
"""
my_var = 10
my_var = my_var + 5

print(my_var)  # 15

"""
A vantagem da atribuição aumentada é que ela oferece uma maneira concisa e legível de atualizar o valor de uma variável sem repetir o nome da variável. Por sua vez, isso reduz a redundância e os possíveis erros que poderiam surgir de um erro de digitação ou algo semelhante.

Os operadores aritméticos e bit a bit possuem formas de atribuição aumentadas. Já vimos o operador de atribuição de adição ( +=), então vamos ver outros.

O operador de atribuição de subtração ( -=) subtrai o operando da direita da variável da esquerda e armazena a diferença na variável da esquerda:
"""
count = 14
count -= 3

print(count)  # 11

"""
O operador de atribuição de multiplicação ( *=) multiplica a variável da esquerda pelo operando da direita e armazena o produto de volta na variável da esquerda:
"""
product = 65
product *= 7

print(product)  # 455

"""
O operador de atribuição de divisão ( /=) divide a variável da esquerda pela da direita e armazena o resultado de volta na variável da esquerda:
"""
price = 100
price /= 4

print(price)  # 25.0

"""
O operador de atribuição de divisão inteira ( //=) divide a variável da esquerda pela da direita e armazena o resultado de volta na variável da esquerda:
"""
total_pages = 23
total_pages //= 5

print(total_pages)  # 4

"""
O operador de atribuição de módulo ( %=) calcula o resto da divisão da variável da esquerda pela da direita e o armazena de volta na variável da esquerda:
"""
bits = 35
bits %= 2

print(bits)  # 1

"""
O operador de atribuição de exponenciação ( **=) eleva a variável da esquerda à potência da variável da direita e armazena o resultado de volta na variável da esquerda:
"""
power = 2
power **= 3

print(power)  # 8


"""
Como formatar números em uma F-string?
Às vezes, um número é adequado para seus cálculos, mas parece um pouco incompleto quando impresso. Se você estiver mostrando um preço, por exemplo, 12.50pode parecer mais natural do que 12.5.

Uma f-string permite controlar a aparência de um número quando exibido, sem alterar o valor original, possibilitando que você continue usando-o em cálculos.

Como funcionam as especificações de formato
A expressão f"{value:.2f}"é exibida valuecom exatamente dois dígitos após a vírgula decimal.

Dentro dos colchetes, cada caractere tem uma função específica:

Os dois pontos :introduzem a especificação de formato.
.2Seleciona duas casas decimais.
fSeleciona a apresentação em ponto fixo, que exibe o número em notação decimal.
Isso significa que print(f"{12.5:.2f}")produz 12.50, mantendo o valor inicial inalterado:
"""
value = 12.5

print(f"{value:.2f}")  # 12.50
print(value)  # 12.5

"""
A saída mostra isso 12.50porque a .2fespecificação do formato sempre exibe duas casas decimais, então o Python preenche o resultado com um zero à direita. O valor armazenado valueainda é 12.5.

Por outro lado, formatar um valor dessa forma 12.3456produz .2f, 12.35porque o número precisa ser arredondado para exibição:
"""
value = 12.3456

print(f"{value:.2f}")  # 12.35
print(value)  # 12.3456

"""
A formatação com uma F-String produz uma string.
Uma f-string produz uma string:
"""
value = 12.3456
display = f"{value:.2f}"

print(display)  # 12.35
print(value)  # 12.3456

print(type(display))  # <class 'str'>
print(type(value))  # <class 'float'>

"""
Isso significa que você pode salvar a string resultante separadamente e ainda usar o número original nos cálculos.

Como round()difere da formatação de strings F
Uma expressão como essa round(value, 2)fornece um resultado numérico que você pode usar em cálculos posteriores.

A impressão desse resultado utiliza a exibição numérica padrão do Python, portanto, a presença de zeros à direita não é garantida:
"""
value = 12.5

rounded_value = round(value, 2)
formatted_value = f"{value:.2f}"

print(rounded_value)  # 12.5
print(formatted_value)  # 12.50

"""
A formatação não altera o valor subjacente.
Como você viu anteriormente, alguns números decimais, como 1 0.1e 2, 0.2só podem ser aproximados como números de ponto flutuante. Portanto, a soma deles pode parecer um pouco surpreendente quando impressa diretamente:
"""
total = 0.1 + 0.2

print(total)  # 0.30000000000000004
print(f"{total:.2f}")  # 0.30

"""
Como você pode ver, a string de ponto flutuante arredonda a soma para exibição. Qualquer cálculo que utilize esse valor totalainda usa o mesmo valor de ponto flutuante.
"""
