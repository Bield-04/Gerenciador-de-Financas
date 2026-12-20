# 💰 Calculadora de Finanças Pessoais

Um script simples em Python feito para ajudar no controle financeiro mensal via terminal. Ele coleta os dados de salário e despesas fixas/variáveis, calcula o valor restante no final do mês e sugere uma quantia para investimento.

## 🚀 Funcionalidades

* Coleta do salário mensal.
* Registro de contas básicas (luz, água, internet, etc.).
* Pergunta condicional para gastos com **aluguel ou financiamento**.
* Registro de gastos mensais com alimentação.
* Pergunta condicional para **impostos**.
* Cálculo do saldo restante no mês.
* Sugestão automática de investimento (**15%** do valor que sobrar).

## 📋 Pré-requisitos

* **Python 3.x** instalado na máquina.
* Nenhuma biblioteca externa é necessária.

## ▶️ Como executar

1. Clone ou baixe este repositório:
   ```bash
   git clone https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git
   ```
2. Navegue até a pasta do projeto:
   ```bash
   cd SEU-REPOSITORIO
   ```
3. Execute o script:
   ```bash
   python finanças.py
   ```

## 💻 Exemplo de uso

```text
Digite o seu salario: 3000
Digite quanto vc gasta com as suas contas (luz,água,internet etc): 400
Você paga aluguel ou tem algo financia uma casa/apartamento ?: sim
Quanto você paga por mês ?: 1000
Quanto vc gasta com comida por mês ?: 600
Você paga imposto ?: não
```

## 📌 Melhorias futuras (To-Do)

* [ ] Corrigir a lógica de soma para não incluir o `salario` dentro da variável `despesas`.
* [ ] Definir o valor como `0` quando o usuário responder `"não"` para aluguel ou imposto (evitando `TypeError`).
* [ ] Aceitar valores com centavos (`float` em vez de `int`).
* [ ] Tratar entradas em maiúsculas/minúsculas (ex.: `"Sim"`, `"SIM"`, `"nao"`).
* [ ] Criar um loop para repetir a pergunta caso o usuário digite uma opção inválida.

## 📄 Licença

Este projeto está sob a licença MIT. Sinta-se à vontade para usar, estudar e modificar!
