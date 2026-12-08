"""
Crie um planejador de clima para viagens
Neste laboratório, você usará instruções condicionais para determinar se o deslocamento diário é possível com base nas condições climáticas, na distância a percorrer e na disponibilidade de um veículo.

Objetivo: Cumprir as histórias de usuário abaixo e passar em todos os testes para concluir o laboratório.

Histórias de Usuário:

Você deve criar as seguintes variáveis:
distance_mi(um número que representa a distância a percorrer em milhas)
is_raining(um valor booleano que representa se o usuário está atualmente em um dia chuvoso)
has_bike(um valor booleano que representa se o usuário possui uma bicicleta)
has_car(um valor booleano que representa se o usuário possui um carro)
has_ride_share_app(um valor booleano que representa se o usuário possui um aplicativo que permite solicitar uma viagem)
Você deve usar instruções condicionais para determinar se o deslocamento diário é possível com base nos valores dessas variáveis.
Você deve usar as instruções `and` if, elif`or` e `or` elsepara avaliar as categorias de distância em ordem crescente.
Você deve usar pelo menos um operador booleano ( and, or, ou not) em seu código.
Se distance_mifor um valor falso:
Você deve imprimir False.
Se a distância for menor ou igual a 1 milha :
Você só deve imprimir Truese não estiver chovendo .
Caso contrário, você deve imprimir False.
Se a distância for maior que 1 milha e menor ou igual a 6 milhas :
Você só deve imprimir Truese a pessoa tiver uma bicicleta e não estiver chovendo.
Caso contrário, você deve imprimir False.
Se a distância for superior a 6 milhas :
Você deve imprimir Truese a pessoa tiver um carro ou usar um aplicativo de transporte compartilhado.
Caso contrário, você deve imprimir False.
Testes:
Aguardando :1. Você deve ter uma variável chamada distance_mi.
Aguardando :2. Você deve atribuir um número à sua distance_mivariável.
Aguardando :3. Você deve ter uma variável chamada is_raining.
Aguardando :4. Você deve atribuir um valor booleano à sua is_rainingvariável.
Aguardando :5. Você deve ter uma variável chamada has_bike.
Aguardando :6. Você deve atribuir um valor booleano à sua has_bikevariável.
Aguardando :7. Você deve ter uma variável chamada has_car.
Aguardando :8. Você deve atribuir um valor booleano à sua has_carvariável.
Aguardando :9. Você deve ter uma variável chamada has_ride_share_app.
Aguardando :10. Você deve atribuir um valor booleano à sua has_ride_share_appvariável.
Aguardando :11. Você deve usar pelo menos uma ifdeclaração.
Aguardando :12. Você deve usar pelo menos um eliframo (ou ramificação) em seu programa.
Aguardando :13. Você deve usar pelo menos um operador booleano ( and, or, ou not) em seu código.
Aguardando :14. Você deve usar a print()função para exibir o resultado.
Aguardando :15. Quando distance_mifor um valor falso, o programa deve imprimir False.
Aguardando :16. Quando a distância for de 1uma milha ou menos e não estiver chovendo, o programa deverá imprimir True.
Aguardando :17. Quando a distância for de 1uma milha ou menos e estiver chovendo, o programa deverá imprimir False.
Aguardando :18. Quando a distância estiver entre 1milhas (excluídas) e 6milhas (incluídas), e estiver chovendo sem bicicleta, o programa deverá imprimir False.
Aguardando :19. Quando a distância estiver entre 1milhas (excluídas) e 6milhas (incluídas), não estiver chovendo, mas nenhuma bicicleta estiver disponível, o programa deverá imprimir False.
Aguardando :20. Quando a distância estiver entre 1milhas (excluídas) e 6milhas (incluídas), uma bicicleta estiver disponível e não estiver chovendo, o programa deverá imprimir True.
Aguardando :21. Quando a distância estiver entre 1milhas (excluídas) e 6milhas (incluídas), uma bicicleta estiver disponível e estiver chovendo, o programa deverá imprimir False.
Aguardando :22. Quando a distância for maior que 6milhas e um aplicativo de compartilhamento de viagens estiver disponível, o programa deverá imprimir True.
Aguardando :23. Quando a distância for maior que 6milhas e houver um carro disponível, o programa deverá imprimir True.
Aguardando :24. Quando a distância for maior que 6milhas e não houver carro nem aplicativo de transporte disponível, o programa deverá imprimir False.
"""

distance_mi = 8
is_raining = False
has_bike = True
has_car = False
has_ride_share_app = True

if not distance_mi:
    print(False)

elif distance_mi <= 1:
    if not is_raining:
        print(True)
    else:
        print(False)

elif distance_mi <= 6:
    if has_bike and not is_raining:
        print(True)
    else:
        print(False)
else:
    if has_car or has_ride_share_app:
        print(True)
    else:
        print(False)
