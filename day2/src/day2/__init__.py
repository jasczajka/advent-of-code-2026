from pathlib import Path
from day2.parse_file_to_txt import parse_file_to_txt
from day2.calculate_move_count_from_program import calculate_move_count_from_program
from day2.rearrange_program_for_longest import rearrange_program_for_longest
from day2.calculate_move_count_from_program import calculate_move_count_from_program

def main() -> None:
    # part 1
    program = parse_file_to_txt(Path('input.txt'))
    print(calculate_move_count_from_program(program))

    program_2 = parse_file_to_txt(Path('input_2.txt'))
    rearranged_program = rearrange_program_for_longest(program_2)
    print(calculate_move_count_from_program(rearranged_program))

    # part 2
    # count waypoints in program
    # for each of waypoint
    # until counter is empty, increase
    # when the counter is empty, find next furthest waypoint


