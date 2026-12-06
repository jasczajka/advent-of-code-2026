
from day2.calculate_move_count_from_program import calculate_move_count_from_program
from day2.calculate_move_count import calculate_move_count

WAYPOINT_PATTERN = list("roygbv")
TEST_PROGRAM = 'vbgyor'

def test_calculate_move_count_within_range():
    result = calculate_move_count('y', 'v')
    assert result == 3

def test_calculate_move_count_within_range_2():
    result = calculate_move_count('y', 'b')
    assert result == 2

def test_calculate_move_count_outside_range():
    result = calculate_move_count('y', 'r')
    assert result == 4

def test_calculate_move_count_outside_range_2():
    result = calculate_move_count('o', 'r')
    assert result == 5

def test_calculate_move_count_from_program():
    result = calculate_move_count_from_program(TEST_PROGRAM)
    assert result == 30