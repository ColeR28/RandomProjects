import random

randInt = random.randint(1,100)
numToGuess = str(randInt)
guessedNum = 0
isGuessed = "false"
playAgain = "y"

print("Would you like to guess?")
guess = input("If so type 0(thats a zero btw), if not type anything you feel like. Maybe a diary entry, how do you feel today?: ")

while playAgain == "y":
    if guess == "0":
        guessedNum = input("I'm thinking of a number between 1-100. Try to guess!: ")
        randInt = random.randint(1,100)
        numToGuess = str(randInt)
        
        while isGuessed == "false":
            
            if guessedNum == numToGuess: 
                print("Congratulations! You guess my number!")
                isGuessed == "true"
                break
            else:
                if guessedNum < numToGuess:
                    guessedNum = input("That's not it, it's higher, try again: ")
                else:
                    guessedNum = input("That's not it, it's lower, try again: ")
    else:
        chosenNum = input("Pick a number for me to guess. I promise I wont look :) ")
        print("HMM is your number  ", chosenNum, "  HAHAHAHA I'm just kidding")
        chosenNum = input("Pick another number between one and one-hundred: ")
        
        correct = "false"
        minNum = 1
        maxNum = 100
        
        while correct == "false":
            randInt = random.randint(minNum,maxNum)
            aiNum = str(randInt)
            print("Is your number ", aiNum)
            guessedCorrect = input(" y/higher/lower: ")


            if guessedCorrect == "y":
                print("HAHAHA twas to easy for me simple human!")
                playAgain = input("Would you like to play agian? y/n: ")
                if playAgain == "y":
                    break
                else:
                    playAgain = "n"
                    break
            elif guessedCorrect == "higher":
                minNum = int(aiNum) + 1
            
            else:
                maxNum = int(aiNum) - 1

