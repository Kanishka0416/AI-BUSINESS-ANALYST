# 📊 AI Business Analyst Assistant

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

## 🎯 Objectives

- Let non-technical users ask questions about sales data in plain English
- Convert each question into pandas code using the Gemini API
- Show answers as tables, numbers or interactive Plotly charts
- Provide a filterable dashboard with KPI cards and charts
- Generate business insights with AI in one click

---

## 🛠️ Tools Used

- Python and Pandas
- Streamlit
- Plotly
- Google Gemini API
- Git and GitHub
- Streamlit Community Cloud (deployment)

---

## 📁 Dataset

The dataset used in this project is available on Kaggle.

**Dataset Link:** [https://www.kaggle.com/datasets/rohitsahoo/sales-forecasting](https://www.kaggle.com/datasets/rohitsahoo/sales-forecasting)

- 9,800 orders from 2015 to 2018
- No Profit or Quantity columns, so all analysis is based on Sales

---

## 🗂️ Dataset Schema

| Column | Description |
|---|---|
| Row ID, Order ID | Row and order identifiers |
| Order Date, Ship Date | Dates (day/month/year format) |
| Ship Mode | Shipping method |
| Customer ID, Customer Name, Segment | Customer details |
| Country, City, State, Postal Code, Region | Location |
| Product ID, Category, Sub-Category, Product Name | Product details |
| Sales | Sales amount |

---

## ⚙️ How It Works

1. The user asks a question in plain English.
2. The app sends column names, data types and a few sample rows to Gemini.
3. Gemini returns pandas code.
4. The code is checked against a blocklist and run with restricted builtins.
5. The answer is shown as a table, number or chart, and the generated code stays visible for transparency.

---

## ✨ Features

- 25+ one-click suggested questions
- Year and region filters
- 4 KPI cards and 5 dashboard charts
- AI-generated business insights
- Auto-retry when the free Gemini API is busy

---

## 🚀 Run Locally

1. Clone the repo
2. `pip install -r requirements.txt`
3. Set your key: `GEMINI_API_KEY=your-key`
4. `streamlit run app.py`
