
#  Simulador de Crédito

Projeto desenvolvido em Python para simular financiamentos, calcular parcelas mensais e avaliar a aprovação de crédito com base no score do cliente e no comprometimento de sua renda.

##  Objetivo

Desenvolver um programa que permita ao usuário informar seu score de crédito, o valor desejado para financiamento, o prazo de pagamento e sua renda mensal.

Com essas informações, o sistema calcula a taxa de juros aplicável, determina o valor das parcelas e verifica se o financiamento pode ser aprovado.

##  1. Faixas de Score e Taxas de Juros

O sistema utiliza quatro faixas de score, considerando que clientes com pontuações mais elevadas representam, em princípio, menor risco de crédito.

| Faixa de Score | Taxa de Juros Mensal |
|---|---:|
| 0 a 249 | 4% |
| 250 a 499 | 3% |
| 500 a 749 | 2% |
| 750 a 1000 | 1% |

Quanto maior o score do cliente, menor será a taxa de juros aplicada ao financiamento.

##  2. Fórmula de Cálculo das Parcelas

Para calcular o valor das prestações mensais, o projeto utiliza a fórmula de financiamento com parcelas fixas:

\[
P = \frac{V \times i}{1-(1+i)^{-n}}
\]

Onde:

- **P:** valor da parcela mensal.
- **V:** valor financiado.
- **i:** taxa de juros mensal em formato decimal.
- **n:** quantidade de parcelas.

A taxa percentual é convertida para decimal antes do cálculo.

Exemplo: 4% = 0,04.

### Implementação em Python

```python
def calcular_parcela(valor, taxa, meses):
    return (valor * taxa) / (1 - ((1 + taxa) ** -meses))
```

O cálculo utiliza o operador `**` para representar a potenciação.

##  3. Critério de Aprovação

O financiamento é aprovado quando o valor da parcela não ultrapassa 30% da renda mensal do cliente.

A regra utilizada é:

\[
P \leq R \times 0,30
\]

Onde:

- **P:** valor da parcela.
- **R:** renda mensal.

Caso a parcela ultrapasse 30% da renda, o crédito será reprovado.

##  4. Simulações

### Simulação 1 — Score alto

| Informação | Valor |
|---|---:|
| Score | 850 |
| Valor financiado | R$ 10.000,00 |
| Taxa mensal | 1% |
| Prazo | 12 meses |
| Renda mensal | R$ 5.000,00 |
| Valor da parcela | R$ 888,49 |
| Limite de comprometimento | R$ 1.500,00 |

**Resultado: APROVADO**

A parcela representa aproximadamente 17,77% da renda mensal.

### Simulação 2 — Crédito reprovado

| Informação | Valor |
|---|---:|
| Score | 600 |
| Valor financiado | R$ 10.000,00 |
| Taxa mensal | 2% |
| Prazo | 12 meses |
| Renda mensal | R$ 2.000,00 |
| Valor da parcela | R$ 945,60 |
| Limite de comprometimento | R$ 600,00 |

**Resultado: REPROVADO**

A parcela representa aproximadamente 47,28% da renda mensal, ultrapassando o limite permitido.

### Simulação 3 — Score intermediário

| Informação | Valor |
|---|---:|
| Score | 300 |
| Valor financiado | R$ 5.000,00 |
| Taxa mensal | 3% |
| Prazo | 12 meses |
| Renda mensal | R$ 3.000,00 |
| Valor da parcela | R$ 502,31 |
| Limite de comprometimento | R$ 900,00 |

**Resultado: APROVADO**

A parcela representa aproximadamente 16,74% da renda mensal.

##  5. Validações Implementadas

O programa possui verificações para evitar cálculos com informações inválidas:

- Score deve estar entre 0 e 1000.
- Valor financiado deve ser maior que zero.
- Prazo de financiamento deve ser maior que zero.
- Renda mensal deve ser maior que zero.
- Entradas não numéricas são tratadas com mensagem de erro.

## 6. Tecnologias Utilizadas

- Python 3.
- Estruturas condicionais (`if`, `elif` e `else`).
- Funções e parâmetros.
- Retorno de valores (`return`).
- Operadores matemáticos.
- Tratamento de exceções (`try` e `except`).

##  7. Estrutura do Projeto

```text
simulador_credito/
│
├── credito.py
└── README.md
```

## ▶ 8. Como Executar

1. Clone o repositório:

```bash
git clone https://github.com/JoaoPrazo/simulador_credito
```

2. Entre na pasta do projeto:

```bash
cd simulador_credito
```

3. Execute o programa:

```bash
python credito.py
```

##  9. Considerações Finais

O projeto foi desenvolvido como exercício prático de lógica de programação e fundamentos de Python, aplicando conceitos de funções, estruturas condicionais, operações matemáticas e validação de dados.

A proposta é demonstrar como conceitos de programação podem ser utilizados para construir uma ferramenta simples de simulação de crédito, relacionando score, taxas de juros e capacidade de pagamento.

**Observação:** as taxas e os critérios utilizados são hipotéticos e possuem finalidade exclusivamente educacional. Não representam uma política real de concessão de crédito.