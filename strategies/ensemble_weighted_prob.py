STRATEGY_NAME = "Ensemble_Weighted_Prob"

def init_state():
    return {"last_att": [], "last_payoff": 0, "slope": 0, "p_go": 0.5}

def decide(round_index, attendance_history, capacity, n_players, state):
    import random
    # Moving average
    if len(attendance_history) >= 3:
        pred = 0.5*attendance_history[-1] + 0.3*attendance_history[-2] + 0.2*attendance_history[-3]
        state["slope"] = attendance_history[-1] - attendance_history[-2]
    elif attendance_history:
        pred = attendance_history[-1]
        state["slope"] = 0
    else:
        pred = 0
        state["slope"] = 0

    weight = 0.0
    if pred < capacity:
        weight += 0.5
    if state["slope"] < 0:
        weight += 0.3
    if state["last_payoff"] > 0:
        weight += 0.2

    state["p_go"] = min(1.0, weight)
    return 1 if random.random() < state["p_go"] else 0

def update_state(round_index, attendance_history, capacity, n_players, state, my_action, my_payoff):
    state["last_payoff"] = my_payoff
    if len(attendance_history) > 0:
        state["last_att"].append(attendance_history[-1])
        if len(state["last_att"]) > 3:
            state["last_att"].pop(0)
