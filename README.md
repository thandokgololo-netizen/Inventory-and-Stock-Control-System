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