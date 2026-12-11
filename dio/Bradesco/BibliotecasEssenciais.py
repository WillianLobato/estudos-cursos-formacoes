"""
Fundamentos Avançados: NumPy, Pandas e Matplotlib

Bibliotecas Essenciais de Python para Análise de Dados

Na análise de dados com Python, **NumPy**, **Pandas** e **Matplotlib** formam a base essencial que aparece no notebook da aula. Pense neles como uma linha de montagem em que cada biblioteca resolve uma etapa específica do trabalho com dados:


### 1. NumPy (`np`) — Cálculo numérico rápido

O **NumPy** trabalha com **arrays** (estruturas de dados em grade, como vetores e matrizes) e operações matemáticas otimizadas.

* **Por que importa para iniciantes:** fazer contas em listas comuns do Python pode ser lento ou verboso quando há muitos números; o NumPy aplica operações em blocos de forma rápida e limpa.


* **Onde entra na análise de dados:** cálculos matemáticos, estatística básica (média, desvio padrão, soma), álgebra e base numérica usada por outras bibliotecas.

### 2. Pandas (`pd`) — Manipulação de tabelas

O **Pandas** é focado em **dados estruturados** (linhas e colunas). Sua estrutura principal é o **DataFrame**, que funciona de forma parecida com uma planilha ou tabela de banco de dados.

* **Por que importa para iniciantes:** permite ler arquivos (como CSV ou Excel), filtrar linhas, criar colunas calculadas, agrupar informações (como somar valores por categoria ou período) e lidar com dados faltantes.
* **Onde entra na análise de dados:** é a ferramenta principal para limpar, organizar e responder perguntas de negócio a partir de tabelas.

### 3. Matplotlib (`plt`) — Visualização em gráficos

O **Matplotlib** cria **gráficos** a partir dos dados numéricos ou tabulares que você preparou.

* **Por que importa para iniciantes:** transformar números em gráficos de linha, barras ou dispersão facilita enxergar tendências, comparações e outliers rapidamente.
* **Onde entra na análise de dados:** na etapa de exploração visual e apresentação de resultados para outras pessoas.


### Como elas trabalham juntas na prática

No código exibido no Google Colab, o padrão da comunidade é importar as três com apelidos curtos:


Um fluxo típico de iniciante segue esta ordem:

1. Usar **Pandas** para carregar e filtrar uma tabela de dados.
2. Usar **NumPy** (muitas vezes por baixo dos panos ou diretamente em cálculos) para operações numéricas.
3. Usar **Matplotlib** para plotar o resultado em um gráfico e interpretar o que aconteceu.

"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

array = np.array([1, 2, 3, 4, 5])
print(array)
