"""
Como declarar variáveis ​​e quais são as convenções de nomenclatura para nomeá-las?
Declarando variáveis
Em Python, as variáveis ​​são como caixas etiquetadas para armazenar e referenciar dados de diferentes tipos. Para criar uma variável, escreva seu nome à esquerda, seguido pelo =operador de atribuição ( ) e o valor que você deseja armazenar à direita. Aqui está um exemplo de como criar namevariáveis age:
"""

name = "John Doe"
age = 25

my_variable_name = "freeCodeCamp"

"""
No exemplo acima, a variável namearmazena o valor 'John Doe'. Esse valor é uma string, que é uma sequência de caracteres usada para representar texto. Strings são escritas com aspas simples ou duplas, por exemplo 'Hello', ou "Hello". Em lições futuras, você aprenderá mais sobre como trabalhar com strings em Python.

Seguindo as regras de nomenclatura
Ao nomear variáveis ​​em Python, existem algumas regras importantes que você deve ter em mente:

Os nomes das variáveis ​​só podem começar com uma letra ou um sublinhado ( __), não com um número.
Os nomes das variáveis ​​podem conter letras ( a-z, A-Z), dígitos ( 0-9) e sublinhados ( _).
Os nomes das variáveis ​​diferenciam maiúsculas de minúsculas: age, Age, e AGEsão todas consideradas únicas.
Os nomes das variáveis ​​não podem ser uma das palavras-chave reservadas do Python, como if, class, ou def.
Se você usar uma sintaxe inválida para o nome de uma variável, como iniciá-la com um número, seu programa Python lançará uma exceção SyntaxError:

    5variable_name = 5
     ^
SyntaxError: invalid syntax
Seguindo as convenções de nomenclatura
Agora vamos analisar algumas convenções comuns de nomenclatura para variáveis ​​em Python.

Primeiro, os nomes das variáveis ​​devem estar em letras minúsculas, com as palavras separadas por um sublinhado. Isso é chamado de snake case:
"""

my_variable_name = "freeCodeCamp"

"""
Em seguida, você deve usar nomes descritivos para as variáveis. Por exemplo, se você quiser salvar a idade de um usuário como uma variável, user_ageé melhor usar age`user` do que uma abreviação como `user` ua.
"""
user_age = 30

"""
Dessa forma, você pode comunicar facilmente a finalidade de uma variável a outros membros da equipe (ou a você mesmo no futuro) em uma base de código extensa.

Outra convenção é evitar o uso de nomes de variáveis ​​com uma única letra. Nomes de uma única letra são comuns em Python, mas devem ser evitados porque não comunicam nenhum propósito ou significado:
"""

x = 56  # What do you mean by x?

"""
Escrevendo comentários
O símbolo de cerquilha ( ##) e o texto que o segue formam um comentário. Os comentários permitem adicionar notas e explicações ao seu código.

Em Python, os comentários começam com um símbolo de cerquilha ( ##), e a linguagem ignora tudo o que vem depois do #símbolo nessa linha:
"""

# This is a single-line comment

"""
Comentários de várias linhas podem ser criados usando comentários consecutivos de linha única:
"""
# This is a
# multi-line
# comment
