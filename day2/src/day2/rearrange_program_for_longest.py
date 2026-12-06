from day2.calculate_move_count import calculate_move_count, WAYPOINT_PATTERN
from collections import defaultdict

def rearrange_program_for_longest(program: str) -> list[str]:
    result = []
    waypoint_counter = defaultdict(int)
    # count waypoints in program
    current_waypoint = 'r'
    for waypoint in program:
        waypoint_counter[waypoint] += 1

    while waypoint_counter:

        max_distance = -1
        next_waypoint = None
        # furthest waypoint
        for target in waypoint_counter:
            distance = calculate_move_count(current_waypoint, target)

            if distance > max_distance:
                max_distance = distance
                next_waypoint = target

        result.append(next_waypoint)
        current_waypoint = next_waypoint
        waypoint_counter[next_waypoint] -= 1

        if waypoint_counter[next_waypoint] == 0:
            del waypoint_counter[next_waypoint]
    return result