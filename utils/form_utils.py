def decay_weighted_form_score(results):
    weights = {"W": 3, "D": 1, "L": 0}
    decay = [0.4, 0.25, 0.2, 0.1, 0.05]
    score = sum(weights.get(r.strip(), 0) * decay[i] for i, r in enumerate(results))
    return round(score / sum(decay) / 3, 2)
