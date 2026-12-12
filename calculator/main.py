import sys


def calculate(left, operator, right):
    if operator == "+":
        return left + right
    if operator == "-":
        return left - right
    if operator == "*":
        return left * right
    if operator == "/":
        return left / right
    raise ValueError(f"Unknown operator: {operator}")


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 3:
        raise SystemExit("Usage: main.py LEFT OPERATOR RIGHT")

    left_text, operator, right_text = args
    left = float(left_text)
    right = float(right_text)
    print(calculate(left, operator, right))


if __name__ == "__main__":
    main()
