"""
AI Player module for Tic Tac Toe.
Implements AI opponents with different difficulty levels using minimax algorithm.
"""
import random
from enum import Enum
from typing import Tuple, Optional
from .board import Board
from .player import Player, PlayerType
from .game_logic import GameLogic


class Difficulty(Enum):
    """AI difficulty levels."""
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


class AIPlayer(Player):
    """
    AI player implementation with different difficulty levels.
    
    Extends the base Player class with AI decision-making capabilities.
    """
    
    def __init__(self, name: str, symbol: str, difficulty: Difficulty):
        """
        Initialize AI player with specified difficulty.
        
        Args:
            name: AI player name
            symbol: Player symbol ('X' or 'O')
            difficulty: AI difficulty level
        """
        player_type_map = {
            Difficulty.EASY: PlayerType.AI_EASY,
            Difficulty.MEDIUM: PlayerType.AI_MEDIUM,
            Difficulty.HARD: PlayerType.AI_HARD
        }
        
        super().__init__(name, symbol, player_type_map[difficulty])
        self.difficulty = difficulty
    
    def get_move(self, board: Board) -> Tuple[int, int]:
        """
        Get the AI's move based on difficulty level.
        
        Args:
            board: Current game board
            
        Returns:
            Tuple[int, int]: (row, col) for the AI's move
            
        Raises:
            ValueError: If no valid moves available
        """
        empty_cells = board.get_empty_cells()
        if not empty_cells:
            raise ValueError("No valid moves available")
        
        if self.difficulty == Difficulty.EASY:
            return self._get_easy_move(board, empty_cells)
        elif self.difficulty == Difficulty.MEDIUM:
            return self._get_medium_move(board, empty_cells)
        else:  # HARD
            return self._get_hard_move(board)
    
    def _get_easy_move(self, board: Board, empty_cells: list) -> Tuple[int, int]:
        """
        Easy AI: Random moves with occasional strategic play.
        
        Args:
            board: Current game board
            empty_cells: List of available positions
            
        Returns:
            Tuple[int, int]: Selected move position
        """
        # 30% chance to make a strategic move, 70% random
        if random.random() < 0.3:
            # Try to win or block opponent
            strategic_move = self._find_strategic_move(board)
            if strategic_move:
                return strategic_move
        
        return random.choice(empty_cells)
    
    def _get_medium_move(self, board: Board, empty_cells: list) -> Tuple[int, int]:
        """
        Medium AI: Strategic moves with some randomness.
        
        Args:
            board: Current game board
            empty_cells: List of available positions
            
        Returns:
            Tuple[int, int]: Selected move position
        """
        # Always try strategic moves first
        strategic_move = self._find_strategic_move(board)
        if strategic_move:
            return strategic_move
        
        # Prefer center and corners
        preferred_moves = self._get_preferred_moves(empty_cells)
        if preferred_moves:
            return random.choice(preferred_moves)
        
        return random.choice(empty_cells)
    
    def _get_hard_move(self, board: Board) -> Tuple[int, int]:
        """
        Hard AI: Uses minimax algorithm for optimal play.
        
        Args:
            board: Current game board
            
        Returns:
            Tuple[int, int]: Optimal move position
        """
        _, best_move = self._minimax(board, True, self.symbol)
        return best_move
    
    def _find_strategic_move(self, board: Board) -> Optional[Tuple[int, int]]:
        """
        Find immediate win or block opponent win.
        
        Args:
            board: Current game board
            
        Returns:
            Optional[Tuple[int, int]]: Strategic move or None
        """
        # First, try to win
        win_move = self._find_winning_move(board, self.symbol)
        if win_move:
            return win_move
        
        # Then, try to block opponent
        opponent_symbol = 'O' if self.symbol == 'X' else 'X'
        block_move = self._find_winning_move(board, opponent_symbol)
        if block_move:
            return block_move
        
        return None
    
    def _find_winning_move(self, board: Board, symbol: str) -> Optional[Tuple[int, int]]:
        """
        Find a move that wins the game for the given symbol.
        
        Args:
            board: Current game board
            symbol: Symbol to find winning move for
            
        Returns:
            Optional[Tuple[int, int]]: Winning move or None
        """
        for row, col in board.get_empty_cells():
            test_board = board.copy()
            test_board.make_move(row, col, symbol)
            
            if GameLogic.check_winner(test_board) == symbol:
                return (row, col)
        
        return None
    
    def _get_preferred_moves(self, empty_cells: list) -> list:
        """
        Get preferred moves (center and corners).
        
        Args:
            empty_cells: List of available positions
            
        Returns:
            list: Filtered list of preferred positions
        """
        # Prefer center (1,1), then corners
        preferred_order = [(1, 1), (0, 0), (0, 2), (2, 0), (2, 2)]
        
        preferred_moves = []
        for pos in preferred_order:
            if pos in empty_cells:
                preferred_moves.append(pos)
        
        return preferred_moves
    
    def _minimax(self, board: Board, is_maximizing: bool, 
                maximizing_symbol: str, depth: int = 0) -> Tuple[int, Optional[Tuple[int, int]]]:
        """
        Minimax algorithm implementation for optimal AI play.
        
        Args:
            board: Current game board
            is_maximizing: True if maximizing player's turn
            maximizing_symbol: Symbol of the maximizing player
            depth: Current search depth
            
        Returns:
            Tuple[int, Optional[Tuple[int, int]]]: (score, best_move)
        """
        # Terminal state evaluation
        winner = GameLogic.check_winner(board)
        if winner == maximizing_symbol:
            return 10 - depth, None
        elif winner is not None:
            return depth - 10, None
        elif board.is_full():
            return 0, None
        
        best_move = None
        
        if is_maximizing:
            max_eval = float('-inf')
            current_symbol = maximizing_symbol
            
            for row, col in board.get_empty_cells():
                board.make_move(row, col, current_symbol)
                eval_score, _ = self._minimax(board, False, maximizing_symbol, depth + 1)
                board.undo_move(row, col)
                
                if eval_score > max_eval:
                    max_eval = eval_score
                    best_move = (row, col)
            
            return max_eval, best_move
        
        else:
            min_eval = float('inf')
            opponent_symbol = 'O' if maximizing_symbol == 'X' else 'X'
            
            for row, col in board.get_empty_cells():
                board.make_move(row, col, opponent_symbol)
                eval_score, _ = self._minimax(board, True, maximizing_symbol, depth + 1)
                board.undo_move(row, col)
                
                if eval_score < min_eval:
                    min_eval = eval_score
                    best_move = (row, col)
            
            return min_eval, best_move
    
    @classmethod
    def create_ai(cls, symbol: str, difficulty: Difficulty) -> 'AIPlayer':
        """
        Factory method to create AI players with appropriate names.
        
        Args:
            symbol: Player symbol ('X' or 'O')
            difficulty: AI difficulty level
            
        Returns:
            AIPlayer: Configured AI player instance
        """
        name_map = {
            Difficulty.EASY: "AI (Easy)",
            Difficulty.MEDIUM: "AI (Medium)",
            Difficulty.HARD: "AI (Hard)"
        }
        
        return cls(name_map[difficulty], symbol, difficulty)
    
    def __str__(self) -> str:
        """String representation of AI player."""
        return f"{self.name} ({self.symbol}) - {self.difficulty.value.title()}"