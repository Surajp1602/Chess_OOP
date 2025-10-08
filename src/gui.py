import pygame
from src.game import Game

class ChessGUI:
    SQ_SIZE = 80
    WIDTH, HEIGHT = 8 * SQ_SIZE, 8 * SQ_SIZE

    LIGHT_COLOR = (240, 217, 181)
    DARK_COLOR = (181, 136, 99)
    CHECK_COLOR = (255, 0, 0)

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption("Chess Game")
        self.game = Game()
        self.selected = None
        self.moves = []
        self.font = pygame.font.SysFont(None, 30)
        self.load_images()

    def load_images(self):
        self.images = {}
        pieces = ["white_pawn","white_knight","white_bishop","white_rook","white_queen","white_king",
                  "black_pawn","black_knight","black_bishop","black_rook","black_queen","black_king"]
        for piece in pieces:
            self.images[piece] = pygame.image.load(f"assets/{piece}.png")

    def draw_board(self):
        for r in range(8):
            for c in range(8):
                color = self.LIGHT_COLOR if (r + c) % 2 == 0 else self.DARK_COLOR
                pygame.draw.rect(self.screen, color, pygame.Rect(c*self.SQ_SIZE, r*self.SQ_SIZE, self.SQ_SIZE, self.SQ_SIZE))

    def draw_pieces(self):
        for r in range(8):
            for c in range(8):
                piece = self.game.board.grid[r][c]
                if piece:
                    key = f"{piece.color}_{piece.__class__.__name__.lower()}"
                    img = self.images.get(key)
                    if img:
                        self.screen.blit(img, (c*self.SQ_SIZE, r*self.SQ_SIZE))

    def highlight_squares(self):
        if self.selected:
            r, c = self.selected.position
            pygame.draw.rect(self.screen, (0, 255, 0), pygame.Rect(c*self.SQ_SIZE, r*self.SQ_SIZE, self.SQ_SIZE, self.SQ_SIZE), 4)
            for move in self.moves:
                mr, mc = move
                pygame.draw.rect(self.screen, (0, 0, 255), pygame.Rect(mc*self.SQ_SIZE, mr*self.SQ_SIZE, self.SQ_SIZE, self.SQ_SIZE), 4)

    def highlight_check(self):
        color = self.game.players[self.game.turn].color
        if self.game.is_in_check(color):
            king_pos = self.game.board.find_king(color)
            if king_pos:
                r, c = king_pos
                pygame.draw.rect(self.screen, self.CHECK_COLOR, pygame.Rect(c*self.SQ_SIZE, r*self.SQ_SIZE, self.SQ_SIZE, self.SQ_SIZE), 5)

    def draw(self):
        self.draw_board()
        self.highlight_check()
        self.draw_pieces()
        self.highlight_squares()
        color = "White" if self.game.turn == 0 else "Black"
        text_surface = self.font.render(f"{color}'s Turn", True, (0, 0, 0))
        self.screen.blit(text_surface, (10, 10))

    def mainloop(self):
        running = True
        clock = pygame.time.Clock()
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()
                    col = pos[0] // self.SQ_SIZE
                    row = pos[1] // self.SQ_SIZE
                    piece = self.game.board.grid[row][col]
                    if self.selected:
                        if (row, col) in self.moves:
                            self.game.make_move(self.selected, (row, col))
                            if self.game.is_checkmate(self.game.players[self.game.turn].color):
                                self.show_checkmate_popup()
                            self.selected = None
                            self.moves = []
                        elif piece and piece.color == self.game.players[self.game.turn].color:
                            self.selected = piece
                            self.moves = piece.valid_moves(self.game.board)
                        else:
                            self.selected = None
                            self.moves = []
                    else:
                        if piece and piece.color == self.game.players[self.game.turn].color:
                            self.selected = piece
                            self.moves = piece.valid_moves(self.game.board)
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.selected = None
                        self.moves = []

            self.draw()
            pygame.display.flip()
            clock.tick(60)
        pygame.quit()

    def show_checkmate_popup(self):
        color = "White" if self.game.turn == 1 else "Black"
        popup = pygame.Surface((400, 200))
        popup.fill((200, 200, 200))
        font = pygame.font.SysFont(None, 45)
        text = font.render(f"Checkmate! {color} wins!", True, (0, 0, 0))
        popup.blit(text, (50, 80))
        self.screen.blit(popup, (200, 300))
        pygame.display.flip()
        pygame.time.wait(3000)
