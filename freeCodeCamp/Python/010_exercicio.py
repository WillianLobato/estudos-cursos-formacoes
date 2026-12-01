print("****> Construa um divisor de contas")

"""
Etapa 1
Neste workshop, você praticará o trabalho com números e operações matemáticas para construir uma calculadora de divisão de contas. Essa ferramenta calculará quanto cada pessoa deve pagar após a soma dos custos da refeição e da gorjeta.

Para começar, você precisa de uma maneira de acompanhar o valor total à medida que os custos são adicionados.

Crie uma variável chamada running_totale atribua a ela o valor 0.
"""
running_total = 0

"""
Etapa 2
Em seguida, você precisa contabilizar o número de pessoas que dividirão a conta. Armazene esse valor em uma variável, como você fez na etapa anterior.

Crie uma variável chamada num_of_friendse atribua a ela o valor 4. Isso será usado posteriormente no workshop para calcular a divisão final.
"""
running_total = 0

num_of_friends = 4

"""
Etapa 3
Cada curso tem um custo. Você precisa armazenar esses valores em variáveis ​​para usá-los posteriormente. Como esses valores incluem centavos, você usará o tipo de dado float.

Crie quatro variáveis: appetizersdefina como 37.89, main_coursesdefina como 57.34, dessertsdefina como 39.39e drinksdefina como 64.11.
"""
running_total = 0

num_of_friends = 4

appetizers = 37.89
main_courses = 57.34
desserts = 39.39
drinks = 64.11

"""
Etapa 4
Agora que você armazenou os custos individuais, pode calcular o total.

Lembre-se de que o +=operador adiciona um valor a uma variável existente e a atualiza ao mesmo tempo. Por exemplo:

Código de exemplo
total = 10
total += 2 + 2 + 1
print(total)  # total is now 15
Use o +=operador uma vez para adicionar appetizers, main_courses, desserts, e drinksa running_total.

Finalmente, use print()para exibir a string Total bill so far:seguida de um espaço e o valor de running_total.

Observação: você pode notar que a saída tem mais casas decimais do que o esperado. Como você aprendeu em uma lição anterior, isso acontece porque os números são armazenados em binário e muitos valores decimais não podem ser representados exatamente nesse formato, o que leva a erros de arredondamento. Você corrigirá a forma como esse valor é exibido na próxima etapa.
"""
running_total = 0

num_of_friends = 4

appetizers = 37.89
main_courses = 57.34
desserts = 39.39
drinks = 64.11

running_total += appetizers + main_courses + desserts + drinks

print("Total bill so far:", running_total)


"""
Etapa 5
O total está correto, mas valores monetários geralmente são exibidos com exatamente duas casas decimais. Você pode controlar a forma como um número é exibido usando um especificador de formato dentro de uma f-string, como você aprendeu em uma lição anterior.

Atualize sua print()chamada para que ela use uma f-string para exibir o valor, Total bill so far:seguida de um espaço e running_totalformatada com duas casas decimais.
"""
running_total = 0

num_of_friends = 4

appetizers = 37.89
main_courses = 57.34
desserts = 39.39
drinks = 64.11

running_total += appetizers + main_courses + desserts + drinks

print(f"Total bill so far: {running_total:.2f}")

"""
Etapa 6
O serviço foi excelente, então o grupo decidiu deixar uma gorjeta de 25%. Para calcular uma porcentagem em Python, você pode multiplicar o total pelo equivalente decimal da porcentagem.

Por exemplo, para encontrar 10% de um valor, você o multiplicaria usando 0.10o *operador:

Código de exemplo
tax = total * 0.10
Crie uma variável chamada tipe atribua a ela o resultado da multiplicação running_totalpor 0.25.

Por fim, use uma f-string para imprimir, Tip amount:seguida de um espaço e tipformatada com duas casas decimais.
"""
running_total = 0

num_of_friends = 4

appetizers = 37.89
main_courses = 57.34
desserts = 39.39
drinks = 64.11

running_total += appetizers + main_courses + desserts + drinks
print(f"Total bill so far: {running_total:.2f}")

tip = running_total * 0.25
print(f"Tip amount: {tip:.2f}")

"""
Etapa 7
Agora que você calculou a gorjeta, precisa adicioná-la ao total running_totalpara encontrar o valor final da conta.

Use o +=operador para adicionar o valor de tipao seu running_total.

Por fim, use uma f-string para imprimir, Total with tip:seguida de um espaço e running_totalformatada com duas casas decimais.
"""
running_total = 0

num_of_friends = 4

appetizers = 37.89
main_courses = 57.34
desserts = 39.39
drinks = 64.11

running_total += appetizers + main_courses + desserts + drinks
print(f"Total bill so far: {running_total:.2f}")

tip = running_total * 0.25
print(f"Tip amount: {tip:.2f}")

running_total += tip
print(f"Total with tip: {running_total:.2f}")

"""
Etapa 8
Com a gorjeta já incluída, você tem o valor final para todo o grupo. Agora, você precisa calcular quanto cada pessoa deve pagar, dividindo o valor total da conta pelo número de amigos.

Em Python, você usa a barra (/) /para realizar a divisão. Por exemplo:

Código de exemplo
half = 10 / 2
Crie uma variável chamada final_bille atribua a ela o resultado da divisão running_totalpor num_of_friends.

Por fim, use uma f-string para imprimir, Bill per person:seguida de um espaço e final_billformatada com duas casas decimais.
"""
running_total = 0

num_of_friends = 4

appetizers = 37.89
main_courses = 57.34
desserts = 39.39
drinks = 64.11

running_total += appetizers + main_courses + desserts + drinks
print(f"Total bill so far: {running_total:.2f}")

tip = running_total * 0.25
print(f"Tip amount: {tip:.2f}")

running_total += tip
print(f"Total with tip: {running_total:.2f}")

final_bill = running_total / num_of_friends
print(f"Bill per person: {final_bill:.2f}")

"""
Etapa 9
O :.2fespecificador de formato que você tem usado altera apenas a forma como os números são exibidos. Os valores em si ainda mantêm todas as suas casas decimais. Para obter um número que seja arredondado e possa ser usado em cálculos posteriores, você pode usar a round()função.

Em uma lição anterior, você aprendeu que a round()função recebe dois argumentos: o número que você deseja arredondar e o número de casas decimais a serem mantidas. Aqui está um exemplo:

Código de exemplo
num = 4.815162342
round(num, 3) # 4.815
Use a round()função para arredondar final_billpara duas casas decimais e atribua o resultado a uma nova variável chamada each_pays.

Em seguida, use print()para exibir a string Each person pays:seguida de um espaço e sua each_paysvariável. Não formate o número desta vez.
"""
running_total = 0

num_of_friends = 4

appetizers = 37.89
main_courses = 57.34
desserts = 39.39
drinks = 64.11

running_total += appetizers + main_courses + desserts + drinks
print(f"Total bill so far: {running_total:.2f}")

tip = running_total * 0.25
print(f"Tip amount: {tip:.2f}")

running_total += tip
print(f"Total with tip: {running_total:.2f}")

final_bill = running_total / num_of_friends
print(f"Bill per person: {final_bill:.2f}")

each_pays = round(final_bill, 2)
print(f"Each person pays: {each_pays}")

"""
Etapa 10
Observe que each_paysfoi impresso como 62.1em vez de 62.10. Isso ocorre porque round()retorna um número de ponto flutuante, e o Python não imprime zeros à direita para números de ponto flutuante.

É aqui que a formatação de números ajuda. round()Ela fornece um número com o qual você pode continuar calculando, e o :.2fespecificador de formato controla como esse número é exibido.

Atualize sua última print()chamada para que ela use uma f-string para exibir o valor, Each person pays:seguida de um espaço e each_paysformatada com duas casas decimais.

Com isso, a oficina de divisão de contas está concluída.
"""
running_total = 0

num_of_friends = 4

appetizers = 37.89
main_courses = 57.34
desserts = 39.39
drinks = 64.11

running_total += appetizers + main_courses + desserts + drinks
print(f"Total bill so far: {running_total:.2f}")

tip = running_total * 0.25
print(f"Tip amount: {tip:.2f}")

running_total += tip
print(f"Total with tip: {running_total:.2f}")

final_bill = running_total / num_of_friends
print(f"Bill per person: {final_bill:.2f}")

each_pays = round(final_bill, 2)
print(f"Each person pays: {each_pays:.2f}")
