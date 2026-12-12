import argparse


def count_words(text: str) -> int:
    """Return the number of whitespace-separated words."""
    return len(text.split())


def count_lines(text: str) -> int:
    """Return the number of lines, treating empty text as zero lines."""
    if not text:
        return 0
    return text.count("\n") + 1


def main() -> None:
    parser = argparse.ArgumentParser(description="Count words and lines in text.")
    parser.add_argument("text", help="Text to analyze.")
    args = parser.parse_args()
    print(f"Words: {count_words(args.text)}")
    print(f"Lines: {count_lines(args.text)}")


if __name__ == "__main__":
    main()
