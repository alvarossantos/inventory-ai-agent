# 🧠 Inventory AI Agent

[![Python Version](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://chatgpt.com/LICENSE)

> Agente de Inteligência Artificial para gestão de inventário: previsão de demanda, sugestões de reposição e automação de decisões.

---

## 👀 Visão Geral

Este projeto desenvolve um  **agente inteligente para controle de inventário** , com funcionalidades como:

* Análise de dados históricos e em tempo real
* Previsão de demanda com modelos de machine learning
* Sugestão (ou execução) de pedidos de reposição
* Detecção de anomalias nos níveis de estoque
* Ciclo de decisão contínuo com possibilidade de feedback humano

> 🔍 Desenvolvido como parte do  **Curso IA Master** .

O principal objetivo é reduzir **rupturas** e  **estoques excessivos** , otimizando a operação de forma **proativa** e  **inteligente** .

---

## 📁 Estrutura do Projeto

```
├── main.py                  # Ponto de entrada do agente
├── estoque.db               # Banco de dados SQLite com histórico de estoque e transações
├── requirements_dev.txt     # Dependências para desenvolvimento e testes
├── .env.example             # Exemplo de variáveis de ambiente
├── .flake8                  # Configurações de lint
├── README.md
└── (outros módulos / pacotes …)
```

---

## 🚀 Funcionalidades

| 🔧 Funcionalidade                     | 💡 Descrição                                                               |
| ------------------------------------- | ---------------------------------------------------------------------------- |
| **Previsão de Demanda**        | Modelos preditivos baseados em séries temporais, sazonalidade e tendências |
| **Reposição Inteligente**     | Sugestões de reabastecimento baseadas em previsões e políticas de estoque |
| **Detecção de Anomalias**     | Identifica picos ou quedas inesperadas no estoque                            |
| **Loop de Decisão**            | Coleta → Previsão → Decisão → Ação → Feedback humano                 |
| **Configuração via `.env`** | Integração flexível com APIs, bancos e serviços externos                 |

---

## ⚙️ Instalação

1. **Clone o repositório**
   ```bash
   git clone https://github.com/alvarossantos/inventory-ai-agent.git
   cd inventory-ai-agent
   ```
2. **Crie e ative um ambiente virtual**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Linux/macOS
   # ou
   .venv\Scripts\activate     # Windows
   ```
3. **Instale as dependências**
   ```bash
   pip install -r requirements_dev.txt
   ```
4. **Configure variáveis de ambiente**
   * Copie o arquivo `.env.example` e renomeie para `.env`
   * Preencha com suas configurações (ex: chaves de API, caminhos de banco etc.)
5. **Execute o agente**
   ```bash
   python main.py
   ```

---

## 📦 Como Funciona

Exemplo de ciclo completo:

1. O agente lê o histórico de vendas e estoque no `estoque.db`
2. Roda um modelo de previsão de demanda
3. Avalia a necessidade de reposição ou sinaliza anomalias
4. (Opcional) Executa ações como pedidos automáticos via API
5. Registra decisões e logs para análise posterior

---

## 🧠 Casos de Uso

* **Lojas físicas** com muitos SKUs e sazonalidade
* **E-commerces** que precisam balancear capital de giro e disponibilidade
* **Operações logísticas** com interesse em automação, mas mantendo supervisão humana

---

## 📈 Métricas de Avaliação

A performance do agente pode ser avaliada por:

* Erro de previsão: `MAPE`, `RMSE`, `MAE`
* Redução de **rupturas** e de **estoques excedentes**
* Latência na resposta do sistema
* Acurácia das recomendações
* Taxa de aceitação das sugestões pelos operadores humanos

> 📊 Recomenda-se a prática de **backtesting** com dados históricos antes da produção.

---

## 🧩 Extensões Possíveis

* Substituição do SQLite por bancos como PostgreSQL ou MySQL
* Integração com ERPs, WMS ou APIs de marketplaces
* Uso de modelos mais sofisticados (ex: Prophet, LSTM, Transformers)
* Deploy como **microserviço** ou com interface web usando Streamlit ou Dash
* Suporte multi-filial e multi-SKU escalável
