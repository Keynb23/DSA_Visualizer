# utils/frames.py

def make_frame(step, description, state, pointers=None, highlight=None):
    return {
        "step": step,
        "description": description,
        "state": state,
        "pointers": pointers or {},
        "highlight": highlight or []
    }
