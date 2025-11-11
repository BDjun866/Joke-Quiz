questions = ("What does the earth do while rotating?: ",
             "I am on a seafood diet.: ",
             "Are Malaysian earth tigers beautiful?: ")

options = (("A. It makes my day", "B. It makes me dizzy", "C. idk", "D. ?"),
           ("A. baby shark", "B. I see food and i eat it", "C. 987", "D. seafood"),
           ("A. disgusting", "B. cute", "C. scary", "D. yes"),)
answers = ("A", "B", "D")
guesses = []
score = 0
question_num = 0

for question in questions:
    print("-------------")
    print(question)
    for option in options[question_num]:
        