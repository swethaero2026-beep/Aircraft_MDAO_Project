
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Aircraft MDAO Dashboard",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / "results"
PLOTS_DIR = BASE_DIR / "plots"

st.title("Aircraft MDAO Optimization Dashboard")

# =====================================
# AERODYNAMIC ANALYSIS
# =====================================

st.subheader("Baseline vs Optimized Aircraft Performance")

mdao_file = RESULTS_DIR / "aircraft_mdao_results.csv"

if not mdao_file.exists():
    st.error("MDAO results CSV not found. Run aircraft_mdao.py first.")
    st.stop()

df = pd.read_csv(mdao_file)

required_columns = {"Parameter", "Baseline", "Optimized"}

if not required_columns.issubset(df.columns):
    st.error("MDAO CSV is missing required columns.")
    st.stop()

# Extract aerodynamic values

lift_base = df.loc[
    df["Parameter"] == "Lift (N)", "Baseline"
].iloc[0]

lift_opt = df.loc[
    df["Parameter"] == "Lift (N)", "Optimized"
].iloc[0]

drag_base = df.loc[
    df["Parameter"] == "Drag (N)", "Baseline"
].iloc[0]

drag_opt = df.loc[
    df["Parameter"] == "Drag (N)", "Optimized"
].iloc[0]

ld_base = lift_base / drag_base
ld_opt = lift_opt / drag_opt

drag_reduction = drag_base - drag_opt
drag_improvement = (drag_reduction / drag_base) * 100
ld_change = ((ld_opt - ld_base) / ld_base) * 100

# Performance metrics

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

for i, parameter in enumerate(df["Parameter"]):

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
        text_auto=".3f",
        labels={
            "Value": parameter,
            "Aircraft": "Aircraft"
        }
    )

    st.plotly_chart(
        fig,
        width="stretch",
        key=f"aircraft_chart_{i}"
    )

# =====================================
# STRUCTURAL ANALYSIS
# =====================================

st.divider()
st.title("Wing Structural Analysis")

struct_file = RESULTS_DIR / "structural_analysis_results.csv"

if struct_file.exists():

    struct_df = pd.read_csv(struct_file)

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
    "Calculated Tip Deflection",
    f"{struct_df['tip_deflection_m'].iloc[0]:.3f} m",
    help="Allowable deflection limit has not been established. Compliance is not verified."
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

    st.warning(
        "Deflection compliance: NOT VERIFIED. "
        "An allowable deflection limit has not yet been established."
    )



    st.subheader("Complete Structural Results")
    st.dataframe(struct_df, width="stretch")

    st.divider()
    st.subheader("Wing Structural Plots")

    plot_files = [
        ("wing_lift_distribution.png", "Elliptical Wing Lift Distribution"),
        ("wing_bending_moment.png", "Wing Bending Moment Distribution"),
        ("wing_stress_distribution.png", "Wing Bending Stress Distribution")
    ]

    for i in range(0, len(plot_files), 2):

        cols = st.columns(2)

        for j, (filename, caption) in enumerate(plot_files[i:i + 2]):

            plot_path = PLOTS_DIR / filename

            with cols[j]:
                if plot_path.exists():
                    st.image(
                        str(plot_path),
                        caption=caption,
                        width="stretch"
                    )
                else:
                    st.warning(f"Plot not found: {filename}")

else:
    st.warning("Structural results CSV not found. Run aircraft_mdao.py first.")

# =====================================
# LOAD FACTOR STUDY
# =====================================

st.divider()
st.title("Load Factor Structural Study")

load_file = RESULTS_DIR / "load_factor_study.csv"

if load_file.exists():

    load_df = pd.read_csv(load_file)

    required_load_columns = {
        "load_factor",
        "bending_stress_MPa",
        "factor_of_safety"
    }

    if required_load_columns.issubset(load_df.columns):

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

        fig_stress.add_hline(
            y=324,
            line_dash="dash",
            annotation_text="Assumed Yield Strength (324 MPa)"
        )

        st.plotly_chart(
             fig_stress,
             width="stretch",
             key="stress_chart"
        )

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

        fig_fos.add_hline(
            y=1.0,
            line_dash="dash"
        )

        st.plotly_chart(
            fig_fos,
            width="stretch",
            key="fos_chart"
        )

    else:
        st.error("Load factor CSV has missing columns.")

else:
    st.warning("Load factor study CSV not found. Other dashboard sections are available.")

# =====================================
# FINAL STATUS
# =====================================

st.divider()
st.success("Available MDAO and structural results loaded successfully.")

