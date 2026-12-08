"""
 que são funções?
Funções são trechos de código reutilizáveis ​​que são executados quando você as chama. O Python fornece funções integradas, incluindo `map` print(), que você usou em lições anteriores.

Outra função integrada útil é a `switch` input(), que permite solicitar a entrada de dados do usuário:

Código de exemplo:

Por outro lado, int()converte um número, um valor booleano ou uma string que representa um inteiro em um inteiro:
"""

name = input("What's your name? ")
print("Hello, ", name)

print(int(3.14))
print(int("42"))
print(int(True))
print(int(False))

"""
Definindo e Chamando Funções
Você também pode escrever suas próprias funções personalizadas. Para isso, use a defpalavra-chave `function`, seguida do nome que deseja dar à sua função, um par de parênteses e dois pontos. Em seguida, em uma nova linha, escreva o código que sua função deve executar. O código que a função executa também é chamado de corpo da função.

Aqui está um exemplo de uma função personalizada chamada helloque imprime a string Hello Worldno terminal:

Código de exemplo
"""


def hello():
    print("Hello World")


"""
Para executar a função, você precisa chamá-la com o nome seguido de um par de parênteses:
"""
hello()  # Chamando a função


"""
Observe o recuo antes de print('Hello World'). Como você deve se lembrar de lições anteriores, o Python utiliza o recuo para determinar quais grupos de instruções pertencem ao mesmo conjunto. Esses grupos de instruções são chamados de blocos de código.

Utilizando parâmetros e argumentos
Aqui está outra função simples que imprime a soma de dois números no terminal:

Código de exemplo
"""


def calculate_sum(a, b):
    print(a + b)


"""
Você pode ver que nossa função, calculate_sum, tem ae bentre parênteses, separados por uma vírgula. Esses são chamados de parâmetros. Pense nos parâmetros como variáveis ​​de espaço reservado que atuam como "espaços" para os valores que você passa para as funções quando as chama.

Para usar os parâmetros, você precisa passar "argumentos". Argumentos são os valores que você passa para uma função quando a chama.

Eis como chamar a calculate_sumfunção para somar os números 3:1

Código de exemplo
"""
calculate_sum(3, 1)  # Chamando a função com argumentos

"""
Se você chamar a função sem o número correto de argumentos, você receberá um erro TypeError:

Código de exemplo
"""
# calculate_sum(3)  # Chamando a função com argumentos insuficientes

"""
Argumentos posicionais e de palavras-chave
Os argumentos em calculate_sum(3, 1)são argumentos posicionais. O Python os associa a parâmetros por sua posição: 3vai para a, e 1vai para b.

Eis uma função onde a ordem dos argumentos importa:

Código de exemplo
"""


def introduce(name, age):
    print(f"My name is {name} and I am {age} years old.")


introduce("Alice", 25)

"""
Se você trocar os argumentos posicionais, name`receives` 25e age`receives` 'Alice':

Código de exemplo
"""
introduce(25, "Alice")
# My name is 25 and I am Alice years old.

"""
Você também pode passar argumentos nomeados escrevendo o nome do parâmetro seguido por =um valor. O Python reconhece esses argumentos pelo nome, então você pode escrevê-los em uma ordem diferente:

Código de exemplo
"""
introduce(age=25, name="Alice")

"""
Aqui, name='Alice'o valor é passado 'Alice'para o nameparâmetro. Não é atribuída uma variável com o nome especificado namefora da função.

Você pode combinar argumentos posicionais e argumentos nomeados, mas os argumentos posicionais devem vir primeiro:
"""
introduce("Alice", age=25)

"""
Colocar um argumento posicional após um argumento nomeado causa um erro de digitação ( SyntaxError:).

Código de exemplo
"""
# introduce(name='Alice', 25)

"""
Você também não pode fornecer um valor para o mesmo parâmetro mais de uma vez:

Código de exemplo
"""
# introduce("Alice", name="Bob", age=25)

"""
Nessa chamada, o argumento posicional 'Alice'já fornece o valor para name. Passar name='Bob'fornece um segundo valor para esse mesmo parâmetro.

Retornando valores de funções
As funções também usam uma palavra-chave especial returnpara sair da função e retornar um valor. Se você não usar explicitamente `exit` return, o Python retornará ` Nonenull` por padrão.

Como você aprendeu na lição sobre operadores de identidade, Nonerepresenta a ausência de um valor. Aqui, indica que a função não retornou um resultado explícito.

Aqui está um exemplo:

Código de exemplo
"""


def calculate_sum(a, b):
    print(a + b)


my_sum = calculate_sum(3, 1)
print(my_sum)

"""
Você pode ver que a calculate_sumfunção imprime a soma de ` aa` e `b` b, mas não retorna nada explicitamente. Portanto, quando atribuímos seu resultado a `a` my_sum, o valor é, na verdade, `b` None. Para corrigir isso, você pode usar a returnpalavra-chave `return` para retornar o resultado:

Agora, calculate_sumretorna a soma de ae b, que é armazenada em my_sum.
Código de exemplo
"""


def calculate_sum(a, b):
    return a + b


my_sum = calculate_sum(3, 1)
print(my_sum)
