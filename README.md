# AI Business Analyst Assistant

Ask questions about sales data in plain English and get answers, charts and AI-written insights.

**Live demo:** https://kanishka-ai-analyst.streamlit.app

## Features
- Plain-English questions converted to pandas code using the Gemini API
- Safe code execution (blocked imports, restricted builtins)
- Interactive dashboard with year and region filters, KPI cards and 5 charts
- One-click AI-generated business insights
- 25+ ready-made suggested questions

## Tech stack
Python, Streamlit, Pandas, Plotly, Google Gemini API

## Dataset
Superstore sales data: 9,800 orders, 2015 to 2018

## Run locally
1. Clone the repo
2. `pip install -r requirements.txt`
3. Set your key: `GEMINI_API_KEY=your-key`
4. `streamlit run app.py`
