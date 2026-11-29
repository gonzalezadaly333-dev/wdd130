import random

# 1.INITIALIZE
guess = 0
count = 0
play = "yes"
# 2. GET VALUES
# 3. DO WORK
while play == "yes":
    number = random.randint(1,100)
    guess = 0
    count = 0
    while guess != number:
        guess = int(input("What is your guess?"))
        count += 1
        if guess < number:
            print("Lower")
        elif guess > number:
            print("Higher")
        else:
            print("You guessed it!")
    print(f"It took you {count} guesses")
    print()
    play = input("Would you like to play again (yes/no)")
print("Thank you for playing. Goodbye.")
# 4. DISPLAY RESULTS

