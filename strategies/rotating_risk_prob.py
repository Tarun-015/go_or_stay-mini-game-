STRATEGY_NAME = "Rotating_Risk_Prob"

def init_state():
    return {"p_go": 0.5, "last_att": 0, "rotation": 0}

def decide(round_index, attendance_history, capacity, n_players, state):
    import random
    last_att = attendance_history[-1] if attendance_history else 0
    # Risk factor
    risk = last_att / capacity if capacity > 0 else 0
    p_go = max(0.1, min(0.9, 1.0 - risk))

    # Rotation to prevent predictability
    if state["rotation"] % 2 == 0:
        p_go = min(1.0, p_go + 0.1)
    else:
        p_go = max(0.0, p_go - 0.1)

    state["p_go"] = p_go
    return 1 if random.random() < p_go else 0

def update_state(round_index, attendance_history, capacity, n_players, state, my_action, my_payoff):
    state["last_att"] = attendance_history[-1] if attendance_history else 0
    state["rotation"] += 1
