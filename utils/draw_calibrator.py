def calibrate_draw_prob(goal_expectancy):
    if goal_expectancy < 2.0:
        return 0.36
    elif goal_expectancy < 2.4:
        return 0.30
    else:
        return 0.24
