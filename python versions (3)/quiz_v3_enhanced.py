# Quiz_final.py
import time

print("=" * 40)
print("     WELCOME TO THE QUIZ APP")
print("=" * 40)

# Get player name
name = input("\nEnter your name: ")
print(f"\nHello {name}! Let's see how smart you are...")
time.sleep(1)
score = 0
questions = [
# Each question is a tuple: (question text, [options], correct answer)
    #Question1
    ("What is the capital of France?", 
     ["A. London", "B. Berlin", "C. Paris", "D. Madrid"], 
     "C"),
    #Question2
    ("What is 5 + 7?", 
     ["A. 10", "B. 11", "C. 12", "D. 13"], 
     "C"),
    #Question3
    ("Which planet is known as the Red Planet?", 
     ["A. Mars", "B. Jupiter", "C. Venus", "D. Saturn"], 
     "A"),
    #Question4
    ("Who painted the Mona Lisa?", 
     ["A. Van Gogh", "B. Picasso", "C. Da Vinci", "D. Rembrandt"], 
     "C"),
    #Question5
    ("What is the largest ocean on Earth?", 
     ["A. Atlantic", "B. Indian", "C. Arctic", "D. Pacific"], 
     "D"),
    #Question6
    ("What is the chemical symbol for water?", 
     ["A. H2O", "B. CO2", "C. O2", "D. NaCl"],
     "A"),
    #Question7
    ("What year did the Titanic sink?", 
     ["A. 1910", "B. 1912", "C. 1914", "D. 1916"],
     "B"),
    #Question8
    ("What is the largest mammal?", 
     ["A. Elephant", "B. Blue Whale", "C. Giraffe", "D. Hippopotamus"],
     "B"),
    #Question9
    ("What is the smallest prime number?", 
     ["A. 0", "B. 1", "C. 2", "D. 3"],
     "C"),
    #Question10
    ("What is the speed of light?", 
     ["A. 300,000 km/s", "B. 150,000 km/s", "C. 450,000 km/s", "D. 600,000 km/s"],
     "A"),
    #Question11
    ("What is the powerhouse of the cell?", 
     ["A. Nucleus", "B. Mitochondria", "C. Ribosome", "D. Endoplasmic Reticulum"],
     "B"),
    #Question12
    ("What is the largest desert in the world?", 
     ["A. Sahara", "B. Arabian", "C. Gobi", "D. Antarctic"] ,
     "D"),
    #Question13
    ("What is the currency of Japan?", 
     ["A. Yen", "B. Dollar", "C. Euro", "D. Pound"],
     "A"),
    #Question14
    ("What is the tallest mountain in the world?", 
     ["A. K2", "B. Kangchenjunga", "C. Lhotse", "D. Everest"],
     "D"),
    #Question15
    ("What is the chemical symbol for gold?", 
     ["A. Au", "B. Ag", "C. Fe", "D. Pb"],
     "A"),
    #Question16
    ("What is the largest planet in our solar system?", 
     ["A. Earth", "B. Jupiter", "C. Saturn", "D. Neptune"],
     "B"),
    #Question17
    ("What is the smallest country in the world?", 
     ["A. Monaco", "B. Vatican City", "C. Nauru", "D. San Marino"],
     "B"),
    #Question18
    ("What is the most spoken language in the world?", 
     ["A. English", "B. Mandarin", "C. Spanish", "D. Hindi"],
     "B"),
    #Question19
    ("What is the longest river in the world?", 
     ["A. Amazon", "B. Nile", "C. Yangtze", "D. Mississippi"],
     "B"),
    #Question20
    ("What is the largest continent on Earth?", 
     ["A. Africa", "B. Asia", "C. Europe", "D. North America"],
     "B"),
]

# Ask each question
for i, (question, options, correct) in enumerate(questions, 1):
    print(f"\n Question {i}/{len(questions)}")
    print(question)
    for option in options:
        print(option)
    
 # Get answer with validation
    while True:
        answer = input("\nYour choice (A/B/C/D): ").upper()
        if answer in ['A', 'B', 'C', 'D']:
            break
        print("Invalid choice! Please enter A, B, C, or D")
    
    if answer == correct:
        print(" CORRECT! +1 point")
        score += 1
    else:
        print(f" WRONG! The correct answer was {correct}")

# Show correct answer text
        for option in options:
            if option.startswith(f"{correct}."):
                print(f"   Correct: {option}")
    
    print(f"Current score: {score}/{i}")
    time.sleep(1)

# Final results
print("\n" + "=" * 40)
print("QUIZ COMPLETE!")
print("=" * 40)
print(f"Player: {name}")
print(f"Final Score: {score}/{len(questions)}")
print(f"Percentage: {(score/len(questions))*100}%")

# Personalized feedback
if score == len(questions):
    print("\n PERFECT SCORE! You're a genius! ")
elif score >= len(questions) - 1:
    print("\n Excellent work! So close to perfect! ")
elif score >= len(questions) // 2:
    print("\n Good job! Keep learning! ")
else:
    print("\n Keep studying! You'll do better next time! ")

# Play again?
play_again = input("\nPlay again? (yes/no): ").lower()
if play_again == 'yes':
    print("\nRestarting...\n")
    # You'd need to wrap everything in a loop for this to work
    print("(Copy and run the code again to replay)")
else:
    print(f"\nThanks for playing, {name}! Goodbye! ")