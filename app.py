import os
import re
import streamlit as st
import pandas as pd
import plotly.express as px
from google import genai

MODEL = "gemini-3.5-flash-lite"  # change if Google renames it

st.set_page_config(page_title="AI Business Analyst", page_icon="📊", layout="wide")

# ---------- Styling ----------
st.markdown("""
<style>
.hero {padding: 1.6rem 2rem; border-radius: 18px; margin-bottom: 1.2rem;
       background: linear-gradient(135deg, #6366f1, #8b5cf6, #ec4899); color: white;}
.hero h1 {margin: 0; font-size: 2.2rem; color: white;}
.hero p {margin: .3rem 0 0; opacity: .9; font-size: 1.05rem;}
div[data-testid="stMetric"] {background: rgba(130,130,160,.12);
       border: 1px solid rgba(130,130,160,.25); padding: 1rem 1.2rem; border-radius: 14px;}
.block-container {padding-top: 2rem;}
</style>
<div class="hero">
  <h1>📊 AI Business Analyst Assistant</h1>
  <p>Ask questions about your sales data in plain English and get answers, charts and insights.</p>
</div>
""", unsafe_allow_html=True)

# ---------- Sidebar ----------
st.sidebar.header("⚙️ Settings")
api_key = os.getenv("GEMINI_API_KEY") or st.sidebar.text_input("Gemini API key", type="password")
file = st.sidebar.file_uploader("Upload a CSV (optional)", type="csv")

if file is not None:
    df = pd.read_csv(file)
elif os.path.exists("train.csv"):
    df = pd.read_csv("train.csv")
else:
    st.info("👈 Upload your CSV in the sidebar to begin.")
    st.stop()

df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)
df["Ship Date"] = pd.to_datetime(df["Ship Date"], dayfirst=True)

st.sidebar.divider()
st.sidebar.subheader("🔎 Filters")
years = sorted(df["Order Date"].dt.year.unique())
regions = sorted(df["Region"].unique())
sel_years = st.sidebar.multiselect("Year", years, default=years)
sel_regions = st.sidebar.multiselect("Region", regions, default=regions)
df = df[df["Order Date"].dt.year.isin(sel_years) & df["Region"].isin(sel_regions)]

if df.empty:
    st.warning("No data for these filters. Change them in the sidebar.")
    st.stop()


import time

def ask_gemini(prompt, retries=3):
    client = genai.Client(api_key=api_key)
    for attempt in range(retries):
        try:
            return client.models.generate_content(model=MODEL, contents=prompt).text
        except Exception as e:
            busy = "503" in str(e) or "429" in str(e) or "UNAVAILABLE" in str(e)
            if busy and attempt < retries - 1:
                time.sleep(3 * (attempt + 1))  # wait 3s, then 6s
                continue
            raise


# ---------- KPI cards ----------
k1, k2, k3, k4 = st.columns(4)
k1.metric("💰 Total Sales", f"${df['Sales'].sum():,.0f}")
k2.metric("🧾 Orders", f"{df['Order ID'].nunique():,}")
k3.metric("👥 Customers", f"{df['Customer ID'].nunique():,}")
k4.metric("📦 Avg Order Value", f"${df.groupby('Order ID')['Sales'].sum().mean():,.0f}")

tab1, tab2, tab3 = st.tabs(["📈 Dashboard", "🤖 Ask AI", "🗂 Data"])

# ---------- Tab 1: Dashboard ----------
with tab1:
    monthly = (df.groupby(df["Order Date"].dt.to_period("M").dt.to_timestamp())["Sales"]
                 .sum().reset_index())
    monthly.columns = ["Month", "Sales"]
    st.plotly_chart(px.area(monthly, x="Month", y="Sales", title="Monthly Sales Trend"),
                    use_container_width=True)

    c1, c2 = st.columns(2)
    cat = df.groupby("Category")["Sales"].sum().reset_index()
    c1.plotly_chart(px.bar(cat, x="Category", y="Sales", color="Category",
                           title="Sales by Category"), use_container_width=True)
    seg = df.groupby("Segment")["Sales"].sum().reset_index()
    c2.plotly_chart(px.pie(seg, names="Segment", values="Sales", hole=0.5,
                           title="Sales by Segment"), use_container_width=True)

    c3, c4 = st.columns(2)
    states = df.groupby("State")["Sales"].sum().nlargest(10).sort_values().reset_index()
    c3.plotly_chart(px.bar(states, x="Sales", y="State", orientation="h",
                           title="Top 10 States"), use_container_width=True)
    reg = df.groupby("Region")["Sales"].sum().reset_index()
    c4.plotly_chart(px.bar(reg, x="Region", y="Sales", color="Region",
                           title="Sales by Region"), use_container_width=True)

    st.subheader("💡 AI Insights")
    if st.button("Generate insights", type="primary"):
        if not api_key:
            st.error("Add your API key in the sidebar.")
        else:
            summary = f"""Total sales: {df['Sales'].sum():,.0f}
Sales by year: {df.groupby(df['Order Date'].dt.year)['Sales'].sum().round(0).to_dict()}
Sales by region: {df.groupby('Region')['Sales'].sum().round(0).to_dict()}
Sales by category: {df.groupby('Category')['Sales'].sum().round(0).to_dict()}
Top 5 sub-categories: {df.groupby('Sub-Category')['Sales'].sum().nlargest(5).round(0).to_dict()}
Top 5 states: {df.groupby('State')['Sales'].sum().nlargest(5).round(0).to_dict()}"""
            with st.spinner("Analyzing..."):
                try:
                    text = ask_gemini(
                        "You are a business analyst. Based on this sales summary, write 4 short, "
                        "specific bullet-point insights and 1 recommendation for a manager.\n\n" + summary
                    )
                    st.success(text)
                except Exception as e:
                    st.error(f"API error: {e}")

# ---------- Tab 2: Ask AI ----------
with tab2:
    st.subheader("Ask a question about your data")
    st.caption("Click a suggestion to run it instantly, or type your own question.")

    suggestions = {
        "🛍 Products": [
            "Which 10 products had the highest sales?",
            "What are the top 3 products in each category?",
            "Which sub-category has the lowest sales?",
            "How many unique products are in each category?",
        ],
        "👥 Customers": [
            "Which customers placed the most orders, and how much did they spend in total?",
            "Who are the top 5 customers in the Corporate segment?",
            "How many customers are in each segment?",
            "Which customers spent more than $10,000 in total?",
        ],
        "📅 Time trends": [
            "Show monthly sales as a line chart",
            "Show quarterly sales as a bar chart",
            "Which month had the highest sales in each year?",
            "Show year-over-year sales growth for each category",
            "Which day of the week has the most orders?",
        ],
        "📍 Location": [
            "Show the top 10 cities by sales as a bar chart",
            "Which city has the highest sales in the West region?",
            "Which state has the lowest sales?",
            "Compare sales across regions for each category as a grouped bar chart",
        ],
        "🚚 Shipping": [
            "What is the average number of days between order date and ship date for each ship mode?",
            "Show the share of orders by ship mode as a pie chart",
        ],
        "🔥 Advanced": [
            "Which sub-categories grew the most from 2016 to 2017?",
            "What percentage of total sales comes from the top 10 customers?",
            "Which region and category combination has the highest sales?",
        ],
    }

    def run_suggestion(q):
        st.session_state.q = q
        st.session_state.auto = True

    for n, (topic, qs) in enumerate(suggestions.items()):
        with st.expander(f"{topic} ({len(qs)})", expanded=(n == 0)):
            for i, ex in enumerate(qs):
                st.button(ex, key=f"ex{n}_{i}", on_click=run_suggestion,
                          args=(ex,), use_container_width=True)

    question = st.text_input("Your question", key="q",
                             placeholder="e.g. Which city has the highest sales in the West region?")
    ask_clicked = st.button("✨ Ask", type="primary")
    auto = st.session_state.pop("auto", False)

    if (ask_clicked or auto) and question:
        if not api_key:
            st.error("Add your API key in the sidebar.")
            st.stop()

        prompt = f"""You are a data analyst. A pandas DataFrame named df is already loaded.
Columns and types:
{df.dtypes.to_string()}

Sample rows:
{df.head(3).to_string()}

Notes: Order Date and Ship Date are datetime columns. There is no Profit column.

Write Python code that answers this question: {question}

Rules:
- Use only pandas (pd) and plotly.express (px). Do not import anything.
- Store the final answer in a variable called result (a DataFrame, Series, or number).
- If a chart would help, store a plotly figure in a variable called fig.
- Reply with ONLY the code, no explanation."""

        st.markdown(f"**Question:** {question}")

        with st.spinner("Thinking..."):
            try:
                code = re.sub(r"```(?:python)?", "", ask_gemini(prompt)).strip()
            except Exception as e:
                st.error(f"API error: {e}")
                st.stop()

        banned = ["import", "open(", "os.", "sys.", "subprocess", "eval(", "exec(", "__"]
        if any(b in code for b in banned):
            st.error("The generated code looked unsafe, so it was not run.")
            st.stop()

        safe_builtins = {
            "len": len, "sum": sum, "min": min, "max": max, "round": round,
            "sorted": sorted, "abs": abs, "range": range, "list": list,
            "int": int, "float": float, "str": str, "dict": dict,
            "tuple": tuple, "bool": bool, "enumerate": enumerate, "zip": zip,
        }
        env = {"__builtins__": safe_builtins, "df": df.copy(), "pd": pd, "px": px}

        try:
            exec(code, env)
            result, fig = env.get("result"), env.get("fig")
            st.markdown("### ✅ Answer")
            if isinstance(result, (pd.DataFrame, pd.Series)):
                st.dataframe(result, use_container_width=True)
            elif result is not None:
                st.success(str(result))
            if fig is not None:
                st.plotly_chart(fig, use_container_width=True)
        except Exception as e:
            st.error(f"Could not run the code: {e}")

        with st.expander("🔍 See the generated code"):
            st.code(code, language="python")

# ---------- Tab 3: Data ----------
with tab3:
    st.dataframe(df, use_container_width=True, height=450)
    st.download_button("⬇️ Download filtered data", df.to_csv(index=False), "filtered_data.csv")