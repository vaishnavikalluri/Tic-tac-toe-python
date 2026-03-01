import tkinter as tk

from engine import TicTacToeLogic
from theme import (
    BG_COLOR, WINDOW_SIZE, TITLE_FONT, STATUS_FONT,
    LABEL_COLOR, CANVAS_SIZE, LINE_COLOR, GRID_LINE_WIDTH,
    X_COLOR, O_COLOR, SYMBOL_FONT, BUTTON_FONT,
    WIN_LINE_WIDTH, TEXT_COLOR
)

class TicTacToeApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Tic-Tac-Toe")
        self.root.geometry(WINDOW_SIZE)
        self.root.resizable(False, False)
        self.root.configure(bg=BG_COLOR)

        self.logic = TicTacToeLogic()
        self.game_over = False
        self.waiting_for_computer = False
        
        # UI Elements
        self.main_container = tk.Frame(self.root, bg=BG_COLOR)
        self.main_container.pack(expand=True, fill="both", padx=10, pady=10)

        self.title_label = tk.Label(
            self.main_container, text="Tic-Tac-Toe", font=TITLE_FONT,
            bg=BG_COLOR, fg=TEXT_COLOR
        )
        self.title_label.pack(pady=5)

        self.status_label = tk.Label(
            self.main_container, text="Your Turn (X)", font=STATUS_FONT,
            bg=BG_COLOR, fg=LABEL_COLOR
        )
        self.status_label.pack(pady=2)

        # Canvas for the Grid
        self.cell_size = CANVAS_SIZE // 3
        self.grid_canvas = tk.Canvas(
            self.main_container, width=CANVAS_SIZE, height=CANVAS_SIZE,
            bg="white", highlightthickness=1, highlightbackground=LINE_COLOR,
            borderwidth=0
        )
        self.grid_canvas.pack(pady=10)
        self.draw_grid()
        self.grid_canvas.bind("<Button-1>", self.on_canvas_click)

        # Reset Button
        self.reset_btn = tk.Button(
            self.main_container, text="Reset Game", font=BUTTON_FONT,
            command=self.reset_game
        )
        self.reset_btn.pack(pady=10)

    def draw_grid(self):
        for i in range(1, 3):
            pos = i * self.cell_size
            self.grid_canvas.create_line(pos, 0, pos, CANVAS_SIZE, fill=LINE_COLOR, width=GRID_LINE_WIDTH)
            self.grid_canvas.create_line(0, pos, CANVAS_SIZE, pos, fill=LINE_COLOR, width=GRID_LINE_WIDTH)

    def on_canvas_click(self, event):
        if self.game_over or self.waiting_for_computer:
            return
        
        col = event.x // self.cell_size
        row = event.y // self.cell_size
        index = row * 3 + col
        
        if 0 <= index < 9:
            self.process_move(index)

    def process_move(self, index):
        if self.logic.make_move(index, self.logic.player) and not self.game_over:
            self.draw_symbol(index, self.logic.player)
            
            winner = self.logic.check_winner(self.logic.player)
            if winner:
                self.end_game("You Win!", winner)
            elif self.logic.is_draw():
                self.end_game("It's a Draw!")
            else:
                self.status_label.config(text="Computer is thinking...")
                self.waiting_for_computer = True
                self.root.after(500, self.computer_move)

    def computer_move(self):
        if self.game_over:
            return
            
        move = self.logic.get_best_move()
        if move != -1:
            self.logic.make_move(move, self.logic.computer)
            self.draw_symbol(move, self.logic.computer)
            
            winner = self.logic.check_winner(self.logic.computer)
            if winner:
                self.end_game("Computer Wins!", winner)
            elif self.logic.is_draw():
                self.end_game("It's a Draw!")
            else:
                self.status_label.config(text="Your Turn (X)")
                self.waiting_for_computer = False

    def draw_symbol(self, index, player):
        row, col = index // 3, index % 3
        x = col * self.cell_size + self.cell_size // 2
        y = row * self.cell_size + self.cell_size // 2
        color = X_COLOR if player == "X" else O_COLOR
        
        self.grid_canvas.create_text(
            x, y, text=player, font=SYMBOL_FONT, 
            fill=color, tags=f"cell_{index}"
        )

    def end_game(self, result, winning_path=None):
        self.game_over = True
        self.status_label.config(text=result, fg=TEXT_COLOR)
        if winning_path:
            self.draw_winning_line(winning_path)

    def draw_winning_line(self, path):
        row1, col1 = path[0] // 3, path[0] % 3
        row2, col2 = path[-1] // 3, path[-1] % 3
        x1, y1 = col1 * self.cell_size + self.cell_size // 2, row1 * self.cell_size + self.cell_size // 2
        x2, y2 = col2 * self.cell_size + self.cell_size // 2, row2 * self.cell_size + self.cell_size // 2
        color = X_COLOR if self.logic.board[path[0]] == "X" else O_COLOR
        self.grid_canvas.create_line(x1, y1, x2, y2, fill=color, width=WIN_LINE_WIDTH, capstyle="round", tags="winline")

    def reset_game(self):
        self.logic.reset()
        self.game_over = False
        self.grid_canvas.delete("all")
        self.draw_grid()
        self.waiting_for_computer = False
        self.status_label.config(text="Your Turn (X)", fg=LABEL_COLOR)

if __name__ == "__main__":
    print("Starting Tic-Tac-Toe...")
    root = tk.Tk()
    app = TicTacToeApp(root)
    root.mainloop()
