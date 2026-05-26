import random as rd
def randball():
    options=["Red","Blue","Yellow","Green","Red","Blue","Yellow","Green","Red","Blue","Yellow","Green","Red","Blue","Yellow","Green","Red","Blue","Yellow","Green","Red","Blue","Yellow","Green","Rainbow"]
    chosenball=rd.choice(options)
    probabilities=options.count(chosenball)/len(options)
    print("You got ",chosenball,"the chance of this is",probabilities)
    choice=input("Would you like to give it another go y/n")
    if choice=="y" or choice=="Y":
        randball()
randball()