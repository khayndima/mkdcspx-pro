import streamlit as st
import pandas as pd
from utils.prediction_engine import predict_match
from utils.ev_optimizer import highlight_ev
from utils.league_bias import get_league_bias
from utils.form_weighting import weighted_avg
from utils.batch_predictor import run_batch

# Sidebar navigation
selected_tab = st.sidebar.radio("Navigation", ["Single Match Predictor", "Batch Predictor"])

# ───────────────────────────────────────────────────────────────
# Tab 1: Single Match Predictor
# ───────────────────────────────────────────────────────────────
if selected_tab == "Single Match Predictor":
    st.title("MKDCSPx Pro – Match Predictor")

    home_team = st.text_input("Home Team")
    away_team = st.text_input("Away Team")
    league = st.selectbox("League", ["Azadegan", "Jordan 1st", "U23 Qatar", "Kosovo Superliga", "Sodra Gotaland"])

    home_btts_pct = st.slider("Home BTTS Rate (%)", 0, 100, 33)
    away_btts_pct = st.slider("Away BTTS Rate (%)", 0, 100, 45)
    home_btts = home_btts_pct / 100
    away_btts = away_btts_pct / 100

    if st.button("Predict"):
        result = predict_match(home_team, away_team, league, home_btts, away_btts)
        st.subheader("Predicted Scoreline")
        st.write(result["scoreline"])
        st.subheader("EV Overlay")
        highlight_ev(result["ev"])

# ───────────────────────────────────────────────────────────────
# Tab 2: Batch Predictor
# ───────────────────────────────────────────────────────────────
elif selected_tab == "Batch Predictor":
    st.title("MKDCSPx Pro – Batch Predictor")
    uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

    if uploaded_file is not None:
        st.success("CSV uploaded successfully!")
        run_batch(uploaded_file)
