import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from ai_engine import run_simulation
import os

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="Orbis Praesidium | Carbon-Aware AI",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- CUSTOM CSS FOR PREMIUM LOOK ---
st.markdown("""
<style>
    .main {
        background-color: #0e1117;
    }
    .stMetric {
        background-color: #161b22;
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #30363d;
    }
    .decision-log {
        background-color: #161b22;
        padding: 15px;
        border-left: 5px solid #238636;
        margin-bottom: 10px;
        border-radius: 5px;
    }
    .decision-id {
        color: #58a6ff;
        font-weight: bold;
    }
    .decision-dc {
        color: #7ee787;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# --- SIDEBAR CONTROLS ---
with st.sidebar:
    st.image("https://img.icons8.com/colors/96/server.png", width=80)
    st.title("Control Center")
    st.markdown("---")
    num_jobs = st.slider("Workloads to Simulate", 1, 50, 10)
    run_btn = st.button("🚀 Run AI Optimizer", use_container_width=True)
    st.markdown("---")
    st.info("Orbis Praesidium uses a Digital Twin simulation to route jobs to the cleanest data center available.")

# --- MAIN CONTENT ---
st.title("🌍 Orbis Praesidium")
st.subheader("AI Carbon-Aware Data Center Optimizer")

if run_btn:
    with st.spinner("AI Engine running digital twin simulations..."):
        results = run_simulation(num_jobs)
        df = pd.DataFrame(results)

    # --- TOP METRICS ---
    m1, m2, m3 = st.columns(3)
    m1.metric("Total Jobs Optimized", len(df))
    m2.metric("Total Carbon (gCO2e)", f"{df['carbon_emission'].sum():,.2f}")
    m3.metric("Avg Energy (kWh)", f"{df['energy_consumption'].mean():.2f}")

    st.markdown("---")

    # --- CHARTS SECTION ---
    c1, c2 = st.columns(2)

    with c1:
        st.write("### 📊 Job Routing Distribution")
        fig_dist = px.bar(
            df['selected_data_center'].value_counts().reset_index(),
            x='selected_data_center',
            y='count',
            labels={'selected_data_center': 'Data Center', 'count': 'Jobs'},
            color='selected_data_center',
            color_discrete_map={'Iceland': '#7ee787', 'Europe': '#58a6ff', 'India': '#f85149'},
            template="plotly_dark"
        )
        st.plotly_chart(fig_dist, use_container_width=True)

    with c2:
        st.write("### 🌍 Carbon Emissions per Job")
        fig_carbon = px.scatter(
            df,
            x='job_id',
            y='carbon_emission',
            color='selected_data_center',
            size='energy_consumption',
            hover_data=['cpu_required'],
            template="plotly_dark",
            color_discrete_map={'Iceland': '#7ee787', 'Europe': '#58a6ff', 'India': '#f85149'}
        )
        st.plotly_chart(fig_carbon, use_container_width=True)

    c3, c4 = st.columns(2)

    with c3:
        st.write("### ⚡ Energy Consumption Profile")
        fig_energy = px.line(
            df,
            x='job_id',
            y='energy_consumption',
            template="plotly_dark",
            line_shape='spline',
            render_mode='svg'
        )
        fig_energy.update_traces(line_color='#58a6ff')
        st.plotly_chart(fig_energy, use_container_width=True)

    with c4:
        st.write("### ♻️ Renewable Energy Usage")
        fig_renew = px.pie(
            df,
            names='selected_data_center',
            values='renewable_percentage',
            hole=0.4,
            template="plotly_dark",
            color='selected_data_center',
            color_discrete_map={'Iceland': '#7ee787', 'Europe': '#58a6ff', 'India': '#f85149'}
        )
        st.plotly_chart(fig_renew, use_container_width=True)

    st.markdown("---")

    # --- AI DECISION LOG ---
    st.write("### 🧠 Premium AI Decision Log")
    for index, row in df.iterrows():
        with st.expander(f"Job {row['job_id']} Routing Decision"):
            st.markdown(f"""
            <div class="decision-log">
                <span class="decision-id">Routing Decision:</span> Job {row['job_id']} ➡️ <span class="decision-dc">{row['selected_data_center']}</span><br>
                <b>CPU Required:</b> {row['cpu_required']} | <b>Energy:</b> {row['energy_consumption']} kWh<br>
                <b>Carbon Impact:</b> {row['carbon_emission']} gCO2e<br>
                <b>Reason:</b> {row['explanation']}
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")

    # --- DATA TABLE ---
    st.write("### �� Full Optimization Dataset")
    st.dataframe(df, use_container_width=True)

else:
    st.info("👈 Use the sidebar to select the number of workloads and click 'Run AI Optimizer' to start the simulation.")
    st.image("https://images.unsplash.com/photo-1558494949-ef010cbdcc4b?ixlib=rb-1.2.1&auto=format&fit=crop&w=1350&q=80", caption="Digital Twin Data Center Simulation Hub")

# --- FOOTER ---
st.markdown("---")
st.caption("“Instead of forcing data centers to consume more cooling energy, our AI routes computing workloads to the most sustainable location using a digital twin simulation.”")
