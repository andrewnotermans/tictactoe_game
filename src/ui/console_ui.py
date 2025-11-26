"""
Console UI module for Tic Tac Toe.
Handles all console-based user interface interactions.
"""
import os
import sys
from typing import Tuple, Optional
from ..game.board import Board
from ..game.player import Player
from ..game.game_logic import GameState, GameLogic
from ..utils.input_validator import InputValidator


class ConsoleUI:
    """
    Console-based user interface for Tic Tac Toe game.
    
    Provides methods for displaying game state, getting user input,
    and managing console interactions.
    """
    
    # ANSI color codes for enhanced display
    COLORS = {
        'red': '\033[91m',
        'green': '\033[92m',
        'yellow': '\033[93m',
        'blue': '\033[94m',
        'magenta': '\033[95m',
        'cyan': '\033[96m',
        'white': '\033[97m',
        'bold': '\033[1m',
        'underline': '\033[4m',
        'reset': '\033[0m'
    }
    
    def __init__(self, use_colors: bool = True):
        """
        Initialize console UI.
        
        Args:
            use_colors: Whether to use ANSI colors (may not work on all terminals)
        """
        self.use_colors = use_colors and self._supports_color()
    
    def _supports_color(self) -> bool:
        """
        Check if terminal supports ANSI colors.
        
        Returns:
            bool: True if colors are supported
        """
        # Check for Windows and common terminal support
        return (
            hasattr(sys.stdout, "isatty") and sys.stdout.isatty() and
            (os.environ.get("TERM") or os.environ.get("COLORTERM") or 
             os.environ.get("FORCE_COLOR"))
        )
    
    def _colorize(self, text: str, color: str) -> str:
        """
        Apply color to text if colors are enabled.
        
        Args:
            text: Text to colorize
            color: Color name from COLORS dict
            
        Returns:
            str: Colorized text or plain text
        """
        if not self.use_colors or color not in self.COLORS:
            return text
        return f"{self.COLORS[color]}{text}{self.COLORS['reset']}"
    
    def clear_screen(self):
        """Clear the console screen."""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def display_title(self):
        """Display game title and welcome message."""
        title = """
╔══════════════════════════════════════╗
║           TIC TAC TOE GAME           ║
║         Python Implementation        ║
╚══════════════════════════════════════╝
        """
        print(self._colorize(title, 'cyan'))
    
    def display_board(self, board: Board, highlight_winning_line: bool = False, 
                     winning_line: list = None):
        """
        Display the game board with enhanced formatting.
        
        Args:
            board: Game board to display
            highlight_winning_line: Whether to highlight winning line
            winning_line: List of (row, col) tuples for winning positions
        """
        print("\n" + self._colorize("Current Board:", 'bold'))
        print("   0   1   2")
        print("  " + self._colorize("───────────", 'blue'))
        
        for row in range(Board.SIZE):
            line = f"{self._colorize(str(row), 'yellow')} │"
            
            for col in range(Board.SIZE):
                symbol = board.get_symbol(row, col)
                
                if symbol is None:
                    display_symbol = " "
                else:
                    # Color symbols differently
                    color = 'red' if symbol == 'X' else 'green'
                    
                    # Highlight winning line
                    if (highlight_winning_line and winning_line and 
                        (row, col) in winning_line):
                        color = 'bold'
                        display_symbol = self._colorize(symbol, color)
                        display_symbol = self._colorize(display_symbol, 'yellow')
                    else:
                        display_symbol = self._colorize(symbol, color)
                
                line += f" {display_symbol} │"
            
            print(line)
            if row < Board.SIZE - 1:
                print("  " + self._colorize("───────────", 'blue'))
        
        print()
    
    def display_game_info(self, current_player: Player, move_count: int):
        """
        Display current game information.
        
        Args:
            current_player: Player whose turn it is
            move_count: Number of moves made so far
        """
        turn_info = f"Turn {move_count + 1}: {current_player.name}'s turn ({current_player.symbol})"
        
        if current_player.is_ai():
            turn_info += f" - {current_player.get_difficulty()} AI"
            color = 'magenta'
        else:
            color = 'cyan'
        
        print(self._colorize(turn_info, color))
        print()
    
    def get_player_move(self, player: Player) -> Tuple[int, int]:
        """
        Get move input from human player.
        
        Args:
            player: Player making the move
            
        Returns:
            Tuple[int, int]: (row, col) coordinates
        """
        while True:
            try:
                move_prompt = f"{player.name}, enter your move (row col): "
                user_input = input(self._colorize(move_prompt, 'white')).strip()
                
                if user_input.lower() in ['quit', 'exit', 'q']:
                    return (-1, -1)  # Special case for quitting
                
                row, col = InputValidator.parse_move_input(user_input)
                return (row, col)
                
            except ValueError as e:
                print(self._colorize(f"❌ {str(e)}", 'red'))
                self._display_move_help()
    
    def _display_move_help(self):
        """Display help for move input format."""
        help_text = """
💡 Move format: row col (e.g., "1 2" for row 1, column 2)
   • Rows and columns are numbered 0-2
   • Type 'quit' to exit the game
        """
        print(self._colorize(help_text, 'yellow'))
    
    def display_ai_thinking(self, ai_player: Player):
        """
        Display AI thinking message.
        
        Args:
            ai_player: AI player making the move
        """
        thinking_msg = f"🤖 {ai_player.name} is thinking..."
        print(self._colorize(thinking_msg, 'magenta'))
    
    def display_move_result(self, player: Player, row: int, col: int, success: bool):
        """
        Display the result of a move attempt.
        
        Args:
            player: Player who made the move
            row: Row of the move
            col: Column of the move
            success: Whether move was successful
        """
        if success:
            msg = f"✅ {player.name} placed {player.symbol} at ({row}, {col})"
            color = 'green'
        else:
            msg = f"❌ Invalid move: ({row}, {col}) is already occupied!"
            color = 'red'
        
        print(self._colorize(msg, color))
        print()
    
    def display_game_result(self, state: GameState, player1: Player, player2: Player, 
                          winning_line: list = None):
        """
        Display final game result with celebration.
        
        Args:
            state: Final game state
            player1: First player (X)
            player2: Second player (O)
            winning_line: Winning line coordinates if applicable
        """
        print(self._colorize("═" * 50, 'blue'))
        
        if state == GameState.X_WINS:
            winner = player1
            msg = f"🎉 CONGRATULATIONS! {winner.name} ({winner.symbol}) WINS! 🎉"
            color = 'green'
        elif state == GameState.O_WINS:
            winner = player2
            msg = f"🎉 CONGRATULATIONS! {winner.name} ({winner.symbol}) WINS! 🎉"
            color = 'green'
        elif state == GameState.DRAW:
            msg = "🤝 IT'S A DRAW! Well played both players! 🤝"
            color = 'yellow'
        else:
            msg = "Game ended unexpectedly"
            color = 'red'
        
        print(self._colorize(msg, 'bold'))
        print(self._colorize(msg, color))
        print(self._colorize("═" * 50, 'blue'))
        print()
    
    def display_game_stats(self, player1: Player, player2: Player):
        """
        Display game statistics for both players.
        
        Args:
            player1: First player
            player2: Second player
        """
        print(self._colorize("📊 Game Statistics:", 'bold'))
        print(self._colorize("─" * 30, 'blue'))
        
        print(f"  {player1.get_stats_summary()}")
        print(f"  {player2.get_stats_summary()}")
        print()
    
    def display_menu(self, title: str, options: list) -> int:
        """
        Display a menu and get user selection.
        
        Args:
            title: Menu title
            options: List of menu option strings
            
        Returns:
            int: Selected option index (0-based)
        """
        while True:
            print(self._colorize(f"\n{title}", 'bold'))
            print(self._colorize("─" * len(title), 'blue'))
            
            for i, option in enumerate(options, 1):
                print(f"  {i}. {option}")
            
            try:
                choice = input(f"\nSelect option (1-{len(options)}): ").strip()
                choice_num = int(choice) - 1
                
                if 0 <= choice_num < len(options):
                    return choice_num
                else:
                    print(self._colorize(f"❌ Please enter a number between 1 and {len(options)}", 'red'))
                    
            except ValueError:
                print(self._colorize("❌ Please enter a valid number", 'red'))
    
    def confirm_action(self, message: str) -> bool:
        """
        Ask user for yes/no confirmation.
        
        Args:
            message: Confirmation message
            
        Returns:
            bool: True if user confirms, False otherwise
        """
        while True:
            response = input(f"{message} (y/n): ").strip().lower()
            
            if response in ['y', 'yes', '1', 'true']:
                return True
            elif response in ['n', 'no', '0', 'false']:
                return False
            else:
                print(self._colorize("❌ Please enter 'y' for yes or 'n' for no", 'red'))
    
    def pause_for_input(self, message: str = "Press Enter to continue..."):
        """
        Pause execution until user presses Enter.
        
        Args:
            message: Message to display
        """
        input(self._colorize(message, 'cyan'))
    
    def display_error(self, error_message: str):
        """
        Display an error message.
        
        Args:
            error_message: Error message to display
        """
        print(self._colorize(f"❌ Error: {error_message}", 'red'))
    
    def display_warning(self, warning_message: str):
        """
        Display a warning message.
        
        Args:
            warning_message: Warning message to display
        """
        print(self._colorize(f"⚠️  Warning: {warning_message}", 'yellow'))
    
    def display_info(self, info_message: str):
        """
        Display an info message.
        
        Args:
            info_message: Info message to display
        """
        print(self._colorize(f"ℹ️  {info_message}", 'blue'))