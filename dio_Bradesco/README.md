# 🏦 Desafios Bancários em Python e Simuladores Web — DIO / Bradesco

Soluções desenvolvidas para os desafios de código do bootcamp **Bradesco - Agentes de IA do Zero a Prática** (DIO), acompanhadas de interfaces web interativas criadas para consolidar os conceitos na prática.

## 📋 Desafios Implementados

### 1. Auditoria Bancária com Condicionais e Laços (`Python`)
Processa uma sequência de $N$ operações em um caixa eletrônico a partir de saldo inicial `0`:
* Valores positivos somam ao saldo (depósitos); valores negativos subtraem (saques); `0` é ignorado (`continue`).
* Se um saque deixar o saldo negativo, encerra imediatamente (`break`) e exibe `saldo insuficiente`. Caso contrário, exibe `saldo X` ao final.

### 2. Antifraude Bancário com Condicionais e Laços (`Python`)
Avalia até `N` códigos inteiros (`codigos[:n]`) para classificar a liberação de cartão virtual:
* Um código é suspeito se for negativo (`codigo < 0`) ou múltiplo de 7 (`codigo % 7 == 0`), contando apenas uma vez por código mesmo quando ambos os critérios se aplicam.
* Classificação final: `0` suspeitas → `LIBERAR`; `1` a `2` suspeitas → `REVISAR`; `3` ou mais suspeitas → `BLOQUEAR`.

---

## 🌐 Evoluções Web Interativas (`HTML`, `CSS` e `JavaScript`)

* **Caixa eletrônico (`Banco Digital`):** adapta a lógica de depósitos, saques, valor zero e bloqueio imediato por saldo insuficiente com histórico de operações e formatação `pt-BR`.
* **Central antifraude (`Análise de risco`):** valida quantidade e sequência de códigos, calcula a recomendação (`LIBERAR`, `REVISAR` ou `BLOQUEAR`) e exibe o diagnóstico individual de cada código.

---

## 🛠️ Tecnologias Utilizadas

* **Python 3:** condicionais, laços de repetição, controle de fluxo (`continue` e `break`) e fatiamento de listas.
* **HTML5 & CSS3:** layout responsivo com Grid, variáveis CSS e atributos de acessibilidade (`ARIA`).
* **JavaScript (ES6+):** manipulação do DOM, validação de entradas, `Intl.NumberFormat` e `BigInt`.

---

## 💻 Como Executar

* **Scripts Python:** execute os arquivos `.py` via terminal (`python arquivo.py`) e informe as entradas conforme o enunciado de cada desafio.
* **Aplicações Web:** abra os arquivos `.html` diretamente em um navegador moderno.
