def grade_easy(action):
    return 1.0 if action.chosen_slot == 0 else 0.0

def grade_medium(action):
    return 1.0 if action.chosen_slot < 2 else 0.5

def grade_hard(action):
    return 1.0 if action.chosen_slot == 0 else 0.2