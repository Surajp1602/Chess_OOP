# Chess Game - Python OOP with Pygame GUI

## Overview
This project is a fully object-oriented chess game implemented in Python with a Pygame graphical user interface (GUI). It supports standard chess rules, player turns, move validation, capturing pieces, and core game logic including check and checkmate detection.

## Features
- Clear OOP design with separation of concerns
- Playable GUI with highlights for selected pieces and valid moves
- Check and checkmate detection with visual alerts
- Verbose piece names to improve clarity
- Unit testing of game logic with Python’s `unittest` module
- Easy setup using standard Python packages


## Project Structure
chess_game/
│
├── src/ # Core source code modules
│ ├── pieces.py # Chess piece classes (Pawn, Rook, Knight, Bishop, Queen, King)
│ ├── board.py # Board and piece position management
│ ├── player.py # Player management
│ ├── move.py # Move representation
│ ├── game.py # Main game logic, rules, turn management
│ ├── gui.py # Pygame GUI implementation
│
├── assets/ # Chess piece images with descriptive names
│
├── tests/ # Unit tests for game validation
│ ├── test_game.py
│
├── resize_image.py # For resizing images
├── run.py # Entry point to start the game
├── README.md # This file gives detail explanation for the user
├── requirements.txt # Required Python packages
└── .gitignore # Recommended ignores

## Installation

1. Clone the repository:
Clone this repository
cd chess_game


2. Install dependencies:
pip install -r requirements.txt


3. Download chess piece images and place them inside the `assets/` folder. The images should be named:

- `white_pawn.png`, `white_rook.png`, `white_knight.png`, `white_bishop.png`, `white_queen.png`, `white_king.png`
- `black_pawn.png`, `black_rook.png`, `black_knight.png`, `black_bishop.png`, `black_queen.png`, `black_king.png`

-Recommended sources to obtain free images include [Wikimedia Chess Pieces](https://commons.wikimedia.org/wiki/Category:SVG_chess_pieces).

## Usage

Run the game with:

python run.py

Controls:
- Click on a piece to select it; valid moves highlight on the board.
- Click on a highlighted square to move the piece.
- Press `Esc` to deselect a piece.
- The GUI highlights when a player is in check.
- The game announces a checkmate with a popup.

## Testing

Run unit tests with:

python -m unittest discover tests

- Tests cover move validation, check detection, and basic game scenarios.

## License

Specify your license here—for example, MIT License.

## Contribution

Contributions are welcome! Please fork the repo and submit pull requests.