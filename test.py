import requests; import html; import json; import random

class TooManyRquests(Exception):
    """Raised when there are too many requests to the API"""
    pass

def get_questions():
    """Retrieves trivia questions from the API"""
    try:
        print("Retrieving trivia questions...")
        url = "https://opentdb.com/api.php?amount=5&type=multiple"; response = requests.get(url, timeout=10)
        if response.status_code == 429:
            raise TooManyRquests("The Server Responded with a 429 code")
        data = response.json(); info = []
        for rec in data["results"]:
            stats = [
                html.unescape(rec["question"]), html.unescape(rec["difficulty"]), html.unescape(rec["category"]),
                [html.unescape(rec["correct_answer"]), *[html.unescape(answer) for answer in rec["incorrect_answers"]]]
                ]
            random.shuffle(stats[3])
            info.append(stats)
        print("5 questions successfully retrieved!")
        prepare_answers(info)
        for question_num in range(5):
            display_question(
                info[question_num][2], info[question_num][1], info[question_num][0],
                info[question_num][3], question_num+1)
    except Exception as e:
        print(e)

def prepare_answers(question_list):
    """Combines, decodes, and randomizes answers"""
    random.shuffle(question_list)

def display_question(category, difficulty, question, choices, question_num):
    """Displays the question and possible answers"""
    print(f"Question {question_num} of 5")
    print(f"Category: {category}")
    print(f"Difficulty: {difficulty}")
    print()
    print(question)
    for num, choice in  enumerate(choices, start = 1):
        print(f"{num}. {choice}")

def get_user_answer(correct):
    """Retrieves and validates the player's selection"""
    correct_choices = 0
    while True:
        user_choice = input("Enter your answer (1-4): ")
        if not user_choice.isdigit():
            print("Invalid input. Please enter a number from 1 to 4")
        elif int(user_choice) not in range(1, 5):
            print("Invalid selection. Please enter a number from 1 to 4")
        else:
            if user_choice - 1 == correct:
                print("Correct!")
                correct_choices += 1
            else:
                print("Incorrect!")
            print()

# IS UNFINISHED - needs to calculate percentage and display the num of correct & incorrect answers
def display_results(num_of_correct):
    """Calculates and displays final results"""
    print("========================================")
    print("             FINAL RESULTS")
    print("========================================")
    print("Total Questions: 5")
    print(f"Correct Answers: {num_of_correct}")
    print(f"Incorrect Answers: {5 - num_of_correct}")
    print(f"Percentage Score: {num_of_correct/5:.2f}%")
    print()
    print("Thank you for playing Trivia Challenge!")
    print("========================================")


def main():
    get_questions()

if __name__ == "__main__":
    main()