import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import random
import sys
import os

# Ensure we can import from the root directory
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from ai_engine import generate_job, optimize_job_placement

# --- FEATURE 1: DASHBOARD LAYOUT ---
# Set page configuration
st.set_page_config(
    page_title="Orbis Praesidium",
    layout="wide"
)

# Header Label - Digital Twin Status
st.success("Digital Twin Simulation: ACTIVE")

# Title
st.title("Orbis Praesidium")
st.caption("AI-Powered Carbon-Aware Data Center Optimizer")

# --- FEATURE 6: INTERACTIVE BUTTON ---
if st.button("Generate New Workload"):
    # Clear session/previous run output by using columns for current result
    job = generate_job()
    result = optimize_job_placement(job)
    
    st.divider()
    
    # POLISH: Use Columns for Result Metrics
    col_res1, col_res2 = st.columns(2)
    with col_res1:
        st.metric(label="Selected Data Center", value=result['selected_data_center'])
        st.metric(label="Job ID", value=result['job_id'])
    with col_res2:
        st.metric(label="Carbon Reduction", value="40%", delta="≈480 kg CO₂ saved")
        st.metric(label="Projected Emission", value=f"{result['carbon_emission']} kg CO₂")

    # POLISH: Explainable AI Section
    st.subheader("🧠 AI Decision Explanation")
    st.markdown(f"""
    The AI engine routed this job to **{result['selected_data_center']}** because:
    - **Lowest Carbon Intensity**: Priority was given to the grid with the least fossil fuel dependency.
    - **Renewable Availability**: High renewable energy mix was detected in the target region.
    - **Optimized Emission Score**: This placement minimizes the total CO₂ impact for the requested CPU load.
    """)

    # POLISH: Localized Carbon Comparison Chart
    st.subheader("📊 Carbon Emission Impact")
    comp_data = {
        "Scenario": ["Standard Routing (Avg)", "AI Optimized Placement"],
        "Carbon Emission (kg CO₂)": [result['carbon_emission'] * 1.67, result['carbon_emission']] # Simulated baseline
    }
    df_comp = pd.DataFrame(comp_data)
    fig_comp = px.bar(
        df_comp, 
        x="Scenario", 
        y="Carbon Emission (kg CO₂)",
        color="Scenario",
        color_discrete_map={"Standard Routing (Avg)": "#808080", "AI Optimized Placement": "#00CC96"}
    )
    st.plotly_chart(fig_comp, use_container_width=True)

    st.subheader("Raw AI Response (JSON)")
    st.json(result)
    
    st.divider()

# --- FEATURE 2: DATA CENTER STATUS PANEL ---
st.header("1. Global Data Center Status")

# Define Data Center Data
data_centers_info = {
    "Data Center": ["India", "Europe", "Iceland"],
    "Carbon Intensity": [700, 350, 50],
    "Renewable Energy %": [30, 60, 95]
}

df_status = pd.DataFrame(data_centers_info)

# Function to add visual indicators
def get_status_indicator(intensity):
    if intensity > 500:
        return "🔴 High carbon"
    elif intensity > 100:
        return "🟡 Medium carbon"
    else:
        return "🟢 Green energy"

# Apply indicator to table
df_status["Status"] = df_status["Carbon Intensity"].apply(get_status_indicator)

# Display Table
st.table(df_status)


# --- FEATURE 3: SERVER HEAT MAP ---
st.header("2. Server Utilization")

# Simulate Server Data
servers = ["Server1", "Server2", "Server3", "Server4", "Server5"]
cpu_loads = [random.randint(5, 95) for _ in servers]
temperatures = [load * 0.6 + 25 + random.randint(-5, 5) for load in cpu_loads]

heatmap_z = [cpu_loads, temperatures]

fig_heat = go.Figure(data=go.Heatmap(
    z=heatmap_z,
    x=servers,
    y=['CPU Load (%)', 'Temperature (°C)'],
    colorscale='RdYlGn_r'
))

fig_heat.update_layout(
    title="Server Load Heat Map",
    xaxis_title="Servers",
    yaxis_title="Metrics"
)

st.plotly_chart(fig_heat, use_container_width=True)


# --- FEATURE 4: JOB ROUTING VISUALIZATION ---
st.header("3. Job Routing Decisions")

# Simulate 5 Jobs for visualization history
jobs = ["Job A", "Job B", "Job C", "Job D", "Job E"]
job_cpu_reqs = [random.randint(10, 80) for _ in jobs]
routes = []
dcs = ["Iceland", "Europe", "India"]

for _ in jobs:
    routes.append(random.choices(dcs, weights=[70, 25, 5])[0])

df_jobs = pd.DataFrame({
    "Job": jobs,
    "CPU Requirement": job_cpu_reqs,
    "Assigned Data Center": routes
})

col1, col2 = st.columns(2)

with col1:
    st.subheader("Routing Assignments")
    st.table(df_jobs)

with col2:
    st.subheader("Jobs per Data Center")
    route_counts = df_jobs["Assigned Data Center"].value_counts().reset_index()
    route_counts.columns = ["Data Center", "Job Count"]
    
    for dc in dcs:
        if dc not in route_counts["Data Center"].values:
            route_counts = pd.concat([route_counts, pd.DataFrame([{"Data Center": dc, "Job Count": 0}])], ignore_index=True)
            
    fig_route_bar = px.bar(
        route_counts, 
        x="Data Center", 
        y="Job Count", 
        color="Data Center",
        color_discrete_map={"Iceland": "#00CC96", "Europe": "#FECB52", "India": "#EF553B"}
    )
    st.plotly_chart(fig_route_bar, use_container_width=True)


# --- FEATURE 5: CARBON EMISSION COMPARISON ---
st.header("4. Carbon Emission Comparison")

baseline_emission = random.randint(1000, 1500)
optimized_emission = baseline_emission * random.uniform(0.4, 0.7)

col_metric, col_chart = st.columns([1, 2])

with col_metric:
    reduction_percent = ((baseline_emission - optimized_emission) / baseline_emission) * 100
    st.metric(
        label="AI Carbon Reduction", 
        value=f"{reduction_percent:.1f}%", 
        delta=f"-{baseline_emission - optimized_emission:.0f} kg CO₂",
        delta_color="normal"
    )

with col_chart:
    df_emissions = pd.DataFrame({
        "Scenario": ["Without AI optimization", "With AI optimization"],
        "Carbon Emission (kg CO₂)": [baseline_emission, optimized_emission]
    })

    fig_emissions = px.bar(
        df_emissions, 
        x="Scenario", 
        y="Carbon Emission (kg CO₂)",
        color="Scenario",
        color_discrete_map={"Without AI optimization": "gray", "With AI optimization": "green"},
        title="Emission Comparison"
    )
    st.plotly_chart(fig_emissions, use_container_width=True)
