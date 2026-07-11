import random
s=random.randint(1,100)
x=0
while True:
    x=x+1
    n=int(input("enter the number between 1 to 100"))
    if(s==n):
        print("you have won the game! in ",x,"trail")
        break
    elif s<n:
        print("Go lower")
    elif (s>n):
        print("Go heigher")