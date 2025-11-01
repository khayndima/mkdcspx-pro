def get_league_bias(league):
    bias_map = {
        "Azadegan": 2.4,
        "Jordan 1st": 2.6,
        "U23 Qatar": 3.0,
        "Kosovo Superliga": 2.5,
        "Sodra Gotaland": 2.8
    }
    return bias_map.get(league, 2.5)
