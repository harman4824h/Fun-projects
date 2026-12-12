"""A tiny multiple-choice quiz using only the Python standard library."""

QUESTIONS = [
    {"question": "What is the capital of France?", "answer": "Paris"},
    {"question": "How many continents are there?", "answer": "7"},
    {"question": "Which planet is known as the Red Planet?", "answer": "Mars"},
]


def score_answers(questions, answers):
    """Return the number correct, ignoring case and surrounding whitespace."""
    if len(questions) != len(answers):
        raise ValueError("the number of answers must match the questions")

    return sum(
        answer.strip().casefold() == question["answer"].strip().casefold()
        for question, answer in zip(questions, answers)
    )


def main():
    answers = [
        input(f"{question['question']} ")
        for question in QUESTIONS
    ]
    score = score_answers(QUESTIONS, answers)
    print(f"You scored {score} out of {len(QUESTIONS)}.")


if __name__ == "__main__":
    main()
