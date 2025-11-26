"""
Game helper utilities for Tic Tac Toe.
Contains utility functions and constants used throughout the game.
"""
import time
from typing import Dict, List, Tuple
from ..game.player import PlayerType
from ..game.ai_player import Difficulty


class GameHelpers:
    """
    Collection of helper functions for the Tic Tac Toe game.
    """
    
    # Game constants
    SYMBOLS = ['X', 'O']
    DEFAULT_PLAYER_NAMES = {
        'X': 'Player 1',
        'O': 'Player 2'
    }
    
    # AI difficulty mapping
    DIFFICULTY_MAP = {
        'easy': Difficulty.EASY,
        'medium': Difficulty.MEDIUM,
        'hard': Difficulty.HARD,
        '1': Difficulty.EASY,
        '2': Difficulty.MEDIUM,
        '3': Difficulty.HARD
    }
    
    @staticmethod
    def get_opposite_symbol(symbol: str) -> str:
        """
        Get the opposite symbol for a given symbol.
        
        Args:
            symbol: Current symbol ('X' or 'O')
            
        Returns:
            str: Opposite symbol
            
        Raises:
            ValueError: If symbol is not 'X' or 'O'
        """
        if symbol == 'X':
            return 'O'
        elif symbol == 'O':
            return 'X'
        else:
            raise ValueError(f"Invalid symbol: {symbol}. Must be 'X' or 'O'")
    
    @staticmethod
    def format_time_elapsed(start_time: float) -> str:
        """
        Format elapsed time in a human-readable format.
        
        Args:
            start_time: Start time (from time.time())
            
        Returns:
            str: Formatted time string
        """
        elapsed = time.time() - start_time
        
        if elapsed < 60:
            return f"{elapsed:.1f} seconds"
        elif elapsed < 3600:
            minutes = int(elapsed // 60)
            seconds = int(elapsed % 60)
            return f"{minutes}m {seconds}s"
        else:
            hours = int(elapsed // 3600)
            minutes = int((elapsed % 3600) // 60)
            return f"{hours}h {minutes}m"
    
    @staticmethod
    def create_game_summary(moves: List[Dict], winner: str = None, 
                          game_duration: float = 0) -> Dict:
        """
        Create a summary of the game for logging or display.
        
        Args:
            moves: List of move dictionaries
            winner: Winner symbol or None for draw
            game_duration: Game duration in seconds
            
        Returns:
            Dict: Game summary information
        """
        return {
            'moves': moves,
            'total_moves': len(moves),
            'winner': winner,
            'duration': game_duration,
            'duration_formatted': GameHelpers.format_time_elapsed(time.time() - game_duration),
            'is_draw': winner is None,
            'game_ended': True
        }
    
    @staticmethod
    def validate_game_mode(mode: str) -> bool:
        """
        Validate if a game mode string is valid.
        
        Args:
            mode: Game mode string
            
        Returns:
            bool: True if mode is valid
        """
        valid_modes = [
            'human_vs_human',
            'human_vs_ai',
            'ai_vs_ai',
            'hvh', 'hva', 'ava'  # Short forms
        ]
        return mode.lower() in valid_modes
    
    @staticmethod
    def parse_difficulty(difficulty_input: str) -> Difficulty:
        """
        Parse difficulty input to Difficulty enum.
        
        Args:
            difficulty_input: User input for difficulty
            
        Returns:
            Difficulty: Parsed difficulty level
            
        Raises:
            ValueError: If difficulty is not recognized
        """
        normalized = difficulty_input.lower().strip()
        
        if normalized in GameHelpers.DIFFICULTY_MAP:
            return GameHelpers.DIFFICULTY_MAP[normalized]
        else:
            raise ValueError(f"Unknown difficulty: {difficulty_input}. "
                           f"Valid options: easy, medium, hard")
    
    @staticmethod
    def get_player_type_description(player_type: PlayerType) -> str:
        """
        Get human-readable description of player type.
        
        Args:
            player_type: PlayerType enum value
            
        Returns:
            str: Human-readable description
        """
        descriptions = {
            PlayerType.HUMAN: "Human Player",
            PlayerType.AI_EASY: "AI Player (Easy)",
            PlayerType.AI_MEDIUM: "AI Player (Medium)",
            PlayerType.AI_HARD: "AI Player (Hard)"
        }
        return descriptions.get(player_type, "Unknown Player Type")
    
    @staticmethod
    def calculate_ai_move_delay(difficulty: Difficulty) -> float:
        """
        Calculate artificial delay for AI moves to make them feel more natural.
        
        Args:
            difficulty: AI difficulty level
            
        Returns:
            float: Delay in seconds
        """
        delays = {
            Difficulty.EASY: 0.5,
            Difficulty.MEDIUM: 1.0,
            Difficulty.HARD: 1.5
        }
        return delays.get(difficulty, 1.0)
    
    @staticmethod
    def generate_move_notation(row: int, col: int, symbol: str, move_number: int) -> str:
        """
        Generate chess-like notation for a move.
        
        Args:
            row: Row index (0-2)
            col: Column index (0-2)
            symbol: Player symbol
            move_number: Move number in the game
            
        Returns:
            str: Move notation (e.g., "1. Xa1")
        """
        # Convert to chess-like notation
        col_letter = chr(ord('a') + col)  # 0->a, 1->b, 2->c
        row_number = row + 1  # 0->1, 1->2, 2->3
        
        return f"{move_number}. {symbol}{col_letter}{row_number}"
    
    @staticmethod
    def create_ascii_celebration(winner_name: str) -> str:
        """
        Create ASCII art celebration for winner.
        
        Args:
            winner_name: Name of the winning player
            
        Returns:
            str: ASCII celebration art
        """
        celebration = f"""
    🎉 🎉 🎉 WINNER! 🎉 🎉 🎉
    
         {winner_name.upper()}
         
    ⭐ ⭐ ⭐ ⭐ ⭐ ⭐ ⭐ ⭐ ⭐
        """
        return celebration
    
    @staticmethod
    def get_game_tips() -> List[str]:
        """
        Get list of gameplay tips for beginners.
        
        Returns:
            List[str]: List of helpful tips
        """
        return [
            "💡 Try to control the center square (1,1) - it gives you the most winning opportunities",
            "💡 If you can't win, try to block your opponent from winning",
            "💡 Corners are the second-best positions after the center",
            "💡 Watch for forks - positions where you can win in two different ways",
            "💡 Against AI Hard mode, perfect play always results in a draw",
            "💡 The first player (X) has a slight advantage if they play optimally"
        ]
    
    @staticmethod
    def format_coordinate_help() -> str:
        """
        Format coordinate system help text.
        
        Returns:
            str: Formatted help text for coordinates
        """
        return """
    Coordinate System:
    
       0   1   2
    0  ·   ·   ·
    1  ·   ·   ·  
    2  ·   ·   ·
    
    Examples:
    • "0 0" = top-left corner
    • "1 1" = center square
    • "2 2" = bottom-right corner
        """