"""
Player module for Tic Tac Toe game.
Handles player representation and types.
"""
from enum import Enum
from typing import Optional


class PlayerType(Enum):
    """Enumeration for different player types."""
    HUMAN = "human"
    AI_EASY = "ai_easy"
    AI_MEDIUM = "ai_medium"
    AI_HARD = "ai_hard"


class Player:
    """
    Represents a player in the Tic Tac Toe game.
    
    Attributes:
        name: Player's display name
        symbol: Player's symbol ('X' or 'O')
        player_type: Type of player (human or AI with difficulty)
        wins: Number of games won
        losses: Number of games lost
        draws: Number of games drawn
    """
    
    def __init__(self, name: str, symbol: str, player_type: PlayerType = PlayerType.HUMAN):
        """
        Initialize a new player.
        
        Args:
            name: Player's display name
            symbol: Player's symbol ('X' or 'O')
            player_type: Type of player (defaults to HUMAN)
            
        Raises:
            ValueError: If symbol is not 'X' or 'O'
        """
        if symbol not in ['X', 'O']:
            raise ValueError("Symbol must be 'X' or 'O'")
            
        self.name = name
        self.symbol = symbol
        self.player_type = player_type
        self.wins = 0
        self.losses = 0
        self.draws = 0
    
    @property
    def total_games(self) -> int:
        """Get total number of games played."""
        return self.wins + self.losses + self.draws
    
    @property
    def win_rate(self) -> float:
        """
        Calculate win rate as a percentage.
        
        Returns:
            float: Win rate (0.0 to 100.0)
        """
        if self.total_games == 0:
            return 0.0
        return (self.wins / self.total_games) * 100
    
    def is_human(self) -> bool:
        """
        Check if player is human.
        
        Returns:
            bool: True if player is human, False if AI
        """
        return self.player_type == PlayerType.HUMAN
    
    def is_ai(self) -> bool:
        """
        Check if player is AI.
        
        Returns:
            bool: True if player is AI, False if human
        """
        return self.player_type != PlayerType.HUMAN
    
    def get_difficulty(self) -> Optional[str]:
        """
        Get AI difficulty level.
        
        Returns:
            Optional[str]: Difficulty level or None if human player
        """
        if self.is_human():
            return None
            
        difficulty_map = {
            PlayerType.AI_EASY: "Easy",
            PlayerType.AI_MEDIUM: "Medium", 
            PlayerType.AI_HARD: "Hard"
        }
        return difficulty_map.get(self.player_type, "Unknown")
    
    def record_win(self):
        """Record a win for this player."""
        self.wins += 1
    
    def record_loss(self):
        """Record a loss for this player."""
        self.losses += 1
    
    def record_draw(self):
        """Record a draw for this player."""
        self.draws += 1
    
    def reset_stats(self):
        """Reset all game statistics."""
        self.wins = 0
        self.losses = 0
        self.draws = 0
    
    def get_stats_summary(self) -> str:
        """
        Get a formatted statistics summary.
        
        Returns:
            str: Formatted statistics string
        """
        if self.total_games == 0:
            return f"{self.name} ({self.symbol}): No games played"
            
        return (f"{self.name} ({self.symbol}): "
                f"{self.wins}W-{self.losses}L-{self.draws}D "
                f"({self.win_rate:.1f}% win rate)")
    
    def __str__(self) -> str:
        """
        String representation of the player.
        
        Returns:
            str: Player name and symbol
        """
        type_str = ""
        if self.is_ai():
            difficulty = self.get_difficulty()
            type_str = f" (AI - {difficulty})"
        
        return f"{self.name} ({self.symbol}){type_str}"
    
    def __repr__(self) -> str:
        """
        Developer representation of the player.
        
        Returns:
            str: Technical representation
        """
        return (f"Player(name='{self.name}', symbol='{self.symbol}', "
                f"type={self.player_type}, stats={self.wins}-{self.losses}-{self.draws})")
    
    def __eq__(self, other) -> bool:
        """
        Check equality with another player.
        
        Args:
            other: Another Player instance
            
        Returns:
            bool: True if players are equal
        """
        if not isinstance(other, Player):
            return False
        return (self.name == other.name and 
                self.symbol == other.symbol and 
                self.player_type == other.player_type)