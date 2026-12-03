
class Quiz:
    def __init__(self, questions):
        self.questions = questions
        self.score = 0
        self.total_questions = len(questions)

    def start(self):
        print("\n========== PYTHON QUIZ ==========\n")

        for index, question in enumerate(self.questions, start=1):
            print(f"\nQuestion {index}: {question['question']}")

            for option in question["options"]:
                print(option)

            answer = input("Enter your answer (A/B/C/D): ").strip().upper()

            while answer not in ["A", "B", "C", "D"]:
                print("Invalid choice. Please enter A, B, C, or D.")
                answer = input("Your answer: ").strip().upper()

            if answer == question["answer"]:
                print("Correct answer!")
                self.score += 1
            else:
                print(f"Wrong answer! Correct answer: {question['answer']}")

        return self.score
