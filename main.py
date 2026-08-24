usrInput = int(input("Enter a number: "))

strInput = str(usrInput)
reversedInput = strInput[::-1]

reversedInput = int(reversedInput)

if reversedInput == usrInput:
    print("Palindrome Nunber")
else:
    print("Not Palindrome Nunber")