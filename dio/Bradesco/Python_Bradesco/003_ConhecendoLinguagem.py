"""
Conhecendo a Linguagem Python

1. Tipos de Dados
Os tipos definem as características e os comportamentos de um objeto para o interpretador (por exemplo, permitir operações matemáticas ou determinar quanto espaço ocupa na memória). Os principais tipos built-in são:
> Texto (str): sequências de caracteres entre aspas simples ('...') ou duplas ("...").
> Numéricos (int, float, complex): números inteiros (int), números de ponto flutuante/decimais (float) e números complexos (complex).
> Booleano (bool): valores lógicos True ou False.
> Sequências e coleções (list, tuple, range, dict, set): estruturas para organizar vários valores.
"""

# 1. Variáveis (snake_case) e Constantes (UPPER_CASE)
TAXA_DESCONTO = 0.10  # Constante por convenção
nome_cliente = "Lucas"
quantidade_itens = 3
preco_unitario = 49.90
ativo = True

# Imagine um pequeno script que calcula quanto falta para completar 100 pontos no jogo:
pontos_atuais = 65
faltam = 100 - pontos_atuais
print("Faltam:", faltam)

"""
2. Modo Interativo
Permite executar comandos Python linha a linha diretamente no terminal, recebendo o retorno imediato sem precisar criar um arquivo .py antes.
> Pode ser iniciado digitando python ou python3 no terminal, ou executando um script com a flag -i (python -i meu_script.py).
> Útil para testar expressões, inspecionar tipos com type() e consultar documentação com dir() e help().
"""
# 2. Entrada de dados (retorna str) e Conversão de tipos
cupom_extra = float(input("Digite o valor adicional de desconto (ex: 5.0): "))

"""
3. Variáveis e Constantes
Variáveis: nomes que referenciam valores armazenados na memória e podem ser reatribuídos ao longo do programa. Em Python, usa-se snake_case por convenção (nome_usuario = "Ana").

Constantes: Python não possui palavra-chave nativa para impedir alteração de valor, mas a convenção da comunidade é usar letras maiúsculas (PI = 3.14159, TAXA_JUROS = 0.05) para indicar que o valor não deve ser alterado.
"""
# 3. Processamento e tipos de dados
subtotal = quantidade_itens * preco_unitario
desconto_total = (subtotal * TAXA_DESCONTO) + cupom_extra
valor_final = subtotal - desconto_total


"""
 Conversão de Tipos (Type Casting)
 
 É a transformação de um valor de um tipo para outro quando necessário (por exemplo, converter texto lido do teclado em número para fazer contas):
 > int("42")        -> 42
 > float("3.5")     -> 3.5
 > str(100)         -> "100"
 > bool(0)          -> False / bool(1) -> True
 """
# 4. Saída de dados
print("Cliente:", nome_cliente, "| Ativo:", ativo, sep=" ")
print(f"Subtotal: R$ {subtotal:.2f}")
print(f"Valor final com desconto: R$ {valor_final:.2f}")

# Verificando tipos em tempo de execução
print("Tipo de valor_final:", type(valor_final))

"""
Conhecendo a Linguagem Python

1 - Analogia do dia a dia: É como aprender um idioma direto e claro, em que você escreve instruções quase como se estivesse dando um passo a passo para um assistente eficiente, sem precisar montar uma estrutura burocrática antes de começar.
2 - Funcionamento técnico: Linguagem interpretada, multiparadigma e de tipagem dinâmica e forte. O código-fonte é traduzido/executado pelo interpretador, com forte foco em legibilidade e indentação significativa (blocos definidos por recuo, não por chaves).
3 - Exemplo prático (código / arquitetura):
"""
# Imagine um pequeno script que calcula quanto falta para completar 100 pontos no jogo:
pontos_atuais = 65
faltam = 100 - pontos_atuais
print("Faltam:", faltam)


# Em arquiteturas web/APIs (ex.: FastAPI/Flask) ou automações,
# o Python coordena entradas, regras de negócio e respostas com baixo acoplamento.
def calcular_frete(peso_kg: float, taxa_por_kg: float = 8.5) -> float:
    if peso_kg <= 0:
        return 0.0
    return round(peso_kg * taxa_por_kg, 2)


"""
Tipos de Dados
1 - Analogia do dia a dia: Pense em recipientes na cozinha: você não coloca sopa numa peneira nem guarda açúcar solto num saco furado. Cada recipiente define o que cabe e como dá para mexer nele.
2 - Funcionamento técnico: Os tipos básicos que você mais vai usar no começo são:
    int: números inteiros (ex.: 10, -3).
    float: números com vírgula/ponto decimal (ex.: 9.5, 19.99).
    str: textos entre aspas (ex.: "Maria", 'Python').
    bool: verdadeiro ou falso (True ou False).
3 - Exemplo prático (código / arquitetura):
"""
nome_aluno = "Bruno"  # str (texto)
idade = 19  # int (número inteiro)
nota_media = 8.75  # float (número decimal)
aprovado = True  # bool (verdadeiro/falso)


pedido = {
    "id": 1042,  # int (imutável)
    "valor_total": 189.90,  # float (imutável)
    "itens": ["teclado"],  # list (mutável)
    "pago": True,  # bool (imutável)
}
pedido["itens"].append("mouse")

"""
Modo Interativo
1 - Analogia do dia a dia: É como experimentar temperos na colher antes de colocar na panela inteira: você testa rápido, vê o gosto na hora e ajusta sem refazer o prato inteiro.
2 - Funcionamento técnico: Um REPL (Read–Eval–Print Loop) que lê uma instrução, avalia/executa no interpretador Python e imprime o resultado imediatamente, mantendo o estado das variáveis da sessão ativa.
3 - Exemplo prático (código / arquitetura):

# No terminal:
# Digite `python` ou `python3` no terminal para abrir o modo interativo:
>>> 2 + 2
4
>>> type("oi")
<class 'str'>

ou

python3 -i service/billing.py
>>> valor = 100.0
>>> type(valor)
<class 'float'>
>>> dir(valor)

Em produção ou desenvolvimento, ajuda a inspecionar objetos, testar funções importadas de um módulo e reproduzir comportamentos pontuais.
"""

"""
Variáveis e Constantes
1 - Analogia do dia a dia: Uma variável é uma etiqueta colada numa caixa que pode trocar de conteúdo ao longo do dia; uma constante é uma placa fixa na parede dizendo "não mexa nesse valor".
2 - Funcionamento técnico: Variáveis em Python são nomes/referências ligados a objetos na memória (não "caixinhas" de tamanho fixo), podendo ser reatribuídas. A linguagem não impõe imutabilidade forçada por palavra-chave para constantes; usa-se a convenção UPPER_SNAKE_CASE para sinalizar que o valor deve ser tratado como fixo.
3 - Exemplo prático (código / arquitetura):
"""
MAX_TENTATIVAS_LOGIN = 5  # Convenção de constante de configuração
tentativas_atuais = 0  # Variável de estado em snake_case

tentativas_atuais += 1
bloqueado = tentativas_atuais >= MAX_TENTATIVAS_LOGIN

"""
Conversão de Tipos
1 - Analogia do dia a dia: É como converter reais em dólares ou trocar moedas no caixa antes de pagar uma conta em outro país: o valor representa a mesma ideia, mas precisa estar no formato aceito pela operação.
2 - Funcionamento técnico: A conversão explícita (type casting) chama construtores de tipo como int(), float(), str() ou bool() para criar um novo objeto no tipo desejado. Se o formato for incompatível com o tipo alvo, o Python lança exceções como ValueError ou TypeError.
3 - Exemplo prático (código / arquitetura):
"""
preco_texto = "15.50"  # Ainda é texto (str)
preco_numero = float(preco_texto)  # Virou número decimal (float)
total = preco_numero * 2

print("Total: R$ " + str(total))  # Convertemos para str para juntar com texto


# Variáveis de ambiente ou payloads externos costumam chegar como texto
timeout_env = "30"
timeout_segundos = int(timeout_env)

# Em uma camada de serialização/API, formatamos para saída textual
mensagem = "Timeout configurado (s): " + str(timeout_segundos)

"""
Funções de Entrada e Saída
1 - Analogia do dia a dia: input() é ouvir o que a pessoa fala no balcão; print() é responder ou colocar um aviso no painel.
2 - Funcionamento técnico: input() lê uma linha da entrada padrão (stdin), remove a quebra de linha final e sempre retorna str. print() escreve representações textuais na saída padrão (stdout), podendo receber múltiplos objetos, separador (sep) e terminador (end). Em sistemas reais, print() simples muitas vezes dá lugar a logging estruturado, enquanto input() é mais comum em CLIs e scripts interativos.
3 - Exemplo prático (código / arquitetura):
"""
nome = input("Qual é o seu nome? ")
ano_nascimento = int(input("Em que ano você nasceu? "))
idade_aproximada = 2026 - ano_nascimento

print("Olá,", nome + "! Você tem cerca de", idade_aproximada, "anos.")


# Script CLI simples:
nome = input("Nome do operador: ").strip()
qtd_raw = input("Quantidade de lotes: ").strip()

try:
    qtd = int(qtd_raw)
    print(f"Operador={nome}", f"Lotes={qtd}", sep=" | ")
except ValueError:
    print("Erro: quantidade deve ser um número inteiro.")

"""
2 Erros Comuns em Produção
Confiar no tipo de input(), variáveis de ambiente ou JSON sem validar/converter: Assumir que um valor lido como texto já é número ou booleano (bool("false") em Python é True porque é uma string não vazia!). Em produção, isso gera falhas silenciosas de regra de negócio ou ValueError não tratado derrubando o processo.

Usar print() solto em vez de logging estruturado (e deixar dados sensíveis ou código de depuração): Em serviços em produção, print() não diferencia níveis (INFO, WARNING, ERROR), não carrega contexto/timestamp padronizado como um logger configurado e pode vazar informações ou poluir saídas de CLI/pipelines.
"""
