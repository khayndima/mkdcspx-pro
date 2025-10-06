import numpy as np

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
