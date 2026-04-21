#quiz questions and answers
print("=== GENERAL KNOWLEDGE QUIZ ===\n")
score = 0
# Question 1
print("1. What is the capital of France?")
answer=input("Your answer: ").lower()
if answer == "paris":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is Paris.\n")
# Question 2
print("2. Who wrote 'Romeo and Juliet'?")
answer=input("Your answer: ").lower()
if answer == "william shakespeare":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is William Shakespeare.\n")
# Question 3
print("3. What is the largest planet in our solar system?")
answer=input("Your answer: ").lower()
if answer == "jupiter":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is Jupiter.\n")
# Question 4
print("4. In which year did the Titanic sink?")
answer=input("Your answer: ").lower()
if answer == "1912":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is 1912.\n")
# Question 5
print("5. What is the chemical symbol for gold?")
answer=input("Your answer: ").lower()
if answer == "au":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is Au.\n")
# Question 6
print("6. Who painted the Mona Lisa?")
answer=input("Your answer: ").lower()
if answer == "leonardo da vinci":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is Leonardo da Vinci.\n")
# Question 7
print("7. What is the smallest country in the world?")
answer=input("Your answer: ").lower()
if answer == "vatican city":
    print("Correct!\n")
    score += 1  
else:
    print("Wrong! The correct answer is Vatican City.\n")
# Question 8
print("8. Who is the author of 'Harry Potter' series?")
answer=input("Your answer: ").lower()
if answer == "j.k. rowling":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is J.K. Rowling.\n")
# Question 9
print("9. What is the largest mammal in the world?")    
answer=input("Your answer: ").lower()
if answer == "blue whale":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is Blue Whale.\n")
# Question 10   
print("10. What is the chemical formula for water?")
answer=input("Your answer: ").lower()
if answer == "h2o":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is H2O.\n")
# Final score
print(f"Your final score is: {score}/10")

