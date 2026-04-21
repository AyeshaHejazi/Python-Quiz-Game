print("=== MULTIPLE CHOICE QUIZ ===")
score = 0
# Question 1 formate: (question, options, correct_option)
questions = [
    ("What is the capital of France?", ["A) Berlin", "B) Madrid", "C) Paris", "D) Rome"], "C"),
    ("Which planet is known as the Red Planet?", ["A) Earth", "B) Mars", "C) Jupiter", "D) Saturn"], "B"),
    ("What is the largest ocean on Earth?", ["A) Atlantic", "B) Indian", "C) Arctic", "D) Pacific"], "D"),
    ("Who wrote 'To Kill a Mockingbird'?", ["A) Harper Lee", "B) Mark Twain", "C) J.K. Rowling", "D) Ernest Hemingway"], "A"),
    ("What is the chemical symbol for water?", ["A) H2O", "B) CO2", "C) O2", "D) NaCl"], "A"),
    ("Which country is known as the Land of the Rising Sun?", ["A) China", "B) Japan", "C) South Korea", "D) Thailand"], "B"),
    ("What is the largest mammal?", ["A) Elephant", "B) Blue Whale", "C) Giraffe", "D) Hippopotamus"], "B"),
    ("Who painted the Mona Lisa?", ["A) Vincent van Gogh", "B) Pablo Picasso", "C) Leonardo da Vinci", "D) Michelangelo"], "C"),
    ("What is the smallest prime number?", ["A) 0", "B) 1", "C) 2", "D) 3"], "C"),
    ("Which element has the atomic number 1?", ["A) Helium", "B) Hydrogen", "C) Oxygen", "D) Carbon"], "B")
]
for i, (question, options, correct_option) in enumerate(questions, 1):
    print(f"\nQuestion {i}: {question}")
    for option in options:
        print(option)
    answer = input("Your answer (A/B/C/D): ").upper()
    if answer == correct_option:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! The correct answer is {correct_option}.")
# Final score
print(f"\n{'=' * 30}")
print(f"FINAL SCORE: {score}/{len(questions)}")
percentage = (score / len(questions)) * 100
if percentage >= 90:
    print("Excellent! You have a great knowledge.")
elif percentage >= 70:
    print("Good job! You have a good understanding.")
elif percentage >= 50:
    print("Not bad! You have a fair understanding.")
else:
    print("Better luck next time! Keep learning.")
