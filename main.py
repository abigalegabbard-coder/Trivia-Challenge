import requests; import html; import json

url = "https://opentdb.com/api.php?amount=5&type=multiple"
response = requests.get(url, timeout = 10)
data = response.json()

def get_questions():
    """Retrieves trivia questions from the API"""
    info = []
    for rec in data["results"]:
        stats = [
            html.unescape(rec["question"]), html.unescape(rec["difficulty"]), html.unescape(rec["category"]), 
            [html.unescape(rec["correct_answer"]), html.unescape(rec["incorrect_answers"])]
            ]
        info.append(stats)

def prepare_answers():
    """Combines, decodes, and randomizes answers"""

def display_question():
    """Displays the question and possible answers"""
    question_num = 1
    print(f"Question {question_num} of 5")

def get_user_answer(prompt):
    """Retrieves and validates the player's selection"""
    if prompt is str:
        print("Invalid input. Please enter a number from 1 to 4")
    elif 0 >= prompt or 5 <= prompt:
        print("Invalid selection. Please enter a number from 1 to 4")

def ask_question():
    """Manages an individual trivia question"""

# IS UNFINISHED - needs to calculate percentage and display the num of correct & incorrect answers
def display_results():
    """Calculates and displays final results"""
    print("========================================")
    print("              FINAL RESULTS")
    print("========================================")
    print("Total Questions: 5")
    print(f"Correct Answers: ")
    print(f"Incorrect Answers: ")
    print(f"Percentage Score: %")
    print()
    print("Thank you for playing Trivia Challenge!")
    print("========================================")


def main():
    display_results()

if __name__ == "__main__":
    main()