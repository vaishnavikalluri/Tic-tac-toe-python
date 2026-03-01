class TicTacToeLogic:
    def __init__(self):
        self.board = [""] * 9
        self.player = "X"
        self.computer = "O"

    def reset(self):
        self.board = [""] * 9

    def make_move(self, index, player):
        if self.board[index] == "":
            self.board[index] = player
            return True
        return False

    def check_winner(self, player, board=None):
        if board is None:
            board = self.board
            
        win_conditions = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8], # Horizontal
            [0, 3, 6], [1, 4, 7], [2, 5, 8], # Vertical
            [0, 4, 8], [2, 4, 6]            # Diagonal
        ]
        for cond in win_conditions:
            if all(board[i] == player for i in cond):
                return cond
        return None

    def is_draw(self):
        return "" not in self.board

    def minimax(self, board, depth, is_maximizing):
        if self.check_winner(self.computer, board):
            return 10.0 - depth
        if self.check_winner(self.player, board):
            return depth - 10.0
        if "" not in board:
            return 0.0

        if is_maximizing:
            best_val = -1000.0
            for i in range(9):
                if board[i] == "":
                    board[i] = self.computer
                    score = float(self.minimax(board, depth + 1, False))
                    board[i] = ""
                    best_val = max(score, best_val)
            return best_val
        else:
            best_val = 1000.0
            for i in range(9):
                if board[i] == "":
                    board[i] = self.player
                    score = float(self.minimax(board, depth + 1, True))
                    board[i] = ""
                    best_val = min(score, best_val)
            return best_val

    def get_best_move(self):
        best_score = -1000.0
        move = -1
        
        for i in range(9):
            if self.board[i] == "":
                self.board[i] = self.computer
                score = float(self.minimax(self.board, 0, False))
                self.board[i] = ""
                if score > best_score:
                    best_score = score
                    move = i
        return move
