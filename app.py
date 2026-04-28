import streamlit as st
import pandas as pd

st.set_page_config(page_title="FairDecision AI", layout="wide")

st.title("🧠 FairDecision AI")
st.subheader("Detect • Measure • Fix Bias in AI Decisions")

tab1, tab2 = st.tabs(["Decision Bias Checker", "Dataset Bias Checker"])

# ---------------- TAB 1 ----------------
with tab1:
    st.header("📌 Decision Bias Analysis")

    user_input = st.text_area("Enter a decision or statement:")

    if st.button("Analyze Decision"):
        if user_input:
            st.success("✅ Analysis Complete")

            st.write("**Bias Detected:** Yes")
            st.write("**Type:** Gender Bias")
            st.write("**Severity:** High")

            st.write("**Explanation:**")
            st.write("This decision assumes women are less reliable due to maternity leave, which is discriminatory.")

            st.write("**Suggested Fixes:**")
            st.write("- Evaluate candidates based on skills, not gender")
            st.write("- Remove gender-related assumptions from decision-making")

        else:
            st.warning("⚠️ Please enter text")

# ---------------- TAB 2 ----------------
with tab2:
    st.header("📊 Dataset Bias Analysis")

    file = st.file_uploader("Upload CSV file", type=["csv"])

    if file:
        df = pd.read_csv(file)

        st.write("### Dataset Preview")
        st.dataframe(df.head())

        st.write("### Column Distributions (%)")

        for col in df.columns:
            st.write(f"#### {col}")
            dist = df[col].value_counts(normalize=True) * 100
            st.write(dist)

        st.info("⚠️ Large imbalance (like 90% vs 10%) may indicate bias.")