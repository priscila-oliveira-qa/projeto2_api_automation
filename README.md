# 🚀 Automação de Testes de API com Pytest e Faker

Este projeto foi desenvolvido como o **Projeto 2** do meu plano de estudos de 100 dias com foco em Quality Assurance (QA). O objetivo principal foi estruturar cenários de testes automatizados para uma API REST, utilizando dados dinâmicos para evitar conflitos de cadastro.

## 🛠️ Tecnologias Utilizadas
* **Python** (Linguagem base)
* **Pytest** (Framework de testes)
* **Requests** (Biblioteca para consumo de APIs HTTP)
* **Faker** (Geração de dados realistas e dinâmicos)

## 🧪 Cenários Automatizados (API ServeRest)
* **Cenário Positivo:** Criação de um usuário com sucesso, validando o `status_code == 201`, mensagem de sucesso e geração de ID.
* **Cenário Negativo:** Validação da regra de negócio que impede o cadastro de usuários com e-mails duplicados, garantindo o retorno `status_code == 400` e a mensagem de erro correspondente.

## 📂 Estrutura do Projeto
```text
├── tests/
│   └── test_usuarios.py   # Scripts de testes e asserções
├── utils/
│   └── data_generator.py  # Gerador de massa dinâmica com Faker
└── requirements.txt       # Gerenciamento de dependências
\`\`\`

## 🚀 Como Executar o Projeto
1. Instale as dependências:
   ```bash
   pip install -r requirements.txt