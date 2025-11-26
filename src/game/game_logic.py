"""
Game logic module for Tic Tac Toe.
Handles win detection, game state management, and rule validation.
"""
from enum import Enum
from typing import List, Optional, Tuple
from .board import Board


class GameState(Enum):
    """Enumeration for different game states."""
    PLAYING = "playing"
    X_WINS = "x_wins"
    O_WINS = "o_wins"
    DRAW = "draw"


class GameLogic:
    """
    Core game logic for Tic Tac Toe.
    
    Handles win detection, game state evaluation, and rule validation.
    """
    
    @staticmethod
    def check_winner(board: Board) -> Optional[str]:
        """
        Check if there's a winner on the board.
        
        Args:
            board: The game board to check
            
        Returns:
            Optional[str]: Winner symbol ('X' or 'O') or None if no winner
        """
        # Check rows
        for row in range(Board.SIZE):
            if GameLogic._check_line([board.get_symbol(row, col) 
                                    for col in range(Board.SIZE)]):
                return board.get_symbol(row, 0)
        
        # Check columns
        for col in range(Board.SIZE):
            if GameLogic._check_line([board.get_symbol(row, col) 
                                    for row in range(Board.SIZE)]):
                return board.get_symbol(0, col)
        
        # Check main diagonal (top-left to bottom-right)
        if GameLogic._check_line([board.get_symbol(i, i) 
                                for i in range(Board.SIZE)]):
            return board.get_symbol(0, 0)
        
        # Check anti-diagonal (top-right to bottom-left)
        if GameLogic._check_line([board.get_symbol(i, Board.SIZE - 1 - i) 
                                for i in range(Board.SIZE)]):
            return board.get_symbol(0, Board.SIZE - 1)
        
        return None
    
    @staticmethod
    def _check_line(line: List[Optional[str]]) -> bool:
        """
        Check if a line (row, column, or diagonal) has three in a row.
        
        Args:
            line: List of symbols in the line
            
        Returns:
            bool: True if line has three identical non-None symbols
        """
        if len(line) != Board.SIZE:
            return False
        
        first_symbol = line[0]
        if first_symbol is None:
            return False
            
        return all(symbol == first_symbol for symbol in line)
    
    @staticmethod
    def is_draw(board: Board) -> bool:
        """
        Check if the game is a draw.
        
        Args:
            board: The game board to check
            
        Returns:
            bool: True if game is a draw (board full with no winner)
        """
        return board.is_full() and GameLogic.check_winner(board) is None
    
    @staticmethod
    def get_game_state(board: Board) -> GameState:
        """
        Get the current game state.
        
        Args:
            board: The game board to evaluate
            
        Returns:
            GameState: Current state of the game
        """
        winner = GameLogic.check_winner(board)
        
        if winner == 'X':
            return GameState.X_WINS
        elif winner == 'O':
            return GameState.O_WINS
        elif GameLogic.is_draw(board):
            return GameState.DRAW
        else:
            return GameState.PLAYING
    
    @staticmethod
    def is_game_over(board: Board) -> bool:
        """
        Check if the game is over.
        
        Args:
            board: The game board to check
            
        Returns:
            bool: True if game is over (win or draw)
        """
        return GameLogic.get_game_state(board) != GameState.PLAYING
    
    @staticmethod
    def get_winning_line(board: Board) -> Optional[List[Tuple[int, int]]]:
        """
        Get the winning line coordinates if there's a winner.
        
        Args:
            board: The game board to check
            
        Returns:
            Optional[List[Tuple[int, int]]]: List of (row, col) tuples for winning line
        """
        winner = GameLogic.check_winner(board)
        if not winner:
            return None
        
        # Check rows
        for row in range(Board.SIZE):
            if GameLogic._check_line([board.get_symbol(row, col) 
                                    for col in range(Board.SIZE)]):
                return [(row, col) for col in range(Board.SIZE)]
        
        # Check columns
        for col in range(Board.SIZE):
            if GameLogic._check_line([board.get_symbol(row, col) 
                                    for row in range(Board.SIZE)]):
                return [(row, col) for row in range(Board.SIZE)]
        
        # Check main diagonal
        if GameLogic._check_line([board.get_symbol(i, i) 
                                for i in range(Board.SIZE)]):
            return [(i, i) for i in range(Board.SIZE)]
        
        # Check anti-diagonal
        if GameLogic._check_line([board.get_symbol(i, Board.SIZE - 1 - i) 
                                for i in range(Board.SIZE)]):
            return [(i, Board.SIZE - 1 - i) for i in range(Board.SIZE)]
        
        return None
    
    @staticmethod
    def evaluate_position(board: Board, maximizing_symbol: str) -> int:
        """
        Evaluate board position for AI algorithms.
        
        Args:
            board: The game board to evaluate
            maximizing_symbol: Symbol of the maximizing player
            
        Returns:
            int: Position evaluation score
        """
        winner = GameLogic.check_winner(board)
        
        if winner == maximizing_symbol:
            return 10
        elif winner is not None:  # Other player wins
            return -10
        else:
            return 0  # Draw or ongoing game
    
    @staticmethod
    def get_possible_moves(board: Board) -> List[Tuple[int, int]]:
        """
        Get all possible moves on the board.
        
        Args:
            board: The game board
            
        Returns:
            List[Tuple[int, int]]: List of (row, col) tuples for empty cells
        """
        return board.get_empty_cells()
    
    @staticmethod
    def simulate_move(board: Board, row: int, col: int, symbol: str) -> Board:
        """
        Simulate a move without modifying the original board.
        
        Args:
            board: Original game board
            row: Row for the move
            col: Column for the move
            symbol: Player symbol
            
        Returns:
            Board: New board with the move applied
        """
        new_board = board.copy()
        new_board.make_move(row, col, symbol)
        return new_board
    
    @staticmethod
    def format_game_result(state: GameState, player1_name: str, player2_name: str) -> str:
        """
        Format game result message.
        
        Args:
            state: Final game state
            player1_name: Name of player X
            player2_name: Name of player O
            
        Returns:
            str: Formatted result message
        """
        if state == GameState.X_WINS:
            return f"🎉 {player1_name} (X) wins!"
        elif state == GameState.O_WINS:
            return f"🎉 {player2_name} (O) wins!"
        elif state == GameState.DRAW:
            return "🤝 It's a draw!"
        else:
            return "Game in progress"