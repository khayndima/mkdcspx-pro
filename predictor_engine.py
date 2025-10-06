from scipy.stats import poisson
import numpy as np

def decay_weighted_form_score(results):
    weights = {"W": 3, "D": 1, "L": 0}
    decay = [0.4, 0.25, 0.2, 0.1, 0.05]
    score = sum(weights.get(r.strip(), 0) * decay[i] for i, r in enumerate(results))
    return round(score / sum(decay) / 3, 2)

def recent_goal_rate(goals_scored, matches=5):
    return round(goals_scored / matches, 2)

def normalize_goals(team_avg, league_avg):
    return round(team_avg / league_avg, 2)

def simulate_score_probs(home_avg, away_avg, max_goals=5):
    score_matrix = {}
    for h in range(max_goals + 1):
        for a in range(max_goals + 1):
            prob = poisson.pmf(h, home_avg) * poisson.pmf(a, away_avg)
            score_matrix[(h, a)] = prob
    return score_matrix

def outcome_probs(score_matrix):
    home_win = sum(p for (h, a), p in score_matrix.items() if h > a)
    draw = sum(p for (h, a), p in score_matrix.items() if h == a)
    away_win = sum(p for (h, a), p in score_matrix.items() if h < a)
    return {"home_win": home_win, "draw": draw, "away_win": away_win}

def btts_prob(home_btts, away_btts):
    return round(home_btts * away_btts, 2)

def over_under_probs(score_matrix, threshold=2.5):
    over = sum(p for (h, a), p in score_matrix.items() if h + a > threshold)
    under = sum(p for (h, a), p in score_matrix.items() if h + a <= threshold)
    return {"over": over, "under": under}

def expected_value(prob, odds):
    return round((prob * odds) - 1, 2)

def build_parlay(bets, max_legs=3):
    sorted_bets = sorted(bets, key=lambda x: x[1], reverse=True)[:max_legs]
    combined_odds = np.prod([1 + ev for _, ev in sorted_bets])
    return sorted_bets, round(combined_odds, 2)

def simulate_parlay(bets, runs=10000):
    win_count = 0
    for _ in range(runs):
        result = all(np.random.rand() < (ev / (1 + ev)) for _, ev in bets)
        win_count += result
    win_rate = win_count / runs
    payout = np.prod([1 + ev for _, ev in bets])
    expected_return = round(win_rate * payout, 2)
    return round(win_rate, 2), expected_return

def predict_match(data):
    home_form_factor = decay_weighted_form_score(data["home_form"])
    away_form_factor = decay_weighted_form_score(data["away_form"])
    home_recent_rate = recent_goal_rate(data["home_goals_scored"])
    away_recent_rate = recent_goal_rate(data["away_goals_scored"])

    home_avg = (data["home_avg_goals"] + home_recent_rate) / 2 * (0.8 + 0.4 * home_form_factor)
    away_avg = (data["away_avg_goals"] + away_recent_rate) / 2 * (0.8 + 0.4 * away_form_factor)

    home_avg *= normalize_goals(data["home_avg_goals"], data["league_avg_goals"])
    away_avg *= normalize_goals(data["away_avg_goals"], data["league_avg_goals"])

    if data["use_h2h_bias"]:
        away_avg *= 1.1

    score_matrix = simulate_score_probs(home_avg, away_avg)
    outcomes = outcome_probs(score_matrix)
    btts = btts_prob(data["home_btts"], data["away_btts"])
    ou = over_under_probs(score_matrix)

    return {
        "score_probs": score_matrix,
        "outcomes": outcomes,
        "btts_yes_prob": btts,
        "over_under_2_5": ou
    }
