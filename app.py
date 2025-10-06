import streamlit as st
from predictor_engine import predict_match, expected_value, build_parlay, simulate_parlay

st.set_page_config(page_title="MKDCSPx Pro", layout="wide")
st.title("⚽ MKDCSPx Pro — Manual Match Predictor")

st.sidebar.header("🔧 Match Input")

home_team = st.sidebar.text_input("Home Team", "Hvidovre IF")
away_team = st.sidebar.text_input("Away Team", "Lyngby BK")

home_avg_goals = st.sidebar.number_input("Home Avg Goals", value=1.50)
away_avg_goals = st.sidebar.number_input("Away Avg Goals", value=2.60)
home_btts = st.sidebar.slider("Home BTTS Rate", 0.0, 1.0, 0.67)
away_btts = st.sidebar.slider("Away BTTS Rate", 0.0, 1.0, 0.60)
league_avg_goals = st.sidebar.number_input("League Avg Goals", value=2.46)

st.sidebar.subheader("📈 Recent Form")
home_form = st.sidebar.text_input("Home Last 5 (W/D/L)", "W,W,W,D,L").split(",")
away_form = st.sidebar.text_input("Away Last 5 (W/D/L)", "W,D,W,W,L").split(",")
home_goals_scored = st.sidebar.number_input("Home Goals Scored (Last 5)", value=8)
away_goals_scored = st.sidebar.number_input("Away Goals Scored (Last 5)", value=10)

st.sidebar.subheader("💰 Odds Inputs")
odds_home = st.sidebar.number_input("Home Win Odds", value=3.35)
odds_draw = st.sidebar.number_input("Draw Odds", value=3.40)
odds_away = st.sidebar.number_input("Away Win Odds", value=2.04)
odds_btts = st.sidebar.number_input("BTTS Yes Odds", value=1.63)
odds_over25 = st.sidebar.number_input("Over 2.5 Goals Odds", value=1.67)

use_h2h_bias = st.sidebar.checkbox("Apply Head-to-Head Bias", value=False)

if st.sidebar.button("🔍 Predict Match"):
    data = {
        "home_team": home_team,
        "away_team": away_team,
        "home_avg_goals": home_avg_goals,
        "away_avg_goals": away_avg_goals,
        "home_btts": home_btts,
        "away_btts": away_btts,
        "home_form": home_form,
        "away_form": away_form,
        "home_goals_scored": home_goals_scored,
        "away_goals_scored": away_goals_scored,
        "league_avg_goals": league_avg_goals,
        "use_h2h_bias": use_h2h_bias
    }

    pred = predict_match(data)

    st.subheader(f"📊 Prediction for {home_team} vs {away_team}")
    st.metric("Home Win", f"{pred['outcomes']['home_win']:.2%}")
    st.metric("Draw", f"{pred['outcomes']['draw']:.2%}")
    st.metric("Away Win", f"{pred['outcomes']['away_win']:.2%}")
    st.metric("BTTS Yes", f"{pred['btts_yes_prob']:.2%}")
    st.metric("Over 2.5 Goals", f"{pred['over_under_2_5']['over']:.2%}")
    st.metric("Under 2.5 Goals", f"{pred['over_under_2_5']['under']:.2%}")

    st.write("🔢 Most Likely Scorelines")
    top_scores = sorted(pred["score_probs"].items(), key=lambda x: x[1], reverse=True)[:5]
    for (h, a), prob in top_scores:
        st.write(f"{home_team} {h} - {a} {away_team}: {prob:.2%}")

    st.subheader("🎯 Suggested Bets")
    bets = []
    for market, prob, odds in [
        ("Home Win", pred["outcomes"]["home_win"], odds_home),
        ("Draw", pred["outcomes"]["draw"], odds_draw),
        ("Away Win", pred["outcomes"]["away_win"], odds_away),
        ("BTTS Yes", pred["btts_yes_prob"], odds_btts),
        ("Over 2.5 Goals", pred["over_under_2_5"]["over"], odds_over25)
    ]:
        ev = expected_value(prob, odds)
        if ev > 0:
            st.write(f"✅ {market} — EV: {ev}")
            bets.append((market, ev))

    st.subheader("💡 Optimized Parlay")
    parlay, payout = build_parlay(bets)
    for leg, ev in parlay:
        st.write(f"- {leg} (EV: {ev})")")