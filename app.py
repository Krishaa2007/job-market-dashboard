import streamlit as st
import pandas as pd
import plotly.express as px
import sys
sys.path.append('.')
from modules.data_cleaning import load_and_clean_data
from modules.analytics import get_top_skills, get_top_cities, get_salary_by_role
from modules.recommender import recommend_jobs

st.set_page_config(page_title="Job Market Dashboard", layout="wide")

df = load_and_clean_data()

page = st.sidebar.selectbox("Navigate", [
    "Home",
    "Skill Analysis",
    "Salary Analysis",
    "Location Analysis",
    "Career Recommendation"
])

if page == "Home":
    st.title("Job Market Analytics Dashboard")
    st.markdown("### Welcome! Explore the Indian job market.")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Jobs", len(df))
    col2.metric("Avg Salary", f"₹{int(df['Salary'].mean()):,}")
    col3.metric("Cities", df['Location'].nunique())

elif page == "Skill Analysis":
    st.title("Most Demanded Skills")
    skill_counts = get_top_skills(df)
    fig = px.bar(
        x=skill_counts.head(10).values,
        y=skill_counts.head(10).index,
        orientation='h',
        title="Top 10 In-Demand Skills",
        labels={'x': 'Number of Jobs', 'y': 'Skill'},
        color=skill_counts.head(10).values,
        color_continuous_scale='teal'
    )
    st.plotly_chart(fig, use_container_width=True)

elif page == "Salary Analysis":
    st.title("Salary Analysis")
    salary = get_salary_by_role(df)
    fig = px.bar(
        x=salary.values,
        y=salary.index,
        orientation='h',
        title="Average Salary by Role",
        labels={'x': 'Average Salary (₹)', 'y': 'Job Role'},
        color=salary.values,
        color_continuous_scale='blues'
    )
    st.plotly_chart(fig, use_container_width=True)

elif page == "Location Analysis":
    st.title("Top Hiring Cities")
    city_counts = get_top_cities(df)
    fig = px.pie(
        values=city_counts.values,
        names=city_counts.index,
        title="Job Distribution by City"
    )
    st.plotly_chart(fig, use_container_width=True)

elif page == "Career Recommendation":
    st.title("Career Recommendation")
    st.markdown("Enter your skills and get matched to the best jobs!")
    
    user_input = st.text_input("Your skills (e.g. Python, SQL, Excel)")
    
    if st.button("Find Jobs"):
        if user_input:
            results = recommend_jobs(user_input)
            if not results.empty:
                st.success(f"Found {len(results)} matching jobs!")
                st.dataframe(results, use_container_width=True)
            else:
                st.warning("No matches found. Try different skills.")
        else:
            st.error("Please enter at least one skill.")