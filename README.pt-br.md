# To-Do List

Aplicação web de gerenciamento de tarefas construída com Django, com login por sessão, CRUD completo de tarefas, filtros e página de perfil do usuário.

O projeto segue uma arquitetura de dois apps: `auth_api` cuida de toda a lógica de autenticação e usuários através de uma camada de serviço, enquanto `tasks` gerencia o domínio de tarefas de forma independente. A autenticação fica atrás de uma classe `APIService`, que imita as respostas de uma API externa (`DummyResponse`), mas resolve tudo no banco local. Assim, o projeto roda sozinho.

---

## Funcionalidades

| Funcionalidade          | Descrição                                                                                                 |
| ----------------------- | --------------------------------------------------------------------------------------------------------- |
| Cadastro e Login        | Criação de usuário e autenticação por sessão via e-mail e senha                                           |
| CRUD de Tarefas         | Criar, editar, visualizar e excluir tarefas com título, descrição, prazo, status e prioridade             |
| Filtros                 | Filtrar tarefas por status (pendente, em progresso, concluída) e prioridade (baixa, média, alta)          |
| Perfil do Usuário       | Ver estatísticas de tarefas, editar username/e-mail e excluir a conta                                     |
| Gerenciamento de Sessão | Sessão autenticada persiste por 24 horas via engine de sessão do Django                                   |
| UI Responsiva           | Layout Bootstrap 5 adaptado para desktop, tablet e mobile                                                 |

---

## Screenshots

| Login | Cadastro |
| --- | --- |
| ![Login](docs/screenshots/login.png) | ![Cadastro](docs/screenshots/registro.png) |

| Lista vazia | Lista com tarefas |
| --- | --- |
| ![Lista vazia](docs/screenshots/tela_inicial.png) | ![Lista com tarefas](docs/screenshots/tela_inicial_com_tarefa.png) |

| Cadastrar tarefa | Perfil do usuário |
| --- | --- |
| ![Cadastrar tarefa](docs/screenshots/cadastrar_tarefa.png) | ![Perfil do usuário](docs/screenshots/perfil.png) |

---

## Rotas

| Rota                        | O que faz                                       |
| --------------------------- | ----------------------------------------------- |
| `/` e `/login/`             | Login                                           |
| `/register/`                | Cadastro                                        |
| `/logout/`                  | Encerra a sessão                                |
| `/tasks/`                   | Lista de tarefas, com filtros `status` e `priority` |
| `/tasks/new/`               | Cria uma tarefa                                 |
| `/tasks/<id>/edit/`         | Edita uma tarefa                                |
| `/tasks/<id>/delete/`       | Exclui uma tarefa                               |
| `/profile/`                 | Perfil e estatísticas                           |
| `/profile/update/`          | Altera username e e-mail                        |
| `/profile/delete/`          | Exclui a conta e as tarefas dela                |
| `/admin/`                   | Admin do Django                                 |

Cada usuário só vê e altera as próprias tarefas.

---

## Estrutura do Projeto

```
├── auth_api/                  # App de autenticação e gerenciamento de usuários
│   ├── services.py            # APIService — abstrai a lógica de auth com fallback local
│   ├── views.py               # Login, cadastro, perfil e exclusão de conta
│   └── tests.py               # Teste de cadastro e login
├── tasks/                     # App do domínio de tarefas
│   ├── models.py              # Model Task (título, descrição, prazo, status, prioridade)
│   ├── forms.py               # TaskForm com widgets compatíveis com Bootstrap
│   ├── views.py               # TaskListView, TaskCreateView, TaskUpdateView, TaskDeleteView
│   └── urls.py                # Rotas de tarefas
├── templates/
│   ├── auth/                  # login.html, register.html, profile.html
│   └── tasks/                 # task_list.html, task_form.html
├── docs/
│   └── screenshots/           # Screenshots do projeto
├── todolist_project/
│   ├── settings.py
│   └── urls.py
├── manage.py
└── requirements.txt
```

---

## Tecnologias

**Backend**

- Python 3.12
- Django 5.2
- django-crispy-forms + crispy-bootstrap5

**Frontend**

- Bootstrap 5.3
- Bootstrap Icons
- JavaScript (vanilla)

**Banco de Dados**

- SQLite (desenvolvimento local)

**Servidor**

- Gunicorn

---

## Como Executar

**1. Clonar o repositório**

```bash
git clone https://github.com/lucsemanoel/to_do_list.git
cd to_do_list
```

**2. Criar e ativar o ambiente virtual**

```bash
python -m venv venv
# Windows
.\venv\Scripts\Activate.ps1
# Linux/Mac
source venv/bin/activate
```

**3. Instalar as dependências**

```bash
pip install -r requirements.txt
```

**4. Aplicar as migrações**

```bash
python manage.py migrate
```

**5. Criar um superusuário (opcional, para o `/admin/`)**

```bash
python manage.py createsuperuser
```

**6. Iniciar o servidor**

```bash
python manage.py runserver
```

Acesse em `http://127.0.0.1:8000/`

---

## Testes

```bash
python manage.py test
```

Um teste cobre o caminho principal: criar a conta e entrar sem depender de uma API externa.

---

## Limitações Conhecidas

- **Alterar senha:** o formulário existe e valida os campos, mas ainda não grava a senha nova.
- **Página de perfil:** o username e o e-mail aparecem em branco, embora a edição funcione.
- **Configuração de desenvolvimento:** o `DEBUG` está ligado e a `SECRET_KEY` está no repositório. Troque os dois antes de publicar o projeto.

---

## Autores

- [Lucas Emanoel da Silva Freitas](https://www.linkedin.com/in/lucas-emanoel-38a440238/)
- [Júlia Galvão](https://www.linkedin.com/in/júlia-galvão-644ab9270/)

---

[Read in English](README.md)
