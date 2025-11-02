import random

def list_question():

    return [
        {
            "question": "What level is the Wish spell?",
            "choices": ["6th", "7th", "8th", "9th"],
            "answer": "9th"
        },
        {
            "question": "What condition causes a creature to automatically fail Strength and Dexterity saving throws?",
            "choices": ["Paralyzed", "Charmed", "Blinded", "Prone"],
            "answer": "Paralyzed"
        },
        {
            "question": "Which ability score affects initiative rolls?",
            "choices": ["Strength", "Dexterity", "Wisdom", "Intelligence"],
            "answer": "Dexterity"
        },
        {
            "question": "What is the hit die of a Wizard in D&D 5e?",
            "choices": ["d10", "d8", "d6", "d12"],
            "answer": "d6"
        },
        {
            "question": "What is the maximum number of attuned magic items a character can have?",
            "choices": ["1", "2", "3", "4"],
            "answer": "3"
        },
        {
            "question": "What action allows a character to avoid opportunity attacks when leaving a creature's range?",
            "choices": ["Dash", "Dodge", "Disengage", "Hide"],
            "answer": "Disengage"
        },
        {
            "question": "What type of creature is a “Beholder”?",
            "choices": ["Dragon", "Aberration", "Undead", "Elemental"],
            "answer": "Aberration"
        },
        {
            "question": "What is the source of power for a sorcerer?",
            "choices": ["Study and training", " Divine favor", "Innate magical bloodline", " Ritual magic"],
            "answer": "Innate magical bloodline"
        },
        {
            "question": "What is the name of the powerful evil entity that rules the Nine Hells?",
            "choices": ["Orcus", "Asmodeus", "Demogorgon", "Tiamat"],
            "answer": "Asmodeus"
        },
        {
            "question": "What is the name of the plane of existence that is a shadowy reflection of the Material Plane?",
            "choices": ["The Feywild", "The Elemental Plane of Air", "The Shadowfell", "The Astral Plane"],
            "answer": "The Shadowfell"
        }
    ]



def ask_question(question):
    print("\n" + question["question"])
    for idx, choice in enumerate(question["choices"],1):
            print(f"{idx}. {choice}")
    try:
        answer_idx=int(input("Your answer (1-4):")) -1
        an_answer= question["choices"][answer_idx]
        if an_answer == question["answer"]:
                print("Correct:)")
                return True
        else:
                print(f"Wrong! Such a loser LoL The correct answer was:{question['answer']}")
                return False
    except (ValueError, IndexError):
        print("Invalid input.Please enter the number 1-4.")
        return False

def running_quiz(questions):
            print ("Welcome to Dungeons and Dragons quiz project🧙🏿")
            score=0
            asked_questions = random.sample(questions,10)
            for q in asked_questions:
                if ask_question(q):
                    score+= 1
            print(f"\nYour final score: {score}/10")
            if score==10:
                print("Phenomenal! You are the dungeon master")
            elif score>=7:
                print("Good job,traveler")
            elif score>=4:
                print("You need to study spell more")
            else:
                print("Trolls might be smarter than you!")

def main():
     questions=list_question()
     running_quiz(questions)










if __name__ == "__main__":
    main()

