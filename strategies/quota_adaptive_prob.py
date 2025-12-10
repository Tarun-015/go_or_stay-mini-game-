STRATEGY_NAME = "Quota_Adaptive_Prob"

def init_state():
    return {"go_count": 0, "p_go": 0.5, "last_payoff": 0}

def decide(round_index, attendance_history, capacity, n_players, state):
    import random
    max_go = round_index * capacity / n_players
    p_go = max(0.0, (max_go - state["go_count"]) / max(1, max_go))

    # Adjust based on last payoff
    if state["last_payoff"] > 0:
        p_go = min(1.0, p_go + 0.1)
    elif state["last_payoff"] < 0:
        p_go = max(0.0, p_go - 0.1)

    state["p_go"] = p_go
    return 1 if random.random() < p_go else 0

def update_state(round_index, attendance_history, capacity, n_players, state, my_action, my_payoff):
    state["last_payoff"] = my_payoff
    state["go_count"] += my_action
