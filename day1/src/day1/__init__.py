from pathlib import Path
from day1.parse_file_to_txt import parse_file_to_txt
from day1.parse_num_list import parse_num_list
from day1.find_n_most_common import find_n_most_common

def main() -> None:
    raw_text = parse_file_to_txt(Path("input.txt"))
    nums = parse_num_list(raw_text)
    top_3 = find_n_most_common(nums, 3)
    sum = 1
    for num in top_3:
        sum *=num
    print(sum)