import random
def guess(a,g):
    n=int(input("Enter your Guess: "))
    if(n==a):
        print(f"You Guessed in {g+1} attempts")
    elif(n>a):
        print("High")
        guess(a,g+1)
    elif(n<a):
        print("Low")
        guess(a,g+1)
a=random.randint(0,100)
g=0

guess(a,g)
