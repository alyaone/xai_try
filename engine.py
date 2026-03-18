import chess
import chess.engine

ENGINE_PATH = r"C:\Users\Alyapresilis\Documents\Kuliah Elins\SKRIPSKUY\xai_try\stockfish-windows-x86-64-avx2\stockfish\stockfish-windows-x86-64-avx2.exe"

engine = chess.engine.SimpleEngine.popen_uci(ENGINE_PATH)

def analyze_position(board):
    result = engine.analyse(board, chess.engine.Limit(depth=15))
    score = result["score"].white()

    # Format evaluation
    if score.is_mate():
        evaluation = f"Mate in {score.mate()}"
    else:
        evaluation = f"{score.score()/100:.2f}"

    # Best move sebagai object
    best_move_obj = result["pv"][0]

    # Convert langsung ke SAN dari posisi ini
    best_move_san = board.san(best_move_obj)

    return evaluation, best_move_san


def close_engine():
    engine.quit()