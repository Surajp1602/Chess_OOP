class Move:
    def __init__(self, piece, start_pos, end_pos, captured=None):
        self.piece = piece
        self.start_pos = start_pos
        self.end_pos = end_pos
        self.captured = captured

    def __str__(self):
        return f"{self.piece} {self.start_pos} -> {self.end_pos}"
