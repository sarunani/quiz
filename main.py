
from questions import questions
from quiz import Quiz
from result import show_result


def main():
    print("Welcome to Python Quiz Application!")

    name = input("Enter your name: ")

    print(f"\nHello, {name}! Let's start the quiz.")

    quiz = Quiz(questions)

    score = quiz.start()

    show_result(score, quiz.total_questions)

    print(f"\nThank you for participating, {name}!")


if __name__ == "__main__":
    main()
