# [Inventory-and-Stock-Control-System]

[One or two sentences: This system helps businesses to keep track of their stock orders.]

**Learner:** [MOHAU THANDO KGOLOLO] · **Student number:** [0502280223087] · **Supervisor:** [MR JEFFERY]

## Problem

[Two or three sentences describing the problem the system solves.]
 It helps the business to be able to receive stock 
 It helps to manage low-stock alerts
 It also helps with dashboards and keep reports

## Features

- Add, edit, and delete products  
- Sell stock
- Login and user roles

## User Roles

| Role | What they can do |
| --- | --- |
| Admin | Can do everything|
|Staff | Can add stock, sell stock , and view products |

## Tech Stack

| Part | Technology |
| --- | --- |
| Language | Python 3.12 |
| Framework | Django 5 |
| Database | SQLite |
| Frontend | [Django templates and Bootstrap / React] |
| Testing | Django test framework |

## Setup

### Requirements

- Python 3.12
- Git
- [MySQL / PostgreSQL, if used]
- [Node.js, if the project has a React frontend]

### Installation

```bash
git clone https://github.com/KgololoThando/Inventory-and-Stock-System.git
cd Inventory-and-Stock-Control-System
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
pip install -r requirements.txt
```

### Environment variables

Copy the example file and fill in your own values:

```bash
cp .env.example .env
```

| Variable | Purpose |
| --- | --- |
| `DJANGO_SECRET_KEY` | Django secret key |
| `DJANGO_DEBUG` | `True` for development, `False` for production |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated host names |
| `DB_ENGINE`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` | Database connection |

### Database and demo data

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py loaddata demo_data.json  # if provided
```

### Run the application

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Running the Tests

```bash
python manage.py test
```

## Demo Accounts

Demo accounts are created by the demo data. Ask your supervisor for the login details; do not publish passwords in this file.

## Project Documents

| Document | Location |
| --- | --- |
| Proposal | `docs/` |
| Requirements (SRS) | `docs/` |
| Work Breakdown Structure | `docs/` |
| Design (ERD, URL map, wireframes) | `docs/` |
| Test plan | `docs/` |

## Screenshots

Screenshots will be added here.
