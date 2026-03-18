import chess

CENTER_SQUARES = [chess.D4, chess.E4, chess.D5, chess.E5]

PIECE_VALUES = {
    chess.PAWN: 1,
    chess.KNIGHT: 3,
    chess.BISHOP: 3,
    chess.ROOK: 5,
    chess.QUEEN: 9,
    chess.KING: 0
}

def evaluate_material(board):
    score = 0
    for piece_type in PIECE_VALUES:
        score += len(board.pieces(piece_type, chess.WHITE)) * PIECE_VALUES[piece_type]
        score -= len(board.pieces(piece_type, chess.BLACK)) * PIECE_VALUES[piece_type]
    return score

def evaluate_mobility(board):
    return len(list(board.legal_moves))

def evaluate_center_control(board):
    score = 0
    for square in CENTER_SQUARES:
        attackers_white = board.attackers(chess.WHITE, square)
        attackers_black = board.attackers(chess.BLACK, square)
        score += len(attackers_white)
        score -= len(attackers_black)
    return score

def extract_features(board):
    return {
        "material": evaluate_material(board),
        "mobility": evaluate_mobility(board),
        "center": evaluate_center_control(board)
    }