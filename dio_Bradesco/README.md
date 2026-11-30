# 🏦 Auditoria Bancária e Simulador de Caixa Eletrônico

Solução desenvolvida para o desafio de código **"Auditoria Bancária com Condicionais e Laços em Python"** (Bootcamp DIO / Bradesco), acompanhada de uma evolução prática para interface web interativa.

## 📋 Sobre o Desafio

O objetivo original consiste em processar uma sequência de $N$ operações bancárias realizadas em um caixa eletrônico a partir de um saldo inicial igual a `0`:
* **Valores positivos:** representam depósitos e são somados ao saldo.
* **Valores negativos:** representam saques e são subtraídos do saldo.
* **Valor zero (`0`):** operação inválida, deve ser ignorada sem alterar o saldo.
* **Regra de interrupção:** caso qualquer saque deixe o saldo negativo, o processamento é encerrado imediatamente com a mensagem `saldo insuficiente`. Caso contrário, exibe `saldo X` ao final.

---

## 🚀 Evolução do Projeto

### 1. Solução Original (`Python`)
Implementação focada em lógica de programação, controle de fluxo e eficiência:
* Uso de laço `for` para iterar exatamente sobre a quantidade $N$ de operações informadas.
* Uso da instrução `continue` para ignorar operações nulas (`0`).
* Uso de flag booleana (`saldo_insuficiente`) combinada com `break` para interromper a leitura assim que o saldo fica negativo.

### 2. Interface Web Interativa (`HTML`, `CSS` e `JavaScript`)
Para expandir o aprendizado e simular um ambiente real de internet banking/ATM, a mesma regra de negócio foi adaptada para uma aplicação front-end:
* **Regras de Negócio Preservadas:** ignora entradas iguais a `0` com feedback visual e bloqueia a sessão imediatamente em caso de tentativa de saque acima do saldo disponível (`saldo insuficiente`), exigindo o reinício da sessão.
* **Interface e Acessibilidade:** layout responsivo, uso de atributos ARIA (`aria-live`, `role="status"`), formatação monetária via `Intl.NumberFormat` (`pt-BR`) e histórico dinâmico de transações com registro de horário.

---

## 🛠️ Tecnologias Utilizadas

* **Python 3:** Lógica algorítmica, estruturas condicionais e laços de repetição.
* **HTML5 & CSS3:** Estrutura semântica, CSS Grid, variáveis CSS e design responsivo.
* **JavaScript (ES6+):** Manipulação do DOM, validação de formulários e controle de estado da sessão.

---

## 💻 Como Executar

* **Versão Python:** Execute o arquivo `.py` no terminal (`python nome_do_arquivo.py`) e insira a quantidade de operações seguida dos respectivos valores.
* **Versão Web:** Abra o arquivo `.html` diretamente em qualquer navegador moderno.
