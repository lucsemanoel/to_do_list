# To-Do List

Task management web application built with Django, with session-based login, full task CRUD, filters and a user profile page.

The project follows a two-app architecture: `auth_api` handles all authentication and user logic through a service layer, while `tasks` manages the task domain independently. Authentication sits behind an `APIService` class that mimics the responses of an external API (`DummyResponse`) but resolves everything in the local database, so the project runs on its own.

> The interface is in Brazilian Portuguese.

---

## Features

| Feature              | Description                                                                                  |
| -------------------- | -------------------------------------------------------------------------------------------- |
| Registration & Login | User creation and session-based authentication via email and password                        |
| Task CRUD            | Create, edit, view, and delete tasks with title, description, due date, status, and priority |
| Filtering            | Filter tasks by status (pending, in progress, completed) and priority (low, medium, high)    |
| User Profile         | View task statistics, edit username/email, and delete the account                            |
| Session Management   | Authenticated session persists for 24 hours via Django session engine                        |
| Responsive UI        | Bootstrap 5 layout adapted for desktop, tablet, and mobile                                   |

---

## Screenshots

| Login | Registration |
| --- | --- |
| ![Login](docs/screenshots/login.png) | ![Registration](docs/screenshots/registro.png) |

| Empty list | List with tasks |
| --- | --- |
| ![Empty list](docs/screenshots/tela_inicial.png) | ![List with tasks](docs/screenshots/tela_inicial_com_tarefa.png) |

| Create task | User profile |
| --- | --- |
| ![Create task](docs/screenshots/cadastrar_tarefa.png) | ![User profile](docs/screenshots/perfil.png) |

---

## Routes

| Route                       | What it does                                   |
| --------------------------- | ---------------------------------------------- |
| `/` and `/login/`           | Login                                          |
| `/register/`                | Registration                                   |
| `/logout/`                  | Ends the session                               |
| `/tasks/`                   | Task list, with `status` and `priority` filters |
| `/tasks/new/`               | Creates a task                                 |
| `/tasks/<id>/edit/`         | Edits a task                                   |
| `/tasks/<id>/delete/`       | Deletes a task                                 |
| `/profile/`                 | Profile and statistics                         |
| `/profile/update/`          | Updates username and email                     |
| `/profile/delete/`          | Deletes the account and its tasks              |
| `/admin/`                   | Django admin                                   |

Each user only sees and changes their own tasks.

---

## Project Structure

```
├── auth_api/                  # Authentication and user management app
│   ├── services.py            # APIService — abstracts auth logic with local fallback
│   ├── views.py               # Login, register, profile and account deletion
│   └── tests.py               # Registration and login test
├── tasks/                     # Task domain app
│   ├── models.py              # Task model (title, description, due_date, status, priority)
│   ├── forms.py               # TaskForm with Bootstrap-compatible widgets
│   ├── views.py               # TaskListView, TaskCreateView, TaskUpdateView, TaskDeleteView
│   └── urls.py                # Task routes
├── templates/
│   ├── auth/                  # login.html, register.html, profile.html
│   └── tasks/                 # task_list.html, task_form.html
├── docs/
│   └── screenshots/           # Project screenshots
├── todolist_project/
│   ├── settings.py
│   └── urls.py
├── manage.py
└── requirements.txt
```

---

## Technologies

**Backend**

- Python 3.12
- Django 5.2
- django-crispy-forms + crispy-bootstrap5

**Frontend**

- Bootstrap 5.3
- Bootstrap Icons
- JavaScript (vanilla)

**Database**

- SQLite (local development)

**Server**

- Gunicorn

---

## How to Run

**1. Clone the repository**

```bash
git clone https://github.com/lucsemanoel/to_do_list.git
cd to_do_list
```

**2. Create and activate the virtual environment**

```bash
python -m venv venv
# Windows
.\venv\Scripts\Activate.ps1
# Linux/Mac
source venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Apply migrations**

```bash
python manage.py migrate
```

**5. Create a superuser (optional, for `/admin/`)**

```bash
python manage.py createsuperuser
```

**6. Start the server**

```bash
python manage.py runserver
```

Access at `http://127.0.0.1:8000/`

---

## Tests

```bash
python manage.py test
```

One test covers the main path: creating an account and logging in without an external API.

---

## Known Limitations

- **Change password:** the form exists and validates the fields, but it does not save the new password yet.
- **Profile page:** the username and email show up blank, although editing them works.
- **Development settings:** `DEBUG` is on and the `SECRET_KEY` is in the repository. Replace both before publishing the project.

---

## Authors

- [Lucas Emanoel da Silva Freitas](https://www.linkedin.com/in/lucas-emanoel-38a440238/)
- [Júlia Galvão](https://www.linkedin.com/in/júlia-galvão-644ab9270/)

---

[Leia em Português](README.pt-br.md)
