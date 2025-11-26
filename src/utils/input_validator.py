"""
Input validator module for Tic Tac Toe.
Handles validation and parsing of user inputs.
"""
import re
from typing import Tuple, Optional


class InputValidator:
    """
    Utility class for validating and parsing user inputs.
    """
    
    @staticmethod
    def parse_move_input(user_input: str) -> Tuple[int, int]:
        """
        Parse and validate move input from user.
        
        Args:
            user_input: Raw input string from user
            
        Returns:
            Tuple[int, int]: (row, col) coordinates
            
        Raises:
            ValueError: If input format is invalid or coordinates out of range
        """
        if not user_input or not user_input.strip():
            raise ValueError("Please enter a move (e.g., '1 2' for row 1, column 2)")
        
        # Clean and normalize input
        cleaned_input = re.sub(r'[^\d\s]', '', user_input.strip())
        
        # Split by whitespace and filter empty strings
        parts = [part for part in cleaned_input.split() if part]
        
        if len(parts) != 2:
            raise ValueError("Please enter exactly two numbers separated by space (e.g., '1 2')")
        
        try:
            row = int(parts[0])
            col = int(parts[1])
        except ValueError:
            raise ValueError("Please enter valid numbers for row and column")
        
        # Validate coordinates are within bounds
        if not (0 <= row <= 2):
            raise ValueError(f"Row must be between 0 and 2, got {row}")
        
        if not (0 <= col <= 2):
            raise ValueError(f"Column must be between 0 and 2, got {col}")
        
        return (row, col)
    
    @staticmethod
    def validate_player_name(name: str) -> str:
        """
        Validate and clean player name input.
        
        Args:
            name: Raw player name input
            
        Returns:
            str: Cleaned and validated name
            
        Raises:
            ValueError: If name is invalid
        """
        if not name or not name.strip():
            raise ValueError("Player name cannot be empty")
        
        cleaned_name = name.strip()
        
        if len(cleaned_name) < 2:
            raise ValueError("Player name must be at least 2 characters long")
        
        if len(cleaned_name) > 20:
            raise ValueError("Player name must be 20 characters or less")
        
        # Allow letters, numbers, spaces, and some special characters
        if not re.match(r'^[a-zA-Z0-9\s\-_\.]+$', cleaned_name):
            raise ValueError("Player name can only contain letters, numbers, spaces, hyphens, underscores, and dots")
        
        return cleaned_name
    
    @staticmethod
    def validate_menu_choice(choice: str, max_options: int) -> int:
        """
        Validate menu choice input.
        
        Args:
            choice: Raw choice input
            max_options: Maximum number of menu options
            
        Returns:
            int: Validated choice (0-based index)
            
        Raises:
            ValueError: If choice is invalid
        """
        if not choice or not choice.strip():
            raise ValueError("Please select an option")
        
        try:
            choice_num = int(choice.strip())
        except ValueError:
            raise ValueError("Please enter a valid number")
        
        if not (1 <= choice_num <= max_options):
            raise ValueError(f"Please enter a number between 1 and {max_options}")
        
        return choice_num - 1  # Convert to 0-based index
    
    @staticmethod
    def validate_yes_no(response: str) -> bool:
        """
        Validate yes/no response.
        
        Args:
            response: Raw response input
            
        Returns:
            bool: True for yes, False for no
            
        Raises:
            ValueError: If response is not recognized as yes/no
        """
        if not response or not response.strip():
            raise ValueError("Please enter 'y' for yes or 'n' for no")
        
        normalized = response.strip().lower()
        
        if normalized in ['y', 'yes', '1', 'true', 'ok']:
            return True
        elif normalized in ['n', 'no', '0', 'false']:
            return False
        else:
            raise ValueError("Please enter 'y' for yes or 'n' for no")
    
    @staticmethod
    def is_quit_command(user_input: str) -> bool:
        """
        Check if user input is a quit command.
        
        Args:
            user_input: Raw user input
            
        Returns:
            bool: True if input is a quit command
        """
        if not user_input:
            return False
        
        quit_commands = ['quit', 'exit', 'q', 'bye', 'stop']
        return user_input.strip().lower() in quit_commands
    
    @staticmethod
    def sanitize_input(user_input: str, max_length: int = 100) -> str:
        """
        Sanitize user input for security and consistency.
        
        Args:
            user_input: Raw user input
            max_length: Maximum allowed length
            
        Returns:
            str: Sanitized input
            
        Raises:
            ValueError: If input is too long
        """
        if not user_input:
            return ""
        
        # Remove leading/trailing whitespace
        sanitized = user_input.strip()
        
        # Check length
        if len(sanitized) > max_length:
            raise ValueError(f"Input too long (max {max_length} characters)")
        
        # Remove control characters except newlines and tabs
        sanitized = ''.join(char for char in sanitized 
                          if ord(char) >= 32 or char in '\n\t')
        
        return sanitized