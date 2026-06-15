"""
Streamlit Dashboard for COVID-19 Analysis
لوحة معلومات Streamlit لتحليل COVID-19
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Page config
st.set_page_config(
    page_title="COVID-19 Analysis Dashboard",
    page_icon="🦠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 2px 2px 5px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<h1 class="main-header">🦠 COVID-19 Analysis Dashboard</h1>', unsafe_allow_html=True)
st.markdown("### تحليل البيانات العالمية لجائحة COVID-19")

# Load data
@st.cache_data
def load_data():
    try:
        df = pd.read_csv('processed_data/covid_data_cleaned.csv', parse_dates=['date'])
        return df
    except:
        df = pd.read_csv('owid-covid-data.csv', parse_dates=['date'])
        return df

with st.spinner('Loading data...'):
    df = load_data()

# Sidebar
st.sidebar.header("🔧 Settings | الإعدادات")

# Country selection
countries = sorted(df['location'].unique())
selected_country = st.sidebar.selectbox(
    "Select Country | اختر الدولة",
    countries,
    index=countries.index('World') if 'World' in countries else 0
)

# Metric selection
metric = st.sidebar.selectbox(
    "Select Metric | اختر المقياس",
    ['total_cases', 'total_deaths', 'new_cases', 'new_deaths', 'total_vaccinations'],
    format_func=lambda x: x.replace('_', ' ').title()
)

# Date range
date_range = st.sidebar.date_input(
    "Date Range | نطاق التاريخ",
    value=[df['date'].min(), df['date'].max()],
    min_value=df['date'].min(),
    max_value=df['date'].max()
)

# Filter data
country_data = df[df['location'] == selected_country]
country_data = country_data[
    (country_data['date'] >= pd.Timestamp(date_range[0])) &
    (country_data['date'] <= pd.Timestamp(date_range[1]))
]

# Main content
st.markdown("---")

# KPI Cards
st.subheader("📊 Key Metrics | المؤشرات الرئيسية")
col1, col2, col3, col4 = st.columns(4)

if len(country_data) > 0:
    latest = country_data.iloc[-1]
    
    with col1:
        st.metric(
            label="Total Cases | إجمالي الحالات",
            value=f"{int(latest.get('total_cases', 0)):,}",
        )
    
    with col2:
        st.metric(
            label="Total Deaths | إجمالي الوفيات",
            value=f"{int(latest.get('total_deaths', 0)):,}",
        )
    
    with col3:
        if 'total_deaths' in latest and 'total_cases' in latest:
            cfr = (latest['total_deaths'] / latest['total_cases'] * 100) if latest['total_cases'] > 0 else 0
            st.metric(label="CFR | معدل الوفيات", value=f"{cfr:.2f}%")
    
    with col4:
        if 'total_vaccinations' in latest:
            st.metric(
                label="Vaccinations | التطعيمات",
                value=f"{int(latest.get('total_vaccinations', 0)):,}"
            )

# Charts
st.markdown("---")
st.subheader("📈 Trend Analysis | تحليل الاتجاهات")

# Time series chart
if metric in country_data.columns:
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=country_data['date'],
        y=country_data[metric],
        mode='lines',
        name=metric.replace('_', ' ').title(),
        line=dict(color='#1f77b4', width=2)
    ))
    
    fig.update_layout(
        title=f"{metric.replace('_', ' ').title()} - {selected_country}",
        xaxis_title="Date",
        yaxis_title="Count",
        template='plotly_white',
        height=500
    )
    
    st.plotly_chart(fig, use_container_width=True)

# Country comparison
st.markdown("---")
st.subheader("🌍 Country Comparison | مقارنة الدول")

latest_data = df[df['date'] == df['date'].max()]
if metric in latest_data.columns:
    top_10 = latest_data.nlargest(10, metric)
    
    fig2 = px.bar(
        top_10,
        x='location',
        y=metric,
        title=f"Top 10 Countries by {metric.replace('_', ' ').title()}",
        template='plotly_white'
    )
    fig2.update_layout(height=400)
    st.plotly_chart(fig2, use_container_width=True)

# Data table
st.markdown("---")
st.subheader("📋 Raw Data | البيانات الخام")

if st.checkbox("Show Data | عرض البيانات"):
    st.dataframe(country_data.tail(100), use_container_width=True)
    
    # Download button
    csv = country_data.to_csv(index=False)
    st.download_button(
        label="📥 Download Data | تحميل البيانات",
        data=csv,
        file_name=f'{selected_country}_covid_data.csv',
        mime='text/csv'
    )

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p>Built with Streamlit | Python 3.9 | Data: Our World in Data</p>
    <p>تم بناؤه باستخدام Streamlit | بايثون 3.9 | البيانات: Our World in Data</p>
</div>
""", unsafe_allow_html=True)
