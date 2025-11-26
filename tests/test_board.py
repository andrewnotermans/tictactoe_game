"""
Test suite for Board class.
Tests board functionality, move validation, and state management.
"""
import pytest
from src.game.board import Board


class TestBoard:
    """Test cases for the Board class."""
    
    def test_board_initialization(self):
        """Test board is properly initialized."""
        board = Board()
        
        assert board.SIZE == 3
        assert board.move_count == 0
        assert board.is_empty()
        assert not board.is_full()
        
        # Check all cells are empty
        for row in range(Board.SIZE):
            for col in range(Board.SIZE):
                assert board.get_symbol(row, col) is None
                assert board.is_empty_cell(row, col)
    
    def test_valid_position_checking(self):
        """Test position validation."""
        board = Board()
        
        # Valid positions
        assert board.is_valid_position(0, 0)
        assert board.is_valid_position(1, 1)
        assert board.is_valid_position(2, 2)
        
        # Invalid positions
        assert not board.is_valid_position(-1, 0)
        assert not board.is_valid_position(0, -1)
        assert not board.is_valid_position(3, 0)
        assert not board.is_valid_position(0, 3)
        assert not board.is_valid_position(5, 5)
    
    def test_make_move_success(self):
        """Test successful move making."""
        board = Board()
        
        # Make a valid move
        assert board.make_move(1, 1, 'X')
        assert board.get_symbol(1, 1) == 'X'
        assert board.move_count == 1
        assert not board.is_empty_cell(1, 1)
        
        # Make another move
        assert board.make_move(0, 0, 'O')
        assert board.get_symbol(0, 0) == 'O'
        assert board.move_count == 2
    
    def test_make_move_invalid_position(self):
        """Test move making with invalid positions."""
        board = Board()
        
        # Invalid positions should fail
        assert not board.make_move(-1, 0, 'X')
        assert not board.make_move(0, 3, 'X')
        assert not board.make_move(5, 5, 'X')
        assert board.move_count == 0
    
    def test_make_move_occupied_cell(self):
        """Test move making on occupied cell."""
        board = Board()
        
        # Make initial move
        assert board.make_move(1, 1, 'X')
        
        # Try to overwrite
        assert not board.make_move(1, 1, 'O')
        assert board.get_symbol(1, 1) == 'X'
        assert board.move_count == 1
    
    def test_undo_move(self):
        """Test move undoing."""
        board = Board()
        
        # Make a move then undo it
        assert board.make_move(1, 1, 'X')
        assert board.get_symbol(1, 1) == 'X'
        assert board.move_count == 1
        
        assert board.undo_move(1, 1)
        assert board.get_symbol(1, 1) is None
        assert board.move_count == 0
        assert board.is_empty_cell(1, 1)
    
    def test_undo_move_invalid(self):
        """Test invalid undo operations."""
        board = Board()
        
        # Can't undo from empty cell
        assert not board.undo_move(1, 1)
        
        # Can't undo from invalid position
        assert not board.undo_move(-1, 0)
        assert not board.undo_move(3, 3)
    
    def test_get_empty_cells(self):
        """Test getting empty cells."""
        board = Board()
        
        # Initially all cells empty
        empty_cells = board.get_empty_cells()
        assert len(empty_cells) == 9
        assert (1, 1) in empty_cells
        
        # After making moves
        board.make_move(1, 1, 'X')
        board.make_move(0, 0, 'O')
        
        empty_cells = board.get_empty_cells()
        assert len(empty_cells) == 7
        assert (1, 1) not in empty_cells
        assert (0, 0) not in empty_cells
        assert (0, 1) in empty_cells
    
    def test_board_full(self):
        """Test board full detection."""
        board = Board()
        
        # Fill the board
        moves = [
            (0, 0, 'X'), (0, 1, 'O'), (0, 2, 'X'),
            (1, 0, 'O'), (1, 1, 'X'), (1, 2, 'O'),
            (2, 0, 'X'), (2, 1, 'O'), (2, 2, 'X')
        ]
        
        for i, (row, col, symbol) in enumerate(moves):
            assert not board.is_full()  # Should not be full yet
            board.make_move(row, col, symbol)
            
        assert board.is_full()
        assert len(board.get_empty_cells()) == 0
    
    def test_board_copy(self):
        """Test board copying."""
        original = Board()
        original.make_move(1, 1, 'X')
        original.make_move(0, 0, 'O')
        
        copy_board = original.copy()
        
        # Should have same state
        assert copy_board.get_symbol(1, 1) == 'X'
        assert copy_board.get_symbol(0, 0) == 'O'
        assert copy_board.move_count == original.move_count
        
        # Should be independent
        copy_board.make_move(2, 2, 'X')
        assert original.get_symbol(2, 2) is None
        assert copy_board.get_symbol(2, 2) == 'X'
    
    def test_board_reset(self):
        """Test board reset."""
        board = Board()
        
        # Make some moves
        board.make_move(1, 1, 'X')
        board.make_move(0, 0, 'O')
        
        # Reset
        board.reset()
        
        # Should be like new
        assert board.move_count == 0
        assert board.is_empty()
        assert not board.is_full()
        
        for row in range(Board.SIZE):
            for col in range(Board.SIZE):
                assert board.get_symbol(row, col) is None
    
    def test_board_string_representation(self):
        """Test board string formatting."""
        board = Board()
        board.make_move(1, 1, 'X')
        board.make_move(0, 0, 'O')
        
        board_str = str(board)
        
        # Should contain headers and symbols
        assert "0   1   2" in board_str
        assert "O" in board_str
        assert "X" in board_str
        assert "|" in board_str
    
    def test_board_repr(self):
        """Test board representation."""
        board = Board()
        board.make_move(1, 1, 'X')
        
        repr_str = repr(board)
        
        assert "Board" in repr_str
        assert "move_count=1" in repr_str
        assert "grid=" in repr_str