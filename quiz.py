print("Quiz App")

questions = []
answers = []

n = int(input("How many questions do you want to add? "))

for i in range(n):
    q = input("\nEnter question: ")
    o1 = input("Option 1: ")
    o2 = input("Option 2: ")
    o3 = input("Option 3: ")
    a = int(input("Correct option number (1-3): "))

    questions.append([q, o1, o2, o3])
    answers.append(a)

score = 0

print("\nStarting Quiz")

for i in range(n):
    print("\n" + questions[i][0])
    print("1.", questions[i][1])
    print("2.", questions[i][2])
    print("3.", questions[i][3])

    ans = int(input("Enter answer: "))

    if ans == answers[i]:
        score += 1

print("\nYour Score:", score, "/", n)
