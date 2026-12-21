# AI Business Analyst Assistant

Ask questions about sales data in plain English and get answers, charts and AI-written insights.

**Live demo:** https://kanishka-ai-analyst.streamlit.app

## Screenshots

### Dashboard
(<img width="1896" height="867" alt="dashboard png" src="https://github.com/user-attachments/assets/bcc50d25-7568-4048-bc50-13cc9628b0ae" />
)

### Ask AI: questions related to your problem 
(<img width="1902" height="890" alt="askai" src="https://github.com/user-attachments/assets/b63b137f-2703-4102-bf28-56b0f2e1c56d" />
)

### AI-generated question to answer with generated code
(<img width="1317" height="650" alt="image" src="https://github.com/user-attachments/assets/28272eff-8e6c-4d0c-bcb7-ef8be45a4af9" />
)

## Features
- Plain-English questions converted to pandas code using the Gemini API
- The generated code is shown in the app for transparency
- Safe code execution (blocked imports, restricted builtins)
- Interactive dashboard with year and region filters, KPI cards and 5 charts
- One-click AI-generated business insights
- 25+ ready-made suggested questions

## How it works
1. The user asks a question in plain English.
2. The app sends the column names, data types and a few sample rows to Gemini.
3. Gemini returns pandas code.
4. The code is checked against a blocklist and run with restricted builtins.
5. The answer is shown as a table, number or Plotly chart.

## Tech stack
Python, Streamlit, Pandas, Plotly, Google Gemini API

## Dataset
Superstore sales data: 9,800 orders, 2015 to 2018

## Run locally
1. Clone the repo
2. `pip install -r requirements.txt`
3. Set your key: `GEMINI_API_KEY=your-key`
4. `streamlit run app.py`
