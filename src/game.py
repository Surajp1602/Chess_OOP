from src.board import Board
from src.pieces import Pawn, Rook, Knight, Bishop, Queen, King
from src.player import Player
from src.move import Move

class Game:
    def __init__(self, player1_name='White', player2_name='Black'):
        self.board = Board()
        self.players = [Player(player1_name, 'white'), Player(player2_name, 'black')]
        self.turn = 0  # 0 means white to move; 1 means black to move
        self.move_history = []
        self.setup_pieces()

    def setup_pieces(self):
        # Pawns
        for c in range(8):
            wp = Pawn('white', (6, c))
            bp = Pawn('black', (1, c))
            self.board.place_piece(wp)
            self.board.place_piece(bp)
            self.players[0].add_piece(wp)
            self.players[1].add_piece(bp)
        # Rooks
        for c in (0, 7):
            wr = Rook('white', (7, c))
            br = Rook('black', (0, c))
            self.board.place_piece(wr)
            self.board.place_piece(br)
            self.players[0].add_piece(wr)
            self.players[1].add_piece(br)
        # Knights
        for c in (1, 6):
            wn = Knight('white', (7, c))
            bn = Knight('black', (0, c))
            self.board.place_piece(wn)
            self.board.place_piece(bn)
            self.players[0].add_piece(wn)
            self.players[1].add_piece(bn)
        # Bishops
        for c in (2, 5):
            wb = Bishop('white', (7, c))
            bb = Bishop('black', (0, c))
            self.board.place_piece(wb)
            self.board.place_piece(bb)
            self.players[0].add_piece(wb)
            self.players[1].add_piece(bb)
        # Queens
        wq = Queen('white', (7, 3))
        bq = Queen('black', (0, 3))
        self.board.place_piece(wq)
        self.board.place_piece(bq)
        self.players[0].add_piece(wq)
        self.players[1].add_piece(bq)
        # Kings
        wk = King('white', (7, 4))
        bk = King('black', (0, 4))
        self.board.place_piece(wk)
        self.board.place_piece(bk)
        self.players[0].add_piece(wk)
        self.players[1].add_piece(bk)

    def algebraic_to_pos(self, s: str):
        s = s.strip()
        col = ord(s[0].lower()) - ord('a')
        row = 8 - int(s[1])
        return (row, col)

    def pos_to_algebraic(self, pos):
        r, c = pos
        return f"{chr(c + ord('a'))}{8 - r}"

    def is_in_check(self, color: str) -> bool:
        king_pos = self.board.find_king(color)
        if not king_pos:
            return False
        for r in range(8):
            for c in range(8):
                p = self.board.grid[r][c]
                if p and p.color != color:
                    if king_pos in p.valid_moves(self.board):
                        return True
        return False

    def is_checkmate(self, color: str) -> bool:
        if not self.is_in_check(color):
            return False
        player = self.players[0 if color == 'white' else 1]
        for p in player.pieces:
            for move in p.valid_moves(self.board):
                board_copy = self.board.clone()
                piece_copy = board_copy.grid[p.position[0]][p.position[1]]
                board_copy.move_piece(piece_copy, move)
                game_copy = Game()
                game_copy.board = board_copy
                if not game_copy.is_in_check(color):
                    return False
        return True

    def make_move(self, piece, end_pos):
        captured = self.board.move_piece(piece, end_pos)
        if captured:
            opponent = self.players[0 if captured.color == 'white' else 1]
            opponent.remove_piece(captured)
        self.move_history.append(Move(piece, piece.position, end_pos, captured))
        self.turn = 1 - self.turn
