import chess
from engine import analyze_position
from xai_features import extract_features
from strategy_module import detect_phase, recommend_plan
from xai_explainer import generate_explanation
from gui import display_board

def main():
    board = chess.Board()

    while True:
        display_board(board)

        move_input = input("Enter your move (e.g., e2e4) or 'q': ")
        if move_input == 'q':
            break

        try:
            move = chess.Move.from_uci(move_input)
            if move in board.legal_moves:
                before_features = extract_features(board)
                board.push(move)

                best_move, score = analyze_position(board.fen())
                after_features = extract_features(board)
                phase = detect_phase(board)
                plan = recommend_plan(after_features, phase)

                explanation = generate_explanation(
                    best_move,
                    before_features,
                    after_features,
                    plan
                )

                print("\nEngine Evaluation:", score / 100 if score else "Mate")
                print(explanation)

            else:
                print("Illegal move.")
        except:
            print("Invalid input.")

if __name__ == "__main__":
    main()