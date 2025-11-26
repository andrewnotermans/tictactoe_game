"""
Integration tests for the complete Tic Tac Toe game.
Tests end-to-end game scenarios and component interactions.
"""
import pytest
from unittest.mock import patch, MagicMock
from src.game.game_controller import GameController
from src.game.player import Player, PlayerType
from src.game.ai_player import AIPlayer, Difficulty
from src.game.game_logic import GameState
from src.ui.console_ui import ConsoleUI


class TestGameIntegration:
    """Integration tests for complete game scenarios."""
    
    def setup_method(self):
        """Setup test environment."""
        self.ui = MagicMock(spec=ConsoleUI)
        self.controller = GameController(self.ui)
    
    def test_human_vs_human_complete_game(self):
        """Test complete human vs human game."""
        # Setup players
        player1 = Player("Alice", "X", PlayerType.HUMAN)
        player2 = Player("Bob", "O", PlayerType.HUMAN)
        self.controller.players = [player1, player2]
        
        # Mock UI interactions for a complete game
        # Alice wins with diagonal
        move_sequence = [
            (0, 0),  # Alice X
            (0, 1),  # Bob O  
            (1, 1),  # Alice X
            (0, 2),  # Bob O
            (2, 2),  # Alice X (wins diagonal)
        ]
        
        self.ui.get_player_move.side_effect = move_sequence
        
        # Play the game
        with patch.object(self.ui, 'clear_screen'), \
             patch.object(self.ui, 'display_title'), \
             patch.object(self.ui, 'display_board'), \
             patch.object(self.ui, 'display_game_info'), \
             patch.object(self.ui, 'display_move_result'), \
             patch.object(self.ui, 'display_game_result'), \
             patch.object(self.ui, 'display_game_stats'):
            
            result = self.controller.play_game()
        
        # Verify result
        assert result == GameState.X_WINS
        assert player1.wins == 1
        assert player2.losses == 1
        assert len(self.controller.game_history) == 5
    
    def test_human_vs_ai_game(self):
        """Test human vs AI game."""
        # Setup players
        human = Player("Alice", "X", PlayerType.HUMAN)
        ai = AIPlayer("AI Bot", "O", Difficulty.EASY)
        self.controller.players = [human, ai]
        
        # Mock human moves (AI will generate its own)
        human_moves = [(1, 1), (0, 0), (2, 2)]
        self.ui.get_player_move.side_effect = human_moves
        
        with patch.object(self.ui, 'clear_screen'), \
             patch.object(self.ui, 'display_title'), \
             patch.object(self.ui, 'display_board'), \
             patch.object(self.ui, 'display_game_info'), \
             patch.object(self.ui, 'display_move_result'), \
             patch.object(self.ui, 'display_ai_thinking'), \
             patch.object(self.ui, 'display_game_result'), \
             patch.object(self.ui, 'display_game_stats'):
            
            result = self.controller.play_game()
        
        # Game should complete
        assert result in [GameState.X_WINS, GameState.O_WINS, GameState.DRAW]
        assert self.controller.move_count > 0
        assert len(self.controller.game_history) > 0
    
    def test_ai_vs_ai_game(self):
        """Test AI vs AI game."""
        # Setup AI players
        ai1 = AIPlayer("AI Easy", "X", Difficulty.EASY)
        ai2 = AIPlayer("AI Hard", "O", Difficulty.HARD)
        self.controller.players = [ai1, ai2]
        
        with patch.object(self.ui, 'clear_screen'), \
             patch.object(self.ui, 'display_title'), \
             patch.object(self.ui, 'display_board'), \
             patch.object(self.ui, 'display_game_info'), \
             patch.object(self.ui, 'display_move_result'), \
             patch.object(self.ui, 'display_ai_thinking'), \
             patch.object(self.ui, 'display_game_result'), \
             patch.object(self.ui, 'display_game_stats'):
            
            result = self.controller.play_game()
        
        # Game should complete
        assert result in [GameState.X_WINS, GameState.O_WINS, GameState.DRAW]
        assert len(self.controller.game_history) <= 9  # Max possible moves
    
    def test_game_quit_scenario(self):
        """Test player quitting mid-game."""
        # Setup players
        player1 = Player("Alice", "X", PlayerType.HUMAN)
        player2 = Player("Bob", "O", PlayerType.HUMAN)
        self.controller.players = [player1, player2]
        
        # First move normal, second move quit
        self.ui.get_player_move.side_effect = [(1, 1), (-1, -1)]
        
        with patch.object(self.ui, 'clear_screen'), \
             patch.object(self.ui, 'display_title'), \
             patch.object(self.ui, 'display_board'), \
             patch.object(self.ui, 'display_game_info'), \
             patch.object(self.ui, 'display_move_result'), \
             patch.object(self.ui, 'display_info'):
            
            result = self.controller.play_game()
        
        assert result == GameState.PLAYING  # Game cancelled
    
    def test_draw_game_scenario(self):
        """Test a complete draw game."""
        # Setup players
        player1 = Player("Alice", "X", PlayerType.HUMAN)
        player2 = Player("Bob", "O", PlayerType.HUMAN)
        self.controller.players = [player1, player2]
        
        # Sequence that leads to draw
        draw_moves = [
            (0, 0),  # X
            (0, 1),  # O
            (0, 2),  # X
            (1, 0),  # O
            (1, 1),  # X
            (1, 2),  # O
            (2, 0),  # X
            (2, 1),  # O
            (2, 2),  # X
        ]
        
        self.ui.get_player_move.side_effect = draw_moves
        
        with patch.object(self.ui, 'clear_screen'), \
             patch.object(self.ui, 'display_title'), \
             patch.object(self.ui, 'display_board'), \
             patch.object(self.ui, 'display_game_info'), \
             patch.object(self.ui, 'display_move_result'), \
             patch.object(self.ui, 'display_game_result'), \
             patch.object(self.ui, 'display_game_stats'):
            
            result = self.controller.play_game()
        
        assert result == GameState.DRAW
        assert player1.draws == 1
        assert player2.draws == 1
        assert len(self.controller.game_history) == 9
    
    def test_invalid_move_handling(self):
        """Test handling of invalid moves."""
        # Setup players
        player1 = Player("Alice", "X", PlayerType.HUMAN)
        player2 = Player("Bob", "O", PlayerType.HUMAN)
        self.controller.players = [player1, player2]
        
        # First player makes valid move, then tries invalid move, then valid
        move_sequence = [
            (1, 1),  # Valid move
            (1, 1),  # Invalid (occupied)
            (0, 0),  # Valid move
            (2, 2),  # Valid move
        ]
        
        self.ui.get_player_move.side_effect = move_sequence
        
        with patch.object(self.ui, 'clear_screen'), \
             patch.object(self.ui, 'display_title'), \
             patch.object(self.ui, 'display_board'), \
             patch.object(self.ui, 'display_game_info'), \
             patch.object(self.ui, 'display_move_result'):
            
            # Make first move (should succeed)
            success1 = self.controller._make_move()
            assert success1
            assert self.controller.board.get_symbol(1, 1) == 'X'
            
            # Switch players
            self.controller._switch_player()
            
            # Make invalid move (should fail and retry)
            success2 = self.controller._make_move()
            assert success2  # Should eventually succeed with valid move
    
    def test_game_statistics_tracking(self):
        """Test that statistics are properly tracked."""
        # Setup players
        player1 = Player("Alice", "X", PlayerType.HUMAN)
        player2 = Player("Bob", "O", PlayerType.HUMAN)
        self.controller.players = [player1, player2]
        
        # Play multiple games
        game_results = [
            GameState.X_WINS,
            GameState.O_WINS,
            GameState.DRAW,
            GameState.X_WINS
        ]
        
        for expected_result in game_results:
            self.controller.reset_game()
            self.controller._update_player_stats(expected_result)
        
        # Check final statistics
        assert player1.wins == 2  # X won twice
        assert player1.losses == 1  # X lost once
        assert player1.draws == 1  # One draw
        
        assert player2.wins == 1  # O won once
        assert player2.losses == 2  # O lost twice
        assert player2.draws == 1  # One draw
        
        assert player1.total_games == 4
        assert player2.total_games == 4
    
    def test_game_history_recording(self):
        """Test that move history is properly recorded."""
        # Setup players
        player1 = Player("Alice", "X", PlayerType.HUMAN)
        player2 = Player("Bob", "O", PlayerType.HUMAN)
        self.controller.players = [player1, player2]
        
        self.controller.reset_game()
        
        # Make some moves
        moves = [(0, 0, 'X'), (1, 1, 'O'), (0, 1, 'X')]
        
        for row, col, symbol in moves:
            current_player = self.controller.current_player
            self.controller.board.make_move(row, col, symbol)
            self.controller._record_move(current_player, row, col)
            self.controller.move_count += 1
            self.controller._switch_player()
        
        # Check history
        assert len(self.controller.game_history) == 3
        
        first_move = self.controller.game_history[0]
        assert first_move['move_number'] == 1
        assert first_move['player'] == 'Alice'
        assert first_move['symbol'] == 'X'
        assert first_move['position'] == (0, 0)
        
        # Check notation format
        assert 'X' in first_move['notation']
        assert '1.' in first_move['notation']
    
    def test_hard_ai_never_loses_optimal_play(self):
        """Test that hard AI never loses against another hard AI."""
        # Two hard AIs should always draw with perfect play
        ai1 = AIPlayer("Hard AI 1", "X", Difficulty.HARD)
        ai2 = AIPlayer("Hard AI 2", "O", Difficulty.HARD)
        self.controller.players = [ai1, ai2]
        
        # Play multiple games
        results = []
        for _ in range(5):  # Test multiple games
            self.controller.reset_game()
            
            with patch.object(self.ui, 'clear_screen'), \
                 patch.object(self.ui, 'display_title'), \
                 patch.object(self.ui, 'display_board'), \
                 patch.object(self.ui, 'display_game_info'), \
                 patch.object(self.ui, 'display_move_result'), \
                 patch.object(self.ui, 'display_ai_thinking'), \
                 patch.object(self.ui, 'display_game_result'), \
                 patch.object(self.ui, 'display_game_stats'):
                
                result = self.controller.play_game()
                results.append(result)
        
        # All games should be draws (hard AI plays optimally)
        for result in results:
            assert result == GameState.DRAW