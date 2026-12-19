# MA Industries — SQL Injection Demo Lab

A local Flask + MySQL/MariaDB web application that demonstrates **SQL Injection** versus **Parameterized Queries** through a unified login portal (`auth_secure.py` and `auth_vulnerable.py`).

- **Single Login Portal:** Classifies legitimate logins (secure parameterized query), SQL injection bypasses (vulnerable string interpolation), and invalid credentials with clean popup alerts.
- **Role-Based Portals:** Includes dummy accounts for Admin, Worker, Finance (live balance tracking and transfer history), and Confidential Documents.
- **SQL Query Inspector:** Displays the executed SQL query in a pinned top bar (`SQL>`) inside the logged-in portal.

> **Local educational lab only (`127.0.0.1`).**

## Prerequisites (Windows)
1. **Python 3** — if not installed, run this in PowerShell or CMD, then **close and reopen** the terminal:
```powershell
winget install -e --id Python.Python.3.13
```
   *(Or download from `python.org/downloads` and check **"Add Python to PATH"** during installation.)*
2. **MariaDB** or **MySQL** (standalone server or XAMPP with MySQL started)
3. **Git**

## Run with PowerShell
```powershell
git clone https://github.com/ahtishamasghar/sql-injection.git
cd sql-injection
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
mysql -u root -p < schema.sql
python app.py
```

## Run with Command Prompt (CMD)
```cmd
git clone https://github.com/ahtishamasghar/sql-injection.git
cd sql-injection
python -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
mysql -u root -p < schema.sql
python app.py
```

Open `http://127.0.0.1:5000/` in your browser.

*(If `mysql` is not recognized in your terminal, import `schema.sql` using phpMyAdmin, MySQL Shell, or XAMPP Shell.)*
