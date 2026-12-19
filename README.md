# MA Industries — SQL Injection Demo Lab

A local Flask + MySQL/MariaDB web application demonstrating **SQL Injection** vs. **Parameterized Queries** using a unified login portal (`auth_secure.py` and `auth_vulnerable.py`).

> **Local educational lab only (`127.0.0.1`).** Uses dummy accounts and simulated finance/document portals.

## Prerequisites (Windows)
1. **Python 3** (check "Add Python to PATH" during install)
2. **MariaDB** or **MySQL** (standalone Server, or XAMPP with MySQL started)
3. **Git**

## Setup & Run (PowerShell)
```powershell
git clone https://github.com/ahtishamasghar/sql-injection.git
cd sql-injection
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install flask mysql-connector-python
```

## Database Setup (PowerShell or CMD)
```powershell
mysql -u root -p < schema.sql
```
If `mysql` is not recognized, run the contents of `schema.sql` in MySQL/MariaDB Shell, phpMyAdmin, or XAMPP Shell.

Create the least-privilege user inside MySQL/MariaDB Shell:
```sql
CREATE USER IF NOT EXISTS 'sqli_user'@'localhost' IDENTIFIED BY 'LabPassword123!';
GRANT SELECT ON sqli_lab.* TO 'sqli_user'@'localhost';
FLUSH PRIVILEGES;
```

## Start the App (PowerShell)
```powershell
python app.py
```
Open `http://127.0.0.1:5000/` in your browser.

## Setup & Run (Command Prompt / CMD)
```cmd
git clone https://github.com/ahtishamasghar/sql-injection.git
cd sql-injection
python -m venv .venv
.venv\Scripts\activate.bat
pip install flask mysql-connector-python
python app.py
```

## Demo Accounts
| Email | Password | Role |
|---|---|---|
| `mehak@maindustries.com` | `Mehak@123` | `admin` |
| `aiman@maindustries.com` | `Aiman@123` | `worker` |
| `kiran@maindustries.com` | `Kiran@123` | `worker` |
| `finance@maindustries.com` | `Finance@123` | `finance` |
| `docs@maindustries.com` | `Docs@123` | `confidential` |

## SQL Injection Payloads (leave password blank)
- `mehak@maindustries.com' #`
- `finance@maindustries.com' #`
- `docs@maindustries.com' #`
- `' OR '1'='1' #`
