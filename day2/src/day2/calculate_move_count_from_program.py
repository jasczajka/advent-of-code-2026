from day2.calculate_move_count import calculate_move_count, WAYPOINT_PATTERN

def calculate_move_count_from_program(program: list[str]) -> int:
    # first move from the start
    total_move_count = calculate_move_count(WAYPOINT_PATTERN[0], program[0])
    for i in range(0, len(program) - 1):
        total_move_count += calculate_move_count(program[i], program[i + 1])
    return total_move_count
