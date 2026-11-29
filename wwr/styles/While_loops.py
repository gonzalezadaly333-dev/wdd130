# First ask them for the initial number
number = int(input("Please type a positive number:"))

#Check if it's negative, if so, enter the loop and keep going
#as long as it is negative.
while number < 0:
    print("Sorry, that is a negative number. Please try again.")
    number = int(input("Please type a positive number:"))

print(F"The number is: {number}")

answer = input("May I have a piece of candy? ")

while answer != "yes":
        answer = input("May I have a piece of candy? ")
print ("Thank you.")
