WAYPOINT_PATTERN = list("roygbv")

def calculate_move_count(current_pos: str, target: str) -> int:
    index_pos = WAYPOINT_PATTERN.index(current_pos)
    target_pos = WAYPOINT_PATTERN.index(target)

    is_target_within_cycle = target in WAYPOINT_PATTERN[index_pos:]
    if current_pos == target:
        return len(WAYPOINT_PATTERN)
    elif is_target_within_cycle:
        moves = target_pos -  index_pos
    else:
        moves = len(WAYPOINT_PATTERN) - index_pos + WAYPOINT_PATTERN.index(target)
    return moves
