import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------------------------------
# Page Configuration
# ---------------------------------------------------

st.set_page_config(
    page_title="Data Cleaning Automation Dashboard",
    page_icon="🧹",
    layout="wide"
)

# ---------------------------------------------------
# Title
# ---------------------------------------------------

st.title("🧹 Data Cleaning & Reporting Automation")
st.markdown("Automate data cleaning and reporting workflows")

# ---------------------------------------------------
# Load Dataset
# ---------------------------------------------------

df = pd.read_csv("dirty_data.csv")

# ---------------------------------------------------
# Original Dataset
# ---------------------------------------------------

st.subheader("Original Dataset")
st.dataframe(df)

# ---------------------------------------------------
# Data Cleaning
# ---------------------------------------------------

cleaned_df = df.copy()

# Remove duplicates
cleaned_df = cleaned_df.drop_duplicates()

# Handle missing Salary values
cleaned_df['Salary'] = cleaned_df['Salary'].fillna(
    cleaned_df['Salary'].mean()
)

# Handle missing Name values
cleaned_df['Name'] = cleaned_df['Name'].fillna("Unknown")

# Handle missing Performance values
cleaned_df['Performance'] = cleaned_df['Performance'].fillna("Average")

# ---------------------------------------------------
# Cleaned Dataset
# ---------------------------------------------------

st.subheader("Cleaned Dataset")
st.dataframe(cleaned_df)

# ---------------------------------------------------
# KPI Metrics
# ---------------------------------------------------

total_employees = cleaned_df.shape[0]
average_salary = cleaned_df['Salary'].mean()
highest_salary = cleaned_df['Salary'].max()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Employees", total_employees)

with col2:
    st.metric("Average Salary", f"₹{average_salary:,.0f}")

with col3:
    st.metric("Highest Salary", f"₹{highest_salary:,.0f}")

st.markdown("---")

# ---------------------------------------------------
# Department Count Chart
# ---------------------------------------------------

dept_chart = px.bar(
    cleaned_df['Department'].value_counts().reset_index(),
    x='Department',
    y='count',
    color='Department',
    title='Employees by Department'
)

st.plotly_chart(dept_chart, use_container_width=True)

# ---------------------------------------------------
# Performance Distribution
# ---------------------------------------------------

performance_chart = px.pie(
    cleaned_df,
    names='Performance',
    title='Performance Distribution'
)

st.plotly_chart(performance_chart, use_container_width=True)

# ---------------------------------------------------
# Salary Distribution
# ---------------------------------------------------

salary_chart = px.histogram(
    cleaned_df,
    x='Salary',
    color='Department',
    title='Salary Distribution'
)

st.plotly_chart(salary_chart, use_container_width=True)

# ---------------------------------------------------
# Download Cleaned Report
# ---------------------------------------------------

csv = cleaned_df.to_csv(index=False).encode('utf-8')

st.download_button(
    label="Download Cleaned Report",
    data=csv,
    file_name='cleaned_report.csv',
    mime='text/csv'
)

# ---------------------------------------------------
# Footer
# ---------------------------------------------------

st.markdown("---")
st.markdown("Developed by Rahul | Data Cleaning Automation Project")
