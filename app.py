import streamlit as st
import pandas as pd
import plotly.express as px
import os

# 1. Page Configuration
st.set_page_config(
    page_title="Bengaluru Investor Intel",
    page_icon="🏙️",
    layout="wide"
)

# 2. Modern Aesthetic CSS
st.markdown("""
    <style>
    /* Light Gradient Background */
    .stApp {
        background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
        color: #1e293b;
    }

    /* Elegant White Metric Cards */
    div[data-testid="stMetric"] {
        background: white;
        padding: 24px !important;
        border-radius: 20px;
        box-shadow: 0 10px 25px rgba(0, 0, 0, 0.03);
        border: 1px solid rgba(0, 0, 0, 0.05);
        border-bottom: 4px solid #4361ee;
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: #ffffff !important;
        border-right: 1px solid #e2e8f0;
    }

    /* Title Styling */
    .main-title {
        font-size: 40px;
        font-weight: 800;
        color: #0f172a;
        margin-bottom: 0px;
    }
    </style>
    """, unsafe_allow_html=True)


# 3. Data Loading
@st.cache_data
def load_data():
    filename = "comprehensive_investors_bengaluru.csv"
    if not os.path.exists(filename):
        st.error(f"File '{filename}' not found in the directory!")
        return pd.DataFrame()

    df = pd.read_csv(filename)
    # Ensure investment counts are numeric for charts
    df['Investments_Numeric'] = pd.to_numeric(df['Investments'].str.replace('+', ''), errors='coerce').fillna(0)
    return df


df = load_data()

# 4. Building the UI
if not df.empty:
    st.markdown('<p class="main-title">🏙️ Bengaluru Investor Intelligence</p>', unsafe_allow_html=True)
    st.markdown("##### Exploring capital movers in India's Silicon Valley")

    # --- Sidebar Filters ---
    st.sidebar.header("🔍 Directory Filters")
    search = st.sidebar.text_input("Search Investor or Founder")

    all_sectors = sorted(df['Sector'].unique())
    selected_sectors = st.sidebar.multiselect("Industry Focus", all_sectors, default=all_sectors)

    # Filter Logic
    filtered_df = df[df['Sector'].isin(selected_sectors)]
    if search:
        filtered_df = filtered_df[
            filtered_df['Investor_Name'].str.contains(search, case=False) |
            filtered_df['Founder'].str.contains(search, case=False)
            ]

    # --- KPI Cards ---
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Total Active", len(filtered_df))
    m2.metric("Avg. Portfolio", f"{int(filtered_df['Investments_Numeric'].mean())}")
    m3.metric("Top Sector", filtered_df['Sector'].mode()[0])
    m4.metric("HQ City", "Bengaluru")

    st.write("---")

    # --- Analytics Section ---
    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader("📊 Investment Reach by Sector")
        fig1 = px.bar(
            filtered_df,
            x="Sector",
            y="Investments_Numeric",
            color="Investor_Type",
            template="plotly_white",
            color_discrete_sequence=["#4361ee", "#4cc9f0"]
        )
        st.plotly_chart(fig1, use_container_width=True)

    with col2:
        st.subheader("🥧 Investor Breakdown")
        fig2 = px.pie(
            filtered_df,
            names="Investor_Type",
            hole=0.5,
            template="plotly_white",
            color_discrete_sequence=["#4361ee", "#4895ef"]
        )
        st.plotly_chart(fig2, use_container_width=True)

    # --- The Data Table ---
    st.subheader("📋 Comprehensive Directory")
    st.dataframe(
        filtered_df[['Investor_Name', 'Founder', 'Sector', 'Email', 'LinkedIn', 'Investments']],
        use_container_width=True,
        hide_index=True
    )