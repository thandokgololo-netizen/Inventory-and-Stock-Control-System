# Inventory and Stock Control System

A Django web system that helps a small business keep track of stock orders, stock levels, purchases, and stock movements.

**Learner:** Mohau Thando Kgololo  
**Supervisor:** Mr Jeffrey

## Problem

Small businesses often track stock on paper, which leads to stock running out without warning and no record of what came in or went out. This system records every stock movement, warns when stock is low, and produces reports.

## Features

- Login and user accounts
- Add, edit, and delete products
- Categories and suppliers
- Purchases from suppliers
- Stock in and stock out, with protection against negative stock
- Stock movement history
- Low-stock alerts based on reorder level
- Dashboard with totals and recent movements
- Stock reports page
- PDF report export

## User Roles

| Role | What they can do |
| --- | --- |
| Admin | Can do everything, including managing users |
| Staff | Can add stock, sell stock, and view products and reports |

## Tech Stack

| Part | Technology |
| --- | --- |
| Language | Python 3.12 |
| Framework | Django 5 |
| Frontend | Django templates and HTML |
| Database | SQLite |
| PDF export | ReportLab |
| Testing | Django test framework |

## Setup

### Requirements

- Python 3.12
- Git

### Installation

```powershell
git clone https://github.com/KgololoThando/Inventory-and-Stock-System.git
cd Inventory-and-Stock-System
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt


python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser and log in with the superuser account.

Sample data used during development: category **Snacks**, product **Simba**, supplier **Soweto Wholesale**.

## Running the Tests

```powershell
python manage.py test inventory
```

Result: 8 tests, OK. See TEST_PLAN.md for the full test plan.

## User Guide

1. **Dashboard:** shows total products, total stock, low-stock items, and recent movements.
2. **Products:** add, edit, or delete products. Set a reorder level for low-stock warnings.
3. **Categories / Suppliers:** maintain the lists used when adding products and purchases.
4. **Purchases:** record stock bought from a supplier. Stock only increases when the purchase is received.
5. **Stock Movements:** record stock in (deliveries) and stock out (sales). Stock cannot go below zero.
6. **Reports:** view stock totals, low-stock list, and movement summary. Click **Download PDF Report** to export.

## Backup

The database is the `db.sqlite3` file in the project folder. To back up, stop the server and copy `db.sqlite3` to a safe location with the date in the filename, for example `db-backup-2027-01-01.sqlite3`. To restore, replace `db.sqlite3` with the backup copy.

## Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Products
![Products](screenshots/products.png)

### Categories
![Categories](screenshots/categories.png)

### Suppliers
![Suppliers](screenshots/suppliers.png)

### Purchases
![Purchases](screenshots/purchases.png)

### Stock Movements
![Stock Movements](screenshots/stock.png)

### Reports
![Reports](screenshots/reports.png)

### PDF Report
![PDF Report](screenshots/pdf-report.png)