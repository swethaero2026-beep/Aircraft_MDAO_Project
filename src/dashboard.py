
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
st.dataframe(df, use_container_width=True)

# Individual performance graphs
st.subheader("Individual Performance Analysis")

for parameter in df["Parameter"]:

    chart_df = df[df["Parameter"] == parameter]

    fig = px.bar(
        chart_df.melt(
            id_vars="Parameter",
            var_name="Aircraft",
            value_name="Value"
        ),
        x="Aircraft",
        y="Value",
        color="Aircraft",
        title=f"{parameter} Comparison",
        text_auto=".3f"
    )

    st.plotly_chart(fig, use_container_width=True)

st.success("Dashboard Updated Using Live MDAO Results!")
