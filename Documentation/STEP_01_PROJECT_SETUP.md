# Step 1: Complete Project Setup

Welcome to the IPL Intelligence Hub build.

In this step, your goal is not to build the full analytics system yet. Your goal is to prepare the professional workspace that every later module will use.

## 1. What You Are Building

You are building a cricket analytics platform.

Think of it like a small analytics company product:

- Python will clean data, call APIs, automate refreshes, and train models.
- MySQL will store clean business-ready data.
- Power BI or Tableau will show dashboards.
- GitHub will present the project professionally to recruiters.
- Documentation will explain the business value and technical design.

## 2. Software To Install

Install these tools first:

- Python 3.11 or newer
- VS Code
- Git for Windows
- MySQL Community Server
- MySQL Workbench
- Power BI Desktop, or Tableau Public
- Postman
- Google Chrome

Current setup check:

- Python command is not available yet.
- Git command is not available yet.
- Historical IPL data is already present.

So your immediate priority is installing Python and Git.

Beginner meaning:

- Python runs our code.
- VS Code is where we write code.
- Git tracks project history.
- GitHub stores the project online.
- MySQL stores structured tables.
- Power BI/Tableau creates dashboards.
- Postman tests APIs before we write Python code.

## 3. Project Folder

Your project is here:

```text
C:\Users\A9128\OneDrive\Documents\New project\IPL_Intelligence_Hub
```

Important beginner rule:

Keep all project files inside this folder. Do not scatter files across Desktop, Downloads, and Documents.

## 4. Folder Purpose

- `Data_Raw`: Original downloaded data. Do not edit manually.
- `Data_Cleaned`: Data cleaned by Python.
- `Data_API`: Files received from live cricket APIs.
- `Data_Warehouse`: Final BI-ready tables.
- `Python_Notebooks`: Learning notebooks and experiments.
- `Python_Scripts`: Reusable production scripts.
- `SQL_Database`: MySQL table design and SQL analysis.
- `API`: API tests and ingestion code.
- `ETL`: Automated data pipelines.
- `ML_Models`: Machine learning training code.
- `Saved_Models`: Saved trained models.
- `PowerBI_Dashboard`: Power BI files and documentation.
- `Tableau_Dashboard`: Tableau files if used.
- `Reports`: Business reports and interview material.
- `Documentation`: Technical and setup documentation.
- `Images`: Charts and architecture visuals.
- `Dashboard_Screenshots`: Final dashboard images.
- `Logs`: Automation logs.
- `Tests`: Data and code quality checks.

## 5. Create Python Environment

Open PowerShell inside the project folder.

Run:

```powershell
python --version
```

If you see this message:

```text
Python was not found
```

Install Python from:

```text
https://www.python.org/downloads/
```

During installation, tick:

```text
Add python.exe to PATH
```

This checkbox is important. It lets PowerShell understand the `python` command.

If Python is installed, create a virtual environment:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install libraries:

```powershell
pip install -r requirements.txt
```

Beginner meaning:

A virtual environment is a private Python toolbox for this project. It prevents this project from fighting with other Python projects on your computer.

## 6. Run First Setup Check

After installing libraries, run:

```powershell
python main.py
```

Expected output:

```text
IPL Intelligence Hub
Raw data folder: ...
Cleaned data folder: ...
Step 1 setup check completed.
```

## 7. Git And GitHub Setup

Your terminal currently does not recognize `git`, so install Git for Windows first.

After installing Git, close PowerShell and open it again.

Check:

```powershell
git --version
```

Initialize tracking if needed:

```powershell
git init
git add .
git commit -m "Initial IPL Intelligence Hub setup"
```

Then create a GitHub repository named:

```text
IPL_Intelligence_Hub
```

Connect it:

```powershell
git remote add origin https://github.com/YOUR_USERNAME/IPL_Intelligence_Hub.git
git branch -M main
git push -u origin main
```

## 8. First Historical Dataset

You already have Cricsheet IPL data in:

```text
Data_Raw/ipl_json.zip
Data_Raw/ipl_json/
```

This is excellent. Cricsheet is a strong historical data source because it provides structured ball-by-ball cricket data in JSON, CSV, YAML, and XML formats.

Your first beginner task:

1. Open `Data_Raw`.
2. Confirm that `ipl_json.zip` exists.
3. Open `Data_Cleaned`.
4. Confirm that `matches.csv` and `deliveries.csv` exist.
5. Do not edit these files manually.

## 9. API Setup

Read:

```text
Documentation/API_SETUP_GUIDE.md
```

Your goal is only to register and test one simple API request in Postman. We will write Python API code in the next module.

## 10. Completion Checklist

Before saying `Next Step`, complete this checklist:

- Python installed.
- VS Code installed.
- Git installed and `git --version` works.
- MySQL Workbench installed.
- Postman installed.
- Project opened in VS Code.
- Virtual environment created.
- `pip install -r requirements.txt` completed.
- `python main.py` runs successfully.
- Cricket API account created.
- API key stored privately in `.env`.
- Historical IPL data confirmed in `Data_Raw`.

When all items are done, say:

```text
Next Step
```
