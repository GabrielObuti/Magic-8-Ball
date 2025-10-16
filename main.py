import random

name = input("Insert your name: ")
question = input("Insert your question: ")
answer = ""
decision = ""

#Random number between 1~12
random_number = random.randint(1, 12)

#If to give the answers
if random_number == 1:
    answer = "Yes - definitely"
elif random_number == 2:
    answer = "It is decidedly so"
elif random_number == 3:
    answer = "Without a doubt"
elif random_number == 4:
    answer = "Reply hazy, try again"
elif random_number == 5:
    answer = "Ask again later"
elif random_number == 6:
    answer = "Better not tell you now"
elif random_number == 7:
    answer = "My sources say no"
elif random_number == 8:
    answer = "Outlook not so good"
elif random_number == 9:
    answer = "Very doubtful"
elif random_number == 10:
    answer = "Let's think about it later"
elif random_number == 11:
    answer = "I'm sorry, but NO and NO"

#Check if the question is empty
if question == "":
    print("Sorry, try to insert a question!")
else:
    if name == "":
        print(f"Question: {question}")
        print(f"Magic 8-ball answer: {answer}")
        print()
        decision = input("""1 - Continue ; 2 - Exit """)
    else:
        print(f"{name} asks: {question}")
        print(f"Magic 8-ball answer: {answer}")
        print()
        decision = input("""1 - Continue ; 2 - Exit """)

#Loop to decide to continue or to exit
while decision == "1":
    name = input("Insert your name: ")
    question = input("Insert your question: ")
    answer = ""

    random_number = random.randint(1, 12)

    if random_number == 1:
        answer = "Yes - definitely"
    elif random_number == 2:
        answer = "It is decidedly so"
    elif random_number == 3:
        answer = "Without a doubt"
    elif random_number == 4:
        answer = "Reply hazy, try again"
    elif random_number == 5:
        answer = "Ask again later"
    elif random_number == 6:
        answer = "Better not tell you now"
    elif random_number == 7:
        answer = "My sources say no"
    elif random_number == 8:
        answer = "Outlook not so good"
    elif random_number == 9:
        answer = "Very doubtful"
    elif random_number == 10:
        answer = "Let's think about it later"
    elif random_number == 11:
        answer = "I'm sorry, but NO and NO"

    if question == "":
        print("Sorry, try to insert a question!")
    else:
        if name == "":
            print(f"Question: {question}")
            print(f"Magic 8-ball answer: {answer}")
            print()
            decision = input("""1 - Continue ; 2 - Exit """)
        else:
            print(f"{name} asks: {question}")
            print(f"Magic 8-ball answer: {answer}")
            print()
            decision = input("""1 - Continue ; 2 - Exit """)

    if decision == "2":
        break




