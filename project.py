import random

target = random.randint(1,1000)

while True:
    userno = input("Guess the Target No.: or Quit(Q)")

    if(userno == "Q"):
        break

    userno = int(userno)
    if(userno == target):
        print("Success : Correct Number Guess !!")
        break

    elif(userno < target):
        print("Your NO. Is Too Small.. Take Bigger Guess--Guess Again")

    else:
        print("Your NO. Is Too Big.. Take Smaller Guess--Guess Again")




print ("----GAME OVER----")