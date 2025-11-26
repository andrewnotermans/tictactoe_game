"""
Board module for Tic Tac Toe game.
Handles the 3x3 game board representation, validation, and display.
"""
from typing import List, Optional, Tuple


class Board:
    """
    Represents a 3x3 Tic Tac Toe board.
    
    The board uses a 2D list where:
    - Empty cells contain None
    - Player moves are represented by their symbols ('X' or 'O')
    """
    
    SIZE = 3
    
    def __init__(self):
        """Initialize an empty 3x3 board."""
        self.grid: List[List[Optional[str]]] = [[None for _ in range(self.SIZE)] 
                                                for _ in range(self.SIZE)]
        self.move_count = 0
    
    def is_valid_position(self, row: int, col: int) -> bool:
        """
        Check if a position is valid on the board.
        
        Args:
            row: Row index (0-2)
            col: Column index (0-2)
            
        Returns:
            bool: True if position is valid, False otherwise
        """
        return 0 <= row < self.SIZE and 0 <= col < self.SIZE
    
    def is_empty_cell(self, row: int, col: int) -> bool:
        """
        Check if a cell is empty.
        
        Args:
            row: Row index (0-2)
            col: Column index (0-2)
            
        Returns:
            bool: True if cell is empty, False otherwise
        """
        if not self.is_valid_position(row, col):
            return False
        return self.grid[row][col] is None
    
    def make_move(self, row: int, col: int, symbol: str) -> bool:
        """
        Make a move on the board.
        
        Args:
            row: Row index (0-2)
            col: Column index (0-2)
            symbol: Player symbol ('X' or 'O')
            
        Returns:
            bool: True if move was successful, False otherwise
        """
        if not self.is_valid_position(row, col):
            return False
            
        if not self.is_empty_cell(row, col):
            return False
            
        self.grid[row][col] = symbol
        self.move_count += 1
        return True
    
    def undo_move(self, row: int, col: int) -> bool:
        """
        Undo a move on the board.
        
        Args:
            row: Row index (0-2)
            col: Column index (0-2)
            
        Returns:
            bool: True if undo was successful, False otherwise
        """
        if not self.is_valid_position(row, col):
            return False
            
        if self.grid[row][col] is None:
            return False
            
        self.grid[row][col] = None
        self.move_count -= 1
        return True
    
    def get_symbol(self, row: int, col: int) -> Optional[str]:
        """
        Get the symbol at a specific position.
        
        Args:
            row: Row index (0-2)
            col: Column index (0-2)
            
        Returns:
            Optional[str]: Symbol at position or None if empty/invalid
        """
        if not self.is_valid_position(row, col):
            return None
        return self.grid[row][col]
    
    def get_empty_cells(self) -> List[Tuple[int, int]]:
        """
        Get all empty cells on the board.
        
        Returns:
            List[Tuple[int, int]]: List of (row, col) tuples for empty cells
        """
        empty_cells = []
        for row in range(self.SIZE):
            for col in range(self.SIZE):
                if self.is_empty_cell(row, col):
                    empty_cells.append((row, col))
        return empty_cells
    
    def is_full(self) -> bool:
        """
        Check if the board is full.
        
        Returns:
            bool: True if board is full, False otherwise
        """
        return self.move_count == self.SIZE * self.SIZE
    
    def is_empty(self) -> bool:
        """
        Check if the board is empty.
        
        Returns:
            bool: True if board is empty, False otherwise
        """
        return self.move_count == 0
    
    def reset(self):
        """Reset the board to empty state."""
        self.grid = [[None for _ in range(self.SIZE)] 
                     for _ in range(self.SIZE)]
        self.move_count = 0
    
    def copy(self) -> 'Board':
        """
        Create a deep copy of the board.
        
        Returns:
            Board: A new Board instance with the same state
        """
        new_board = Board()
        for row in range(self.SIZE):
            for col in range(self.SIZE):
                if self.grid[row][col] is not None:
                    new_board.grid[row][col] = self.grid[row][col]
        new_board.move_count = self.move_count
        return new_board
    
    def __str__(self) -> str:
        """
        String representation of the board.
        
        Returns:
            str: Formatted board display
        """
        lines = []
        lines.append("   0   1   2")
        lines.append("  -----------")
        
        for row in range(self.SIZE):
            line = f"{row} |"
            for col in range(self.SIZE):
                symbol = self.grid[row][col] if self.grid[row][col] else ' '
                line += f" {symbol} |"
            lines.append(line)
            if row < self.SIZE - 1:
                lines.append("  -----------")
        
        return "\n".join(lines)
    
    def __repr__(self) -> str:
        """
        Developer representation of the board.
        
        Returns:
            str: Technical representation
        """
        return f"Board(move_count={self.move_count}, grid={self.grid})"