def detect_phase(board):
    pieces = len(board.piece_map())
    if pieces > 20:
        return "Opening"
    elif pieces > 10:
        return "Middlegame"
    else:
        return "Endgame"

def recommend_plan(features, phase):
    if features["material"] > 1 and phase == "Endgame":
        return "Simplify position to convert material advantage."
    elif features["material"] > 0:
        return "Trade pieces and reduce counterplay."
    elif features["center_control"] > 1:
        return "Increase pressure in the center."
    else:
        return "Improve piece activity."