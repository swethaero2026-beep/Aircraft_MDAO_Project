
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Aircraft MDAO Dashboard",
    layout="wide"
)

st.title("Aircraft MDAO Optimization Dashboard")
st.subheader("Baseline vs Optimized Aircraft Performance")

# Load MDAO results automatically
df = pd.read_csv("results/aircraft_mdao_results.csv")

# Calculate L/D ratio
lift_base = df.loc[df["Parameter"] == "Lift (N)", "Baseline"].iloc[0]
lift_opt = df.loc[df["Parameter"] == "Lift (N)", "Optimized"].iloc[0]

drag_base = df.loc[df["Parameter"] == "Drag (N)", "Baseline"].iloc[0]
drag_opt = df.loc[df["Parameter"] == "Drag (N)", "Optimized"].iloc[0]

ld_base = lift_base / drag_base
ld_opt = lift_opt / drag_opt

# Add L/D ratio to comparison table
ld_row = pd.DataFrame([{
    "Parameter": "L/D Ratio",
    "Baseline": ld_base,
    "Optimized": ld_opt
}])

df = pd.concat([df, ld_row], ignore_index=True)

# Performance metrics
drag_reduction = drag_base - drag_opt
drag_improvement = (drag_reduction / drag_base) * 100
ld_change = ((ld_opt - ld_base) / ld_base) * 100

col1, col2, col3 = st.columns(3)

col1.metric("Drag Reduction", f"{drag_reduction:.2f} N")
col2.metric("Drag Improvement", f"{drag_improvement:.2f}%")
col3.metric("L/D Change", f"{ld_change:.2f}%")

st.divider()

# Comparison table
st.subheader("Performance Comparison")
st.dataframe(df, width="stretch")

# Individual performance graphs
st.subheader("Individual Performance Analysis")

for parameter in df["Parameter"]:

    chart_df = df[df["Parameter"] == parameter]

    fig = px.bar(
        chart_df.melt(
            id_vars="Parameter",
            var_name="Aircraft",
            value_name="Value",
        ),
        x="Aircraft",
        y="Value",
        color="Aircraft",
        title=f"{parameter} Comparison",
        text_auto=".3f",
        labels={"Value": parameter, "Aircraft": "Aircraft"}
    )

    st.plotly_chart(fig, width="stretch")
 st.info("Dashboard loaded from saved MDAO results.")
# =====================================
# STRUCTURAL ANALYSIS DASHBOARD
# =====================================

st.divider()

st.title("Wing Structural Analysis")

# Load structural results
struct_df = pd.read_csv("results/structural_analysis_results.csv")

st.subheader("Structural Performance Metrics")

s1, s2, s3 = st.columns(3)

s1.metric(
    "Factor of Safety",
    f"{struct_df['factor_of_safety'].iloc[0]:.3f}"
)

s2.metric(
    "Bending Stress",
    f"{struct_df['bending_stress_MPa'].iloc[0]:.2f} MPa"
)

s3.metric(
    "Tip Deflection",
    f"{struct_df['tip_deflection_m'].iloc[0]:.3f} m"
)

s4, s5 = st.columns(2)

s4.metric(
    "Spar Mass",
    f"{struct_df['spar_mass_kg'].iloc[0]:.2f} kg"
)

s5.metric(
    "Stress Margin",
    f"{struct_df['stress_margin_MPa'].iloc[0]:.2f} MPa"
)

st.subheader("Complete Structural Results")

st.dataframe(struct_df, width="stretch")
st.divider()

st.subheader("Wing Structural Plots")

col1, col2 = st.columns(2)

with col1:
    st.image(
        "plots/wing_lift_distribution.png",
        caption="Elliptical Wing Lift Distribution",
        width="stretch"
    )

with col2:
    st.image(
        "plots/wing_bending_moment.png",
        caption="Wing Bending Moment Distribution",
        width="stretch"
    )

st.success("MDAO and Structural Analysis Results Loaded!")
# =====================================
# LOAD FACTOR STUDY
# =====================================

st.divider()
st.title("Load Factor Structural Study")

load_df = pd.read_csv("results/load_factor_study.csv")

st.subheader("Structural Response vs Load Factor")

st.dataframe(load_df, width="stretch")

fig_stress = px.line(
    load_df,
    x="load_factor",
    y="bending_stress_MPa",
    markers=True,
    title="Bending Stress vs Load Factor",
    labels={
        "load_factor": "Load Factor",
        "bending_stress_MPa": "Bending Stress (MPa)"
    }
)

st.plotly_chart(fig_stress, width="stretch")

fig_fos = px.line(
    load_df,
    x="load_factor",
    y="factor_of_safety",
    markers=True,
    title="Factor of Safety vs Load Factor",
    labels={
        "load_factor": "Load Factor",
        "factor_of_safety": "Factor of Safety"
    }
)

fig_fos.add_hline(y=1.0, line_dash="dash")

st.plotly_chart(fig_fos, width="stretch")

