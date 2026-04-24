# Expense Tracker AI

A Streamlit application for tracking expenses, viewing analytics, generating AI-based spending insights, and checking stock market data.

## Features

- Add and store expenses in a local SQLite database
- View all saved expenses in a table
- Analyze spending by category
- Generate AI insights using the Groq API
- Fetch recent stock market data with Yahoo Finance

## Project Structure

```text
expense-tracker-ai/
|-- app.py
|-- ai_insights.py
|-- analytics.py
|-- db.py
|-- expense.py
|-- finance_api.py
|-- utils.py
|-- requirements.txt
|-- .gitignore
`-- .streamlit/
    `-- secrets.toml.example
```

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create your Streamlit secrets file:

```bash
mkdir -p .streamlit
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```

4. Add your Groq API key to `.streamlit/secrets.toml`.

## Run

```bash
streamlit run app.py
```

## GitHub Repository Setup

Initialize git and make your first commit:

```bash
git init
git add .
git commit -m "Initial Streamlit expense tracker"
```

Then create a GitHub repository and push:

```bash
git remote add origin https://github.com/<your-username>/expense-tracker-ai.git
git branch -M main
git push -u origin main
```

## Notes

- The SQLite database file `data.db` is created automatically when the app runs.
- Keep `.streamlit/secrets.toml` out of git.
