import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Load data
BASE_DIR = Path(__file__).resolve().parent

df = pd.read_csv(BASE_DIR / "Job_cleaned.csv")
 
# Skill Demand Analysis
st.divider()
st.subheader("📊 Most In-Demand Skills")

SKILL_FILE = BASE_DIR / "skill_demanded_analysis.csv"

skill_df = pd.read_csv(SKILL_FILE)

skill_df = skill_df.sort_values(
    by="Job_Count",
    ascending=False
).head(10)

fig = px.bar(
    skill_df,
    x="Job_Count",
    y="Skill",
    orientation="h",
    title="Top 10 In-Demand Skills",
    text="Job_Count"
)

fig.update_layout(yaxis={"categoryorder": "total ascending"})

st.plotly_chart(fig, use_container_width=True)

st.dataframe(skill_df, use_container_width=True)


# Remote Job Analysis

st.divider()
st.subheader("🌍 Remote Job Analysis")

# Count remote and non-remote jobs
remote_counts = (
    df["remote"]
    .astype(str)
    .str.lower()
    .map({"true": "Remote", "false": "On-site"})
    .fillna("Not Specified")
    .value_counts()
    .reset_index()
)

remote_counts.columns = ["Work Mode", "Job Count"]

# Calculate remote percentage
total_jobs = len(df)
remote_jobs = remote_counts.loc[
    remote_counts["Work Mode"] == "Remote", "Job Count"
].sum()

remote_percentage = (
    remote_jobs / total_jobs * 100 if total_jobs > 0 else 0
)

col1, col2 = st.columns(2)

col1.metric("Remote Jobs", int(remote_jobs))
col2.metric("Remote Job Percentage", f"{remote_percentage:.1f}%")

# Create chart
fig = px.pie(
    remote_counts,
    names="Work Mode",
    values="Job Count",
    title="Remote vs On-site Jobs",
    hole=0.4
)

st.plotly_chart(fig, use_container_width=True)

## understand job type 


# Job Type Analysis

st.divider()
st.subheader("💼 Job Type Analysis")

# Convert job_types into individual job types
job_types = df["job_types"].dropna().astype(str)

job_type_list = []

for item in job_types:
    try:
        import ast
        parsed = ast.literal_eval(item)

        if isinstance(parsed, list):
            job_type_list.extend(parsed)
        else:
            job_type_list.append(str(parsed))

    except (ValueError, SyntaxError):
        job_type_list.append(item)

# Count job types
job_type_df = pd.Series(job_type_list).value_counts().reset_index()
job_type_df.columns = ["Job Type", "Job Count"]

# Display chart
fig = px.bar(
    job_type_df,
    x="Job Type",
    y="Job Count",
    title="Distribution of Job Types",
    text="Job Count"
)

st.plotly_chart(fig, use_container_width=True)

# Display table
st.dataframe(job_type_df, use_container_width=True)




