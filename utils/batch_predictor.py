import streamlit as st
import pandas as pd
from utils.prediction_engine import predict_match
from utils.ev_optimizer import highlight_ev

def run_batch(uploaded_file):
    try:
        df = pd.read_csv(uploaded_file)
    except Exception as e:
        st.error(f"❌ Failed to read CSV: {e}")
        return

    required_columns = {"home_team", "away_team", "league", "home_btts", "away_btts"}
    if not required_columns.issubset(df.columns):
        st.error(f"❌ CSV is missing required columns: {required_columns - set(df.columns)}")
        return

    st.success("✅ CSV loaded successfully!")
    st.dataframe(df)

    st.markdown("---")
    st.subheader("🔮 Batch Predictions")

    for idx, row in df.iterrows():
        home = row["home_team"]
        away = row["away_team"]
        league = row["league"]
        try:
            home_btts = float(row["home_btts"])
            away_btts = float(row["away_btts"])
        except ValueError:
            st.warning(f"⚠️ Skipping row {idx+1}: Invalid BTTS values")
            continue

        result = predict_match(home, away, league, home_btts, away_btts)

        st.markdown(f"### {home} vs {away}")
        st.write("**Predicted Scoreline:**", result["scoreline"])
        highlight_ev(result["ev"])
        st.markdown("---")
