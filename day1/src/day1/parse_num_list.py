def parse_num_list(raw_text: str) -> list[int]:
    list_to_return = []
    for line in raw_text.splitlines():
        if line.strip():
            list_to_return.append(int(line))
    return list_to_return