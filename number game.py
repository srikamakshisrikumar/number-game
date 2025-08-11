from ast import Try
import random #importing module
playing=True#initialise
number=str(random.randint(10,20))#random in-built function
print("I will generate a number from 0 to 9, and you have to \
guess the number one digit at a time.")
print("the game ends when you get one hero!")
#iterate loop till the condition is true 
while playing:
    guess=input("give me your best guess!\n")
    if number==guess:
        print("you win the game")
        print("the number was",number)
        break
    else:
        print("Your guess isn't quite right. Try again.\n")