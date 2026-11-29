print("Welcome to the word guessing game!")

secret_word = "mosiah"
guess = ""
guess_count =0

print("Your hint is:")
for index in range(len(secret_word)):
    print("_", end="")
print()

while guess != secret_word:
    guess = input("What is your guess? ").lower()
    guess_count = guess_count + 1

    
    if len(guess) != len(secret_word):
        print("Sorry, the guess must have the same number of letters as the secret word. ")
   
    elif guess != secret_word:
        print("Your hint is:", end= "")

        
    for index in range(len(secret_word)):
     if guess[index] == secret_word[index]:
      print(guess[index].upper(), end="")

     elif guess[index] in secret_word:
        print(guess[index].lower(), end="")
     else: 
        print("", end="")
    print()


print("Congratulations! You guessed it!")
print("It took you", guess_count, "guesses")
 
