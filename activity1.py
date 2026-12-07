import random
playing = True
number = str(random.randint(0,9))
print("I will generate a number from 0 to 9, and you will have to guess the number one digit at a time.")
print("The game ends when you get 1 hero!")
while playing:
    guess = input("give me your best guess! \n")
    if number == guess:
        print("you win the game")
        print("the no. was",number)
        break
    else:
        print("your guess is not quite right, try again. \n")