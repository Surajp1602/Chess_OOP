from src.pieces import Piece

class Board:
    def __init__(self):
        self.grid = [[None for _ in range(8)] for _ in range(8)]

    def place_piece(self, piece: Piece):
        r, c = piece.position
        self.grid[r][c] = piece

    def remove_piece(self, position: tuple):
        r, c = position
        self.grid[r][c] = None

    def move_piece(self, piece: Piece, new_position: tuple):
        sr, sc = piece.position
        tr, tc = new_position
        captured = self.grid[tr][tc]
        self.grid[sr][sc] = None
        piece.position = (tr, tc)
        self.grid[tr][tc] = piece
        return captured

    def is_empty(self, position: tuple) -> bool:
        r, c = position
        return self.grid[r][c] is None

    def find_king(self, color: str):
        for r in range(8):
            for c in range(8):
                p = self.grid[r][c]
                if p and p.__class__.__name__ == 'King' and p.color == color:
                    return (r, c)
        return None

    def clone(self):
        from src.pieces import Pawn, Rook, Knight, Bishop, Queen, King
        new_board = Board()
        for r in range(8):
            for c in range(8):
                p = self.grid[r][c]
                if p:
                    cls = p.__class__
                    new_p = cls(p.color, (r, c))
                    new_board.grid[r][c] = new_p
        return new_board

    def display_ascii(self):
        print("  A B C D E F G H")
        for r in range(8):
            row_str = f"{8 - r} "
            for c in range(8):
                p = self.grid[r][c]
                row_str += (str(p) if p else '.') + ' '
            row_str += f"{8 - r}"
            print(row_str)
        print("  A B C D E F G H")
