STRATEGY_NAME = "Anti_Crowd_Oscillator"

def init_state():
    return {"last_att": 0, "last_action": 0, "p_go": 0.5}

def decide(round_index, attendance_history, capacity, n_players, state):
    import random
    # Adjust probability based on last attendance
    last_att = attendance_history[-1] if attendance_history else 0
    p_go = 0.8 if last_att < capacity else 0.2

    # Oscillation
    if state["last_action"] == 1:
        p_go *= 0.5

    state["p_go"] = p_go
    return 1 if random.random() < p_go else 0

def update_state(round_index, attendance_history, capacity, n_players, state, my_action, my_payoff):
    state["last_action"] = my_action
    state["last_att"] = attendance_history[-1] if attendance_history else 0
