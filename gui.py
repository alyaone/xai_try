import tkinter as tk
import chess
from engine import analyze_position, close_engine
from xai_features import extract_features
from xai_explainer import generate_feature_explanation

SQUARE_SIZE = 70
LIGHT = "#F0D9B5"
DARK = "#B58863"
HIGHLIGHT = "#A9A9A9"
MOVE_HINT = "#90EE90"


class ChessGUI:

    def __init__(self, root):
        self.root = root
        self.root.title("Simple XAI Chess")

        self.board = chess.Board()
        self.selected_square = None
        self.move_number = 1  # numbering PGN

        self.canvas = tk.Canvas(root, width=8*SQUARE_SIZE, height=8*SQUARE_SIZE)
        self.canvas.pack()

        self.info_label = tk.Label(
            root,
            text="Welcome to XAI Chess",
            font=("Arial", 12),
            justify="left"
        )
        self.info_label.pack(pady=10)

        self.canvas.bind("<Button-1>", self.on_click)

        self.draw_all()

    # ========================
    # DRAWING FUNCTIONS
    # ========================

    def draw_all(self):
        self.draw_board()
        self.highlight_selection()
        self.highlight_legal_moves()
        self.draw_pieces()

    def draw_board(self):
        self.canvas.delete("square")
        for row in range(8):
            for col in range(8):
                color = LIGHT if (row + col) % 2 == 0 else DARK
                self.canvas.create_rectangle(
                    col*SQUARE_SIZE,
                    row*SQUARE_SIZE,
                    (col+1)*SQUARE_SIZE,
                    (row+1)*SQUARE_SIZE,
                    fill=color,
                    tags="square"
                )

    def draw_pieces(self):
        self.canvas.delete("piece")
        for square in chess.SQUARES:
            piece = self.board.piece_at(square)
            if piece:
                row = 7 - chess.square_rank(square)
                col = chess.square_file(square)
                self.canvas.create_text(
                    col*SQUARE_SIZE + SQUARE_SIZE//2,
                    row*SQUARE_SIZE + SQUARE_SIZE//2,
                    text=piece.symbol(),
                    font=("Arial", 28),
                    tags="piece"
                )

    def highlight_selection(self):
        if self.selected_square is not None:
            row = 7 - chess.square_rank(self.selected_square)
            col = chess.square_file(self.selected_square)
            self.canvas.create_rectangle(
                col*SQUARE_SIZE,
                row*SQUARE_SIZE,
                (col+1)*SQUARE_SIZE,
                (row+1)*SQUARE_SIZE,
                fill=HIGHLIGHT,
                stipple="gray25"
            )

    def highlight_legal_moves(self):
        if self.selected_square is None:
            return

        for move in self.board.legal_moves:
            if move.from_square == self.selected_square:
                row = 7 - chess.square_rank(move.to_square)
                col = chess.square_file(move.to_square)
                self.canvas.create_oval(
                    col*SQUARE_SIZE + 20,
                    row*SQUARE_SIZE + 20,
                    col*SQUARE_SIZE + SQUARE_SIZE - 20,
                    row*SQUARE_SIZE + SQUARE_SIZE - 20,
                    fill=MOVE_HINT
                )

    # ========================
    # CLICK HANDLER
    # ========================

    def on_click(self, event):
        col = event.x // SQUARE_SIZE
        row = event.y // SQUARE_SIZE

        if col < 0 or col > 7 or row < 0 or row > 7:
            return

        square = chess.square(col, 7 - row)

        # ==========================
        # Select piece
        # ==========================
        if self.selected_square is None:
            piece = self.board.piece_at(square)
            if piece and piece.color == self.board.turn:
                self.selected_square = square

        # ==========================
        # Execute move
        # ==========================
        else:
            move = chess.Move(self.selected_square, square)

            if move not in self.board.legal_moves:
                move = chess.Move(self.selected_square, square, promotion=chess.QUEEN)

            if move in self.board.legal_moves:

                # 1. SAN user move
                san_move = self.board.san(move)

                # 2. Engine eval & best move (sebelum move dimainkan)
                evaluation, best_move_san = analyze_position(self.board)

                # 3. Extract features before move
                before_features = extract_features(self.board)

                # 4. Push move
                self.board.push(move)

                # 5. Extract features after move
                after_features = extract_features(self.board)

                feature_explanation = generate_feature_explanation(
                    before_features,
                    after_features
                )

                reasons_line = feature_explanation.replace("\n", ", ")

                # ==========================
                # PRINT PGN STYLE
                # ==========================
                if self.board.turn == chess.BLACK:
                    print(f"{self.move_number}. {san_move} "
                          f"(eval={evaluation} | reasons={reasons_line} | best={best_move_san})")
                else:
                    print(f"{self.move_number}... {san_move} "
                          f"(eval={evaluation} | reasons={reasons_line} | best={best_move_san})")
                    self.move_number += 1

                # Update GUI label
                final_text = (
                    f"{san_move}\n\n"
                    f"Eval: {evaluation}\n"
                    f"Best: {best_move_san}\n\n"
                    f"{feature_explanation}"
                )

                self.info_label.config(text=final_text)

            self.selected_square = None

        self.draw_all()

    # ========================
    # CLOSE HANDLER
    # ========================

    def on_close(self):
        close_engine()
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = ChessGUI(root)
    root.protocol("WM_DELETE_WINDOW", app.on_close)
    root.mainloop()