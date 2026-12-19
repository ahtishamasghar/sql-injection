# MA Industries — SQL Injection Demo Lab

A local Flask + MySQL/MariaDB web application that demonstrates **SQL Injection** versus **Parameterized Queries** through a unified login portal (`auth_secure.py` and `auth_vulnerable.py`).

- **Single Login Portal:** Classifies legitimate logins (secure parameterized query), SQL injection bypasses (vulnerable string interpolation), and invalid credentials with clean popup alerts.
- **Role-Based Portals:** Includes dummy accounts for Admin, Worker, Finance (live balance tracking and transfer history), and Confidential Documents.
- **SQL Query Inspector:** Displays the executed SQL query in a pinned top bar (`SQL>`) inside the logged-in portal.

> **Local educational lab only (`127.0.0.1`).**

## Prerequisites (Windows)
Install any missing tools from **Command Prompt (CMD)** using `winget`, then **close and reopen** CMD:
```cmd
winget install -e --id Python.Python.3.13
winget install -e --id Git.Git
winget install -e --id MariaDB.Server
```
*(During MariaDB setup, remember the `root` password you choose. You can also use XAMPP instead of standalone MariaDB if you prefer a GUI.)*

## Run on Windows (Command Prompt / CMD)
```cmd
cd %USERPROFILE%\Desktop
git clone https://github.com/ahtishamasghar/sql-injection.git
cd sql-injection
python -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
mysql -u root -p < schema.sql
python app.py
```
*(If `mysql` is not recognized in CMD, import `schema.sql` using phpMyAdmin, MySQL Shell, or XAMPP Shell.)*

## Run on Linux (Debian / Ubuntu / Kali)
```bash
sudo apt update
sudo apt install -y git python3 python3-venv mariadb-server
sudo systemctl start mariadb
cd ~/Desktop
git clone https://github.com/ahtishamasghar/sql-injection.git
cd sql-injection
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
sudo mariadb < schema.sql
python app.py
```

Open `http://127.0.0.1:5000/` in your browser.
