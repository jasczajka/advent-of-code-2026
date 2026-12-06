from pathlib import Path

def parse_file_to_txt(path: Path) -> str:
    return path.read_text(encoding="utf-8")