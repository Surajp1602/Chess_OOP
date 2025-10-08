from abc import ABC, abstractmethod

class Piece(ABC):
    def __init__(self, color: str, position: tuple):
        assert color in ("white", "black")
        self.color = color
        self.position = position  # (row, col)

    @abstractmethod
    def valid_moves(self, board):
        """Return list of valid coordinates this piece can move to ignoring checks."""
        pass

    def is_opponent(self, other):
        return other is not None and other.color != self.color

    def __str__(self):
        return f"{self.color.title()} {self.__class__.__name__}"

class Pawn(Piece):
    def valid_moves(self, board):
        moves = []
        row, col = self.position
        direction = -1 if self.color == "white" else 1
        # forward
        fr = row + direction
        if 0 <= fr < 8:
            if board.is_empty((fr, col)):
                moves.append((fr, col))
                # first double step
                start = 6 if self.color == "white" else 1
                if row == start:
                    dr2 = fr + direction
                    if 0 <= dr2 < 8 and board.is_empty((dr2, col)):
                        moves.append((dr2, col))
        # captures
        for dc in (-1,1):
            c = col + dc
            if 0 <= c < 8:
                target = board.grid[fr][c]
                if target and self.is_opponent(target):
                    moves.append((fr, c))
        return moves

class Rook(Piece):
    def valid_moves(self, board):
        moves = []
        row, col = self.position
        directions = [(-1,0), (1,0), (0,-1), (0,1)]
        for dr, dc in directions:
            r, c = row + dr, col + dc
            while 0 <= r < 8 and 0 <= c < 8:
                if board.is_empty((r,c)):
                    moves.append((r,c))
                else:
                    if self.is_opponent(board.grid[r][c]):
                        moves.append((r,c))
                    break
                r += dr
                c += dc
        return moves

class Knight(Piece):
    def valid_moves(self, board):
        moves = []
        row, col = self.position
        offsets = [(2,1),(2,-1),(-2,1),(-2,-1),(1,2),(1,-2),(-1,2),(-1,-2)]
        for dr, dc in offsets:
            r, c = row + dr, col + dc
            if 0 <= r < 8 and 0 <= c < 8:
                if board.is_empty((r,c)) or self.is_opponent(board.grid[r][c]):
                    moves.append((r,c))
        return moves

class Bishop(Piece):
    def valid_moves(self, board):
        moves = []
        row, col = self.position
        directions = [(-1,-1), (-1,1), (1,-1), (1,1)]
        for dr, dc in directions:
            r, c = row + dr, col + dc
            while 0 <= r < 8 and 0 <= c < 8:
                if board.is_empty((r,c)):
                    moves.append((r,c))
                else:
                    if self.is_opponent(board.grid[r][c]):
                        moves.append((r,c))
                    break
                r += dr
                c += dc
        return moves

class Queen(Piece):
    def valid_moves(self, board):
        moves = Rook(self.color, self.position).valid_moves(board)
        moves += Bishop(self.color, self.position).valid_moves(board)
        return list(set(moves))

class King(Piece):
    def valid_moves(self, board):
        moves = []
        row, col = self.position
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                r, c = row + dr, col + dc
                if 0 <= r < 8 and 0 <= c < 8:
                    if board.is_empty((r,c)) or self.is_opponent(board.grid[r][c]):
                        moves.append((r,c))
        return moves
