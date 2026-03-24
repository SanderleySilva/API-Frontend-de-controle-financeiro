# 💰 Sistema Financeiro API

API REST para gerenciamento de receitas e despesas, desenvolvida com foco em organização financeira pessoal e integração com aplicações web e mobile.

---

## 📌 Sobre o projeto

Este projeto consiste em uma API desenvolvida com **Django REST Framework**, permitindo o controle de transações financeiras como receitas e despesas.

A aplicação foi criada com o objetivo de praticar desenvolvimento backend, arquitetura de APIs e boas práticas com Python.

---

## 🚀 Tecnologias utilizadas

* Python
* Django
* Django REST Framework
* SQLite
* Git e GitHub

---

## ⚙️ Como rodar o projeto

### 🔽 Clone o repositório

```bash
git clone https://github.com/seu-usuario/sistema-financeiro-api.git
```

### 📂 Acesse a pasta

```bash
cd sistema-financeiro-api
```

### 🐍 Crie o ambiente virtual

```bash
python -m venv venv
```

### ▶️ Ative o ambiente virtual

**Windows**

```bash
venv\Scripts\activate
```

**Linux / Mac**

```bash
source venv/bin/activate
```

### 📦 Instale as dependências

```bash
pip install -r requirements.txt
```

### 🗄️ Execute as migrações

```bash
python manage.py migrate
```

### 🚀 Inicie o servidor

```bash
python manage.py runserver
```

---

## 🔑 Funcionalidades

* Cadastro de usuários
* Autenticação de usuários
* CRUD de receitas
* CRUD de despesas
* Cálculo automático de saldo
* Organização de transações financeiras

---

## 📡 Endpoints da API

| Método | Rota                    | Descrição                 |
| ------ | ----------------------- | ------------------------- |
| GET    | /api/transactions/      | Lista todas as transações |
| POST   | /api/transactions/      | Cria uma nova transação   |
| GET    | /api/transactions/{id}/ | Detalha uma transação     |
| PUT    | /api/transactions/{id}/ | Atualiza uma transação    |
| DELETE | /api/transactions/{id}/ | Remove uma transação      |

---

## 🔐 Autenticação

A API utiliza autenticação baseada em sessão/token.

Para acessar rotas protegidas, é necessário estar autenticado.

---

## 🧪 Testes

Os testes da API podem ser realizados utilizando:

* Postman
* Insomnia
* Navegador (interface do Django REST Framework)

---

## 📁 Estrutura do projeto

```bash
DjangoProject/ │ 
├── financeiro/ # Regras de negócio (receitas e despesas) # 
├── users/ # Autenticação e usuários 
├── relatorios/ # Geração de relatórios 
├── frontend/ # Interface web 
├── FinanceProject/ # Configurações do Django 
├── manage.py 
├── db.sqlite3 
├── requirements.txt 
└── README.md
```

---

## 📌 Melhorias futuras

* Integração com PostgreSQL
* Autenticação com JWT
* Deploy em nuvem (AWS, Heroku, Railway)
* Documentação automática com Swagger
* Criação de dashboard frontend

---


## 🤝 Contribuição

Contribuições são bem-vindas!

1. Faça um fork do projeto
2. Crie uma branch (`git checkout -b minha-feature`)
3. Commit suas mudanças (`git commit -m 'Minha nova feature'`)
4. Push (`git push origin minha-feature`)
5. Abra um Pull Request

---

## 👨‍💻 Autor

Desenvolvido por **Sanderley Nascimento**

* GitHub: https://github.com/SanderleySilva
* LinkedIn: https://www.linkedin.com/in/sanderley-jos%C3%A9-276357248/

---

## 📄 Licença

Este projeto está sob a licença MIT.
