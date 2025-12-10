STRATEGY_NAME = "Trend_Prob_Predictor"

def init_state():
    return {"last_att": [], "p_go": 0.6, "last_payoff": 0}

def decide(round_index, attendance_history, capacity, n_players, state):
    import random
    # Moving average prediction
    if len(attendance_history) >= 3:
        pred = 0.5*attendance_history[-1] + 0.3*attendance_history[-2] + 0.2*attendance_history[-3]
    elif attendance_history:
        pred = attendance_history[-1]
    else:
        pred = 0

    # Base probability
    p_go = 0.6 if pred < capacity else 0.3

    # Adjust probability based on last payoff
    if state["last_payoff"] > 0:
        p_go = min(1.0, p_go + 0.1)
    elif state["last_payoff"] < 0:
        p_go = max(0.0, p_go - 0.1)

    state["p_go"] = p_go
    return 1 if random.random() < p_go else 0

def update_state(round_index, attendance_history, capacity, n_players, state, my_action, my_payoff):
    state["last_payoff"] = my_payoff
    if len(attendance_history) > 0:
        state["last_att"].append(attendance_history[-1])
        if len(state["last_att"]) > 3:
            state["last_att"].pop(0)
