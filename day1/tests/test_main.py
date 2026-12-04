from day1.parse_num_list import parse_num_list

SAMPLE_INPUT = """
1
2
3
"""

def test_parse_num_list():
    result = parse_num_list(SAMPLE_INPUT)
    assert result == [1, 2, 3]