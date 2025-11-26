"""
Game controller module for Tic Tac Toe.
Manages game flow, player turns, and coordinates between game components.
"""
import time
from typing import List, Optional, Dict, Any
from .board import Board
from .player import Player, PlayerType
from .ai_player import AIPlayer, Difficulty
from .game_logic import GameLogic, GameState
from ..ui.console_ui import ConsoleUI
from ..utils.game_helpers import GameHelpers


class GameController:
    """
    Main controller for managing Tic Tac Toe game flow.
    
    Coordinates between the game logic, board, players, and UI to provide
    a complete game experience.
    """
    
    def __init__(self, ui: ConsoleUI):
        """
        Initialize game controller.
        
        Args:
            ui: Console UI instance for user interaction
        """
        self.ui = ui
        self.board = Board()
        self.players: List[Player] = []
        self.current_player_index = 0
        self.game_history: List[Dict[str, Any]] = []
        self.game_start_time = 0
        self.move_count = 0
    
    @property
    def current_player(self) -> Player:
        """Get the current player."""
        return self.players[self.current_player_index]
    
    @property
    def other_player(self) -> Player:
        """Get the other player (not current)."""
        return self.players[1 - self.current_player_index]
    
    def setup_players(self, game_mode: str) -> bool:
        """
        Set up players based on game mode.
        
        Args:
            game_mode: Type of game (human_vs_human, human_vs_ai, ai_vs_ai)
            
        Returns:
            bool: True if setup successful, False if cancelled
        """
        self.players = []
        
        try:
            if game_mode == 'human_vs_human':
                return self._setup_human_vs_human()
            elif game_mode == 'human_vs_ai':
                return self._setup_human_vs_ai()
            elif game_mode == 'ai_vs_ai':
                return self._setup_ai_vs_ai()
            else:
                raise ValueError(f"Unknown game mode: {game_mode}")
                
        except Exception as e:
            self.ui.display_error(f"Failed to setup players: {str(e)}")
            return False
    
    def _setup_human_vs_human(self) -> bool:
        """Setup two human players."""
        self.ui.display_info("Setting up Human vs Human game")
        
        # Get player names
        try:
            name1 = input("Enter name for Player 1 (X): ").strip() or "Player 1"
            name2 = input("Enter name for Player 2 (O): ").strip() or "Player 2"
            
            self.players = [
                Player(name1, 'X', PlayerType.HUMAN),
                Player(name2, 'O', PlayerType.HUMAN)
            ]
            return True
            
        except KeyboardInterrupt:
            return False
    
    def _setup_human_vs_ai(self) -> bool:
        """Setup human vs AI game."""
        self.ui.display_info("Setting up Human vs AI game")
        
        try:
            # Get human player name
            name = input("Enter your name: ").strip() or "Player"
            
            # Choose who goes first
            first_choice = self.ui.display_menu(
                "Who should go first?",
                ["You (X)", "AI (X)", "Random"]
            )
            
            # Choose AI difficulty
            difficulty_choice = self.ui.display_menu(
                "Choose AI difficulty:",
                ["Easy", "Medium", "Hard"]
            )
            
            difficulties = [Difficulty.EASY, Difficulty.MEDIUM, Difficulty.HARD]
            ai_difficulty = difficulties[difficulty_choice]
            
            # Create players based on choice
            if first_choice == 0:  # Human goes first (X)
                human_player = Player(name, 'X', PlayerType.HUMAN)
                ai_player = AIPlayer.create_ai('O', ai_difficulty)
            elif first_choice == 1:  # AI goes first (X)
                ai_player = AIPlayer.create_ai('X', ai_difficulty)
                human_player = Player(name, 'O', PlayerType.HUMAN)
            else:  # Random
                import random
                if random.choice([True, False]):
                    human_player = Player(name, 'X', PlayerType.HUMAN)
                    ai_player = AIPlayer.create_ai('O', ai_difficulty)
                    self.ui.display_info("Random choice: You go first!")
                else:
                    ai_player = AIPlayer.create_ai('X', ai_difficulty)
                    human_player = Player(name, 'O', PlayerType.HUMAN)
                    self.ui.display_info("Random choice: AI goes first!")
            
            # Order players by symbol (X first)
            if human_player.symbol == 'X':
                self.players = [human_player, ai_player]
            else:
                self.players = [ai_player, human_player]
            
            return True
            
        except KeyboardInterrupt:
            return False
    
    def _setup_ai_vs_ai(self) -> bool:
        """Setup AI vs AI game."""
        self.ui.display_info("Setting up AI vs AI game")
        
        try:
            # Choose difficulty for AI 1 (X)
            diff1_choice = self.ui.display_menu(
                "Choose difficulty for AI 1 (X):",
                ["Easy", "Medium", "Hard"]
            )
            
            # Choose difficulty for AI 2 (O)
            diff2_choice = self.ui.display_menu(
                "Choose difficulty for AI 2 (O):",
                ["Easy", "Medium", "Hard"]
            )
            
            difficulties = [Difficulty.EASY, Difficulty.MEDIUM, Difficulty.HARD]
            
            ai1 = AIPlayer.create_ai('X', difficulties[diff1_choice])
            ai2 = AIPlayer.create_ai('O', difficulties[diff2_choice])
            
            self.players = [ai1, ai2]
            return True
            
        except KeyboardInterrupt:
            return False
    
    def play_game(self) -> GameState:
        """
        Play a complete game of Tic Tac Toe.
        
        Returns:
            GameState: Final game state
        """
        self.reset_game()
        self.game_start_time = time.time()
        
        self.ui.clear_screen()
        self.ui.display_title()
        
        # Display player information
        self.ui.display_info(f"Game starting: {self.players[0]} vs {self.players[1]}")
        
        # Show coordinate help for human players
        if any(player.is_human() for player in self.players):
            print(GameHelpers.format_coordinate_help())
            self.ui.pause_for_input()
        
        # Main game loop
        while True:
            self.ui.clear_screen()
            self.ui.display_title()
            
            # Display current board
            winning_line = GameLogic.get_winning_line(self.board)
            self.ui.display_board(self.board, winning_line is not None, winning_line)
            
            # Check if game is over
            game_state = GameLogic.get_game_state(self.board)
            if game_state != GameState.PLAYING:
                self.ui.display_game_result(game_state, self.players[0], self.players[1], winning_line)
                self._update_player_stats(game_state)
                break
            
            # Display current player info
            self.ui.display_game_info(self.current_player, self.move_count)
            
            # Get and make move
            if self._make_move():
                self.move_count += 1
                self._switch_player()
            else:
                # Player chose to quit
                self.ui.display_info("Game cancelled by player")
                return GameState.PLAYING
        
        # Display final statistics
        self.ui.display_game_stats(self.players[0], self.players[1])
        
        return game_state
    
    def _make_move(self) -> bool:
        """
        Handle move making for current player.
        
        Returns:
            bool: True if move was made, False if player quit
        """
        current_player = self.current_player
        
        if current_player.is_human():
            return self._handle_human_move(current_player)
        else:
            return self._handle_ai_move(current_player)
    
    def _handle_human_move(self, player: Player) -> bool:
        """
        Handle move input from human player.
        
        Args:
            player: Human player making the move
            
        Returns:
            bool: True if move was made, False if player quit
        """
        while True:
            row, col = self.ui.get_player_move(player)
            
            # Check for quit command
            if row == -1 and col == -1:
                return False
            
            # Attempt to make the move
            if self.board.make_move(row, col, player.symbol):
                self.ui.display_move_result(player, row, col, True)
                self._record_move(player, row, col)
                return True
            else:
                self.ui.display_move_result(player, row, col, False)
    
    def _handle_ai_move(self, ai_player: AIPlayer) -> bool:
        """
        Handle AI player move.
        
        Args:
            ai_player: AI player making the move
            
        Returns:
            bool: True (AI always makes a move)
        """
        self.ui.display_ai_thinking(ai_player)
        
        # Add artificial delay for better UX
        delay = GameHelpers.calculate_ai_move_delay(ai_player.difficulty)
        time.sleep(delay)
        
        # Get AI move
        row, col = ai_player.get_move(self.board)
        
        # Make the move (should always succeed for AI)
        success = self.board.make_move(row, col, ai_player.symbol)
        if not success:
            self.ui.display_error(f"AI move failed: ({row}, {col})")
            return False
        
        self.ui.display_move_result(ai_player, row, col, True)
        self._record_move(ai_player, row, col)
        
        # Pause to show AI move
        if not all(player.is_ai() for player in self.players):
            time.sleep(1.0)
        
        return True
    
    def _switch_player(self):
        """Switch to the other player."""
        self.current_player_index = 1 - self.current_player_index
    
    def _record_move(self, player: Player, row: int, col: int):
        """
        Record a move in game history.
        
        Args:
            player: Player who made the move
            row: Move row
            col: Move column
        """
        move_record = {
            'move_number': self.move_count + 1,
            'player': player.name,
            'symbol': player.symbol,
            'position': (row, col),
            'timestamp': time.time(),
            'notation': GameHelpers.generate_move_notation(row, col, player.symbol, self.move_count + 1)
        }
        self.game_history.append(move_record)
    
    def _update_player_stats(self, game_state: GameState):
        """
        Update player statistics based on game result.
        
        Args:
            game_state: Final game state
        """
        if game_state == GameState.X_WINS:
            self.players[0].record_win()  # X player wins
            self.players[1].record_loss()  # O player loses
        elif game_state == GameState.O_WINS:
            self.players[1].record_win()  # O player wins
            self.players[0].record_loss()  # X player loses
        else:  # Draw
            self.players[0].record_draw()
            self.players[1].record_draw()
    
    def reset_game(self):
        """Reset game state for a new game."""
        self.board.reset()
        self.current_player_index = 0
        self.game_history = []
        self.move_count = 0
        self.game_start_time = time.time()
    
    def get_game_summary(self) -> Dict[str, Any]:
        """
        Get comprehensive game summary.
        
        Returns:
            Dict[str, Any]: Game summary information
        """
        game_duration = time.time() - self.game_start_time if self.game_start_time > 0 else 0
        winner = GameLogic.check_winner(self.board)
        
        return GameHelpers.create_game_summary(
            moves=self.game_history,
            winner=winner,
            game_duration=game_duration
        )
    
    def display_game_history(self):
        """Display the complete game history."""
        if not self.game_history:
            self.ui.display_info("No moves recorded yet")
            return
        
        self.ui.display_info("Game History:")
        print("─" * 40)
        
        for move in self.game_history:
            timestamp = time.strftime('%H:%M:%S', time.localtime(move['timestamp']))
            print(f"{move['notation']} - {move['player']} at {timestamp}")
        
        print("─" * 40)
    
    def can_undo_move(self) -> bool:
        """
        Check if the last move can be undone.
        
        Returns:
            bool: True if undo is possible
        """
        return (len(self.game_history) > 0 and 
                not GameLogic.is_game_over(self.board) and
                any(player.is_human() for player in self.players))
    
    def undo_last_move(self) -> bool:
        """
        Undo the last move made.
        
        Returns:
            bool: True if undo was successful
        """
        if not self.can_undo_move():
            return False
        
        last_move = self.game_history.pop()
        row, col = last_move['position']
        
        if self.board.undo_move(row, col):
            self.move_count -= 1
            self._switch_player()  # Switch back to previous player
            self.ui.display_info(f"Undid move: {last_move['notation']}")
            return True
        
        # Restore move record if undo failed
        self.game_history.append(last_move)
        return False