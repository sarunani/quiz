
def show_result(score, total):
    percentage = (score / total) * 100

    print("\n========== QUIZ RESULT ==========")
    print(f"Total Questions : {total}")
    print(f"Correct Answers : {score}")
    print(f"Wrong Answers   : {total - score}")
    print(f"Percentage      : {percentage:.2f}%")

    if percentage >= 80:
        print("Performance: Excellent!")
    elif percentage >= 60:
        print("Performance: Good!")
    elif percentage >= 40:
        print("Performance: Average!")
    else:
        print("Performance: Needs Improvement!")

    print("=================================")
