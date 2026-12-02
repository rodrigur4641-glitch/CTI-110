# Ruth Rodriguez
# November 29, 2026
# P4LAB2
# Use while loop and for loop together


''' 
Get interger from the user 
Determine id the number is positive or negative, 
If the number is positive, then display multiplication table 
If the number is negative, tell user the program cannot accept it.
Ask user to run again?
If yes, run program and start over
If no, end program
'''

run_again = "yes" 

while run_again != "no":

    user_num = int(input("Enteran integer: "))

    if user_num >0: 
        # display mutiplication table for that value and range (1-12)
        for item in range (1, 13):
            print(f"{user_num} * {item} = {user_num * item}")
    else:
        print("The program does not handle negative values.")

    run_again = input("Would you like to run the program again?: ")

# Loop has been been broken. User entered "no" program will end. 
print("Program is ending...")