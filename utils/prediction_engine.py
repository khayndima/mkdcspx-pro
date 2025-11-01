from utils.league_bias import get_league_bias
from utils.draw_calibrator import calibrate_draw_prob

def predict_match(home, away, league, home_btts, away_btts):
    bias = get_league_bias(league)
    goal_expectancy = (1.4 + 1.2) * (bias / 2.5)
    draw_prob = calibrate_draw_prob(goal_expectancy)
    ev = 0.35 if draw_prob < 0.3 else 0.25
    scoreline = f"{home} 1–1 {away}" if draw_prob > 0.35 else f"{home} 2–1 {away}"
    return {
        "match": f"{home} vs {away}",
        "scoreline": scoreline,
        "ev": ev
    }
