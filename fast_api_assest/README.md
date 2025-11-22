# Asset Management API (FastAPI)

**Overview**
- **Project**: Asset Management API built with `FastAPI`.
- **Location**: The application package is in `app/` and the FastAPI entrypoint is `app/main.py`.

**Prerequisites**
- **Python**: Python 3.10+ installed and on `PATH`.
- **MySQL**: A MySQL server available and accessible (local or remote).
- **Recommended**: Create a virtual environment before installing dependencies.

**Install Dependencies**
- **Create venv**: Run these commands in PowerShell from the project root (`fast_api_assest`):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r .\app\requirements.txt
```

- **Note**: If PowerShell blocks script execution when activating the venv, you may need to run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` as an Administrator (or follow your org's policy).

**Database Setup**
- The application currently uses the configuration in `app/db/database.py`.
- By default that file contains an example config using host `localhost`, user `root`, password `password`, and database `asset_db`.
- It's strongly recommended to update these values to match your environment or replace the file to read environment variables.

- **Sample SQL to create the database and table** (run in your MySQL client):

```sql
CREATE DATABASE IF NOT EXISTS asset_db;
USE asset_db;

CREATE TABLE IF NOT EXISTS assets (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(255) NOT NULL,
  category VARCHAR(255) NOT NULL,
  purchase_date DATE,
  serial_number VARCHAR(255)
);
```

- **Tip**: After creating the database, confirm the credentials in `app/db/database.py` or modify the dict there to match your DB user/password/host.

**Create reports folder**
- The API places generated PDFs at `generated_reports/assets_report.pdf` by default. Create that folder from the project root:

```powershell
mkdir .\generated_reports
```

**Run the API (development)**
- With the venv activated, run the server from the project root (`fast_api_assest`) using `uvicorn`:

```powershell
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

- Open interactive API docs in your browser: `http://127.0.0.1:8000/docs`

**Example API Usage**
- Add an asset (POST) — using `curl.exe` to avoid PowerShell alias issues:

```powershell
curl.exe -H "Content-Type: application/json" -d "{
  \"name\": \"Laptop\",
  \"category\": \"Electronics\",
  \"purchase_date\": \"2024-01-15\",
  \"serial_number\": \"SN12345\"
}" http://127.0.0.1:8000/assets/
```

- List assets (GET):

```powershell
curl.exe http://127.0.0.1:8000/assets/
```

- Generate PDF report (starts background task):

```powershell
curl.exe http://127.0.0.1:8000/assets/report/pdf
```

The generated PDF will be written to `generated_reports/assets_report.pdf` (make sure folder exists and the process has write permissions).

**Notes & Recommendations**
- The project currently contains DB credentials in source (`app/db/database.py`). For production, move credentials to environment variables and change the code to load them securely.
- If you want to change host/port or run under a process manager, update the `uvicorn` command or create a system/service configuration.
- For production use, run with a production ASGI server configuration (e.g., behind Nginx, use `gunicorn` with `uvicorn.workers.UvicornWorker`, etc.) and secure the database credentials.

**Troubleshooting**
- If `uvicorn` is not found, ensure the venv is activated and `uvicorn` is installed (`pip install uvicorn`).
- If DB connections fail, check MySQL is running and the values in `app/db/database.py` match your server.
- If PDF generation fails, ensure `reportlab` is installed (it's listed in `app/requirements.txt`) and the `generated_reports` folder exists.

---

If you'd like, I can:
- Update `app/db/database.py` to read credentials from environment variables, and add an `.env.example` file.
- Add a small script to create the DB/table automatically.

Tell me which of those you want next.