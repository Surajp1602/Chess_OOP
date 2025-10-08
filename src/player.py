class Player:
    def __init__(self, name: str, color: str):
        self.name = name
        self.color = color
        self.pieces = []

    def add_piece(self, piece):
        self.pieces.append(piece)

    def remove_piece(self, piece):
        if piece in self.pieces:
            self.pieces.remove(piece)
