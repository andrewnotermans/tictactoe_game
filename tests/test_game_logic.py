"""
Test suite for game logic functionality.
Tests win detection, game state evaluation, and rule validation.
"""
import pytest
from src.game.board import Board
from src.game.game_logic import GameLogic, GameState


class TestGameLogic:
    """Test cases for GameLogic class."""
    
    def test_row_win_detection(self):
        """Test detection of row wins."""
        board = Board()
        
        # Test each row
        for row in range(3):
            test_board = Board()
            for col in range(3):
                test_board.make_move(row, col, 'X')
            
            assert GameLogic.check_winner(test_board) == 'X'
            assert GameLogic.get_game_state(test_board) == GameState.X_WINS
    
    def test_column_win_detection(self):
        """Test detection of column wins."""
        board = Board()
        
        # Test each column
        for col in range(3):
            test_board = Board()
            for row in range(3):
                test_board.make_move(row, col, 'O')
            
            assert GameLogic.check_winner(test_board) == 'O'
            assert GameLogic.get_game_state(test_board) == GameState.O_WINS
    
    def test_diagonal_win_detection(self):
        """Test detection of diagonal wins."""
        # Main diagonal (top-left to bottom-right)
        board1 = Board()
        for i in range(3):
            board1.make_move(i, i, 'X')
        
        assert GameLogic.check_winner(board1) == 'X'
        assert GameLogic.get_game_state(board1) == GameState.X_WINS
        
        # Anti-diagonal (top-right to bottom-left)
        board2 = Board()
        for i in range(3):
            board2.make_move(i, 2 - i, 'O')
        
        assert GameLogic.check_winner(board2) == 'O'
        assert GameLogic.get_game_state(board2) == GameState.O_WINS
    
    def test_no_winner_ongoing_game(self):
        """Test no winner in ongoing game."""
        board = Board()
        
        # Empty board
        assert GameLogic.check_winner(board) is None
        assert GameLogic.get_game_state(board) == GameState.PLAYING
        
        # Partial game
        board.make_move(1, 1, 'X')
        board.make_move(0, 0, 'O')
        
        assert GameLogic.check_winner(board) is None
        assert GameLogic.get_game_state(board) == GameState.PLAYING
    
    def test_draw_detection(self):
        """Test draw game detection."""
        board = Board()
        
        # Create a draw scenario
        moves = [
            (0, 0, 'X'), (0, 1, 'O'), (0, 2, 'X'),
            (1, 0, 'O'), (1, 1, 'X'), (1, 2, 'O'),
            (2, 0, 'O'), (2, 1, 'X'), (2, 2, 'O')
        ]
        
        for row, col, symbol in moves:
            board.make_move(row, col, symbol)
        
        assert GameLogic.check_winner(board) is None
        assert GameLogic.is_draw(board)
        assert GameLogic.get_game_state(board) == GameState.DRAW
    
    def test_game_over_detection(self):
        """Test game over detection."""
        # Ongoing game
        board1 = Board()
        board1.make_move(1, 1, 'X')
        assert not GameLogic.is_game_over(board1)
        
        # Won game
        board2 = Board()
        for i in range(3):
            board2.make_move(i, i, 'X')
        assert GameLogic.is_game_over(board2)
        
        # Draw game
        board3 = Board()
        moves = [
            (0, 0, 'X'), (0, 1, 'O'), (0, 2, 'X'),
            (1, 0, 'O'), (1, 1, 'X'), (1, 2, 'O'),
            (2, 0, 'O'), (2, 1, 'X'), (2, 2, 'O')
        ]
        for row, col, symbol in moves:
            board3.make_move(row, col, symbol)
        assert GameLogic.is_game_over(board3)
    
    def test_get_winning_line(self):
        """Test getting winning line coordinates."""
        # Row win
        board1 = Board()
        for col in range(3):
            board1.make_move(1, col, 'X')
        
        winning_line = GameLogic.get_winning_line(board1)
        expected = [(1, 0), (1, 1), (1, 2)]
        assert winning_line == expected
        
        # Column win
        board2 = Board()
        for row in range(3):
            board2.make_move(row, 2, 'O')
        
        winning_line = GameLogic.get_winning_line(board2)
        expected = [(0, 2), (1, 2), (2, 2)]
        assert winning_line == expected
        
        # Diagonal win
        board3 = Board()
        for i in range(3):
            board3.make_move(i, i, 'X')
        
        winning_line = GameLogic.get_winning_line(board3)
        expected = [(0, 0), (1, 1), (2, 2)]
        assert winning_line == expected
        
        # No winner
        board4 = Board()
        board4.make_move(0, 0, 'X')
        assert GameLogic.get_winning_line(board4) is None
    
    def test_evaluate_position(self):
        """Test position evaluation for AI."""
        # Winning position for X
        board1 = Board()
        for i in range(3):
            board1.make_move(i, i, 'X')
        
        assert GameLogic.evaluate_position(board1, 'X') == 10
        assert GameLogic.evaluate_position(board1, 'O') == -10
        
        # Ongoing game
        board2 = Board()
        board2.make_move(1, 1, 'X')
        
        assert GameLogic.evaluate_position(board2, 'X') == 0
        assert GameLogic.evaluate_position(board2, 'O') == 0
    
    def test_get_possible_moves(self):
        """Test getting possible moves."""
        board = Board()
        
        # Empty board - all moves possible
        moves = GameLogic.get_possible_moves(board)
        assert len(moves) == 9
        
        # After some moves
        board.make_move(1, 1, 'X')
        board.make_move(0, 0, 'O')
        
        moves = GameLogic.get_possible_moves(board)
        assert len(moves) == 7
        assert (1, 1) not in moves
        assert (0, 0) not in moves
    
    def test_simulate_move(self):
        """Test move simulation."""
        original = Board()
        original.make_move(1, 1, 'X')
        
        # Simulate a move
        simulated = GameLogic.simulate_move(original, 0, 0, 'O')
        
        # Original should be unchanged
        assert original.get_symbol(0, 0) is None
        
        # Simulated should have the move
        assert simulated.get_symbol(0, 0) == 'O'
        assert simulated.get_symbol(1, 1) == 'X'
    
    def test_format_game_result(self):
        """Test game result formatting."""
        result1 = GameLogic.format_game_result(GameState.X_WINS, "Alice", "Bob")
        assert "Alice" in result1 and "wins" in result1
        
        result2 = GameLogic.format_game_result(GameState.O_WINS, "Alice", "Bob") 
        assert "Bob" in result2 and "wins" in result2
        
        result3 = GameLogic.format_game_result(GameState.DRAW, "Alice", "Bob")
        assert "draw" in result3.lower()
        
        result4 = GameLogic.format_game_result(GameState.PLAYING, "Alice", "Bob")
        assert "progress" in result4.lower()
    
    def test_complex_win_scenarios(self):
        """Test complex win scenarios."""
        # Almost win scenarios that shouldn't trigger win
        board = Board()
        
        # Two in a row, not three
        board.make_move(0, 0, 'X')
        board.make_move(0, 1, 'X')
        assert GameLogic.check_winner(board) is None
        
        # Two in diagonal, not three
        board2 = Board()
        board2.make_move(0, 0, 'O')
        board2.make_move(1, 1, 'O')
        assert GameLogic.check_winner(board2) is None
        
        # Mixed symbols in line
        board3 = Board()
        board3.make_move(0, 0, 'X')
        board3.make_move(0, 1, 'O')
        board3.make_move(0, 2, 'X')
        assert GameLogic.check_winner(board3) is None