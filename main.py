#!/usr/bin/env python3
"""
Main entry point for Tic Tac Toe game.
Provides menu system and game session management.
"""
import sys
import time
from typing import Optional
from src.game.game_controller import GameController
from src.game.game_logic import GameState
from src.ui.console_ui import ConsoleUI
from src.utils.game_helpers import GameHelpers


class TicTacToeApp:
    """
    Main application class for Tic Tac Toe game.
    
    Manages the overall application flow, menu system, and game sessions.
    """
    
    def __init__(self):
        """Initialize the application."""
        self.ui = ConsoleUI()
        self.controller = GameController(self.ui)
        self.session_stats = {
            'games_played': 0,
            'x_wins': 0,
            'o_wins': 0,
            'draws': 0
        }
    
    def run(self):
        """Run the main application loop."""
        try:
            self._show_welcome()
            
            while True:
                if not self._show_main_menu():
                    break
            
            self._show_goodbye()
            
        except KeyboardInterrupt:
            self.ui.display_info("\n\nGame interrupted by user")
            self._show_goodbye()
        except Exception as e:
            self.ui.display_error(f"Unexpected error: {str(e)}")
            sys.exit(1)
    
    def _show_welcome(self):
        """Display welcome screen and introduction."""
        self.ui.clear_screen()
        self.ui.display_title()
        
        welcome_text = """
Welcome to the ultimate Tic Tac Toe experience! 🎮

Features:
• Human vs Human gameplay
• AI opponents with 3 difficulty levels
• AI vs AI tournaments
• Move history and statistics
• Colorful console interface
• Professional game logic

Ready to play? Let's get started!
        """
        
        print(welcome_text)
        
        # Show gameplay tips
        if self.ui.confirm_action("Would you like to see some gameplay tips?"):
            self._show_tips()
        
        self.ui.pause_for_input()
    
    def _show_tips(self):
        """Display gameplay tips."""
        self.ui.clear_screen()
        self.ui.display_title()
        
        print("🎯 Gameplay Tips:")
        print("═" * 50)
        
        tips = GameHelpers.get_game_tips()
        for i, tip in enumerate(tips, 1):
            print(f"{i}. {tip}")
        
        print("\n" + GameHelpers.format_coordinate_help())
        self.ui.pause_for_input()
    
    def _show_main_menu(self) -> bool:
        """
        Show main menu and handle user choice.
        
        Returns:
            bool: True to continue, False to exit
        """
        self.ui.clear_screen()
        self.ui.display_title()
        
        # Show session statistics if any games played
        if self.session_stats['games_played'] > 0:
            self._display_session_stats()
        
        menu_options = [
            "🎮 Play Human vs Human",
            "🤖 Play Human vs AI", 
            "⚔️  Watch AI vs AI",
            "📊 View Statistics",
            "💡 Show Tips",
            "ℹ️  About",
            "🚪 Exit Game"
        ]
        
        choice = self.ui.display_menu("Main Menu", menu_options)
        
        return self._handle_menu_choice(choice)
    
    def _handle_menu_choice(self, choice: int) -> bool:
        """
        Handle main menu choice.
        
        Args:
            choice: Menu choice index
            
        Returns:
            bool: True to continue, False to exit
        """
        if choice == 0:  # Human vs Human
            self._play_game('human_vs_human')
        elif choice == 1:  # Human vs AI
            self._play_game('human_vs_ai')
        elif choice == 2:  # AI vs AI
            self._play_game('ai_vs_ai')
        elif choice == 3:  # Statistics
            self._show_statistics()
        elif choice == 4:  # Tips
            self._show_tips()
        elif choice == 5:  # About
            self._show_about()
        elif choice == 6:  # Exit
            return False
        
        return True
    
    def _play_game(self, game_mode: str):
        """
        Play a game with the specified mode.
        
        Args:
            game_mode: Game mode string
        """
        # Setup players
        if not self.controller.setup_players(game_mode):
            self.ui.display_info("Game setup cancelled")
            self.ui.pause_for_input()
            return
        
        # Play the game
        result = self.controller.play_game()
        
        # Update session statistics
        if result != GameState.PLAYING:  # Game completed
            self._update_session_stats(result)
            
            # Ask if player wants to play again with same setup
            if self.ui.confirm_action("Play another game with the same players?"):
                self._play_game_again()
    
    def _play_game_again(self):
        """Play another game with current player setup."""
        while True:
            result = self.controller.play_game()
            
            if result != GameState.PLAYING:
                self._update_session_stats(result)
                
                if not self.ui.confirm_action("Play again?"):
                    break
            else:
                break  # Game was cancelled
    
    def _update_session_stats(self, game_state: GameState):
        """
        Update session statistics.
        
        Args:
            game_state: Final game state
        """
        self.session_stats['games_played'] += 1
        
        if game_state == GameState.X_WINS:
            self.session_stats['x_wins'] += 1
        elif game_state == GameState.O_WINS:
            self.session_stats['o_wins'] += 1
        elif game_state == GameState.DRAW:
            self.session_stats['draws'] += 1
    
    def _display_session_stats(self):
        """Display current session statistics."""
        stats = self.session_stats
        total = stats['games_played']
        
        if total == 0:
            return
        
        print("📈 Session Statistics:")
        print("─" * 25)
        print(f"Games Played: {total}")
        print(f"X Wins: {stats['x_wins']} ({stats['x_wins']/total*100:.1f}%)")
        print(f"O Wins: {stats['o_wins']} ({stats['o_wins']/total*100:.1f}%)")
        print(f"Draws: {stats['draws']} ({stats['draws']/total*100:.1f}%)")
        print()
    
    def _show_statistics(self):
        """Show detailed statistics screen."""
        self.ui.clear_screen()
        self.ui.display_title()
        
        print("📊 Detailed Statistics")
        print("═" * 50)
        
        # Session statistics
        self._display_session_stats()
        
        # Player statistics (if any games played)
        if hasattr(self.controller, 'players') and self.controller.players:
            print("🏆 Player Statistics:")
            print("─" * 25)
            for player in self.controller.players:
                print(f"  {player.get_stats_summary()}")
            print()
        
        # Game history
        if self.controller.game_history:
            print("📋 Last Game History:")
            print("─" * 25)
            self.controller.display_game_history()
        
        self.ui.pause_for_input()
    
    def _show_about(self):
        """Show about/credits screen."""
        self.ui.clear_screen()
        self.ui.display_title()
        
        about_text = """
ℹ️  About Tic Tac Toe Game
═════════════════════════

Version: 1.0.0
Author: Andrew Notermans
Created: November 2025

This is a comprehensive implementation of the classic Tic Tac Toe game
featuring multiple game modes, AI opponents, and a rich console interface.

🎮 Game Features:
• Multiple game modes (Human vs Human, Human vs AI, AI vs AI)
• Three AI difficulty levels using minimax algorithm
• Move validation and game state management
• Statistics tracking and game history
• Colorful console interface with ANSI colors
• Professional software architecture

🤖 AI Implementation:
• Easy: Random moves with occasional strategy
• Medium: Strategic blocking and center preference
• Hard: Optimal play using minimax algorithm

🏗️  Technical Details:
• Object-oriented Python design
• Modular architecture with separation of concerns
• Comprehensive input validation
• Exception handling and error recovery
• Clean code principles and documentation

Thank you for playing! 🎉
        """
        
        print(about_text)
        self.ui.pause_for_input()
    
    def _show_goodbye(self):
        """Display goodbye message."""
        self.ui.clear_screen()
        
        goodbye_text = """
╔══════════════════════════════════════╗
║        Thanks for playing!           ║
║          TIC TAC TOE GAME            ║
╚══════════════════════════════════════╝

Final Session Statistics:
        """
        
        print(goodbye_text)
        self._display_session_stats()
        
        print("👋 See you next time!")
        print("   Hope you had fun! 🎮")


def main():
    """Main entry point for the application."""
    try:
        app = TicTacToeApp()
        app.run()
    except Exception as e:
        print(f"Fatal error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()