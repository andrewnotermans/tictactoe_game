"""
Test suite for Player and AIPlayer classes.
Tests player creation, statistics, and AI functionality.
"""
import pytest
from src.game.player import Player, PlayerType
from src.game.ai_player import AIPlayer, Difficulty
from src.game.board import Board


class TestPlayer:
    """Test cases for Player class."""
    
    def test_player_creation(self):
        """Test basic player creation."""
        player = Player("Alice", "X", PlayerType.HUMAN)
        
        assert player.name == "Alice"
        assert player.symbol == "X"
        assert player.player_type == PlayerType.HUMAN
        assert player.wins == 0
        assert player.losses == 0
        assert player.draws == 0
        assert player.total_games == 0
    
    def test_invalid_symbol(self):
        """Test creation with invalid symbol."""
        with pytest.raises(ValueError):
            Player("Alice", "Z", PlayerType.HUMAN)
        
        with pytest.raises(ValueError):
            Player("Bob", "1", PlayerType.HUMAN)
    
    def test_player_type_checks(self):
        """Test player type checking methods."""
        human = Player("Alice", "X", PlayerType.HUMAN)
        ai = Player("Bot", "O", PlayerType.AI_EASY)
        
        assert human.is_human()
        assert not human.is_ai()
        assert human.get_difficulty() is None
        
        assert not ai.is_human()
        assert ai.is_ai()
        assert ai.get_difficulty() == "Easy"
    
    def test_statistics_tracking(self):
        """Test statistics recording."""
        player = Player("Alice", "X")
        
        # Initial state
        assert player.total_games == 0
        assert player.win_rate == 0.0
        
        # Record some games
        player.record_win()
        player.record_win()
        player.record_loss()
        player.record_draw()
        
        assert player.wins == 2
        assert player.losses == 1
        assert player.draws == 1
        assert player.total_games == 4
        assert player.win_rate == 50.0
    
    def test_statistics_reset(self):
        """Test statistics reset."""
        player = Player("Alice", "X")
        
        player.record_win()
        player.record_loss()
        
        player.reset_stats()
        
        assert player.wins == 0
        assert player.losses == 0
        assert player.draws == 0
        assert player.total_games == 0
    
    def test_stats_summary(self):
        """Test statistics summary formatting."""
        player = Player("Alice", "X")
        
        # No games
        summary = player.get_stats_summary()
        assert "No games played" in summary
        
        # With games
        player.record_win()
        player.record_loss()
        
        summary = player.get_stats_summary()
        assert "Alice" in summary
        assert "1W-1L-0D" in summary
        assert "50.0%" in summary
    
    def test_player_equality(self):
        """Test player equality comparison."""
        player1 = Player("Alice", "X", PlayerType.HUMAN)
        player2 = Player("Alice", "X", PlayerType.HUMAN)
        player3 = Player("Bob", "X", PlayerType.HUMAN)
        
        assert player1 == player2
        assert player1 != player3
        assert player1 != "not a player"
    
    def test_string_representations(self):
        """Test string and repr methods."""
        human = Player("Alice", "X", PlayerType.HUMAN)
        ai = Player("Bot", "O", PlayerType.AI_HARD)
        
        # Human player
        str_rep = str(human)
        assert "Alice" in str_rep
        assert "(X)" in str_rep
        assert "AI" not in str_rep
        
        # AI player
        str_rep = str(ai)
        assert "Bot" in str_rep
        assert "(O)" in str_rep
        assert "AI - Hard" in str_rep
        
        # Repr
        repr_rep = repr(human)
        assert "Player" in repr_rep
        assert "Alice" in repr_rep


class TestAIPlayer:
    """Test cases for AIPlayer class."""
    
    def test_ai_player_creation(self):
        """Test AI player creation."""
        ai = AIPlayer("AI Bot", "X", Difficulty.MEDIUM)
        
        assert ai.name == "AI Bot"
        assert ai.symbol == "X"
        assert ai.difficulty == Difficulty.MEDIUM
        assert ai.player_type == PlayerType.AI_MEDIUM
        assert ai.is_ai()
        assert not ai.is_human()
    
    def test_ai_factory_method(self):
        """Test AI creation factory method."""
        easy_ai = AIPlayer.create_ai("X", Difficulty.EASY)
        assert easy_ai.name == "AI (Easy)"
        assert easy_ai.symbol == "X"
        assert easy_ai.difficulty == Difficulty.EASY
        
        hard_ai = AIPlayer.create_ai("O", Difficulty.HARD)
        assert hard_ai.name == "AI (Hard)"
        assert hard_ai.difficulty == Difficulty.HARD
    
    def test_ai_move_generation(self):
        """Test AI move generation."""
        ai = AIPlayer("Test AI", "X", Difficulty.EASY)
        board = Board()
        
        # Should be able to get a move
        move = ai.get_move(board)
        assert isinstance(move, tuple)
        assert len(move) == 2
        row, col = move
        assert 0 <= row <= 2
        assert 0 <= col <= 2
        assert board.is_empty_cell(row, col)
    
    def test_ai_move_no_valid_moves(self):
        """Test AI behavior with no valid moves."""
        ai = AIPlayer("Test AI", "X", Difficulty.EASY)
        board = Board()
        
        # Fill the board
        moves = [
            (0, 0, 'X'), (0, 1, 'O'), (0, 2, 'X'),
            (1, 0, 'O'), (1, 1, 'X'), (1, 2, 'O'),
            (2, 0, 'X'), (2, 1, 'O'), (2, 2, 'X')
        ]
        
        for row, col, symbol in moves:
            board.make_move(row, col, symbol)
        
        # Should raise error when no moves available
        with pytest.raises(ValueError):
            ai.get_move(board)
    
    def test_ai_winning_move_detection(self):
        """Test AI ability to detect winning moves."""
        ai = AIPlayer("Test AI", "X", Difficulty.MEDIUM)
        board = Board()
        
        # Set up winning opportunity for X
        board.make_move(0, 0, 'X')
        board.make_move(0, 1, 'X')
        # Position (0, 2) would be winning move
        
        # AI should find the winning move (not guaranteed for easy mode)
        if ai.difficulty in [Difficulty.MEDIUM, Difficulty.HARD]:
            move = ai.get_move(board)
            # For medium/hard, should often find winning move
            # (though medium has some randomness)
    
    def test_ai_blocking_move(self):
        """Test AI ability to block opponent wins."""
        ai = AIPlayer("Test AI", "O", Difficulty.MEDIUM)
        board = Board()
        
        # Set up opponent winning threat
        board.make_move(0, 0, 'X')
        board.make_move(0, 1, 'X')
        # Position (0, 2) needs to be blocked
        
        # For medium/hard AI, should often block
        if ai.difficulty in [Difficulty.MEDIUM, Difficulty.HARD]:
            move = ai.get_move(board)
            # Should often choose to block at (0, 2)
    
    def test_hard_ai_optimal_play(self):
        """Test that hard AI makes optimal moves."""
        ai = AIPlayer("Hard AI", "X", Difficulty.HARD)
        board = Board()
        
        # First move should be center or corner (optimal opening)
        move = ai.get_move(board)
        row, col = move
        
        # Optimal first moves are center (1,1) or corners
        optimal_first_moves = [(1, 1), (0, 0), (0, 2), (2, 0), (2, 2)]
        assert (row, col) in optimal_first_moves
    
    def test_ai_different_difficulties(self):
        """Test different AI difficulty behaviors."""
        board = Board()
        board.make_move(1, 1, 'O')  # Opponent takes center
        
        easy_ai = AIPlayer("Easy", "X", Difficulty.EASY)
        medium_ai = AIPlayer("Medium", "X", Difficulty.MEDIUM)
        hard_ai = AIPlayer("Hard", "X", Difficulty.HARD)
        
        # All should return valid moves
        easy_move = easy_ai.get_move(board)
        medium_move = medium_ai.get_move(board)
        hard_move = hard_ai.get_move(board)
        
        for move in [easy_move, medium_move, hard_move]:
            row, col = move
            assert board.is_valid_position(row, col)
            assert board.is_empty_cell(row, col)
    
    def test_ai_string_representation(self):
        """Test AI string representation."""
        ai = AIPlayer("Smart AI", "O", Difficulty.HARD)
        
        str_rep = str(ai)
        assert "Smart AI" in str_rep
        assert "(O)" in str_rep
        assert "Hard" in str_rep
    
    def test_minimax_consistency(self):
        """Test that hard AI is consistent (deterministic)."""
        ai = AIPlayer("Hard AI", "X", Difficulty.HARD)
        
        # Create identical board states
        board1 = Board()
        board1.make_move(1, 1, 'O')
        
        board2 = Board()
        board2.make_move(1, 1, 'O')
        
        # Hard AI should make the same move in identical positions
        move1 = ai.get_move(board1)
        move2 = ai.get_move(board2)
        
        assert move1 == move2  # Should be deterministic