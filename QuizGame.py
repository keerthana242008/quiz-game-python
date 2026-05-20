print("Welcome to the Quiz Game 😊!")

score = 0

answer = input("What is the capital of India? ")

if answer.lower() == "delhi":
    print("Correct 😍 !")
    score += 1
else:
    print("Opps Wrong answer!")

answer = input("Which language are we learning? ")

if answer.lower() == "python":
 print("Correct 😍 !")
    
 score += 1
else:
    print("Opps Wrong answer!")

print("Your final score is: ", score )