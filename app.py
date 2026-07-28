import streamlit as st
import pandas as pd

df = pd.read_csv("jobs_clean.csv")

st.title("India Data Analyst/Data Science Job Market Explorer")
st.write(f"Analysis of {len(df):,} real job postings scraped from Naukri.com")

location = st.selectbox("Filter by Location", ["All"] + sorted(df['Locations'].dropna().unique().tolist()))
data = df if location == "All" else df[df['Locations'] == location]

st.subheader("Skill Demand")
skills = ['sql', 'python', 'excel', 'power bi', 'tableau', 'machine learning']
st.bar_chart(data[skills].sum())

st.subheader("Salary Overview (₹ Lacs PA, disclosed postings only)")
disclosed = data['salary_avg_lacs'].dropna()
col1, col2 = st.columns(2)
col1.metric("Average Salary", f"₹{disclosed.mean():.1f} L" if len(disclosed) else "N/A")
col2.metric("Median Salary", f"₹{disclosed.median():.1f} L" if len(disclosed) else "N/A")
st.caption(f"Salary disclosed in {len(disclosed)} of {len(data)} postings")

st.subheader("Sample Postings")
st.dataframe(data[['Job Titles', 'Company Names', 'Locations', 'Experience Required', 'Package']].head(20))