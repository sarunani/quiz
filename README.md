
# Python Quiz Application

## 1. Project Overview

The Python Quiz Application is a simple command-line-based quiz system developed using Python.

It allows users to answer multiple-choice questions, checks their answers, calculates their final score, and displays their performance at the end of the quiz.

The project is designed for beginners to understand Python programming concepts such as functions, classes, objects, loops, conditional statements, lists, dictionaries, and modules.

## 2. Technologies Used

- **Programming Language:** Python 3
- **Interface:** Command Line Interface (CLI)
- **External Libraries:** None

This project uses Python's built-in features and does not require any third-party packages.

### File Description

| File | Description |
|---|---|
| main.py | Main entry point of the application. |
| questions.py | Stores quiz questions, options, and correct answers. |
| quiz.py | Handles quiz execution, answer validation, and scoring. |
| result.py | Calculates percentage and displays final results. |
| README.md | Project documentation and instructions. |

## 3. How to Run the Project

### Prerequisites

Make sure Python 3 is installed on your computer.

Check your Python installation:

```bash
python --version
```

Alternatively:

```bash
python3 --version
```

### Step 1: Download or Clone the Project

Open your terminal and navigate to the project directory.

```bash
cd python_quiz
```

### Step 2: Run the Application

Execute the following command:

```bash
python main.py
```

On some Linux or macOS systems, use:

```bash
python3 main.py
```

### Step 3: Start Playing

- Enter your name.
- Read each question carefully.
- Select an answer using A, B, C, or D.
- View whether your answer is correct.
- Complete all questions to see your final result.

## 4. Sample Output

```text
Welcome to Python Quiz Application!

Enter your name: Sunita

Hello, Sunita! Let's start the quiz.

========== PYTHON QUIZ ==========

Question 1: What is the output of print(2 ** 3)?

A. 6
B. 8
C. 9
D. 5

Enter your answer (A/B/C/D): B
Correct answer!

Question 2: Which data type stores True or False?

A. int
B. str
C. bool
D. list

Enter your answer (A/B/C/D): C
Correct answer!

Question 3: Which keyword defines a function in Python?

A. function
B. def
C. fun
D. define

Enter your answer (A/B/C/D): A
Wrong answer! Correct answer: B

========== QUIZ RESULT ==========

Total Questions : 5
Correct Answers : 4
Wrong Answers   : 1
Percentage      : 80.00%
Performance: Excellent!

=================================

Thank you for participating, Sunita!
```

*Note: The sample output is illustrative.*


## 5. Future Enhancements

The application can be extended with additional features:

- Random question selection.
- Multiple difficulty levels (Easy, Medium, Hard).
- Quiz timer.
- User login and registration.
- Leaderboard system.
- Save quiz history using JSON or a database.
- Graphical User Interface (GUI).
- Admin panel to manage questions.

