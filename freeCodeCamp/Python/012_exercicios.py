"""
Etapa 1
Neste workshop, você praticará como usar operadores booleanos e instruções condicionais em Python, criando uma calculadora de reserva de ingressos de cinema.

Comece declarando variáveis ​​que armazenam informações sobre o usuário e o filme exibido.

Crie uma variável chamada `basePrice` base_pricepara armazenar o preço base do ingresso de cinema e defina seu valor como `0` 15. Crie outra variável chamada `age` agepara armazenar a idade do usuário e defina seu valor como `1` 21.
"""

base_price = 15
age = 21

"""
Etapa 2
Agora você precisa armazenar alguns valores de texto referentes ao ingresso do cinema.

Crie uma variável chamada `type` seat_typepara armazenar o tipo de assento que o usuário selecionou e defina seu valor como a string `"type"` Gold. Crie outra variável chamada show_time`show` para armazenar o horário do filme e defina seu valor como a string `"time"` Evening.
"""
base_price = 15
age = 21
seat_type = "Gold"
show_time = "Evening"

"""
Etapa 3
Como você aprendeu em lições anteriores, em Python, uma ifinstrução `if` pode ser usada para executar código dependendo se uma condição é verdadeira.

Uma ifinstrução consiste na ifpalavra-chave, seguida por uma condição e dois pontos. O código a ser executado quando a condição for verdadeira, que deve ser indentado, é chamado de corpo da ifinstrução.

Código de exemplo
if condition:
    # Code to execute if condition is True
Uma condição geralmente é uma comparação entre dois valores. O operador "maior que", >, retorna verdadeiro Truequando o valor da esquerda é maior que o valor da direita e Falsefalso caso contrário.

Código de exemplo
score = 85
print(score > 70) # True
print(score > 90) # False
Como uma comparação retorna um valor Truebooleano False, você pode usá-la diretamente como condição de uma ifinstrução condicional:

Código de exemplo
if score > 70:
    print('You passed')
Nesta etapa, você verificará se o usuário está apto a reservar um ingresso de cinema com base em sua idade.

Crie uma ifinstrução para verificar se a idade do ageusuário é maior que um determinado valor 17. Dentro do corpo da ifinstrução, imprima a mensagem User is eligible to book a ticket. Isso imprimirá a mensagem somente quando a idade do usuário for maior que esse valor 17.

Lembre-se de recuar o corpo da ifdeclaração e de envolver a mensagem com aspas simples ou duplas dentro da print()chamada.
"""
base_price = 15
age = 21
seat_type = "Gold"
show_time = "Evening"

if age > 17:
    print("User is eligible to book a ticket")
else:
    print("User is not eligible to book a ticket")


"""
Etapa 4
O operador "maior ou igual a" (> >=) verifica se o valor à sua esquerda é maior ou igual ao valor à sua direita. Ao contrário do operador "maior que" ( >>), >=também retorna verdadeiro Truequando os dois valores são iguais:

Código de exemplo
score = 50
print(score > 50) # False
print(score >= 50) # True
Agora você verificará se o usuário tem permissão para reservar um espetáculo noturno com base em sua idade.

Crie uma ifinstrução para verificar se ageé maior ou igual a 21. Dentro do corpo da ifinstrução, imprima User is eligible for Evening shows.
"""
base_price = 15
age = 21
seat_type = "Gold"
show_time = "Evening"

if age > 17:
    print("User is eligible to book a ticket")

if age >= 21:
    print("User is eligible for Evening shows")

"""
Etapa 5
Na etapa anterior, você verificou uma condição usando uma ifinstrução `if`. A elsecláusula `if` é usada para lidar com o caso em que a condição é falsa. Aqui está a sintaxe de uma if...elseinstrução `if`:

Código de exemplo
if condition:
    # Code to execute if condition is True
else:
    # Code to execute if condition is False
Agora, adicione uma elsecláusula à sua ifdeclaração e imprima- User is not eligible for Evening showsa dentro do elsecorpo. Isso imprimirá apenas quando a condição na ifdeclaração for falsa.
"""
base_price = 15
age = 21
seat_type = "Gold"
show_time = "Evening"

if age > 17:
    print("User is eligible to book a ticket")

if age >= 21:
    print("User is eligible for Evening shows")
else:
    print("User is not eligible for Evening shows")

"""
Etapa 6
Algumas informações só podem ser verdadeiras ou falsas. Como você aprendeu em lições anteriores, isso pode ser representado usando valores booleanos.

Crie uma variável chamada is_memberpara indicar se o usuário é membro e defina seu valor como True.

Abaixo da is_membervariável, crie outra variável chamada is_weekendpara indicar se a exibição do filme ocorre no fim de semana e defina seu valor como False. Não coloque o valor entre aspas.
"""
base_price = 15
age = 21
seat_type = "Gold"
show_time = "Evening"

if age > 17:
    print("User is eligible to book a ticket")

if age >= 21:
    print("User is eligible for Evening shows")
else:
    print("User is not eligible for Evening shows")

is_member = True
is_weekend = False

"""
Etapa 7
O usuário tem direito a um desconto de membro se for membro.

Crie uma variável chamada discounte defina seu valor como 0. Isso armazenará o desconto que o usuário recebe no ingresso de cinema.
"""
base_price = 15
age = 21
seat_type = "Gold"
show_time = "Evening"

if age > 17:
    print("User is eligible to book a ticket")

if age >= 21:
    print("User is eligible for Evening shows")
else:
    print("User is not eligible for Evening shows")

is_member = True
is_weekend = False
discount = 0

"""
Etapa 8
Em Python, ifas condições não precisam comparar explicitamente os valores com ` Truetrue` ou `false` False. Em vez disso, elas se baseiam na veracidade dos valores. Valores verdadeiros são avaliados como `true` Trueem um contexto booleano, como a condição de uma ifinstrução `if`. Isso inclui números diferentes de zero, strings não vazias e o valor booleano `false` True.

Código de exemplo
if value:
    print('value is truthy')
Crie uma ifinstrução para verificar se ` is_memberis` é verdadeiro. Dentro do corpo da ifinstrução, atualize o discountvalor para `true` 3e imprima-o User qualifies for membership discountno terminal.
"""

base_price = 15
age = 21
seat_type = "Gold"
show_time = "Evening"

if age > 17:
    print("User is eligible to book a ticket")

if age >= 21:
    print("User is eligible for Evening shows")
else:
    print("User is not eligible for Evening shows")

is_member = True
is_weekend = False

discount = 0

if is_member:
    discount = 3
    print("User qualifies for membership discount")

"""
Etapa 9
Você também deve lidar com os casos em que o usuário não se qualifica para um desconto de membro.

Adicione uma elsecláusula à sua ifdeclaração e escreva- User does not qualify for membership discounta dentro do elsecorpo do texto.

Você também deseja exibir o valor atualizado de discount. Como se trata de uma quantia em dinheiro, ela deve ser mostrada com duas casas decimais.

Como você aprendeu em uma lição anterior, você pode fazer isso com a .2fespecificação de formato dentro de uma f-string. Funciona também com números inteiros, então um valor como 3é exibido como 3.00.

Abaixo da if...elseinstrução, use uma f-string para imprimir o resultado, Discount:seguida de um espaço e discountformatada com duas casas decimais. Em seguida, verifique a saída no terminal.
"""
base_price = 15
age = 21
seat_type = "Gold"
show_time = "Evening"

if age > 17:
    print("User is eligible to book a ticket")

if age >= 21:
    print("User is eligible for Evening shows")
else:
    print("User is not eligible for Evening shows")

is_member = True
is_weekend = False

discount = 0
if is_member:
    discount = 3
    print("User qualifies for membership discount")
else:
    print("User does not qualify for membership discount")

print(f"Discount: {discount:.2f}")

"""
Etapa 10
Em Python, o andoperador `&` é usado para verificar se várias condições são verdadeiras. Veja como você pode usá-lo para combinar duas condições em uma ifinstrução:

Código de exemplo
if condition1 and condition2:
    # Code to execute if all conditions are True
O desconto para membros só deve ser aplicado a membros se o valor agefor igual ou superior a 21.

Atualize a condição da if is_member:linha usando o andoperador para combinar a condição existente com outra condição que verifica se ageé maior ou igual a 21.
"""
base_price = 15
age = 21
seat_type = "Gold"
show_time = "Evening"

if age > 17:
    print("User is eligible to book a ticket")

if age >= 21:
    print("User is eligible for Evening shows")
else:
    print("User is not eligible for Evening shows")

is_member = True
is_weekend = False

discount = 0
if is_member and age >= 21:
    discount = 3
    print("User qualifies for membership discount")
else:
    print("User does not qualify for membership discount")
print(f"Discount: {discount:.2f}")

"""
Etapa 11
Agora altere o valor da is_membervariável para False"já que o usuário não é membro".

Depois disso, você verá que o discountvalor permanece o mesmo 0, pois ambas as condições devem ser satisfeitas para que o desconto seja aplicado.
"""
base_price = 15
age = 21
seat_type = "Gold"
show_time = "Evening"

if age > 17:
    print("User is eligible to book a ticket")

if age >= 21:
    print("User is eligible for Evening shows")
else:
    print("User is not eligible for Evening shows")

is_member = False
is_weekend = False

discount = 0
if is_member and age >= 21:
    discount = 3
    print("User qualifies for membership discount")
else:
    print("User does not qualify for membership discount")
print(f"Discount: {discount:.2f}")

"""
Etapa 12
Agora crie uma variável chamada extra_chargese defina-a como 0. Isso representará as taxas extras a serem aplicadas ao ingresso do cinema para as sessões noturnas.

O operador de igualdade ( ==) verifica se dois valores são iguais e resulta em Trueou False. Ele é diferente do operador de atribuição ( =), que armazena um valor em uma variável:

Código de exemplo
color = 'red' # Assigns 'red' to color
print(color == 'red') # True
print(color == 'blue') # False
Em seguida, crie uma ifinstrução para verificar se show_timeé igual à string Evening. Dentro do corpo da ifinstrução, atualize o extra_chargesvalor para 2e imprima Extra charges will be appliedno terminal.
"""
base_price = 15
age = 21
seat_type = "Gold"
show_time = "Evening"

if age > 17:
    print("User is eligible to book a ticket")

if age >= 21:
    print("User is eligible for Evening shows")
else:
    print("User is not eligible for Evening shows")

is_member = False
is_weekend = False

discount = 0
if is_member and age >= 21:
    discount = 3
    print("User qualifies for membership discount")
else:
    print("User does not qualify for membership discount")
print(f"Discount: {discount:.2f}")

extra_charges = 0

if show_time == "Evening":
    extra_charges = 2
    print("Extra charges will be applied")

"""
Etapa 13
Agora, adicione uma elsecláusula à sua ifdeclaração e imprima-a No extra charges will be applieddentro do elsecorpo. Isso imprimirá a mensagem somente quando a condição de cobranças extras for falsa.

Em seguida, abaixo da elsecláusula, use uma f-string para imprimir o valor, Extra charges:seguida de um espaço e extra_chargesformatada com duas casas decimais. Depois, verifique a saída no terminal.
"""
base_price = 15
age = 21
seat_type = "Gold"
show_time = "Evening"

if age > 17:
    print("User is eligible to book a ticket")

if age >= 21:
    print("User is eligible for Evening shows")
else:
    print("User is not eligible for Evening shows")

is_member = False
is_weekend = False

discount = 0
if is_member and age >= 21:
    discount = 3
    print("User qualifies for membership discount")
else:
    print("User does not qualify for membership discount")
print(f"Discount: {discount:.2f}")

extra_charges = 0
if show_time == "Evening":
    extra_charges = 2
    print("Extra charges will be applied")
else:
    print("No extra charges will be applied")

print(f"Extra charges: {extra_charges:.2f}")

"""
Etapa 14
O oroperador é usado para verificar se pelo menos uma das duas condições é verdadeira. Veja como você pode usá-lo com uma comparação em uma ifinstrução:

Código de exemplo
day = 'Sunday'
is_raining = False

if day == 'Sunday' or is_raining:
    print('Stay at home')
No exemplo acima, Stay at homeé impresso porque a primeira condição é verdadeira, mesmo que is_rainingseja False.

Custos adicionais também devem ser aplicados nos fins de semana. Atualize a condição da if show_time == 'Evening':linha usando o oroperador para combinar a condição existente com uma segunda condição, verificando se is_weekendela é verdadeira.
"""
base_price = 15
age = 21
seat_type = "Gold"
show_time = "Evening"

if age > 17:
    print("User is eligible to book a ticket")

if age >= 21:
    print("User is eligible for Evening shows")
else:
    print("User is not eligible for Evening shows")

is_member = False
is_weekend = False

discount = 0
if is_member and age >= 21:
    discount = 3
    print("User qualifies for membership discount")
else:
    print("User does not qualify for membership discount")
print(f"Discount: {discount:.2f}")

extra_charges = 0
if show_time == "Evening" or is_weekend:
    extra_charges = 2
    print("Extra charges will be applied")
else:
    print("No extra charges will be applied")
print(f"Extra charges: {extra_charges:.2f}")

"""
Etapa 15
Agora você verificará se o usuário atende às condições para reservar um ingresso de cinema. Usuários com idade igual 21ou superior a 18 anos podem sempre reservar ingressos sem restrições.

Crie uma ifinstrução para verificar se ageé maior ou igual a 21. Dentro do corpo da ifinstrução, imprima Ticket booking condition satisfiedno terminal.

Em seguida, adicione uma elsecláusula à sua ifdeclaração e imprima-a Ticket booking failed due to restrictionsdentro do elsecorpo do texto.
"""
base_price = 15
age = 21
seat_type = "Gold"
show_time = "Evening"

if age > 17:
    print("User is eligible to book a ticket")

if age >= 21:
    print("User is eligible for Evening shows")
else:
    print("User is not eligible for Evening shows")

is_member = False
is_weekend = False

discount = 0
if is_member and age >= 21:
    discount = 3
    print("User qualifies for membership discount")
else:
    print("User does not qualify for membership discount")
print(f"Discount: {discount:.2f}")

extra_charges = 0
if show_time == "Evening" or is_weekend:
    extra_charges = 2
    print("Extra charges will be applied")
else:
    print("No extra charges will be applied")
print(f"Extra charges: {extra_charges:.2f}")

if age >= 21:
    print("Ticket booking condition satisfied")
else:
    print("Ticket booking failed due to restrictions")

"""
Etapa 16
Usuários com 18idade igual ou superior a anos 21podem reservar ingressos, mas somente quando o show_timenão estiver disponível Evening.

O operador de desigualdade ( !=) verifica se dois valores são diferentes. Ele retorna 1 Truequando os valores são diferentes e 0 Falsequando são iguais.

Código de exemplo
day = 'Monday'
print(day != 'Sunday') # True
print(day != 'Monday') # False
Quando ` andif` e `else` orsão usados ​​na mesma expressão, `if` andtem precedência sobre `else` or. Isso significa que as condições unidas por `else` andsão agrupadas, como se estivessem dentro de parênteses. A precedência determina o agrupamento, enquanto o curto-circuito determina se o operando da direita precisa ser avaliado.

Código de exemplo
has_key = True
knows_code = False
is_daytime = False

print(has_key or knows_code and is_daytime) # True
No exemplo acima, a expressão é agrupada como has_key or (knows_code and is_daytime). Como has_keyé True, orocorre um curto-circuito: o Python ignora knows_code and is_daytime, e o resultado é True.

Atualize a condição da if age >= 21:linha. Use o andoperador para construir uma expressão que verifique se ageé maior ou igual a 18e show_timenão é Evening. Em seguida, use o oroperador para combinar essa expressão com a condição existente. Não crie novas variáveis.
"""
base_price = 15
age = 21
seat_type = "Gold"
show_time = "Evening"

if age > 17:
    print("User is eligible to book a ticket")

if age >= 21:
    print("User is eligible for Evening shows")
else:
    print("User is not eligible for Evening shows")

is_member = False
is_weekend = False

discount = 0
if is_member and age >= 21:
    discount = 3
    print("User qualifies for membership discount")
else:
    print("User does not qualify for membership discount")
print(f"Discount: {discount:.2f}")

extra_charges = 0
if show_time == "Evening" or is_weekend:
    extra_charges = 2
    print("Extra charges will be applied")
else:
    print("No extra charges will be applied")
print(f"Extra charges: {extra_charges:.2f}")

if age >= 21 or age >= 18 and show_time != "Evening":
    print("Ticket booking condition satisfied")
else:
    print("Ticket booking failed due to restrictions")

"""
Etapa 17
Existe mais uma exceção às regras de reserva. Usuários com 18idade igual ou superior a [idade mínima] anos 21podem reservar espetáculos noturnos se forem membros.

Como você viu na etapa anterior, `if` andtem precedência maior que `else` or, então as condições unidas por `if` andsão agrupadas, como se estivessem entre parênteses. Você pode usar parênteses ()para alterar a forma como as condições são agrupadas.

Código de exemplo
if condition1 and (condition2 or condition3):
    # Code to execute if conditions evaluate to True
else:
    # Code to execute if conditions evaluate to False
Atualize a condição da if age >= 21 or age >= 18 and show_time != 'Evening':linha para adicionar outra condição usando o oroperador para verificar se is_memberé verdadeiro. Use parênteses ()para agrupar as condições show_time != 'Evening'"e" is_member, como mostrado no exemplo acima.
"""
base_price = 15
age = 21
seat_type = "Gold"
show_time = "Evening"

if age > 17:
    print("User is eligible to book a ticket")

if age >= 21:
    print("User is eligible for Evening shows")
else:
    print("User is not eligible for Evening shows")

is_member = False
is_weekend = False

discount = 0
if is_member and age >= 21:
    discount = 3
    print("User qualifies for membership discount")
else:
    print("User does not qualify for membership discount")
print(f"Discount: {discount:.2f}")

extra_charges = 0
if show_time == "Evening" or is_weekend:
    extra_charges = 2
    print("Extra charges will be applied")
else:
    print("No extra charges will be applied")
print(f"Extra charges: {extra_charges:.2f}")

if age >= 21 or age >= 18 and (show_time != "Evening" or is_member):
    print("Ticket booking condition satisfied")
else:
    print("Ticket booking failed due to restrictions")

"""
Etapa 18
Em Python, uma ifinstrução também pode ser colocada dentro do corpo de outra ifinstrução. Isso é chamado de ifinstrução aninhada.

Uma instrução aninhada ifpermite verificar uma condição adicional somente depois que a primeira condição já tiver sido satisfeita. A ifinstrução interna será executada apenas se a ifcondição externa for verdadeira.

Código de exemplo
if condition1:
    # Code to execute if condition1 is True
    if condition2:
        # Code to execute if both conditions are True
Agora você calculará as taxas de serviço com base no tipo de assento que o usuário selecionou.

Dentro do corpo da última ifinstrução, abaixo da print('Ticket booking condition satisfied')linha, crie uma variável chamada service_chargese atribua o valor 0. Certifique-se de indentar seu código com quatro espaços para mantê-lo dentro do ifcorpo da instrução externa.

Em seguida, crie uma ifinstrução aninhada para verificar se seat_typeé igual a Premium. Dentro do corpo da ifinstrução aninhada, atualize o service_chargesvalor para 5.
"""
base_price = 15
age = 21
seat_type = "Gold"
show_time = "Evening"

if age > 17:
    print("User is eligible to book a ticket")

if age >= 21:
    print("User is eligible for Evening shows")
else:
    print("User is not eligible for Evening shows")

is_member = False
is_weekend = False

discount = 0
if is_member and age >= 21:
    discount = 3
    print("User qualifies for membership discount")
else:
    print("User does not qualify for membership discount")
print(f"Discount: {discount:.2f}")

extra_charges = 0
if show_time == "Evening" or is_weekend:
    extra_charges = 2
    print("Extra charges will be applied")
else:
    print("No extra charges will be applied")
print(f"Extra charges: {extra_charges:.2f}")

if age >= 21 or age >= 18 and (show_time != "Evening" or is_member):
    print("Ticket booking condition satisfied")

    service_charges = 0
    if seat_type == "Premium":
        service_charges = 5
else:
    print("Ticket booking failed due to restrictions")

"""
Etapa 19
Ainda dentro do corpo da ifinstrução externa, adicione uma elsecláusula à if seat_type == 'Premium':instrução aninhada e atualize o service_chargesvalor para 1dentro do elsecorpo. Certifique-se de manter o elserecuo de quatro espaços para permanecer dentro do ifcorpo da instrução externa.
"""
base_price = 15
age = 21
seat_type = "Gold"
show_time = "Evening"

if age > 17:
    print("User is eligible to book a ticket")

if age >= 21:
    print("User is eligible for Evening shows")
else:
    print("User is not eligible for Evening shows")

is_member = False
is_weekend = False

discount = 0
if is_member and age >= 21:
    discount = 3
    print("User qualifies for membership discount")
else:
    print("User does not qualify for membership discount")
print(f"Discount: {discount:.2f}")

extra_charges = 0
if show_time == "Evening" or is_weekend:
    extra_charges = 2
    print("Extra charges will be applied")
else:
    print("No extra charges will be applied")
print(f"Extra charges: {extra_charges:.2f}")

if age >= 21 or age >= 18 and (show_time != "Evening" or is_member):
    print("Ticket booking condition satisfied")

    service_charges = 0
    if seat_type == "Premium":
        service_charges = 5
    else:
        service_charges = 1
else:
    print("Ticket booking failed due to restrictions")

"""
Etapa 20
A if...elif...elseinstrução é usada para verificar várias condições em ordem.

Código de exemplo
if condition1:
    # Code to execute if condition1 is True
elif condition2:
    # Code to execute if condition1 is False and condition2 is True
else:
    # Code to execute if all conditions are False
Ainda dentro do corpo da ifinstrução externa, adicione uma elifcláusula entre as linhas if seat_type == 'Premium':`and` else:e verifique se ` seat_typeis` é igual a ` Gold. Dentro do corpo da elifcláusula, atualize o valor de service_charges`to` para ` 3.

Abaixo da if...elif...elseinstrução aninhada, use uma f-string para imprimir o resultado, Service charges:seguida de um espaço e service_chargesformatada com duas casas decimais. Em seguida, verifique a saída no terminal.
"""
base_price = 15
age = 21
seat_type = "Gold"
show_time = "Evening"

if age > 17:
    print("User is eligible to book a ticket")

if age >= 21:
    print("User is eligible for Evening shows")
else:
    print("User is not eligible for Evening shows")

is_member = False
is_weekend = False

discount = 0
if is_member and age >= 21:
    discount = 3
    print("User qualifies for membership discount")
else:
    print("User does not qualify for membership discount")
print(f"Discount: {discount:.2f}")

extra_charges = 0
if show_time == "Evening" or is_weekend:
    extra_charges = 2
    print("Extra charges will be applied")
else:
    print("No extra charges will be applied")
print(f"Extra charges: {extra_charges:.2f}")

if age >= 21 or age >= 18 and (show_time != "Evening" or is_member):
    print("Ticket booking condition satisfied")

    service_charges = 0
    if seat_type == "Premium":
        service_charges = 5
    elif seat_type == "Gold":
        service_charges = 3
    else:
        service_charges = 1

    print(f"Service charges: {service_charges:.2f}")
else:
    print("Ticket booking failed due to restrictions")

"""
Etapa 21
Nesta etapa final, você calculará o preço final do ingresso de cinema usando os valores calculados nas etapas anteriores.

O preço final do ingresso é calculado adicionando-se as taxas extras e de serviço ao preço base e, em seguida, subtraindo-se o desconto.

Para subtrair um número de outro, você pode usar o operador de subtração, -. Você também pode combiná-lo com o +operador na mesma expressão:

Código de exemplo
total_cost = 50
shipping = 5
coupon = 10

amount_due = total_cost + shipping - coupon
print(amount_due)  # 45
Dentro do corpo da última ifinstrução, abaixo da linha que imprime as taxas de serviço, calcule o preço final do ingresso e armazene-o em uma variável chamada final_price.

Por fim, use uma f-string para imprimir, Final price of ticket:seguida de um espaço e final_priceformatada com duas casas decimais.
"""
base_price = 15
age = 21
seat_type = "Gold"
show_time = "Evening"

if age > 17:
    print("User is eligible to book a ticket")

if age >= 21:
    print("User is eligible for Evening shows")
else:
    print("User is not eligible for Evening shows")

is_member = False
is_weekend = False

discount = 0
if is_member and age >= 21:
    discount = 3
    print("User qualifies for membership discount")
else:
    print("User does not qualify for membership discount")
print(f"Discount: {discount:.2f}")

extra_charges = 0
if show_time == "Evening" or is_weekend:
    extra_charges = 2
    print("Extra charges will be applied")
else:
    print("No extra charges will be applied")
print(f"Extra charges: {extra_charges:.2f}")

if age >= 21 or age >= 18 and (show_time != "Evening" or is_member):
    print("Ticket booking condition satisfied")

    service_charges = 0
    if seat_type == "Premium":
        service_charges = 5
    elif seat_type == "Gold":
        service_charges = 3
    else:
        service_charges = 1
    print(f"Service charges: {service_charges:.2f}")

    final_price = base_price + extra_charges + service_charges - discount

    print(f"Final price of ticket: {final_price:.2f}")

else:
    print("Ticket booking failed due to restrictions")
