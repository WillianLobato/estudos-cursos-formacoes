"""
Operadores Aritméticos
1 - Analogia do dia a dia: É como usar uma calculadora simples no dia a dia para somar compras, dividir uma conta, descobrir quanto sobra de troco ou calcular potência.
2 - Funcionamento técnico: Executam cálculos matemáticos entre valores numéricos:
    + (adição),
    - (subtração),
    * (multiplicação),
    / (divisão real, que sempre retorna float),
    // (divisão inteira/truncada),
    % (módulo/resto da divisão)
    ** (exponenciação/potência).
Respeitam a precedência matemática padrão e podem ser agrupados com parênteses ().
3 - Exemplo prático (código / arquitetura):
"""

# Cálculo de pacotes e sobra de itens em um lote de expedição
total_itens = 23
capacidade_caixa = 5

caixas_completas = total_itens // capacidade_caixa  # 4
itens_soltos = total_itens % capacidade_caixa  # 3
media_por_caixa = total_itens / capacidade_caixa  # 4.6

"""
Operadores de Comparação
1 - Analogia do dia a dia: É como comparar alturas, preços ou idades na fila para ver se algo é igual, diferente, maior ou menor do que o exigido.
2 - Funcionamento técnico: Comparam dois valores e sempre retornam um booleano (True ou False): 
    == (igual a), 
    != (diferente de), 
    > (maior que), 
    < (menor que), 
    >= (maior ou igual a) e 
    <= (menor ou igual a). 
Em Python, também é possível encadear comparações de forma legível, como 10 <= idade <= 17.
3 - Exemplo prático (código / arquitetura):
"""
# Validação de regra de acesso ou faixa etária
idade = 18
senha_digitada = "1234"
senha_correta = "1234"

maior_de_idade = idade >= 18  # True
senha_valida = senha_digitada == senha_correta  # True

"""
Operadores de Atribuição
1 - Analogia do dia a dia: É como atualizar o placar de um jogo ou somar moedas no cofrinho: você pega o valor atual e já guarda o novo valor atualizado ali mesmo.
2 - Funcionamento técnico: Atribuem valores a variáveis (=) ou combinam uma operação com a atribuição em um atalho: 
    +=, 
    -=,    
    *=, 
    /=, 
    //=, 
    %= e 
    **=. 
Por exemplo, saldo += 50 equivale a saldo = saldo + 50 (avaliando a expressão à direita antes de atualizar a referência).
3 - Exemplo prático (código / arquitetura):
"""
# Acumulador simples de pontos ou saldo durante um fluxo
pontos = 100
pontos += 25  # 125
pontos -= 10  # 115
pontos *= 2  # 230

"""
Operadores Lógicos
1 - Analogia do dia a dia: É como checar condições antes de sair de casa: 
    "pego guarda-chuva se estiver nublado e houver chance de chuva" (and), ou 
    "entro de metrô ou de ônibus" (or), ou 
    "não estou cansado" (not).
2 - Funcionamento técnico: Combinam ou invertem expressões booleanas usando 
    and (retorna True apenas se ambos os lados forem verdadeiros), 
    or (retorna True se pelo menos um lado for verdadeiro) e 
    not (inverte o resultado booleano). 
Usam avaliação em curto-circuito (short-circuit): o Python para assim que o resultado já fica garantido.
3 - Exemplo prático (código / arquitetura):
"""
# Regra composta de liberação de pedido
tem_estoque = True
pagamento_aprovado = True
conta_bloqueada = False

pode_enviar = tem_estoque and pagamento_aprovado and not conta_bloqueada
print("Pode enviar:", pode_enviar)  # True

"""
Operadores de Identidade
1 - Analogia do dia a dia: Imagine duas folhas de papel idênticas com o mesmo texto: elas têm o mesmo conteúdo (igualdade), mas são duas folhas físicas diferentes na mesa (identidade).
2 - Funcionamento técnico: Verificam se duas variáveis apontam para o mesmo objeto na memória (mesmo id()), usando is e is not. Diferem de == e !=, que comparam valores. A prática recomendada em Python é usar is / is not especialmente com None (ex.: if resposta is None:).
3 - Exemplo prático (código / arquitetura):
"""
