from collections import defaultdict

def find_n_most_common(nums: list[int], n: int) -> list[int]:
    frequencies = defaultdict(int)
    for num in nums:
        frequencies[num] += 1
    sorted_frequencies = sorted(frequencies.items(), key=lambda item: item[1])[:n]
    return [pair[0] for pair in sorted_frequencies]
