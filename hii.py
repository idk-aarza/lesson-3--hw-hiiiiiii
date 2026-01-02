#write a code to check if no is armstrong or not
# armstrong no is a no, that the sum of digits of the no.s cube is equal to the no.

#for ex: 153, 1^3 + 5^3 + 3^3= 153


a=int(input("Enter a no."))


num = int(input("Enter a number: "))    # takes a number from the user and converts it into an integer.
sum = 0 #Initializes a variable sum to store the sum of powered digits.
temp = num #Stores the original number in temp so that num is not changed while calculations are done
digits = len(str(num)) # Counts how many digits are in the number.

while temp > 0: #Starts a loop that runs until all digits of the number are processed.
    digit = temp % 10  #Extracts the last digit of the number.
    sum += digit ** digits #Raises the digit to the power of total digits and adds it to sum.
    temp //= 10 #Removes the last digit from temp

if sum == num: #Checks whether the calculated sum is equal to the original number.
    print(num, "is an Armstrong number") #Prints this if the condition is true.
else:
    print(num, "is not an Armstrong number") #Prints this if the condition is false.