def weighted_avg(goals, weights=[0.5, 0.3, 0.2]):
    return sum(g * w for g, w in zip(goals[-3:], weights))
